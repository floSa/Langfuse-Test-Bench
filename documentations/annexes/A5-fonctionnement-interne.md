# A5. Fonctionnement interne

> **Objet** : comprendre qui fait quoi pour dépanner.
> **Prérequis** : notions de Docker.
> **Version décrite** : Langfuse 4.105.0, bibliothèque Python langfuse 5.3.0, essais du 24 décembre 2026.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation officielle ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : les noms de tables et de files changent d'une version à l'autre.

## Sommaire

- [1. Architecture](#1-architecture)
- [2. Chemin d'une trace](#2-chemin-dune-trace)
- [3. Services et ports](#3-services-et-ports)
- [4. Réseau](#4-réseau)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Architecture

```mermaid
flowchart LR
  A[Agent] -->|OpenTelemetry, port 3210| W[web : interface et API]
  N[Navigateur] --> W
  W --> M[(MinIO : fichiers)]
  W --> R[(Redis : file d'attente)]
  R --> K[worker : tâches de fond]
  K --> C[(ClickHouse : traces et notes)]
  W --> P[(PostgreSQL : comptes, projets, consignes)]
  W --> C
  K --> P
  K -->|juge| L[Serveur de modèles]
  W -->|Playground| L
```

## 2. Chemin d'une trace

1. La bibliothèque regroupe les étapes et les envoie à `web`.
2. `web` contrôle la clé, dépose les données dans MinIO et un message dans Redis.
3. `worker` calcule tokens et coûts, puis écrit dans ClickHouse.
4. L'interface lit ClickHouse.

[Source]. Le délai total mesuré est d'environ une seconde ([A1](A1-evaluation.md)).

## 3. Services et ports

| Conteneur | Port interne | Port publié |
|---|---|---|
| `banc-langfuse-web` | 3000 | 127.0.0.1:3210 |
| `banc-langfuse-minio` | 9000 | 127.0.0.1:3211 |
| `banc-langfuse-worker` | 3030 | aucun |
| `banc-langfuse-clickhouse` | 8123, 9000 | aucun |
| `banc-langfuse-postgres` | 5432 | aucun |
| `banc-langfuse-redis` | 6379 | aucun |

[Vérifié] dans le [journal d'installation](../../banc-essai/resultats/langfuse/installation-2026-12-24.log). MinIO est publié parce que le navigateur y télécharge directement les exports et les pièces jointes.

## 4. Réseau

`web` et `worker` sont sur deux réseaux : celui du projet et `banc-local`, qui permet de joindre un serveur de modèles lancé dans un autre conteneur.

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Traces acceptées mais jamais visibles | `worker` arrêté | `service/etat.sh`, puis `service/compose.sh logs --tail 50 langfuse-worker` |
| Interface en erreur, bases saines | `web` démarré trop tôt | `service/compose.sh restart langfuse-web` |

## Sources

- [Architecture, documentation officielle](https://langfuse.com/self-hosting), consultée le 24 décembre 2026.
