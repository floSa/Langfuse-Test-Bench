#!/usr/bin/env bash
# Remplace les données actuelles par celles d'une sauvegarde faite par sauvegarder.sh.
# L'archive est contrôlée d'abord ; les données actuelles sont sauvegardées avant d'être remplacées.
# Usage : service/restaurer.sh donnees/sauvegardes/langfuse-….tar.gz
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; . service/volumes.env; set +a
A="${1:?usage : service/restaurer.sh donnees/sauvegardes/${SOLUTION}-….tar.gz}"; A="${A#"$PWD/"}"
[[ "$A" == donnees/sauvegardes/* && -f "$A" ]] || { echo "archive introuvable dans donnees/sauvegardes/ : $A" >&2; exit 1; }
contenu="$(tar -tzf "$A")" || { echo "archive illisible : $A" >&2; exit 1; }
for v in env $VOLUMES; do grep -qE "^$v(/|$)" <<<"$contenu" || { echo "il manque « $v » dans $A : rien n'a été modifié" >&2; exit 1; }; done
echo "sauvegarde des données actuelles…"
service/arreter.sh >/dev/null
service/sauvegarder.sh
service/compose.sh down >/dev/null 2>&1
montages=(); for v in $VOLUMES; do montages+=(-v "${PROJET}_$v:/s/$v"); done
docker run --rm --user 0:0 --entrypoint sh "${montages[@]}" -v "$PWD/donnees:/d" "$IMAGE_OUTIL" -c "
  set -e; for v in $VOLUMES; do find /s/\$v -mindepth 1 -maxdepth 1 -exec rm -rf {} +; done
  tar -xzpf /d/${A#donnees/} -C /s $VOLUMES
  tar -xzOf /d/${A#donnees/} env > /d/$SOLUTION/.env.restaure && chown $(id -u):$(id -g) /d/$SOLUTION/.env.restaure && chmod 600 /d/$SOLUTION/.env.restaure"
mv "donnees/$SOLUTION/.env.restaure" "donnees/$SOLUTION/.env"
service/demarrer.sh
echo "restauré depuis $A"
