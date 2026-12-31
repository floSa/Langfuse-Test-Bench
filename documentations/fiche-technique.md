# Fiche technique

## Images

| Image | Version | Empreinte | Licence |
|---|---|---|---|
| `langfuse/langfuse` | 4.105.0 | `e624f3c74093…` | MIT, sauf dossiers `ee/` |
| `langfuse/langfuse-worker` | 4.105.0 | `7f25047285bf…` | MIT, sauf dossiers `ee/` |
| `clickhouse/clickhouse-server` | 26.3.62.3 | `de3e47c64078…` | Apache 2.0 |
| `cgr.dev/chainguard/minio` | par empreinte seule | `e9cf6b99c226…` | AGPL 3.0 |
| `redis` | 7.4.12 | `2e3eb11462c4…` | RSALv2 ou SSPLv1 (version 7.4) |
| `postgres` | 17.12-alpine | `f9cf3e1f0066…` | PostgreSQL |

Le fichier `service/officiel/docker-compose.yml` est celui de la version 4.105.0, non modifié ; `installer.sh` en contrôle l'empreinte. Tous les écarts sont dans `service/compose.override.yml`.

La licence de Redis 7.4 n'est pas une licence libre au sens habituel : elle interdit de revendre Redis comme service. Elle ne gêne pas un usage interne.

## Bibliothèques Python

| Bibliothèque | Version |
|---|---|
| langfuse | 5.3.0 |
| langgraph, langchain, langchain-openai | 1.3.6, 1.7.1, 1.8.11 |
| deepagents | 0.7.56 |
| openai | 3.76.1 |
| opentelemetry-sdk | 1.46.2 |
| playwright (captures) | 1.66.0 |

Source de vérité : `pyproject.toml` et `uv.lock`.

## Réglages

| Réglage | Valeur | Fichier |
|---|---|---|
| Adresse | `http://127.0.0.1:3210` | `banc-essai/communs/banc.env` |
| Stockage de fichiers | `http://127.0.0.1:3211` | `donnees/langfuse/.env` |
| Hôtes de modèles autorisés | `host.docker.internal,banc-modele` | `donnees/langfuse/.env` |
| Branchement sur LLM-Service, notes par programme | facultatifs, `service/brancher_modeles.sh` | `service/compose.modeles.yml` |
| Statistiques envoyées à l'éditeur | coupées | `donnees/langfuse/.env` |

Architecture : [annexe A5](annexes/A5-fonctionnement-interne.md).
