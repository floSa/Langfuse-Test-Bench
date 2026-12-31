#!/usr/bin/env bash
# Sauvegarde à froid : arrête Langfuse le temps de l'archive, puis le redémarre, même si l'archive échoue.
# Contenu : les volumes des trois bases et du stockage de fichiers, et donnees/langfuse/.env (la clé ENCRYPTION_KEY
# qu'il contient est indispensable pour relire les clés de modèles enregistrées dans Langfuse).
# Usage : service/sauvegarder.sh      → donnees/sauvegardes/langfuse-<date>.tar.gz (contient des secrets : à garder à l'abri)
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; . service/volumes.env; set +a
umask 077
mkdir -p donnees/sauvegardes
A="${SOLUTION}-$(date +%Y%m%d-%H%M%S).tar.gz"
etait_en_marche=$(docker ps -q --filter "name=^${PREFIXE}-${SOLUTION}-web$")
trap 'rm -f "donnees/sauvegardes/$A.partiel"; [ -z "$etait_en_marche" ] || service/demarrer.sh >/dev/null' EXIT
service/arreter.sh >/dev/null
montages=(); for v in $VOLUMES; do docker volume inspect "${PROJET}_$v" >/dev/null; montages+=(-v "${PROJET}_$v:/s/$v:ro"); done
docker run --rm --user 0:0 --entrypoint sh "${montages[@]}" -v "$PWD/donnees/$SOLUTION/.env:/s/env:ro" -v "$PWD/donnees/sauvegardes:/d" \
  "$IMAGE_OUTIL" -c "tar -czf /d/$A.partiel -C /s env $VOLUMES && chown $(id -u):$(id -g) /d/$A.partiel && chmod 600 /d/$A.partiel"
gzip -t "donnees/sauvegardes/$A.partiel"
mv "donnees/sauvegardes/$A.partiel" "donnees/sauvegardes/$A"
echo "donnees/sauvegardes/$A ($(du -h "donnees/sauvegardes/$A" | cut -f1))"
