# Fiche de sortie : Langfuse, version 4.105.0, 28 décembre 2026

Quel modèle prendre pour une application qui interroge une base de données et répond par un chiffre ? Cette fiche a les mêmes lignes que celles des autres bancs qui partagent ces 60 questions. Pour la refaire : [chapitre 20](../manuel/20-comparer-des-modeles.md).

**Résultat : `gemma-4-26b-lite`**, le seul au-dessus du seuil, avec 57 justes sur 60.

## Règle de choix, écrite avant toute mesure

1. **Suffisant** : au moins **54 justes sur 60 (90 %) au moins bon de deux passages** complets.
2. **Choisi** : parmi les suffisants, celui qui prend le moins de mémoire sur la carte ; à moins de 500 Mio d'écart, le plus rapide (médiane des secondes par question).
3. Aucun suffisant : on le dit, on ne baisse pas le seuil.

Les scores 46 (`chat`) et 57 (`gemma-4-26b-lite`) étaient déjà connus ; celui de `gemma-4-e4b` ne l'était pas.

## Conditions

| | |
|---|---|
| Application | Data-Analyst-Agent, version `979293b` |
| Questions | 60, deux passages, une à la fois |
| Réponses | enregistrées (`reponses/par-le-web/` du socle), rangées dans Langfuse sans rappeler de modèle |
| Verdicts | `correcteur/corriger.py`, appelé comme note d'une expérience Langfuse |
| Carte, autres modèles chargés | RTX 4060 Ti 16 Go ; `embed` et `rerank` toujours chargés pendant les réponses |
| Modèle juge utilisé, où il tourne, taux d'accord avec les verdicts connus | aucun pour ces scores ; essai à part : `gemma-4-26b-lite`, sur la machine, sur 60 réponses de `chat` : 59 accords sur 60 avec la bonne réponse, 51 sur 60 sans elle |

## Résultats

| Mesure | `chat` | `gemma-4-e4b` | `gemma-4-26b-lite` | Origine |
|---|---|---|---|---|
| Justes sur 60, passage 1 | 47 | 43 | 57 | donné par l'outil : note « justes » de l'expérience, calculée par une fonction du banc |
| Justes sur 60, passage 2 | 47 | 43 | 57 | donné par l'outil, de même |
| **Justes sur 60, au moins bon passage** | **47** | **43** | **57** | calculé à part : le plus petit des deux |
| Secondes par question, médiane, une question à la fois | 12,6 | 8,0 | 10,9 | calculé à part ; Langfuse les donne seul pour des réponses reçues en direct |
| Jetons lus par question, moyenne | 29 003 | 23 402 | 21 365 | calculé à part ; Langfuse donne la somme par modèle |
| Jetons écrits par question, moyenne | 813 | 450 | 348 | calculé à part, de même |
| Coût en dollars pour 60 questions (0 en local, hors électricité) | 0 | 0 | 0 | sans calcul ; électricité estimée au [chapitre 22](../manuel/22-cout-d-un-modele-local.md) |
| Mémoire de la carte, modèle seul, Mio | non mesuré | non mesuré | non mesuré | Langfuse ne la mesure pas ; le socle donne un total de 7,8 Go avec `chat`, 13,2 Go avec `chat` et `gemma-4-e4b`, 15,9 Go avec `gemma-4-26b-lite` sans `chat` |
| Utilisateurs simultanés | non mesuré | non mesuré | non mesuré | Langfuse ne simule pas d'utilisateurs |
| Pannes, questions reposées | 0 | 0 | 0 | relevé pendant la mesure du socle |

## Lecture

- **Modèle choisi par la règle** : `gemma-4-26b-lite`, seul suffisant. La mémoire ne départage donc pas.
- **L'outil retrouve-t-il 46 et 57 ?** Oui, écart nul, question par question, sur les 240 réponses enregistrées. Les 47 de `chat` ci-dessus viennent d'une autre série de réponses.
- **Export des résultats** : par l'API (`experiments.list_items`, JSON) et à l'écran (CSV, JSON, JSONL, pour les traces). MLflow n'a pas de lecteur pour ce format ; son lecteur « générique » demanderait une petite conversion, non essayée.
- **Ce que l'outil ne sait pas faire** : réunir deux passages en un score, appliquer la règle de choix, mesurer la mémoire de la carte ou l'électricité, simuler des utilisateurs.
- **Non vérifié** : utilisateurs simultanés, juge indépendant, tri de `flint-v1.1` (3 justes sur 5, à finir).
