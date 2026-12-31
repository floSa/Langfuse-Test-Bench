# 06. Lire une trace

> Ce chapitre apprend à trouver, dans une trace, ce que le modèle a reçu, ce qu'il a répondu et où le temps a passé.
> **Point de départ** : la trace « agent-langgraph » du chapitre 05, ouverte en pleine page.
> **Durée** : environ 10 minutes. **Avant** : chapitre 05.

## Ce qu'il faut savoir

Une trace se lit de deux façons. L'arbre, à gauche, donne l'ordre et l'emboîtement des étapes. Le panneau, à droite, donne le détail de l'étape choisie. On part de l'arbre pour repérer l'étape suspecte, puis on lit son entrée et sa sortie.

Le modèle n'a pas de mémoire : à chaque appel, il reçoit de nouveau tout ce qui précède. C'est pourquoi le nombre de tokens augmente d'un appel à l'autre.

## Lire l'ensemble

**Étape 1. Lire l'en-tête**
*Où* : menu de gauche › « Tracing » › ligne « agent-langgraph » › icône de fenêtre avec une flèche.
Regarder la durée et les tokens, puis l'arbre.

![trace en pleine page](../img/06-lire-une-trace/01-trace.png)
*Écran : trace en pleine page.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « 3.25s » | durée totale |
| 2 | « 2k tokens » | tokens de tous les appels additionnés ; le détail s'affiche au survol |
| 3 | « Tree » | vue en arbre |
| 4 | « agent-langgraph » | la racine : l'étape qui contient toutes les autres |
| 5 | « Preview » | entrée et sortie de l'étape choisie |
| 6 | « Metadata » | informations techniques : versions, identifiants |

## Lire une étape

**Étape 1. Ouvrir un appel au modèle**
*Où* : arbre de gauche.
Cliquer sur le premier « ChatOpenAI » (pastille 1).

![trace, appel au modèle](../img/06-lire-une-trace/02-appel-au-modele.png)
*Écran : trace, appel au modèle.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « ChatOpenAI » | l'appel choisi |
| 2 | « qwen3.5-4b » | le modèle utilisé |
| 3 | « System » | la consigne |
| 4 | « User » | la question du client |
| 5 | « Assistant » | la réponse du modèle : ici, une demande d'appel de `lire_commande` pour C-102 |

*Résultat* : on voit exactement ce que le modèle a reçu. « no cost » signifie que Langfuse ne connaît pas le prix du modèle ; le chapitre 09 le lui donne.

**Étape 2. Ouvrir un appel d'outil**
*Où* : arbre de gauche.
Cliquer sur « calculer_livraison » (pastille 1).

![trace, appel d'outil](../img/06-lire-une-trace/03-outil.png)
*Écran : trace, appel d'outil.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « calculer_livraison » | l'outil choisi |
| 2 | « Input » | les valeurs données par le modèle : Lyon et 2,4 |
| 3 | « Output » | le résultat : 12,2 |

*Résultat* : le poids, 2,4, est bien celui de la commande. La réponse finale est juste.

## Voir où passe le temps

**Étape 1. Afficher la chronologie**
*Où* : au-dessus de l'arbre › « Timeline ».
Cliquer sur « Timeline » (pastille 1).

![trace, vue Timeline](../img/06-lire-une-trace/04-chronologie.png)
*Écran : trace, vue Timeline.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Timeline » | chaque barre est une étape ; sa longueur est sa durée |
| 2 | « Show labels » | ajoute le nom des étapes sur les barres |

*Résultat* : presque toute la durée vient des appels au modèle. Les outils prennent quelques millièmes de seconde.

## Relire comme une conversation

**Étape 1. Ouvrir les messages**
*Où* : sous le titre de la trace › « Messages ».
Cliquer sur « Messages » (pastille 1).

![trace, onglet Messages](../img/06-lire-une-trace/05-messages.png)
*Écran : trace, onglet Messages.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Messages » | présente la trace comme un échange |
| 2 | « lire_commande » | un appel d'outil ; un clic le déplie |
| 3 | réponse de l'agent | le texte reçu par le client : 12,20 € |

*Résultat* : cette vue convient pour montrer une réponse à quelqu'un qui ne connaît pas la technique.

## Bon à savoir

- « Formatted » et « Raw », en haut à droite du panneau, passent de la présentation mise en page aux données brutes.
- « Log View » aligne toutes les étapes l'une sous l'autre.
- L'adresse de la page peut être envoyée à un autre membre du projet : elle ouvre la même trace.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
