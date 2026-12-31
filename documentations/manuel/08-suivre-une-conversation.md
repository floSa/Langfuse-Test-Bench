# 08. Suivre une conversation

> Ce chapitre apprend à regrouper plusieurs questions d'une même personne et les relire à la suite.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 5 minutes. **Avant** : chapitre 05.

## Ce qu'il faut savoir

Chaque question produit une trace. Pour relier celles d'une même conversation, le programme leur donne le même identifiant de **session**. Il peut aussi indiquer la personne (`user_id`) et des mots-clés (`tags`). Choisir un identifiant neutre, comme `cliente-17`, plutôt qu'un nom ou une adresse électronique.

## Envoyer une conversation

**Étape 1. Lire le programme**
La ligne importante est `propagate_attributes` : tout ce qui se passe dans son bloc reçoit la session, la personne et les mots-clés.

```python
"""Trois questions d'une même cliente, regroupées en une session."""
from agent_maison import agent
from langfuse import get_client, propagate_attributes

QUESTIONS = ["Bonjour, où en est ma commande C-101 ?",
             "Et combien pèse-t-elle ?",
             "Merci. La livraison à Nantes me coûterait combien ?"]

historique = []
for question in QUESTIONS:
    with propagate_attributes(session_id="conversation-0001", user_id="cliente-17", tags=["boutique"]):
        reponse = agent(question, historique=historique)
    historique += [{"role": "user", "content": question}, {"role": "assistant", "content": reponse}]
    print("-", question, "\n ", reponse)
get_client().flush()
```

**Étape 2. Le lancer**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/10_conversation.py
```

*Résultat* : trois questions et trois réponses s'affichent.

## La relire

**Étape 1. Ouvrir la liste des conversations**
*Où* : menu de gauche › « Sessions ».
Cliquer sur « conversation-0001 » (pastille 2).

![Sessions](../img/08-suivre-une-conversation/01-sessions.png)
*Écran : Sessions.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Sessions » | liste des conversations |
| 2 | « conversation-0001 » | l'identifiant donné par le programme ; un clic ouvre la conversation |
| 3 | « cliente-17 » | la personne |

*Résultat* : la conversation s'ouvre.

**Étape 2. Lire l'échange**
*Où* : page de la conversation › onglet « Messages ».
Faire défiler les trois questions.

![conversation-0001, onglet Messages](../img/08-suivre-une-conversation/02-conversation.png)
*Écran : conversation-0001, onglet Messages.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Et combien pèse-t-elle ? » | la deuxième question ; l'agent comprend « elle » grâce à l'historique |
| 2 | dernière réponse | 8,60 euros, le prix juste pour 0,9 kg à Nantes |

*Résultat* : l'en-tête résume la conversation : trois traces, sa durée et ses tokens.

## Suivre une personne

**Étape 1. Ouvrir la liste des personnes**
*Où* : menu de gauche › « Users ».
Cliquer sur « cliente-17 » (pastille 2).

![Users](../img/08-suivre-une-conversation/03-utilisateurs.png)
*Écran : Users.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Users » | liste des personnes |
| 2 | « cliente-17 » | ouvre sa page |
| 3 | « Trace Count » | nombre de questions posées |

**Étape 2. Lire son activité**
*Où* : page de la personne.
Regarder les totaux, puis les onglets.

![page de cliente-17](../img/08-suivre-une-conversation/04-une-utilisatrice.png)
*Écran : page de cliente-17.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Total Tokens » | tokens consommés par cette personne |
| 2 | « Sessions » | ses conversations |

*Résultat* : on sait combien cette personne a posé de questions et ce qu'elles ont consommé.

## Bon à savoir

Ces « Users » sont les clients de l'application suivie. Les personnes qui se connectent à Langfuse sont des « Members » ([chapitre 15](15-comptes-et-cles.md)).

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
