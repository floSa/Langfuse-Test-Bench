# A7. Choisir et suivre un modèle : mesures et preuves

> **Objet** : preuves des chapitres 20 à 25, pièges, usages non couverts.
> **Prérequis** : le dépôt, Langfuse démarré ; la carte graphique pour `02`, `03` et l'action `juge` de `04`.
> **Version décrite** : Langfuse 4.105.0, bibliothèque Python langfuse 5.3.0, essais du 28 décembre 2026.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation officielle ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : ces programmes n'écrivent que dans `http://127.0.0.1:3210` et refusent toute autre adresse.

## Sommaire

- [1. Programmes](#1-programmes)
- [2. Cas commun](#2-cas-commun)
- [3. Accord du juge](#3-accord-du-juge)
- [4. Ce que chaque usage a donné](#4-ce-que-chaque-usage-a-donné)
- [5. Pièges rencontrés](#5-pièges-rencontrés)
- [6. Non couvert et non vérifié](#6-non-couvert-et-non-vérifié)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Programmes

Dans [`banc-essai/modeles/`](../../banc-essai/modeles/), résultats dans [`banc-essai/resultats/modeles/`](../../banc-essai/resultats/modeles/).

| Programme | Rôle | Carte graphique | Chapitre |
|---|---|---|---|
| `01_importer_cas_commun.py` | 60 questions, plusieurs modèles, correcteur en code | non | 20 |
| `02_juger.py` | un juge en deux versions, son accord avec le correcteur | oui | 21 |
| `03_comparer_en_direct.py` | trois modèles et deux consignes, puissance de la carte | oui | 20, 22 |
| `04_application_en_service.py` | trafic, notes en continu, chiffres, tableau de bord | `juge` seulement | 23 |
| `05_relire.py` | file de relecture des désaccords | non | 21 |
| `06_importer_resultats.py` | résultats de promptfoo, DeepEval, EvalScope | non | 24 |
| `07_seuil.py` | échoue sous 54 justes | non | 20 |
| `prix.py` | trois façons de donner un prix | non | 22 |
| `lot_carte.sh` | les essais de la carte, en morceaux de moins de 10 minutes | oui | |
| `faux_modele.py` | un faux serveur, pour essayer le branchement du juge | non | |

## 2. Cas commun

Le correcteur du socle fait foi. Les notes sont relues dans Langfuse avant d'être comptées. [Vérifié]

| Réponses | Modèle | Justes, passages 1 et 2 | Moins bon |
|---|---|---|---|
| [enregistrées](../../banc-essai/resultats/modeles/cas-commun-enregistrees.json) | `chat` | 48, 46 | **46**, attendu 46 |
| enregistrées | `gemma-4-26b-lite` | 57, 57 | **57**, attendu 57 |
| [par l'adresse web](../../banc-essai/resultats/modeles/cas-commun-par-le-web.json) | `chat` | 47, 47 | **47** |
| par l'adresse web | `gemma-4-e4b` | 43, 43 | **43** |
| par l'adresse web | `gemma-4-26b-lite` | 57, 57 | **57** |

Les 240 verdicts connus sont retrouvés un par un. Fiche complète, avec les lignes communes à tous les bancs : [fiche de sortie](fiche-de-sortie.md).

## 3. Accord du juge

Juge : `gemma-4-26b-lite`, sur la machine, appelé par Langfuse. 60 réponses de `chat`, passage 2 : 46 justes, 14 autres. Un seul passage. [Vérifié], [accord-du-juge.json](../../banc-essai/resultats/modeles/accord-du-juge.json)

| | Sans la bonne réponse | Avec la bonne réponse |
|---|---|---|
| Accord avec le correcteur | 51 sur 60 | **59 sur 60** |
| Réponses justes acceptées | 44 sur 46 | 45 sur 46 |
| Mauvaises réponses refusées | **7 sur 14** | 14 sur 14 |
| Kappa (accord au-delà du hasard, 1 au mieux) | 0,52 | 0,95 |

- Les deux consignes ont été écrites avant la mesure et n'ont pas changé ensuite.
- Durée : environ 10 secondes par réponse avec référence, 15 à 21 sans, calculées sur la durée des morceaux [Estimation].
- Dans l'instance du banc, la consigne sans référence porte les numéros 1 et 3 : le premier essai a échoué sur un délai (piège 11) et a été refait après l'autre. Le texte est le même. Une installation neuve donne les versions 1 et 2.
- Le juge n'a pas jugé les réponses de Gemma : même famille que lui.

## 4. Ce que chaque usage a donné

| Usage | État | Preuve |
|---|---|---|
| Comparer plusieurs modèles, réponses enregistrées | exécuté | section 2 |
| Comparer plusieurs modèles en direct | exécuté | [comparaison-en-direct.json](../../banc-essai/resultats/modeles/comparaison-en-direct.json) |
| Correcteur en code, dans une expérience | exécuté | section 2 |
| Note par programme lancée par Langfuse (TypeScript) | exécuté | chapitre 23 |
| Juge local lancé par Langfuse | exécuté | section 3 |
| Relecture humaine | file et avis exécutés ; avis posé par l'auteur du banc | chapitre 21 |
| Deux versions de la consigne d'un juge | exécuté | section 3 |
| Deux versions de la consigne de l'agent, sur trois modèles | exécuté | [comparaison-en-direct.json](../../banc-essai/resultats/modeles/comparaison-en-direct.json) |
| Prix par jeton, coût envoyé | exécuté | chapitre 22 |
| Traces, conversations, chiffres, tableau de bord d'une application | exécuté sur un trafic rejoué | [chiffres-en-service.json](../../banc-essai/resultats/modeles/chiffres-en-service.json) |
| Résultats d'autres outils | exécuté | [import-autres-outils.txt](../../banc-essai/resultats/modeles/import-autres-outils.txt) |
| Seuil bloquant | exécuté | [seuil.txt](../../banc-essai/resultats/modeles/seuil.txt) |

## 5. Pièges rencontrés

| N° | Ce qui se voit | Cause | Solution |
|---|---|---|---|
| 1 | le bilan d'une comparaison ne correspond pas au score sur 60 | « SUMMARY » porte sur la page affichée, 50 questions au plus | lire la note « justes » de l'expérience |
| 2 | des centaines d'appels au juge après un import | une règle sans filtre d'environnement note aussi les expériences | filtrer sur l'environnement ; la règle « politesse-juge » du chapitre 12 est coupée depuis cet essai |
| 3 | une règle par programme ne pose aucune note | `export` devant `function evaluate` ; l'API accepte le code, l'échec n'apparaît pas dans la trace | retirer `export`, essayer sur quelques réponses |
| 4 | des notes absentes d'un tableau filtré sur `production` | une note posée par programme part dans `default` | `LANGFUSE_TRACING_ENVIRONMENT=production` |
| 5 | erreur 403 en créant un prix ou une connexion à un modèle | la clé « Developer » n'en a pas le droit | le faire à l'écran |
| 6 | une expérience introuvable par son nom | l'API coupe `experiment_name` à chaque virgule | chercher par identifiant, ou éviter la virgule |
| 7 | « Latency » de 0,0002 s | durée de l'import | garder la durée d'origine dans une note |
| 8 | le coût d'électricité affiché vaut « $0.0 » | un grand chiffre du tableau de bord est arrondi | un graphique en barres, ou l'API |
| 9 | une trace supprimée reste comptée quelques minutes | suppression différée, « up to 24 hours » selon l'écran | attendre avant de compter |
| 10 | `output` vaut 0 alors que le modèle a écrit 200 jetons | les jetons de réflexion sont rangés à part, dans `output_reasoning_tokens` | lire « total » |
| 11 | créer un juge par programme échoue avec `ReadTimeout`, mais le juge existe | Langfuse interroge le modèle à la création ; il n'était pas encore chargé | charger le modèle avant, `LANGFUSE_TIMEOUT=90` |
| 12 | un juge en service accepté, mais aucune note sur 20 réponses | la connexion au modèle n'existait pas encore ; l'API ne dit rien, l'écran « Evaluators » affiche « BLOCKED » | créer la connexion d'abord, supprimer le juge bloqué, le recréer |
| 13 | une règle de jugement reste active après la fin du programme | un programme arrêté de force laisse sa règle ; relancé, il en créerait une seconde et chaque réponse serait jugée deux fois | regarder « Evaluators », « Rules » après un arrêt ; `02_juger.py` retire l'ancienne |
| 14 | la raison du juge vaut `None` dans l'API | les notes ne la rendent que sur demande | `fields="details"` |

Tous ont été rencontrés pendant les essais [Vérifié]. Pour le 13, la règle restée active a été vue ; le double jugement est déduit [Estimation].

## 6. Non couvert et non vérifié

| Usage | État | Raison |
|---|---|---|
| Notes par programme en Python, dans Langfuse | non couvert | demande AWS Lambda ou un exécuteur à fabriquer [Source] ; le même besoin est couvert par `04_application_en_service.py lot` |
| Juge de type « decision model » | non couvert | demande un modèle spécialisé, absent de la machine |
| « Run experiment » à l'écran | non couvert | essaie une consigne seule, pas l'application |
| Action GitHub `langfuse/experiment-action` | non couvert | dépôt local, sans GitHub |
| Envoi réel d'une alerte | non couvert | ferait sortir des données de la machine |
| Juge indépendant gratuit (`z-ai/glm-5.3:free`), pour juger les réponses de Gemma | **à faire** | quota du jour épuisé |
| Tri de `flint-v1.1` | **à faire** | même raison ; commande au [chapitre 20](../manuel/20-comparer-des-modeles.md#modèles-gratuits-en-ligne) |
| Utilisateurs simultanés | non mesuré | Langfuse ne simule pas d'utilisateurs |
| Langfuse 4.106.0, paru le 27 décembre 2026 | non essayé | le banc et ses captures décrivent 4.105.0 |
| Trafic réel, sur plusieurs jours | [À tester] | trafic rejoué, en quelques secondes |

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| « LANGFUSE_BASE_URL doit valoir … » | fichier `.env` absent ou autre instance | ajouter `--env-file banc-essai/exemples/.env` |
| « données toujours absentes après l'attente » | tâches de fond arrêtées, ou juge injoignable | `service/etat.sh`, puis `service/compose.sh logs --tail 50 langfuse-worker` |
| « réseau llm-net absent » | LLM-Service éteint | le démarrer, ou garder le serveur du chapitre 10 |

## Sources

Consultées le 28 décembre 2026 : [coûts et jetons](https://langfuse.com/docs/observability/features/token-and-cost-tracking), [notes par programme](https://langfuse.com/docs/evaluation/evaluation-methods/code-evaluators) et [leur installation](https://langfuse.com/self-hosting/configuration/code-evaluators), [intégration continue](https://langfuse.com/docs/evaluation/experiments/experiments-ci-cd), [prix en auto-hébergement](https://langfuse.com/pricing-self-host), [clé de licence](https://langfuse.com/self-hosting/license-key), [versions publiées](https://github.com/langfuse/langfuse/releases).
