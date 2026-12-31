# 17. Cas pratiques

> Ce chapitre apprend à enchaîner les fonctions sur deux besoins réels.
> **Point de départ** : la page « Tracing » du projet.
> **Durée** : environ 30 minutes. **Avant** : chapitres 05 à 14.

## Corriger une réponse fausse, du signalement à la mise en service

Ce cas reprend, dans l'ordre d'une vraie correction, des gestes déjà faits aux chapitres 07 à 13. Les images sont les mêmes ; ce qui existe déjà n'est pas à recréer.

**But** : un client signale un mauvais prix de livraison. Il faut trouver pourquoi, corriger, et prouver que la correction tient.

**Étape 1. Retrouver la réponse**
*Où* : menu de gauche › « Tracing » › ligne « agent-maison » › pleine page.
Prendre celle dont la réponse contient le mauvais prix. Ouvrir la trace, puis « calculer_livraison ». Le poids est inventé (chapitre 07).

![outil calculer_livraison de agent-maison](../img/07-retrouver-une-erreur/05-poids-invente.png)
*Écran : outil calculer_livraison de agent-maison.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « calculer_livraison » | l'étape fautive |
| 2 | « poids_kg » | 2,5 au lieu de 2,4 |

**Étape 2. Noter et expliquer**
*Où* : haut de la trace › « Annotate », puis « Comment ».
Mettre « Fail » et écrire la cause (chapitre 12).

![trace agent-maison, Comments](../img/12-noter-et-evaluer/03-commenter.png)
*Écran : trace agent-maison, Comments.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « pass or fail » | la note |
| 2 | champ de texte | la cause |
| 3 | « Comment » | publie |

**Étape 3. En faire un cas de test**
*Où* : haut de la trace › « Add to » › « Dataset » › « livraisons ».
Corriger la réponse attendue, puis ajouter (chapitre 13).

![Add item to datasets](../img/13-jeux-de-donnees/06-corriger-la-question.png)
*Écran : Add item to datasets.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Target datasets » | le jeu |
| 2 | « Input » | la question |
| 3 | « Expected output » | le bon prix |
| 4 | « Add to dataset » | ajoute |

**Étape 4. Écrire une nouvelle consigne**
*Où* : « Prompts » › « consigne-atelier » › « New version ».
Laisser « production » décochée (chapitre 11).

![Review Prompt Changes](../img/11-versions-de-consignes/05-relire-les-changements.png)
*Écran : Review Prompt Changes.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Previous content (v1) » | ancien texte |
| 2 | « New content (draft) » | nouveau texte |
| 3 | « Save new version » | enregistre |

**Étape 5. Mesurer**
*Où* : « Experiments » › « Compare ».
Lancer les deux commandes, l'une pour la version 1, l'autre pour la version 3, puis comparer. Si la note ne monte pas, écrire une autre version et remplacer 3 par son numéro, ici et à l'étape 6 : la deuxième consigne de ce manuel semblait bonne et n'apportait rien.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/14_experience.py 1
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/14_experience.py 3
```

![comparaison de trois expériences](../img/13-jeux-de-donnees/04-comparer.png)
*Écran : comparaison de trois expériences.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Baseline » | la nouvelle version |
| 2 | « Compare » | les anciennes |
| 3 | « SUMMARY » | le bilan |
| 4 | « false » | une réponse fausse |

**Étape 6. Mettre en service**
*Où* : « Prompts » › « consigne-atelier » › version 3 › « Add label ».
Poser « production » sur la version qui gagne.

![consigne-atelier, version 3 en service](../img/11-versions-de-consignes/07-version-3-en-production.png)
*Écran : consigne-atelier, version 3 en service.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « production » | la version servie aux agents |

*Résultat* : l'agent répond 12,20 € sans que son programme ait changé.

## Faire le tour de ses agents chaque semaine

**But** : en dix minutes, savoir si les agents vont bien.

**Étape 1. Regarder les totaux**
*Où* : menu de gauche › « Home ».
Choisir sept jours et comparer le nombre de traces et le coût à la semaine précédente.

![Home](../img/09-couts-et-tokens/05-accueil.png)
*Écran : Home.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Home » | chiffres d'ensemble |
| 2 | « Past 1 day » | période, à passer à sept jours |
| 3 | « Traces » | activité |
| 4 | « Model costs » | coût |
| 5 | « Model Usage » | évolution |
| 6 | « Usage by type » | tokens par type |

**Étape 2. Passer les pannes en revue**
*Où* : menu de gauche › « Tracing » › champ de recherche.
Écrire `level:ERROR` et ouvrir chaque trace.

![Tracing, filtre sur les erreurs](../img/07-retrouver-une-erreur/01-filtrer-les-erreurs.png)
*Écran : Tracing, filtre sur les erreurs.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | champ de recherche | filtre |
| 2 | ligne « agent-langgraph » | trace en panne |

**Étape 3. Relire quelques réponses au hasard**
*Où* : traces choisies › « Add to » › « Annotation queue », puis « Human annotation ».
En mettre une dizaine dans la file et les noter. C'est le seul moyen de voir les erreurs silencieuses.

![Annotation queue, relecture](../img/12-noter-et-evaluer/12-relire.png)
*Écran : Annotation queue, relecture.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Pass » | réussi |
| 2 | « Mark Completed » | passe à la suivante |

*Résultat* : chaque réponse ratée devient une question du jeu de données.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
