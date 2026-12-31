# 13. Tester un agent sur un jeu de données

> Ce chapitre apprend à mesurer si une nouvelle consigne est vraiment meilleure, sur les mêmes questions.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 15 minutes. **Avant** : chapitre 11, avec ses trois versions de consigne.

## Ce qu'il faut savoir

Une seule bonne réponse ne prouve rien : le modèle varie d'un essai à l'autre. Un jeu de données contient des questions et leur réponse attendue. Une expérience pose toutes les questions à l'agent et note chaque réponse. Deux expériences sur le même jeu se comparent.

## Créer le jeu de données

**Étape 1. Lire le programme**
Il crée six questions : trois commandes, deux villes. Chaque question porte un identifiant fixe, donc relancer le programme ne crée pas de doublon.

```python
"""Remplit le jeu de données « livraisons » : six questions et le prix attendu."""
from langfuse import get_client
from outils import COMMANDES, calculer_livraison

lf = get_client()
lf.create_dataset(name="livraisons", description="Prix de livraison attendu, commande par commande")
for numero in COMMANDES:
    for ville in ("Lyon", "Paris"):
        lf.create_dataset_item(
            dataset_name="livraisons", id=f"livraison-{numero}-{ville}",
            input={"question": f"Où en est la commande {numero}, et combien coûte sa livraison à {ville} ?"},
            expected_output={"prix": calculer_livraison(ville, COMMANDES[numero]["poids_kg"])})
print(len(lf.get_dataset("livraisons").items), "questions dans le jeu de données")
```

**Étape 2. Le lancer**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/13_jeu_de_donnees.py
```

```text
6 questions dans le jeu de données
```

**Étape 3. Ouvrir le jeu**
*Où* : menu de gauche › « Datasets ».
Cliquer sur « livraisons » (pastille 2).

![Datasets](../img/13-jeux-de-donnees/01-jeux.png)
*Écran : Datasets.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Datasets » | liste des jeux |
| 2 | « livraisons » | le jeu créé |
| 3 | « New dataset » | en crée un à la main |

**Étape 4. Vérifier les questions**
*Où* : « Datasets » › « livraisons ».
Comparer les deux colonnes.

![jeu livraisons](../img/13-jeux-de-donnees/02-questions.png)
*Écran : jeu livraisons.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Input » | la question |
| 2 | « Expected Output » | le prix attendu |
| 3 | « New item » | ajoute une question à la main |
| 4 | « Upload CSV » | importe un fichier de tableur enregistré au format CSV |
| 5 | « Experiments » | expériences faites sur ce jeu |

## Lancer les expériences

**Étape 1. Lire le programme**
Il reçoit le numéro de la version de consigne, pose les questions, note chaque prix, puis calcule la part de prix justes.

```python
"""Passe le jeu de données dans l'agent, avec une version de la consigne, et note chaque réponse.

Usage : 14_experience.py <version de la consigne>
"""
import datetime
import re
import sys

from agent_maison import agent
from langfuse import Evaluation, get_client, propagate_attributes

version = int(sys.argv[1])
lf = get_client()
prompt = lf.get_prompt("consigne-atelier", version=version)


def repondre(*, item, **_):
    with propagate_attributes(prompt=prompt):
        return agent(item.input["question"], consigne=prompt.compile())


def prix_juste(*, output, expected_output, **_):
    prix = [float(p.replace(",", ".")) for p in re.findall(r"\d+(?:[.,]\d+)?", output)]
    return Evaluation(name="prix-juste", value=expected_output["prix"] in prix, data_type="BOOLEAN",
                      comment=f"attendu {expected_output['prix']}")


def taux(*, item_results, **_):
    notes = [e.value for r in item_results for e in r.evaluations]
    return Evaluation(name="taux-de-prix-justes", value=sum(notes) / len(notes))


# l'heure rend le nom unique : deux passages du même nom seraient mélangés dans une seule expérience
resultat = lf.get_dataset("livraisons").run_experiment(
    name="consigne-atelier", run_name=f"consigne v{version} à {datetime.datetime.now():%H:%M}", task=repondre,
    evaluators=[prix_juste], run_evaluators=[taux], max_concurrency=1)
print(f"consigne v{version} :", sum(e.value for r in resultat.item_results for e in r.evaluations),
      "prix justes sur", len(resultat.item_results))
lf.flush()
```

**Étape 2. Le lancer pour chaque version**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/14_experience.py 1
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/14_experience.py 2
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/14_experience.py 3
```

*Résultat* :

```text
consigne v1 : 1 prix justes sur 6
consigne v2 : 1 prix justes sur 6
consigne v3 : 6 prix justes sur 6
```

Les nombres exacts dépendent du modèle : une autre série d'essais a donné 0 sur 6 à la version 2.

## Comparer

**Étape 1. Choisir les expériences**
*Où* : menu de gauche › « Experiments ».
Cocher les trois lignes, puis cliquer sur « Compare » (pastille 5) dans la barre qui apparaît en bas.

![Experiments](../img/13-jeux-de-donnees/03-experiences.png)
*Écran : Experiments.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Experiments » | liste des expériences |
| 2 | « taux-de-prix-justes » | courbe de la note globale : elle monte à la troisième version |
| 3 | « Item Count » | nombre de questions posées |
| 4 | « consigne v3 à 20:21 » | l'expérience de la troisième version ; l'heure fait partie du nom |
| 5 | « Compare » | ouvre la comparaison |

**Étape 2. Lire la comparaison**
*Où* : page de comparaison.
Lire le résumé, puis les questions une à une.

![comparaison de trois expériences](../img/13-jeux-de-donnees/04-comparer.png)
*Écran : comparaison de trois expériences.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Baseline » | expérience de référence |
| 2 | « Compare » | expériences comparées à la référence |
| 3 | « SUMMARY » | bilan : 100 % de prix justes contre 17 %, cinq réponses moins bonnes |
| 4 | « false » | réponse fausse pour cette question |

*Résultat* : la version 3 est meilleure. C'est elle qu'on met en service (chapitre 11).

## Faire d'une erreur un cas de test

Chaque erreur trouvée en usage réel mérite d'entrer dans le jeu : elle ne reviendra pas sans être vue.

**Étape 1. Partir de la trace**
*Où* : trace « agent-maison » en pleine page › « Add to » › « Dataset ».
Cliquer sur « livraisons » (pastille 3).

![trace, Add to, Dataset](../img/13-jeux-de-donnees/05-ajouter-une-trace.png)
*Écran : trace, Add to, Dataset.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Add to » | range la trace quelque part |
| 2 | « Dataset » | dans un jeu de données |
| 3 | « livraisons » | le jeu choisi |

**Étape 2. Corriger la réponse attendue**
*Où* : fenêtre « Add item to datasets ».
Langfuse propose la réponse de l'agent comme réponse attendue. Elle est fausse : la remplacer par la bonne. Écrire aussi la question sous la même forme que les autres. Ici, on change en plus la ville, car le jeu contient déjà la question pour Lyon : Nantes, dont le bon prix est 14,6. Puis cliquer sur « Add to dataset » (pastille 4).

![Add item to datasets](../img/13-jeux-de-donnees/06-corriger-la-question.png)
*Écran : Add item to datasets.*

```text
Input           : {"question": "Où en est la commande C-102, et combien coûte sa livraison à Nantes ?"}
Expected output : {"prix": 14.6}
```

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Target datasets » | jeu qui recevra la question |
| 2 | « Input » | la question |
| 3 | « Expected output » | la bonne réponse, ici 14,6 pour Nantes |
| 4 | « Add to dataset » | ajoute la question |

**Étape 3. Relancer l'expérience**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/14_experience.py 3
```

*Résultat* : le jeu contient sept questions, et la version 3 les réussit toutes.

## Bon à savoir

Le bouton « Run experiment » lance une expérience sans programme, sur une consigne et un modèle seuls. Il ne fait pas tourner l'agent avec ses outils : pour un agent, garder le programme.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
