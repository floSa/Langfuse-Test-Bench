# 04. Envoyer une première trace

> Ce chapitre apprend à envoyer une trace depuis un programme et la retrouver à l'écran.
> **Point de départ** : le terminal, dans le dossier du dépôt, avec le fichier `.env` du chapitre 03.
> **Durée** : environ 5 minutes. **Avant** : chapitre 03.

## Ce qu'il faut savoir

Il n'y a pas besoin d'un modèle pour commencer. Le programme de ce chapitre calcule le prix d'une livraison. On place devant la fonction la ligne `@observe` : à chaque appel, la bibliothèque Langfuse note les valeurs d'entrée, le résultat et la durée, puis les envoie.

## Envoyer la trace

**Étape 1. Lire le programme**
Il s'appelle `01_premiere_trace.py`.

```python
"""Première trace : une fonction suivie, sans aucun modèle de langage."""
from langfuse import get_client, observe
from outils import calculer_livraison, lire_commande


@observe(name="devis-livraison")
def devis(numero, ville):
    commande = lire_commande(numero)
    return {"article": commande["article"], "livraison": calculer_livraison(ville, commande["poids_kg"])}


print(devis("C-102", "Lyon"))
get_client().flush()          # attendre que tout soit envoyé avant la fin du programme
print("trace envoyée")
```

L'envoi se fait en arrière-plan, par paquets. L'appel `flush()` attend qu'il soit terminé. Sans lui, un programme court peut finir avant l'envoi et perdre ses traces.

**Étape 2. Le lancer**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/01_premiere_trace.py
```

Le premier lancement installe les bibliothèques, ce qui prend quelques instants.

*Résultat* :

```text
{'article': 'roue avant', 'livraison': 12.2}
trace envoyée
```

## La retrouver à l'écran

**Étape 1. Ouvrir la liste des traces**
*Où* : menu de gauche › « Tracing ».
Chercher la ligne « devis-livraison » (pastille 4) et cliquer dessus. Si elle manque, attendre quelques secondes et recharger la page.

![Tracing, liste des traces](../img/04-premiere-trace/01-liste.png)
*Écran : Tracing, liste des traces.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Tracing » | ouvre la liste |
| 2 | « Past 1 day » | période affichée ; à élargir pour retrouver une trace ancienne |
| 3 | « Start Time » | date de départ ; la plus récente est en haut |
| 4 | ligne « devis-livraison » | la trace envoyée ; un clic l'ouvre |

*Résultat* : un volet s'ouvre à droite.

La capture montre aussi des traces envoyées plus tard, dans les chapitres suivants.

**Étape 2. Lire la trace**
*Où* : volet de droite.
Comparer l'entrée et la sortie avec le programme.

![volet d'une trace](../img/04-premiere-trace/02-volet.png)
*Écran : volet d'une trace.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « devis-livraison » | l'étape choisie ; ici il n'y en a qu'une |
| 2 | « Input » | ce que la fonction a reçu : C-102 et Lyon |
| 3 | « Output » | ce qu'elle a rendu : roue avant, 12.2 |
| 4 | icône de fenêtre avec une flèche | ouvre la trace en pleine page |
| 5 | croix | ferme le volet |

*Résultat* : la trace montre l'entrée, la sortie et la durée. Langfuse reçoit bien les données.

## Bon à savoir

- Les données enregistrées sont celles que la fonction reçoit et rend. Ne pas suivre telle quelle une fonction qui manipule un mot de passe ou une donnée personnelle.
- « trace envoyée » est écrit par le programme, pas par Langfuse. Le message s'affiche même quand l'envoi a échoué ; l'erreur apparaît alors juste au-dessus ([chapitre 18](18-en-cas-de-probleme.md)).

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
