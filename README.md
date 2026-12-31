# Langfuse — service, banc d'essai et manuel utilisateur

**(Une phrase en gras : ce que fait l'outil.)** Ce dépôt contient le service (`service/`, pour lancer Langfuse sous Docker), le banc d'essai (`banc-essai/`) et la documentation avec le manuel utilisateur (`documentations/`).

![Docker](https://img.shields.io/badge/docker-compose-2496ED)
![Langfuse](https://img.shields.io/badge/langfuse-4.105.0-informational)
![Licence](https://img.shields.io/badge/licence-MIT-green)

(Bandeau limité aux briques réellement utilisées, versions lues dans le projet.)

```text
Langfuse-Test-Bench/
├── README.md
├── LICENSE
│
├── service/                 lancer Langfuse (Docker)
│   ├── installer.sh         première installation
│   ├── demarrer.sh
│   ├── arreter.sh
│   └── …                    état, sauvegarde, restauration
│
├── banc-essai/              rejouer les tests
│   ├── communs/             outils partagés : captures, vérification, versions, mesures
│   ├── langfuse/            scripts du banc et des captures propres à Langfuse
│   ├── exemples/            appels à l'API ou à la ligne de commande, avec leurs sorties vérifiées
│   └── resultats/           mesures et preuves brutes
│
└── documentations/          lire
    ├── README.md            sommaire du manuel
    ├── manuel/              le guide, chapitre par chapitre
    ├── annexes/             évaluation, matériel, API, exploitation
    ├── img/                 captures d'écran
    ├── fiche-technique.md   architecture, réglages, versions, licences
    ├── rapport.md           bilan
    └── journal.md           avancement
```

Les fichiers locaux, ignorés par git, restent à la racine : `donnees/` (volumes et identifiants).

## Lancer le service

Prérequis : Docker, (autres prérequis).

```bash
cd service
./installer.sh     # première fois seulement
./demarrer.sh
./arreter.sh
```

## Rejouer le banc

Le service doit tourner.

```bash
uv run python banc-essai/langfuse/banc.py --etiquette defaut
```

## Lire la documentation

| Besoin | Page |
|---|---|
| Utiliser Langfuse pas à pas | [Manuel](documentations/README.md) |
| Installer | [Chapitre 02](documentations/manuel/02-installer-langfuse.md) |
| Résultats détaillés du banc | [Annexe A1](documentations/annexes/A1-evaluation.md) |
| Architecture, réglages, versions, licences | [Fiche technique](documentations/fiche-technique.md) |
| Bilan | [Rapport](documentations/rapport.md) |

## Résultats

(Tableau court des mesures du banc, repris des résultats bruts ; renvoi vers l'annexe A1 et l'annexe A6.)
