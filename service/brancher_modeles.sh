#!/usr/bin/env bash
# Branche Langfuse sur LLM-Service et permet les notes par programme (service/compose.modeles.yml).
# Usage : service/brancher_modeles.sh            brancher
#         service/brancher_modeles.sh retirer    revenir aux réglages ordinaires
# Les données sont conservées ; seuls les conteneurs langfuse-web et langfuse-worker sont recréés.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ "${1:-}" != retirer ]; then
  docker network inspect llm-net >/dev/null 2>&1 || { echo "réseau llm-net absent : démarrer LLM-Service d'abord" >&2; exit 1; }
  service/compose.sh -f service/compose.modeles.yml up -d
  curl -s -o /dev/null --retry 60 --retry-delay 2 --retry-all-errors --fail http://127.0.0.1:3210/api/public/ready
  echo "Langfuse branché sur LLM-Service : http://127.0.0.1:3210"
else
  service/demarrer.sh
fi
