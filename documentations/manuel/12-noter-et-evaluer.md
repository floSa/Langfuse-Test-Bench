# 12. Noter et évaluer les réponses

> Ce chapitre apprend à poser des notes à la main, par programme, et par un modèle qui juge les réponses.
> **Point de départ** : une trace « agent-maison » ouverte en pleine page.
> **Durée** : environ 25 minutes. **Avant** : chapitres 07 et 10.

## Ce qu'il faut savoir

Une note (« score ») attache un jugement à une trace. Il y a trois façons de noter :

| Façon | Quand s'en servir |
|---|---|
| À la main | quelques réponses délicates, ou pour fixer ce qu'est une bonne réponse |
| Par programme | quand une règle suffit : un prix exact, un format, une longueur |
| Par un modèle juge | quand il faut lire : politesse, clarté, fidélité ; à contrôler de temps en temps à la main |

## Noter à la main

**Étape 1. Choisir le type de note**
*Où* : haut de la trace › « Annotate » › « Add score ».
Cliquer sur « pass or fail » (pastille 3).

![trace agent-maison, Annotate](../img/12-noter-et-evaluer/01-annoter.png)
*Écran : trace agent-maison, Annotate.*

L'image vient d'un projet plus avancé : la liste peut être plus courte.

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Annotate » | ouvre le panneau de notes |
| 2 | « Add score » | liste des types de notes |
| 3 | « pass or fail » | réussi ou raté, déjà présent dans un projet neuf |
| 4 | « Add score config » | crée un nouveau type |

**Étape 2. Donner la note**
*Où* : panneau « Annotate ».
La réponse est fausse : cliquer sur « Fail » (pastille 2).

![trace agent-maison, choix de la note](../img/12-noter-et-evaluer/02-choisir-la-note.png)
*Écran : trace agent-maison, choix de la note.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « pass or fail » | le type choisi |
| 2 | « Fail » | raté ; l'enregistrement est immédiat |

*Résultat* : « pass or fail: Fail » apparaît sous le titre de la trace.

**Étape 3. Expliquer**
*Où* : haut de la trace › « Comment ».
Écrire l'explication, puis cliquer sur « Comment » (pastille 3).

![trace agent-maison, Comments](../img/12-noter-et-evaluer/03-commenter.png)
*Écran : trace agent-maison, Comments.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « pass or fail » | la note posée à l'étape précédente |
| 2 | champ de texte | l'explication |
| 3 | « Comment » | publie le commentaire, visible des autres membres |

## Créer son propre type de note

**Étape 1. Ouvrir la page des types**
*Où* : menu de gauche › « Settings » › « Scores Configs ».
Cliquer sur « Add new score config » (pastille 2).

![Project Settings, Score Configs](../img/12-noter-et-evaluer/04-types-de-notes.png)
*Écran : Project Settings, Score Configs.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Scores Configs » | types de notes du projet |
| 2 | « Add new score config » | ouvre la fenêtre de création |

**Étape 2. Décrire le type**
*Où* : fenêtre « Add new score config ».
Écrire `politesse`, choisir « NUMERIC », minimum 1, maximum 5, puis cliquer sur « Submit » (pastille 6).

![Add new score config](../img/12-noter-et-evaluer/05-nouveau-type-de-note.png)
*Écran : Add new score config.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Name » | nom de la note |
| 2 | « Data type » | nombre, choix dans une liste, vrai ou faux, texte ; ne peut plus changer ensuite |
| 3 | « Minimum » | plus petite valeur acceptée |
| 4 | « Maximum » | plus grande valeur acceptée |
| 5 | « Description » | ce que veulent dire les valeurs, pour que tout le monde note pareil |
| 6 | « Submit » | crée le type |

*Résultat* : « politesse » est proposée dans « Annotate ».

## Noter par programme

**Étape 1. Lire le programme**
`score_current_trace` pose la note sur la trace en cours.

```python
"""Une note posée par le programme : la livraison annoncée est-elle la bonne ?"""
from agent_maison import agent
from langfuse import get_client, observe
from outils import QUESTION


@observe(name="question-notee")
def question_notee():
    reponse = agent(QUESTION)
    juste = "12,20" in reponse or "12.20" in reponse or "12,2 " in reponse
    get_client().score_current_trace(name="prix-juste", value=1 if juste else 0, data_type="BOOLEAN",
                                     comment="prix attendu : 12,20 €")
    return reponse, juste


print(question_notee())
get_client().flush()
```

**Étape 2. Le lancer**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/11_notes.py
```

*Résultat* : la réponse, puis `False` quand le prix est faux.

**Étape 3. Relire toutes les notes**
*Où* : menu de gauche › « Scores ».
Parcourir la liste.

![Scores](../img/12-noter-et-evaluer/06-toutes-les-notes.png)
*Écran : Scores.*

L'image vient d'un projet plus avancé : la liste peut être plus courte.

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Scores » | la liste de toutes les notes |
| 2 | « Name » | type de note |
| 3 | « Value » | valeur |
| 4 | « Trace » | ouvre la trace notée |
| 5 | « Analytics » | graphiques et comparaison de deux types de notes |

## Faire noter par un modèle

Il faut la connexion à un modèle du chapitre 10.

**Étape 1. Préparer le juge**
*Où* : menu de gauche › « Evaluators » › « New evaluator ».
Choisir le modèle, écrire la demande ci-dessous, donner le nom `politesse-juge`, puis cliquer sur « Run test » (pastille 7).

```text
Note la politesse de la réponse faite à un client, de 0 (sèche) à 1 (très courtoise).

Question : {{input}}
Réponse : {{output}}
```

![New evaluator](../img/12-noter-et-evaluer/07-evaluateur.png)
*Écran : New evaluator.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « LLM-as-a-judge » | le juge est un modèle ; les deux autres choix sont un programme et un modèle de décision |
| 2 | « modele-local / qwen3.5-4b » | le modèle qui juge |
| 3 | « Prompt » | la demande ; `{{input}}` et `{{output}}` seront remplacés par la question et la réponse |
| 4 | « Return » | forme de la note : ici un nombre entre 0 et 1 |
| 5 | « Name » | `politesse-juge` |
| 6 | « Matching observations » | réponses qui seraient notées avec le filtre actuel |
| 7 | « Run test » | essaie sur la réponse affichée, sans rien enregistrer |
| 8 | « Create evaluator » | crée le juge |

**Étape 2. Lire l'essai**
*Où* : bas de la page, « Test ».
Lire la note et son explication, puis cliquer sur « Create evaluator ».

![New evaluator, résultat de l'essai](../img/12-noter-et-evaluer/08-essai-de-l-evaluateur.png)
*Écran : New evaluator, résultat de l'essai.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Test » | la note donnée, 0,5, et le raisonnement du modèle |

*Résultat* : la fenêtre « Evaluator saved » s'ouvre.

**Étape 3. Mettre le juge en service**
*Où* : fenêtre « Evaluator saved ».
Garder le premier choix et cliquer sur « Execute » (pastille 4).

![Evaluator saved](../img/12-noter-et-evaluer/09-mettre-en-service.png)
*Écran : Evaluator saved.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Reuse the configured filters » | note les nouvelles réponses qui passent le filtre |
| 2 | « Run evaluator on past observations matching these filters » | note aussi les réponses déjà enregistrées ; chacune coûte un appel au modèle |
| 3 | « Sampling » | part des réponses à noter ; à baisser quand elles sont nombreuses |
| 4 | « Execute » | met en service ; « Save for later » garde le juge sans l'activer |

**Étape 4. Contrôler l'état**
*Où* : menu de gauche › « Evaluators ».
Lire la colonne « Status ». Juste après la création, elle peut afficher « INACTIVE » ; elle change à la première note.

![Evaluators](../img/12-noter-et-evaluer/13-evaluateurs.png)
*Écran : Evaluators.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « politesse-juge » | le juge créé ; la seconde ligne est un essai resté inactif |
| 2 | « HEALTHY » | le juge fonctionne |
| 3 | « Rules » | règles qui disent quand il travaille |

**Étape 5. Arrêter ou relancer le juge**
*Où* : « Evaluators » › « Rules ».
L'interrupteur (pastille 1) coupe la règle.

![Evaluators, Rules](../img/12-noter-et-evaluer/14-regle.png)
*Écran : Evaluators, Rules.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Enabled » | règle active ou non |
| 2 | « Filters » | réponses concernées : ici, toutes les étapes principales |

**Étape 6. Lire les notes du juge**
*Où* : menu de gauche › « Scores ».
Poser une nouvelle question à un agent avec la commande ci-dessous, attendre quelques secondes, puis recharger la page.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/07_agent_maison_suivi.py
```

![Scores, notes du juge](../img/12-noter-et-evaluer/15-note-du-juge.png)
*Écran : Scores, notes du juge.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « politesse-juge » | note posée par le modèle |
| 2 | « Comment » | son explication |

*Résultat* : une réponse exacte mais sèche reçoit 0,20 ; une autre, 1,00.

Un juge peut se tromper, et les petits modèles varient d'un essai à l'autre : la même réponse a reçu 0,2 puis 0,5. Relire quelques notes avant de s'y fier. Une note de politesse ne dit rien de la justesse du prix.

## Organiser une relecture à plusieurs

Une file d'annotation (« annotation queue ») est une liste de réponses à relire, avec les notes à donner.

**Étape 1. Créer la file**
*Où* : menu de gauche › « Human annotation » › « New queue ».
Donner le nom `reponses-a-relire`, ajouter « pass or fail » avec « Add score », puis cliquer sur « Create queue » (pastille 3).

![New annotation queue](../img/12-noter-et-evaluer/10-nouvelle-file.png)
*Écran : New annotation queue.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Name » | nom de la file |
| 2 | « Score configs » | notes que chaque relecteur devra donner |
| 3 | « Create queue » | crée la file |

**Étape 2. Y mettre une réponse**
*Où* : trace ouverte en pleine page › « Add to » › « Annotation queue ».
Cliquer sur le nom de la file (pastille 3).

![trace, Add to](../img/12-noter-et-evaluer/11-mettre-dans-la-file.png)
*Écran : trace, Add to.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Add to » | range la trace quelque part |
| 2 | « Annotation queue » | dans une file de relecture |
| 3 | « reponses-a-relire » | la file créée |

**Étape 3. Relire**
*Où* : « Human annotation » › « reponses-a-relire » › « Process queue ».
Lire la réponse, choisir la note, puis cliquer sur « Mark Completed » (pastille 2).

![Annotation queue, relecture](../img/12-noter-et-evaluer/12-relire.png)
*Écran : Annotation queue, relecture.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Pass » | réussi |
| 2 | « Mark Completed » | termine et passe à la suivante |

*Résultat* : le bouton devient « Completed ».

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
