#!/usr/bin/env bash
# Facultatif : un petit serveur de modèles compatible OpenAI, pour les exemples du manuel (carte NVIDIA, environ 4 Go
# de mémoire graphique). Fichier du modèle attendu dans donnees/modeles/ (voir le chapitre 05).
# Depuis le terminal : http://127.0.0.1:3212/v1    Depuis Langfuse : http://banc-modele:8080/v1
# Usage : service/modele.sh demarrer | arreter
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
F=Qwen3.5-4B-Q4_K_M.gguf
case "${1:-}" in
  demarrer)
    [ -f "donnees/modeles/$F" ] || { echo "fichier absent : donnees/modeles/$F (voir le chapitre 05)" >&2; exit 1; }
    docker network inspect "$RESEAU" >/dev/null 2>&1 || docker network create "$RESEAU" >/dev/null
    docker rm -f banc-modele >/dev/null 2>&1 || true
    docker run -d --name banc-modele --network "$RESEAU" --gpus all --memory 6g --no-healthcheck \
      -p 127.0.0.1:3212:8080 -v "$PWD/donnees/modeles:/models:ro" --entrypoint /app/llama-server \
      ghcr.io/mostlygeek/llama-swap:v272-cuda-b12282@sha256:1e1ba956c0d6dcf0448314860a2471acb6e76f4327691297c96efbd8f7c6f690 \
      --host 0.0.0.0 --port 8080 -m "/models/$F" --alias qwen3.5-4b -ngl 99 -np 1 -c 24576 -fa on \
      --jinja --reasoning off --temp 0.2 >/dev/null
    for _ in $(seq 90); do curl -sf -m 2 http://127.0.0.1:3212/v1/models >/dev/null && { echo "modèle prêt : http://127.0.0.1:3212/v1"; exit 0; }; sleep 2; done
    echo "le modèle ne répond pas : docker logs --tail 30 banc-modele" >&2; exit 1 ;;
  arreter) docker rm -f banc-modele >/dev/null && echo "modèle arrêté" ;;
  *) echo "usage : service/modele.sh demarrer | arreter" >&2; exit 1 ;;
esac
