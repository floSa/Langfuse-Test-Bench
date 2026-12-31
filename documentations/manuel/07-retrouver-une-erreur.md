# 07. Retrouver une erreur

> Ce chapitre apprend à trouver une trace en panne, puis la cause d'une réponse fausse qui n'affiche aucune erreur.
> **Point de départ** : la page « Tracing » du projet.
> **Durée** : environ 10 minutes. **Avant** : chapitres 05 et 06.

## Ce qu'il faut savoir

Il y a deux sortes d'erreurs. La **panne** arrête l'agent ; Langfuse la marque en rouge et un filtre la retrouve. L'**erreur silencieuse** ne casse rien : l'agent répond, avec assurance, une chose fausse. Aucun filtre d'erreur ne la trouve ; il faut comparer les étapes.

## Retrouver une panne

**Étape 1. Provoquer la panne**
Le programme demande la commande C-404, qui n'existe pas.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/09_erreur.py
```

```text
échec de l'agent : commande inconnue : C-404
```

**Étape 2. Filtrer les erreurs**
*Où* : menu de gauche › « Tracing » › champ de recherche en haut de la page.
Cliquer dans le champ, écrire `level:ERROR` à la suite du filtre déjà présent, puis valider avec Entrée.

![Tracing, filtre sur les erreurs](../img/07-retrouver-une-erreur/01-filtrer-les-erreurs.png)
*Écran : Tracing, filtre sur les erreurs.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | champ de recherche | reçoit les filtres ; `isRootObservation:true`, présent au départ, limite la liste aux étapes principales |
| 2 | ligne « agent-langgraph » | la seule trace en erreur |

*Résultat* : il ne reste que la trace en panne. La case « ERROR » du filtre « Status », à gauche, fait la même chose à la souris. Une fois la recherche finie, effacer `level:ERROR` du champ, sinon les autres traces restent cachées.

**Étape 3. Ouvrir la trace**
*Où* : ligne « agent-langgraph » › icône de fenêtre avec une flèche.
Suivre les étiquettes « Error » dans l'arbre.

![trace en erreur](../img/07-retrouver-une-erreur/02-trace-en-erreur.png)
*Écran : trace en erreur.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « agent-langgraph » | l'étape principale, arrêtée par l'erreur |
| 2 | « lire_commande » | l'étape la plus profonde marquée « Error » : c'est là que tout commence |
| 3 | « Error » | le message : « commande inconnue : C-404 » |

**Étape 4. Lire l'entrée de l'étape fautive**
*Où* : arbre de gauche › « lire_commande ».
Cliquer sur l'étape et lire l'entrée.

![outil en erreur](../img/07-retrouver-une-erreur/03-outil-en-erreur.png)
*Écran : outil en erreur.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Error » | le message d'origine |
| 2 | « Input » | la valeur reçue : C-404 |

*Résultat* : l'outil a bien fait son travail ; c'est le numéro donné par le client qui n'existe pas. Le remède est dans le programme : renvoyer au modèle une phrase d'explication plutôt que de s'arrêter.

## Trouver une erreur silencieuse

L'agent écrit à la main a répondu 12,50 € au lieu de 12,20 € (chapitre 05). La valeur varie d'un essai à l'autre, et l'agent répond parfois juste. Dans ce cas, relancer `07_agent_maison_suivi.py` jusqu'à obtenir un prix faux. Avec un modèle plus grand qui ne se trompe jamais, suivre les étapes sur les images.

**Étape 1. Regarder ce que le modèle a demandé**
*Où* : « Tracing » › ligne « agent-maison » › pleine page › premier « OpenAI-generation ».
Lire la partie « Assistant ».

![premier appel au modèle de agent-maison](../img/07-retrouver-une-erreur/04-deux-appels-a-la-fois.png)
*Écran : premier appel au modèle de agent-maison.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « OpenAI-generation » | le premier appel au modèle |
| 2 | « 1. lire_commande » | il demande la commande |
| 3 | « 2. calculer_livraison » | il demande **en même temps** le prix, avec un poids de 2,5 |

*Résultat* : au moment où le modèle demande le prix, il n'a pas encore lu la commande : il ne peut pas connaître le poids.

**Étape 2. Vérifier la valeur reçue par l'outil**
*Où* : arbre de gauche › « calculer_livraison ».
Lire « poids_kg ».

![outil calculer_livraison de agent-maison](../img/07-retrouver-une-erreur/05-poids-invente.png)
*Écran : outil calculer_livraison de agent-maison.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « calculer_livraison » | l'outil qui a donné le mauvais prix |
| 2 | « poids_kg » | 2,5 : une valeur inventée ; la vraie est 2,4 |

*Résultat* : la cause est trouvée. L'outil a bien calculé, mais sur un poids inventé par le modèle.

Dans la trace de l'agent LangGraph du chapitre 06, le modèle a lu la commande d'abord et calculé ensuite. Ce n'est pas une garantie : le même agent se trompe aussi à d'autres essais. La suite du manuel exploite cette découverte : noter la réponse (chapitre 12), en faire un cas de test (chapitre 13) et corriger la consigne (chapitre 11).

## Bon à savoir

Méthode pour une réponse fausse :

1. Lire la réponse finale et repérer la valeur douteuse.
2. Remonter à l'étape qui l'a produite.
3. Comparer son entrée avec ce que les étapes précédentes ont rendu.
4. La première entrée qui ne vient de nulle part est la cause.

Autres filtres utiles dans le champ de recherche : `name:agent-maison`, `latency:>2` (plus de deux secondes). Les boutons « Quality », « Slow » et « Cost » en proposent de tout prêts.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
