#!/usr/bin/env bash
# Lance un script de captures Playwright avec le navigateur de la machine (installé une fois par :
# uv run playwright install chromium). Les adresses de Langfuse sont liées à 127.0.0.1 et NextAuth compare
# l'adresse du navigateur à NEXTAUTH_URL : le conteneur Playwright du gabarit ne pourrait pas s'y connecter.
# Usage : banc-essai/communs/lancer_captures.sh banc-essai/langfuse/captures/manuel.py 03-premiers-pas
set -euo pipefail
cd "$(dirname "$0")/../.."
exec uv run python "$@"
