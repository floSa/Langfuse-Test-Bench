"""Agent écrit à la main (une boucle, le client OpenAI), suivi par Langfuse."""
import json

from langfuse import get_client, observe                                          # AJOUT
from langfuse.openai import OpenAI                                                # MODIFIÉ (avant : from openai import OpenAI)
import outils
from outils import CLE_MODELE, CONSIGNE, MODELE, QUESTION, URL_MODELE

client = OpenAI(base_url=URL_MODELE, api_key=CLE_MODELE)
OUTILS = {"lire_commande": outils.lire_commande, "calculer_livraison": outils.calculer_livraison}


def fiche(nom, parametres):
    """Décrit un outil au modèle, dans le format attendu par l'API."""
    return {"type": "function", "function": {
        "name": nom, "description": OUTILS[nom].__doc__,
        "parameters": {"type": "object", "properties": parametres, "required": list(parametres)}}}


FICHES = [fiche("lire_commande", {"numero": {"type": "string"}}),
          fiche("calculer_livraison", {"ville": {"type": "string"}, "poids_kg": {"type": "number"}})]


@observe(as_type="tool")                                                          # AJOUT
def executer(nom, arguments):
    get_client().update_current_span(name=nom, input=arguments)                   # AJOUT
    return OUTILS[nom](**arguments)


@observe(name="agent-maison", as_type="agent")                                    # AJOUT
def agent(question):
    messages = [{"role": "system", "content": CONSIGNE}, {"role": "user", "content": question}]
    for _ in range(6):                                  # six tours au plus
        reponse = client.chat.completions.create(model=MODELE, messages=messages, tools=FICHES)
        message = reponse.choices[0].message
        if not message.tool_calls:
            return message.content
        messages.append(message.model_dump(exclude_none=True))
        for appel in message.tool_calls:
            resultat = executer(appel.function.name, json.loads(appel.function.arguments))
            messages.append({"role": "tool", "tool_call_id": appel.id, "content": json.dumps(resultat, ensure_ascii=False)})
    return "Pas de réponse après six tours."


print(agent(QUESTION))
get_client().flush()                                                              # AJOUT
