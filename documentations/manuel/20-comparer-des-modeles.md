# 20. Comparer plusieurs modèles sur les mêmes questions

> Ce chapitre apprend à dire quel est le plus petit modèle qui suffit à une application, avec les mêmes questions pour tous.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 15 minutes, sans carte graphique. **Avant** : chapitre 13.

## Ce qu'il faut savoir

Le chapitre 13 compare des consignes. Ici, la consigne reste la même et le modèle change. L'application étudiée, Data-Analyst-Agent, reçoit une question, interroge une base et répond par un chiffre. Trois modèles l'ont fait tourner : `chat` (Qwen3.5, 4 milliards de paramètres), `gemma-4-e4b` et `gemma-4-26b-lite`.

Leurs réponses sont déjà enregistrées dans `banc-essai/modeles/socle/`. Il n'y a donc rien à installer ni à attendre : le programme les range dans Langfuse, puis les note.

La règle a été fixée avant de mesurer `gemma-4-e4b` ; les scores de `chat` et de `gemma-4-26b-lite` étaient déjà connus. Un modèle **suffit** avec au moins 54 réponses justes sur 60, au moins bon de deux passages. Un passage est une série complète des 60 questions.

## Ranger et noter les réponses

**Étape 1. Lire le principe**
Le programme [`01_importer_cas_commun.py`](../../banc-essai/modeles/01_importer_cas_commun.py) crée une expérience par modèle et par passage. Deux fonctions font l'essentiel : la première rend la réponse enregistrée au lieu d'appeler un modèle, la seconde appelle le correcteur.

```python
def noter(*, output, metadata, **_):
    """Trois notes d'un coup. Le verdict vient du correcteur commun : Langfuse ne fait que le ranger."""
    c = corriger_ligne(QUESTIONS, output | {"id": metadata["id"]})
    raison = c["raison"] or "conforme"
    return [
        Evaluation(name="juste", value=c["verdict"] == "juste", data_type="BOOLEAN", comment=raison),
        Evaluation(name="verdict", value=c["verdict"], data_type="CATEGORICAL", comment=raison),
        Evaluation(name="fausse-sans-alerte", value=c["verdict"] == "faux" and not c["avertie"], data_type="BOOLEAN"),
        Evaluation(name="secondes", value=output["secondes"], data_type="NUMERIC"),
    ]
```

Le correcteur est un programme, pas un modèle : il cherche les chiffres attendus dans la phrase et dans les tableaux affichés. Pour sa propre application, remplacer ces deux fonctions suffit.

**Étape 2. Vérifier d'abord le branchement**
Si le chapitre 12 a été suivi, couper d'abord sa règle : « Evaluators » › « Rules » › « Enabled ». Sinon, elle fait juger chaque réponse importée, soit des centaines d'appels au modèle.

Deux scores étaient connus avant ce banc : 46 pour `chat`, 57 pour `gemma-4-26b-lite`. Les retrouver prouve que rien ne se perd en route.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/01_importer_cas_commun.py enregistrees
```

*Résultat* : `moins_bon` vaut 46 puis 57, et la dernière ligne dit « 0 écart(s) avec les scores et les 240 verdicts connus ». Ces scores sont comptés sur les notes relues dans Langfuse.

**Étape 3. Ranger les trois modèles**
Ces réponses forment une autre série, obtenue par l'adresse web de l'application : le score de `chat` y est donc un peu différent.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/01_importer_cas_commun.py par-le-web
```

*Résultat* :

| Modèle | Justes sur 60, passages 1 et 2 | Moins bon | Suffit (54) | Secondes par question, médiane |
|---|---|---|---|---|
| `chat` | 47, 47 | **47** | non | 12,6 |
| `gemma-4-e4b` | 43, 43 | **43** | non | 8,0 |
| `gemma-4-26b-lite` | 57, 57 | **57** | **oui** | 10,9 |

Relancer la commande ne crée pas de doublon : une expérience déjà rangée est seulement relue.

## Comparer à l'écran

**Étape 1. Choisir les expériences**
*Où* : menu de gauche › « Experiments ».
Écrire `name:*par-le-web*` dans la recherche (pastille 1), cocher le passage 1 de chaque modèle, puis cliquer sur « Compare » (pastille 3).

![Experiments, recherche par nom](../img/20-comparer-des-modeles/01-experiences.png)
*Écran : Experiments, recherche par nom.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | recherche | les étoiles veulent dire « contient » |
| 2 | « Item Count » | nombre de questions ; 60 partout, donc comparable |
| 3 | « Compare » | ouvre la comparaison |

La colonne « Latency » affiche environ 0,0002 s : c'est la durée de l'import, pas celle du modèle. La vraie durée est dans la note « secondes ».

**Étape 2. Lire les différences**
*Où* : page de comparaison.
Choisir 50 dans « Rows per page » (pastille 4), puis lire « SUMMARY » (pastille 3).

![comparaison de trois modèles](../img/20-comparer-des-modeles/02-comparer.png)
*Écran : comparaison de trois modèles.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Baseline » | le modèle de référence, ici `gemma-4-e4b` |
| 2 | « Compare » | les modèles comparés à lui ; faire défiler vers la droite pour le troisième |
| 3 | « SUMMARY » | bilan de **la page affichée**, 50 questions au plus |
| 4 | « Rows per page » | nombre de questions par page |

*Résultat* : par rapport à la référence, `gemma-4-26b-lite` corrige 13 réponses et en perd une, sur les 50 premières questions.

Le bilan ne porte jamais sur plus de 50 questions. Pour un score sur 60, lire la note « justes » dans la liste des expériences, ou la sortie du programme. Une flèche verte veut dire « plus haut », pas « mieux » : pour « secondes », plus haut est moins bien.

## Poser vraiment les questions

Le programme [`03_comparer_en_direct.py`](../../banc-essai/modeles/03_comparer_en_direct.py) appelle les trois modèles, un par un, avec les versions 1 et 3 de la consigne. Il demande :

- les chapitres 11 (consignes) et 13 (jeu « livraisons ») ;
- un serveur de modèles compatible avec OpenAI, qui propose ces trois noms, et une carte graphique. Celui de la machine d'essai s'appelle LLM-Service ;
- le fichier `donnees/langfuse/llm-service.env`, à créer avec deux lignes : `LLM_SERVICE_URL=` (adresse finissant par `/v1`) et `LLM_SERVICE_KEY=` (clé du serveur). Il est ignoré par git.

```bash
uv run --env-file banc-essai/exemples/.env --env-file donnees/langfuse/llm-service.env python banc-essai/modeles/03_comparer_en_direct.py --refaire
```

Sans `--refaire`, le programme garde les mesures livrées avec le dépôt et ne fait rien. En cas d'arrêt, le relancer sans `--refaire` : il reprend.

*Résultat*, sur les six questions du jeu « livraisons » (chapitre 13), une seule fois chacune :

| Modèle | Prix justes, consigne 1 | Prix justes, consigne 3 | Secondes par question, médiane, consigne 1 puis 3 |
|---|---|---|---|
| `chat` | 4 sur 6 | 6 sur 6 | 5,5 puis 5,1 |
| `gemma-4-e4b` | 6 sur 6 | 6 sur 6 | 9,5 puis 7,2 |
| `gemma-4-26b-lite` | 6 sur 6 | 6 sur 6 | 6,0 puis 5,9 |

La consigne 3 semble aider le plus petit modèle. Six questions ne suffisent pas pour l'affirmer, ni pour choisir : seul le score sur 60 compte ici. Les six expériences se comparent à l'écran comme ci-dessus, avec la recherche `name:*consigne*` ; elles portent le nom du modèle, à la différence de celles du chapitre 13.

## Bloquer une mauvaise version

Un programme peut refuser un modèle sous le seuil, sans personne devant l'écran. [`07_seuil.py`](../../banc-essai/modeles/07_seuil.py) rejoue les deux passages enregistrés, garde le moins bon et lève l'erreur `RegressionError` de la bibliothèque :

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/07_seuil.py chat
```

```text
langfuse.experiment.RegressionError: Regression on `justes`: 47 (threshold 54)
```

*Résultat* : la commande échoue (code 1) avec `chat` et réussit (code 0) avec `gemma-4-26b-lite`. Un service d'intégration continue s'arrête sur ce code. L'action GitHub fournie par Langfuse n'a pas été essayée.

## Modèles gratuits en ligne

Trois modèles gratuits d'OpenRouter ont passé un tri de 10 questions au plus ; il faut 8 justes pour continuer. Leurs réponses se rangent de la même façon :

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/01_importer_cas_commun.py gratuits
```

| Modèle | Tri | Suite |
|---|---|---|
| `nemotron-3-nano-omni-30b-a3b-reasoning` | 6 justes sur 10 | ne continue pas |
| `lfm-3-1.7b` | 3 justes sur 6 | ne continue pas : 7 sur 10 au mieux |
| `flint-v1.1` | 3 justes sur 5 | **à faire** : tri à finir, quota du jour épuisé |

Pour finir le tri, une fois le quota revenu (commande **à faire**, non exécutée ce jour). Elle ne marche que sur la machine d'essai : il faut le dossier voisin `Socle-Bancs-Modeles`, son application déjà installée et une clé OpenRouter gratuite.

```bash
REFLEXION=basse bash ../Socle-Bancs-Modeles/application/trier-gratuits.sh recursive/flint-v1.1:free
cp ../Socle-Bancs-Modeles/reponses/gratuits/flint-v1.1.jsonl banc-essai/modeles/socle/reponses/gratuits/
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/01_importer_cas_commun.py gratuits
```

Seuls les modèles dont le nom finit par `:free` sont gratuits.

---
*Version décrite : Langfuse 4.105.0, essais du 28 décembre 2026. Détails et preuves : [annexe A7](../annexes/A7-choisir-un-modele.md).*
