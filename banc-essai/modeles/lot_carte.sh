#!/usr/bin/env bash
# Les essais qui occupent la carte graphique, en deux morceaux de moins de 10 minutes, relançables.
# Usage, avec le verrou de la carte : flock -w 3600 <verrou> banc-essai/modeles/lot_carte.sh juge | modeles
set -uo pipefail
cd "$(dirname "$0")/../.."
py() { local t=$1; shift; timeout "$t" uv run --env-file banc-essai/exemples/.env --env-file donnees/langfuse/llm-service.env python "$@"; }
date
service/brancher_modeles.sh | tail -1  # sans effet si Langfuse tourne déjà
case $1 in
  juge)
    py 150 banc-essai/langfuse/captures/connexion_llm_service.py llm-service
    SECONDES=230 py 240 banc-essai/modeles/02_juger.py sans-reference
    SECONDES=230 py 240 banc-essai/modeles/02_juger.py avec-reference ;;
  modeles)
    py 420 banc-essai/modeles/03_comparer_en_direct.py
    py 150 banc-essai/modeles/04_application_en_service.py juge ;;
esac
curl -s -m 200 http://127.0.0.1:8081/upstream/chat/health >/dev/null  # remet « chat » sur la carte
date
