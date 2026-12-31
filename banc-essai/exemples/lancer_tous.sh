#!/usr/bin/env bash
# Lance tous les exemples et écrit leurs sorties dans sorties_verifiees.txt.
# Refuse de partir si l'adresse n'est pas celle de l'instance de ce dépôt.
set -euo pipefail
cd "$(dirname "$0")/../.."
E=banc-essai/exemples
grep -qx 'LANGFUSE_BASE_URL="\?http://127.0.0.1:3210"\?' $E/.env || { echo "LANGFUSE_BASE_URL n'est pas http://127.0.0.1:3210 : arrêt" >&2; exit 1; }
{
  echo "# Sorties obtenues le $(date '+%F %H:%M'), Langfuse $(curl -s http://127.0.0.1:3210/api/public/health)"
  for f in $E/[01]*.py; do
    args=""; [[ $f == *14_experience.py ]] && args=3
    echo; echo "\$ uv run --env-file $E/.env python $f $args"
    uv run --env-file $E/.env python "$f" $args 2>&1 || echo "[code de sortie $?]"
  done
} | tee $E/sorties_verifiees.txt
