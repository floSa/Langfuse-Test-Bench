# 11. Gérer les versions d'une consigne

> Ce chapitre apprend à ranger la consigne d'un agent dans Langfuse, la modifier et choisir la version utilisée.
> **Point de départ** : la page « Prompts » du projet.
> **Durée** : environ 15 minutes. **Avant** : chapitre 05.

## Ce qu'il faut savoir

La consigne d'un agent change souvent. Rangée dans Langfuse, elle a un historique, et l'agent lit la version en service à chaque démarrage : on la modifie à l'écran, sans toucher au programme.

Une version ne se modifie jamais ; on en crée une nouvelle. Des **étiquettes** disent laquelle utiliser. « latest » suit toujours la dernière version. « production » se pose à la main : c'est celle que l'agent prend.

La licence gratuite permet à tout membre de déplacer l'étiquette « production ». La protéger demande une licence commerciale.

## Créer la consigne

**Étape 1. Ouvrir la page**
*Où* : menu de gauche › « Prompts ».
Cliquer sur « New prompt » (pastille 2).

![Prompts](../img/11-versions-de-consignes/01-consignes.png)
*Écran : Prompts.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Prompts » | liste des consignes |
| 2 | « New prompt » | crée une consigne |

**Étape 2. Écrire la première version**
*Où* : page « Create new prompt ».
Donner le nom `consigne-atelier` et le texte ci-dessous, cocher l'étiquette, puis cliquer sur « Create prompt » en bas de la page.

```text
Tu es l'assistant de l'Atelier Vélo. Utilise les outils pour trouver les faits, n'invente rien. Réponds en français, en deux phrases au plus.
```

![Create new prompt](../img/11-versions-de-consignes/02-nouvelle-consigne.png)
*Écran : Create new prompt.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Name » | `consigne-atelier` ; le programme s'en sert, il ne change plus |
| 2 | « Prompt » | le texte de la consigne |
| 3 | « Set the "production" label » | met cette version en service dès sa création |

*Résultat* : la version 1 est créée.

## La faire lire par l'agent

**Étape 1. Lire le programme**
`get_prompt` demande la version « production ». `fallback` donne une consigne de secours si Langfuse ne répond pas. `propagate_attributes(prompt=...)` relie chaque appel à la version utilisée.

```python
"""La consigne de l'agent vient de Langfuse : la changer à l'écran suffit, sans toucher au programme."""
from agent_maison import agent
from langfuse import get_client, propagate_attributes
from outils import CONSIGNE, QUESTION

prompt = get_client().get_prompt("consigne-atelier", label="production", fallback=CONSIGNE)
print("version utilisée :", prompt.version)
with propagate_attributes(prompt=prompt):          # relie chaque appel au modèle à cette version
    print(agent(QUESTION, consigne=prompt.compile()))
get_client().flush()
```

**Étape 2. Le lancer**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/12_consigne_langfuse.py
```

*Résultat* : « version utilisée : 1 », puis la réponse. Avec cette consigne, le prix reste souvent faux.

## Créer une nouvelle version

**Étape 1. Partir de la version actuelle**
*Où* : « Prompts » › « consigne-atelier ».
Cliquer sur « New version » (pastille 1).

![consigne-atelier, version 1](../img/11-versions-de-consignes/03-version-1.png)
*Écran : consigne-atelier, version 1.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « New version » | copie le texte dans une nouvelle version |
| 2 | « production » | étiquette de la version en service |
| 3 | « Linked Generations » | appels au modèle faits avec cette version |
| 4 | « Use Prompt » | exemples de code pour la lire |

**Étape 2. Modifier le texte**
*Où* : page « New version ».
Ajouter la phrase suivante, laisser l'étiquette « production » décochée, écrire un message, puis cliquer sur « Review changes » en bas de la page.

> Appelle un seul outil à la fois : lis d'abord la commande, puis calcule la livraison avec le poids lu dans cette commande.

![consigne-atelier, New version](../img/11-versions-de-consignes/04-nouvelle-version.png)
*Écran : consigne-atelier, New version.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Prompt » | le nouveau texte |
| 2 | « Set the "production" label » | décoché : la version sera testée avant d'être mise en service |
| 3 | « Commit message » | ce qui change, pour s'y retrouver plus tard |

**Étape 3. Relire les changements**
*Où* : fenêtre « Review Prompt Changes ».
Comparer les deux textes, puis cliquer sur « Save new version » (pastille 3).

![Review Prompt Changes](../img/11-versions-de-consignes/05-relire-les-changements.png)
*Écran : Review Prompt Changes.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Previous content (v1) » | l'ancien texte |
| 2 | « New content (draft) » | le nouveau ; l'ajout est surligné |
| 3 | « Save new version » | enregistre la version 2 |

*Résultat* : la version 2 existe, sans être en service.

Cette consigne paraît meilleure. Le chapitre 13 la mesure, et la réponse est nette : elle ne corrige rien. L'agent lit bien la commande d'abord, puis annonce un prix sans appeler le second outil. Une troisième version corrige vraiment le problème. La créer de la même façon, en remplaçant **tout** le texte par celui-ci :

> Tu es l'assistant de l'Atelier Vélo. Réponds en français, en deux phrases au plus.
> Pour un prix de livraison, il faut deux appels d'outils, l'un après l'autre : lire_commande pour connaître le poids, puis calculer_livraison avec ce poids. Ne réponds qu'après avoir reçu le résultat de calculer_livraison.

## Mettre une version en service

**Étape 1. Poser l'étiquette**
*Où* : « Prompts » › « consigne-atelier » › version 3.
Cliquer sur « Add label », cocher « production », puis cliquer sur le bouton d'enregistrement, dont le texte devient « Save and promote to production ».

![consigne-atelier, Prompt labels](../img/11-versions-de-consignes/06-etiquette-production.png)
*Écran : consigne-atelier, Prompt labels.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « # 3 » | la version choisie |
| 2 | « Add label » | ouvre la liste des étiquettes |
| 3 | « production » | met la version en service |
| 4 | « Save » | enregistre ; devient « Save and promote to production » une fois l'étiquette cochée |

**Étape 2. Vérifier**
*Où* : même page.
Contrôler que l'étiquette est passée sur la version 3.

![consigne-atelier, version 3 en service](../img/11-versions-de-consignes/07-version-3-en-production.png)
*Écran : consigne-atelier, version 3 en service.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « production » | l'étiquette n'est plus sur la version 1 |

*Résultat* : relancer le programme `12_consigne_langfuse.py` : il affiche « version utilisée : 3 » et répond 12,20 €, sans avoir été modifié.

Pour revenir en arrière, reposer l'étiquette « production » sur l'ancienne version. La bibliothèque garde la consigne en mémoire un court moment : un programme déjà lancé peut mettre une minute environ à voir le changement.

## Comparer les versions

**Étape 1. Lire les mesures**
*Où* : « consigne-atelier » › « Metrics ».
Comparer les lignes.

![consigne-atelier, Metrics](../img/11-versions-de-consignes/08-mesures-par-version.png)
*Écran : consigne-atelier, Metrics.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Metrics » | durée, tokens et coût médians, par version |

*Résultat* : la version 3 consomme un peu plus de tokens par appel que la première : 576 contre 531 en entrée.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
