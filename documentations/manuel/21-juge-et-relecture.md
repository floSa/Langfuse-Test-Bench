# 21. Vérifier un juge avant de lui faire confiance

> Ce chapitre apprend à mesurer si un modèle juge note comme un correcteur sûr, puis à relire leurs désaccords.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 20 minutes, plus une demi-heure de carte graphique. **Avant** : chapitres 12 et 20.

## Ce qu'il faut savoir

Le chapitre 12 crée un juge. Rien n'y prouve qu'il a raison. Pour le savoir, on lui donne des réponses dont le verdict est déjà connu, et on compte les accords.

| Choix | Ici | Raison |
|---|---|---|
| Réponses | 60 réponses de `chat`, passage 2 | 46 justes, 14 fausses ou sans réponse |
| Juge | `gemma-4-26b-lite`, sur la machine | une autre famille que `chat` (Qwen) : un modèle ne juge pas les siens |
| Référence | le correcteur du chapitre 20 | un programme : même réponse, même verdict. Il n'est pas parfait : il refuse par exemple « 1ère classe » |

Deux versions de la consigne du juge sont comparées. Elles ont été écrites avant la mesure et n'ont pas été retouchées ensuite.

| Version | Ce que voit le juge |
|---|---|
| 1, sans référence | la question et la réponse, comme en service |
| 2, avec référence | la bonne réponse en plus, et la consigne d'ignorer le reste du texte |

## Lancer le juge

**Étape 1. Brancher Langfuse sur le serveur de modèles**
Langfuse appelle lui-même le juge. `service/brancher_modeles.sh` relie ses conteneurs au réseau de LLM-Service, le serveur de modèles de la machine d'essai. Avec un autre serveur, sauter cette étape et garder l'adresse du chapitre 10, mais donner à la connexion le nom `llm-service` et au modèle le nom `gemma-4-26b-lite`, ou changer ces noms dans `02_juger.py`.

```bash
service/brancher_modeles.sh
```

`service/demarrer.sh` annule ce branchement : relancer le script après chaque démarrage.

**Étape 2. Créer la connexion**
Suivre le chapitre 10, avec le nom `llm-service`, l'adresse `http://llm-central:8080/v1` et le modèle `gemma-4-26b-lite`. La clé est celle du serveur de modèles (`LLM_SERVICE_KEY`, chapitre 20). La connexion ne se crée pas par programme avec une clé « Developer » : l'API répond 403.

**Étape 3. Juger avec les deux versions**
Poser d'abord une question au modèle, pour qu'il soit chargé. Langfuse l'interroge en créant le juge : à froid, la commande échoue avec `ReadTimeout`. `LANGFUSE_TIMEOUT` allonge ce délai.

```bash
export LANGFUSE_TIMEOUT=90
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/02_juger.py sans-reference
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/02_juger.py avec-reference
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/02_juger.py bilan
```

La première commande crée le juge « juge-chiffres » en version 1, la deuxième lui ajoute la version 2. Le programme envoie quatre réponses à la fois, car le serveur local n'en traite qu'une. Au bout de quelques minutes, il affiche « morceau fini, à relancer » : ce n'est pas une panne. Relancer la même commande jusqu'à « 0 à demander » ; les notes déjà posées sont gardées.

**Étape 4. Voir les versions**
*Où* : menu de gauche › « Evaluators » › « juge-chiffres ».

![Evaluators, juge-chiffres](../img/21-juge-et-relecture/01-juge.png)
*Écran : Evaluators, juge-chiffres.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | modèle | la connexion et le modèle qui juge |
| 2 | « Prompt » | la consigne du juge, dernière version |
| 3 | « maps to » | d'où vient chaque morceau : question, réponse attendue, réponse |
| 4 | « Version history » | les versions précédentes ; une règle utilise toujours la dernière |

## Lire le résultat

*Résultat* ([verdicts et raisons](../../banc-essai/resultats/modeles/accord-du-juge.json)) :

| | Sans la bonne réponse | Avec la bonne réponse |
|---|---|---|
| Accord avec le correcteur | 51 sur 60 | **59 sur 60** |
| Réponses justes acceptées | 44 sur 46 | 45 sur 46 |
| Mauvaises réponses refusées | **7 sur 14** | 14 sur 14 |

- **Sans la bonne réponse, le juge laisse passer une mauvaise réponse sur deux.** Il lit un calcul bien présenté et le croit. Un taux de 51 sur 60 paraît bon ; la ligne des mauvaises réponses montre le problème.
- **Avec la bonne réponse, il ne se trompe qu'une fois**, par excès de sévérité.
- Pour des chiffres, le correcteur en code reste préférable : il est gratuit, immédiat et donne toujours le même verdict. Le juge sert quand la réponse attendue est une phrase.

Ces taux valent pour ce juge, ces questions et ces 60 réponses, en un seul passage.

## Relire les désaccords

Relire 60 réponses est long. Relire les seuls désaccords suffit pour savoir qui se trompe.

**Étape 1. Remplir la file de relecture**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/05_relire.py préparer
```

**Étape 2. Donner son avis**
*Où* : menu de gauche › « Human annotation » › « desaccords-du-juge » › « Process queue ».
La réponse attendue n'est pas sur cet écran : la lire dans « Datasets » › « data-analyst-60 ». Lire ensuite la réponse, choisir « True » ou « False » (pastille 1), puis cliquer sur « Mark Completed » (pastille 3).

![file de relecture desaccords-du-juge](../img/21-juge-et-relecture/02-relecture.png)
*Écran : file de relecture desaccords-du-juge.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « relecture-juste » | l'avis de la personne |
| 2 | « juge-chiffres » | l'avis du juge ; sa raison est dans le fichier de résultats |
| 3 | « Mark Completed » | termine et passe à la suivante |

**Étape 3. Récupérer les avis**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/05_relire.py lire
```

*Résultat* : « relecture-juste True ANNOTATION ».

Le seul désaccord de la version 2 porte sur une station. La réponse attendue est « Cherbourg — Centre, ST-097 (8 bornes) ; 84 ». L'application a répondu « ST-097 » et « 84 », sans le nom de la ville. Le juge refuse, le correcteur accepte. Le code désigne la station sans ambiguïté : la réponse est juste, et la consigne du juge est trop stricte sur les noms.

Cet avis a été posé pendant l'écriture du manuel, pour montrer l'écran. Pour une vraie mesure, le confier à une personne qui n'a pas écrit la consigne.

---
*Version décrite : Langfuse 4.105.0, essais du 28 décembre 2026. Détails et preuves : [annexe A7](../annexes/A7-choisir-un-modele.md).*
