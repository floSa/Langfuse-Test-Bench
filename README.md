# Langfuse : service, banc d'essai et manuel utilisateur

**Langfuse montre, étape par étape, ce que font des agents IA : appels au modèle, outils, durées, coûts, erreurs.** Ce dépôt l'installe sur sa propre machine, le met à l'essai et explique comment s'en servir.

Commencer par le **[manuel utilisateur](documentations/README.md)**. Le chapitre central est [Brancher Langfuse sur un agent](documentations/manuel/05-brancher-un-agent.md) : LangGraph, Deep Agents, code écrit à la main, et tout autre outil par OpenTelemetry.

![Docker](https://img.shields.io/badge/docker-compose-2496ED)
![Langfuse](https://img.shields.io/badge/langfuse-4.105.0-informational)
![Python](https://img.shields.io/badge/python-uv-informational)
![Licence](https://img.shields.io/badge/licence-MIT-green)

```text
Langfuse-Test-Bench/
├── service/            installer, démarrer, arrêter, sauvegarder, restaurer
├── banc-essai/
│   ├── exemples/       les trois agents et les autres programmes du manuel, avec leurs sorties
│   ├── modeles/        choix et suivi de modèles : cas commun, juge, coûts, imports
│   ├── langfuse/       mesures et captures d'écran
│   ├── communs/        outils partagés
│   └── resultats/      résultats bruts
└── documentations/
    ├── manuel/         25 chapitres
    ├── annexes/        mesures, matériel, API, exploitation, essais
    └── img/            captures annotées
```

Les données, les mots de passe et les sauvegardes restent dans `donnees/`, ignoré par git.

Pour **choisir un modèle** plutôt que suivre un agent : [chapitre 25](documentations/manuel/25-quand-choisir-langfuse.md) (Langfuse, MLflow ou promptfoo), puis [chapitre 20](documentations/manuel/20-comparer-des-modeles.md) (trois modèles sur 60 questions) et la [fiche de sortie](documentations/annexes/fiche-de-sortie.md).

## Lancer Langfuse

Il faut Docker et [uv](https://docs.astral.sh/uv/).

```bash
service/installer.sh
```

Ouvrir ensuite `http://127.0.0.1:3210`. L'adresse n'est accessible que depuis la machine. Arrêt et redémarrage : `service/arreter.sh`, `service/demarrer.sh`.

## Rejouer les essais

Après avoir créé une clé et rempli `banc-essai/exemples/.env` ([chapitre 03](documentations/manuel/03-premiers-pas.md)) :

```bash
banc-essai/exemples/lancer_tous.sh
```

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/langfuse/banc.py
```

## Résultats

| Mesure | Valeur |
|---|---|
| Délai avant de voir une trace | environ 1 seconde |
| Temps ajouté à une fonction suivie | environ 0,3 ms |
| Mémoire | environ 2,2 Go au repos, 3 Go en pic |
| Lignes à ajouter pour suivre un agent | 5 à 6 |
| Prix justes de l'agent d'exemple, avant et après correction de la consigne | 1 sur 6, puis 6 sur 6 |
| Réponses justes sur 60, au moins bon passage : `chat`, `gemma-4-e4b`, `gemma-4-26b-lite` | 47, 43, **57** |

Détail : [annexe A1](documentations/annexes/A1-evaluation.md). Bilan : [rapport](documentations/rapport.md). Versions et licences : [fiche technique](documentations/fiche-technique.md).
