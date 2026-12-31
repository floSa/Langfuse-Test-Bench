"""L'agent écrit à la main du chapitre 05, rangé en module pour les exemples suivants.

Différence avec 07_agent_maison_suivi.py : la consigne et l'historique sont des paramètres.
"""
import json

import outils
from langfuse import get_client, observe
from langfuse.openai import OpenAI
from outils import CLE_MODELE, CONSIGNE, MODELE, URL_MODELE

client = OpenAI(base_url=URL_MODELE, api_key=CLE_MODELE)
OUTILS = {"lire_commande": outils.lire_commande, "calculer_livraison": outils.calculer_livraison}


def fiche(nom, parametres):
    return {"type": "function", "function": {
        "name": nom, "description": OUTILS[nom].__doc__,
        "parameters": {"type": "object", "properties": parametres, "required": list(parametres)}}}


FICHES = [fiche("lire_commande", {"numero": {"type": "string"}}),
          fiche("calculer_livraison", {"ville": {"type": "string"}, "poids_kg": {"type": "number"}})]


@observe(as_type="tool")
def executer(nom, arguments):
    get_client().update_current_span(name=nom, input=arguments)
    return OUTILS[nom](**arguments)


@observe(name="agent-maison", as_type="agent")
def agent(question, consigne=CONSIGNE, historique=()):
    messages = [{"role": "system", "content": consigne}, *historique, {"role": "user", "content": question}]
    for _ in range(6):
        reponse = client.chat.completions.create(model=MODELE, messages=messages, tools=FICHES)
        message = reponse.choices[0].message
        if not message.tool_calls:
            return message.content
        messages.append(message.model_dump(exclude_none=True))
        for appel in message.tool_calls:
            resultat = executer(appel.function.name, json.loads(appel.function.arguments))
            messages.append({"role": "tool", "tool_call_id": appel.id, "content": json.dumps(resultat, ensure_ascii=False)})
    return "Pas de réponse après six tours."
