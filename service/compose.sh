#!/usr/bin/env bash
# docker compose pour Langfuse : compose officiel figé (service/officiel/) + override du dépôt.
# Variables : donnees/langfuse/.env (secrets générés localement par installer.sh).
# Usage : service/compose.sh up -d | stop | ps | logs … | down -v
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
exec docker compose -p "${PREFIXE}-${SOLUTION}" --env-file "donnees/${SOLUTION}/.env" \
  -f service/officiel/docker-compose.yml -f service/compose.override.yml "$@"
