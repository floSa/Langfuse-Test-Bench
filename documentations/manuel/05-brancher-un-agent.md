# 05. Brancher Langfuse sur un agent

> Ce chapitre apprend à suivre un agent LangGraph, un agent Deep Agents, un agent écrit à la main, et tout autre outil.
> **Point de départ** : le terminal, dans le dossier du dépôt ; la première trace du chapitre 04 est arrivée.
> **Durée** : environ 30 minutes. **Avant** : chapitres 03 et 04.

## Ce qu'il faut savoir

Les trois agents de ce chapitre font exactement la même tâche. Ils reçoivent la question « Où en est la commande C-102, et combien coûte sa livraison à Lyon ? » et disposent de deux outils : `lire_commande`, qui donne l'article, le poids et le statut, et `calculer_livraison`, qui donne un prix pour une ville et un poids. La bonne réponse est 12,20 €. Avec un petit modèle, chacun des trois agents se trompe parfois sur ce prix : un résultat différent de celui du manuel n'est pas une panne.

Pour chacun, on lit d'abord l'agent seul, puis les lignes à ajouter, puis ce qui apparaît dans Langfuse.

| Façon d'écrire l'agent | Ce qu'on ajoute | Lignes |
|---|---|---|
| LangGraph | un « rappel » (« callback ») donné à l'agent, qui prévient Langfuse à chaque étape | 5 |
| Deep Agents | exactement le même | 5 |
| Code écrit à la main | un client OpenAI fourni par Langfuse, et `@observe` devant les fonctions | 6 |
| Autre outil ou autre langage | la norme OpenTelemetry | selon l'outil |

Aucune ne change le comportement de l'agent.

## Choisir le serveur de modèles

Les agents parlent à n'importe quel serveur « compatible OpenAI », c'est-à-dire qui accepte les mêmes demandes que celui d'OpenAI. LM Studio, Ollama, llama.cpp et vLLM en proposent un sur l'ordinateur ; beaucoup de fournisseurs en ligne aussi. Le modèle choisi doit savoir appeler des outils.

**Étape 1. Choisir ou lancer un serveur**
Avec un serveur déjà en marche, passer à l'étape 2. Sinon, le dépôt sait en lancer un petit, celui des essais de ce manuel. Il demande une carte graphique NVIDIA utilisable par Docker et environ 4 Go de mémoire graphique. Télécharger le modèle (2,7 Go), puis démarrer :

```bash
mkdir -p donnees/modeles && curl -L -o donnees/modeles/Qwen3.5-4B-Q4_K_M.gguf https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/resolve/main/Qwen3.5-4B-Q4_K_M.gguf
```

```bash
service/modele.sh demarrer
```

*Résultat* : « modèle prêt : http://127.0.0.1:3212/v1 ». Le fichier `.env` contient déjà cette adresse : passer directement à l'étape 3. Pour l'éteindre : `service/modele.sh arreter`.

Sans carte graphique, prendre un fournisseur en ligne, ou LM Studio sur un autre ordinateur.

**Étape 2. Renseigner le serveur**
Ouvrir `banc-essai/exemples/.env` et compléter les trois dernières lignes. Exemples d'adresses habituelles :

| Serveur | `LLM_BASE_URL` | `LLM_API_KEY` |
|---|---|---|
| LM Studio | `http://127.0.0.1:1234/v1` | n'importe quel mot |
| Ollama | `http://127.0.0.1:11434/v1` | n'importe quel mot |
| llama.cpp (`llama-server`) | `http://127.0.0.1:8080/v1` | n'importe quel mot, sauf clé choisie au lancement |
| vLLM | `http://127.0.0.1:8000/v1` | n'importe quel mot, sauf clé choisie au lancement |
| Fournisseur en ligne | l'adresse donnée par sa documentation | la clé du compte |

Un serveur lancé sous Windows n'est pas toujours visible d'Ubuntu à l'adresse `127.0.0.1`. Si l'étape 3 échoue, autoriser dans ce serveur l'accès depuis le réseau local et utiliser l'adresse de l'ordinateur.

`LLM_MODEL` est le nom du modèle, tel que le serveur l'annonce. Les essais de ce manuel utilisent llama.cpp avec le petit modèle Qwen3.5-4B ; les réponses varient d'un modèle à l'autre et d'un essai à l'autre.

**Étape 3. Vérifier que le serveur répond**
Remplacer l'adresse par la sienne ; un fournisseur en ligne demande en plus `-H "Authorization: Bearer <clé>"` :

```bash
curl http://127.0.0.1:3212/v1/models
```

*Résultat* : un texte qui contient le nom du modèle.

## La tâche commune

Les deux outils sont des fonctions Python ordinaires. Elles sont dans `outils.py`, avec trois commandes fictives.

```python
"""La tâche commune aux trois agents : renseigner un client d'un atelier de vélos (données fictives).

Deux outils ordinaires, écrits en Python, sans rien de propre à Langfuse.
"""
import os

COMMANDES = {
    "C-101": {"article": "pneu 700x32", "prix": 34.90, "poids_kg": 0.9, "statut": "expédiée"},
    "C-102": {"article": "roue avant", "prix": 119.00, "poids_kg": 2.4, "statut": "en préparation"},
    "C-103": {"article": "selle confort", "prix": 49.50, "poids_kg": 0.7, "statut": "livrée"},
}
TARIF_AU_KILO = {"Lyon": 3.0, "Paris": 3.5, "Nantes": 4.0}

CONSIGNE = (
    "Tu es l'assistant de l'Atelier Vélo. Utilise les outils pour trouver les faits, n'invente rien. "
    "Réponds en français, en deux phrases au plus."
)
QUESTION = "Où en est la commande C-102, et combien coûte sa livraison à Lyon ?"

# le serveur de modèles, choisi dans le fichier .env
MODELE = os.environ.get("LLM_MODEL", "")
URL_MODELE = os.environ.get("LLM_BASE_URL", "")
CLE_MODELE = os.environ.get("LLM_API_KEY", "sans-cle")


def lire_commande(numero: str) -> dict:
    """Donne l'article, le prix, le poids en kilos et le statut d'une commande, par son numéro (exemple : C-101)."""
    if numero not in COMMANDES:
        raise ValueError(f"commande inconnue : {numero}")
    return COMMANDES[numero]


def calculer_livraison(ville: str, poids_kg: float) -> float:
    """Calcule le prix de la livraison en euros, pour une ville et un poids en kilos."""
    return round(5 + TARIF_AU_KILO[ville] * poids_kg, 2)
```

## Agent LangGraph

LangGraph est une bibliothèque qui fait tourner un agent en boucle : le modèle réfléchit, demande un outil, lit le résultat, recommence (méthode dite « ReAct »).

### L'agent seul

```python
"""Agent LangGraph (boucle ReAct), sans suivi."""
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from outils import CLE_MODELE, CONSIGNE, MODELE, QUESTION, URL_MODELE, calculer_livraison, lire_commande

modele = ChatOpenAI(model=MODELE, base_url=URL_MODELE, api_key=CLE_MODELE)
agent = create_agent(modele, tools=[lire_commande, calculer_livraison], system_prompt=CONSIGNE)

resultat = agent.invoke({"messages": [{"role": "user", "content": QUESTION}]})
print(resultat["messages"][-1].content)
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/02_agent_langgraph_seul.py
```

*Résultat* : la réponse s'affiche, et rien n'arrive dans Langfuse.

```text
La commande C-102 pour une roue avant est actuellement en préparation. Sa livraison à Lyon coûte 12,20 euros.
```

### Les lignes à ajouter

Les lignes à ajouter commencent par `+`, celle à remplacer par `-`.

```diff
 from langchain.agents import create_agent
 from langchain_openai import ChatOpenAI
+from langfuse import get_client                                       # AJOUT
+from langfuse.langchain import CallbackHandler                        # AJOUT
 from outils import CLE_MODELE, CONSIGNE, MODELE, QUESTION, URL_MODELE, calculer_livraison, lire_commande
 
 modele = ChatOpenAI(model=MODELE, base_url=URL_MODELE, api_key=CLE_MODELE)
 agent = create_agent(modele, tools=[lire_commande, calculer_livraison], system_prompt=CONSIGNE)
 
-resultat = agent.invoke({"messages": [{"role": "user", "content": QUESTION}]})
+suivi = CallbackHandler()                                             # AJOUT
+resultat = agent.invoke(
+    {"messages": [{"role": "user", "content": QUESTION}]},
+    config={"callbacks": [suivi], "run_name": "agent-langgraph"},     # AJOUT
+)
 print(resultat["messages"][-1].content)
+get_client().flush()                                                  # AJOUT
```

- `CallbackHandler()` est le rappel de Langfuse. Il lit les clés dans les variables du fichier `.env`.
- `config={"callbacks": [...]}` le donne à l'agent, au moment de l'appel.
- `run_name` est le nom affiché dans la liste des traces. Sans lui, toutes portent un nom général, difficile à retrouver.
- `flush()` attend la fin de l'envoi avant de quitter.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/03_agent_langgraph_suivi.py
```

### Ce qu'on voit à l'écran

**Étape 1. Ouvrir la trace**
*Où* : menu de gauche › « Tracing » › ligne « agent-langgraph » › icône de fenêtre avec une flèche.
Lire l'arbre de gauche, de haut en bas.

![trace agent-langgraph en pleine page](../img/05-brancher-un-agent/01-langgraph.png)
*Écran : trace agent-langgraph en pleine page.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « agent-langgraph » | la question entière et sa durée : 3,25 secondes |
| 2 | « ChatOpenAI » | un appel au modèle, avec sa durée et ses tokens ; il y en a trois |
| 3 | « lire_commande » | le premier appel d'outil |
| 4 | « calculer_livraison » | le second appel d'outil, fait après avoir lu le poids |

*Résultat* : on compte trois appels au modèle et deux appels d'outils, dans l'ordre.

Les lignes « model » et « tools » sont les étapes de LangGraph lui-même ; elles contiennent les autres.

**Étape 2. Voir la boucle**
*Où* : même page, au-dessus de l'arbre › « Graph ».
Cliquer sur « Graph » (pastille 1).

![trace agent-langgraph, vue Graph](../img/05-brancher-un-agent/02-langgraph-graphe.png)
*Écran : trace agent-langgraph, vue Graph.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Graph » | dessine le chemin suivi par l'agent |

*Résultat* : « model (3/3) » et « tools (2/2) » : le modèle a été appelé trois fois, les outils deux fois.

## Agent Deep Agents

Deep Agents est une bibliothèque construite sur LangGraph. Elle ajoute à l'agent des outils tout prêts (liste de tâches, fichiers, sous-agents) et une longue consigne interne.

### L'agent seul

```python
"""Agent Deep Agents, sans suivi."""
from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
from outils import CLE_MODELE, CONSIGNE, MODELE, QUESTION, URL_MODELE, calculer_livraison, lire_commande

modele = ChatOpenAI(model=MODELE, base_url=URL_MODELE, api_key=CLE_MODELE)
agent = create_deep_agent(model=modele, tools=[lire_commande, calculer_livraison], system_prompt=CONSIGNE)

resultat = agent.invoke({"messages": [{"role": "user", "content": QUESTION}]})
print(resultat["messages"][-1].content)
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/04_agent_deepagents_seul.py
```

### Les lignes à ajouter

Ce sont les mêmes que pour LangGraph.

```diff
 from deepagents import create_deep_agent
 from langchain_openai import ChatOpenAI
+from langfuse import get_client                                       # AJOUT
+from langfuse.langchain import CallbackHandler                        # AJOUT
 from outils import CLE_MODELE, CONSIGNE, MODELE, QUESTION, URL_MODELE, calculer_livraison, lire_commande
 
 modele = ChatOpenAI(model=MODELE, base_url=URL_MODELE, api_key=CLE_MODELE)
 agent = create_deep_agent(model=modele, tools=[lire_commande, calculer_livraison], system_prompt=CONSIGNE)
 
-resultat = agent.invoke({"messages": [{"role": "user", "content": QUESTION}]})
+suivi = CallbackHandler()                                             # AJOUT
+resultat = agent.invoke(
+    {"messages": [{"role": "user", "content": QUESTION}]},
+    config={"callbacks": [suivi], "run_name": "agent-deepagents"},    # AJOUT
+)
 print(resultat["messages"][-1].content)
+get_client().flush()                                                  # AJOUT
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/05_agent_deepagents_suivi.py
```

Un avertissement `Propagated attribute 'metadata.lc_agent_name' is None` peut s'afficher. Il est sans effet.

### Ce qu'on voit à l'écran

**Étape 1. Ouvrir la trace**
*Où* : menu de gauche › « Tracing » › ligne « agent-deepagents » › icône de fenêtre avec une flèche.
Comparer avec la trace précédente.

![trace agent-deepagents en pleine page](../img/05-brancher-un-agent/03-deepagents.png)
*Écran : trace agent-deepagents en pleine page.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « agent-deepagents » | la question entière |
| 2 | « PatchToolCallsMiddleware.before_agent » | une étape propre à Deep Agents, invisible dans le programme |
| 3 | « ChatOpenAI » | un appel au modèle : 3 026 tokens, contre 478 avec LangGraph |
| 4 | « lire_commande » | l'appel d'outil |

*Résultat* : même réponse, mais environ 9 000 tokens au total contre 2 000. La différence vient de la consigne interne et des outils ajoutés par Deep Agents.

## Agent écrit à la main

Cet agent n'utilise aucune bibliothèque d'agents : une boucle, le client OpenAI, et c'est tout.

### L'agent seul

```python
"""Agent écrit à la main (une boucle, le client OpenAI), sans suivi."""
import json

from openai import OpenAI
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


def executer(nom, arguments):
    return OUTILS[nom](**arguments)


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
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/06_agent_maison_seul.py
```

### Les lignes à ajouter

```diff
 import json
 
-from openai import OpenAI
+from langfuse import get_client, observe                                          # AJOUT
+from langfuse.openai import OpenAI                                                # MODIFIÉ (avant : from openai import OpenAI)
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
 
 
+@observe(as_type="tool")                                                          # AJOUT
 def executer(nom, arguments):
+    get_client().update_current_span(name=nom, input=arguments)                   # AJOUT
     return OUTILS[nom](**arguments)
 
 
+@observe(name="agent-maison", as_type="agent")                                    # AJOUT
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
+get_client().flush()                                                              # AJOUT
```

- `from langfuse.openai import OpenAI` remplace le client habituel. Il s'utilise pareil et enregistre chaque appel au modèle.
- `@observe(as_type="tool")` marque la fonction comme un outil ; `update_current_span` lui donne le nom de l'outil appelé.
- `@observe(name="agent-maison", as_type="agent")` crée la trace qui contient tout le reste.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/07_agent_maison_suivi.py
```

```text
La commande C-102 est une roue avant de 2,4 kg en préparation. Sa livraison à Lyon coûte 12,50 euros.
```

**La réponse est fausse** : le bon prix est 12,20 €. Le programme ne signale rien. L'erreur vient du modèle, pas de la façon d'écrire l'agent : les agents LangGraph et Deep Agents la font aussi. Le chapitre 07 en cherche la cause.

### Ce qu'on voit à l'écran

**Étape 1. Ouvrir la trace**
*Où* : menu de gauche › « Tracing » › ligne « agent-maison » › icône de fenêtre avec une flèche.
Lire l'arbre puis la réponse.

![trace agent-maison en pleine page](../img/05-brancher-un-agent/04-maison.png)
*Écran : trace agent-maison en pleine page.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « agent-maison » | la question entière |
| 2 | « OpenAI-generation » | un appel au modèle ; il n'y en a que deux |
| 3 | « lire_commande » | le premier outil |
| 4 | « calculer_livraison » | le second outil, appelé dans la foulée |
| 5 | « Output » | la réponse donnée au client : 12,50 euros |

*Résultat* : l'arbre est plus court que celui de LangGraph : seules les fonctions marquées apparaissent.

## Tout autre outil : OpenTelemetry

OpenTelemetry est une norme commune pour décrire ce que fait un programme. De nombreux outils, dans tous les langages, savent déjà envoyer leurs traces de cette façon. Langfuse les reçoit directement, sans sa propre bibliothèque.

Il faut quatre réglages :

| Réglage | Valeur |
|---|---|
| Adresse | `http://127.0.0.1:3210/api/public/otel` ; certains outils demandent l'adresse complète, qui finit par `/v1/traces` |
| En-tête `Authorization` | `Bearer` suivi d'une espace et de la clé secrète |
| En-tête `langfuse-project-id` | l'identifiant du projet, soit la valeur de `LANGFUSE_PUBLIC_KEY` |
| En-tête `x-langfuse-ingestion-version` | `4` ; sans lui, les traces peuvent mettre plusieurs minutes à apparaître |

Un en-tête est une information jointe à chaque envoi. L'exemple suivant envoie une trace sans la bibliothèque Langfuse :

```python
"""Envoi par OpenTelemetry seul, sans la bibliothèque Langfuse : la voie pour tout autre outil ou langage."""
import json
import os

from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from outils import calculer_livraison, lire_commande

exportateur = OTLPSpanExporter(
    endpoint=os.environ["LANGFUSE_BASE_URL"] + "/api/public/otel/v1/traces",
    headers={"Authorization": "Bearer " + os.environ["LANGFUSE_SECRET_KEY"],
             "langfuse-project-id": os.environ["LANGFUSE_PUBLIC_KEY"],
             "x-langfuse-ingestion-version": "4"})
fournisseur = TracerProvider()
fournisseur.add_span_processor(BatchSpanProcessor(exportateur))
traceur = fournisseur.get_tracer("outil-sans-langfuse")

with traceur.start_as_current_span("devis-opentelemetry") as racine:
    racine.set_attribute("langfuse.observation.input", json.dumps({"numero": "C-101", "ville": "Nantes"}))
    with traceur.start_as_current_span("lire_commande") as etape:
        etape.set_attribute("langfuse.observation.type", "tool")
        commande = lire_commande("C-101")
        etape.set_attribute("langfuse.observation.output", json.dumps(commande, ensure_ascii=False))
    prix = calculer_livraison("Nantes", commande["poids_kg"])
    racine.set_attribute("langfuse.observation.output", json.dumps({"livraison": prix}))

fournisseur.shutdown()        # envoie ce qui reste
print("livraison :", prix)
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/08_opentelemetry.py
```

Les attributs `langfuse.observation.input`, `langfuse.observation.output` et `langfuse.observation.type` disent à Langfuse où ranger l'entrée, la sortie et le type d'étape.

**Étape 1. Ouvrir la trace**
*Où* : menu de gauche › « Tracing » › ligne « devis-opentelemetry » › icône de fenêtre avec une flèche.
Vérifier l'entrée et la sortie.

![trace devis-opentelemetry en pleine page](../img/05-brancher-un-agent/05-opentelemetry.png)
*Écran : trace devis-opentelemetry en pleine page.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « devis-opentelemetry » | l'étape principale |
| 2 | « lire_commande » | l'étape contenue, affichée comme un outil |

*Résultat* : la trace a la même forme que les autres.

## Appliquer à son propre agent

1. Repérer sa famille dans le tableau du début du chapitre.
2. Reporter les lignes qui portent « AJOUT » ou « MODIFIÉ », ainsi que l'appel à l'agent réécrit dans les lignes `+`. Installer la bibliothèque dans son projet : `uv add langfuse`.
3. Donner au programme les trois variables `LANGFUSE_…` du chapitre 03.
4. Choisir un nom de trace qui dit ce que fait l'agent.
5. Poser une question, puis vérifier dans « Tracing » que chaque appel au modèle et chaque outil apparaît.

## En cas de problème

- Aucune trace : clé ou adresse fausse, ou `flush()` oublié. Voir le [chapitre 18](18-en-cas-de-probleme.md).
- `Connection error` : c'est le serveur de modèles qui ne répond pas, pas Langfuse. Refaire l'étape 3 de « Choisir le serveur de modèles ».
- L'agent répond sans appeler d'outil : le modèle ne sait pas s'en servir, ou le serveur ne l'autorise pas (avec llama.cpp, l'option est `--jinja`). Essayer un autre modèle.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
