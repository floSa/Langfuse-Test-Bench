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
# machine neuve ou données perdues : rien à sauvegarder d'abord, les volumes manquants sont créés
complet=1; [ -f "donnees/$SOLUTION/.env" ] || complet=0
for v in $VOLUMES; do docker volume inspect "${PROJET}_$v" >/dev/null 2>&1 || complet=0; done
SECOURS=""
if [ $complet = 1 ]; then
  echo "sauvegarde des données actuelles…"
  SECOURS="$(service/sauvegarder.sh | cut -d' ' -f1)"
  echo "$SECOURS"
else
  echo "pas d'installation complète à sauvegarder : restauration directe"
fi
trap '[ $? = 0 ] || echo "ÉCHEC de la restauration.${SECOURS:+ Données d’avant : service/restaurer.sh $SECOURS}" >&2' EXIT
mkdir -p "donnees/$SOLUTION"
[ -f "donnees/$SOLUTION/.env" ] || (umask 077; tar -xzOf "$A" env > "donnees/$SOLUTION/.env")
# créer conteneurs et volumes sans démarrer, puis retirer les conteneurs : les volumes restent
docker network inspect "$RESEAU" >/dev/null 2>&1 || docker network create "$RESEAU" >/dev/null
service/compose.sh create --quiet-pull >/dev/null 2>&1
service/compose.sh down >/dev/null 2>&1
montages=(); for v in $VOLUMES; do montages+=(-v "${PROJET}_$v:/s/$v"); done
docker run --rm --user 0:0 --entrypoint sh "${montages[@]}" -v "$PWD/donnees:/d" "$IMAGE_OUTIL" -c "
  set -e; for v in $VOLUMES; do find /s/\$v -mindepth 1 -maxdepth 1 -exec rm -rf {} +; done
  tar -xzpf /d/${A#donnees/} -C /s $VOLUMES
  tar -xzOf /d/${A#donnees/} env > /d/$SOLUTION/.env.restaure && chown $(id -u):$(id -g) /d/$SOLUTION/.env.restaure && chmod 600 /d/$SOLUTION/.env.restaure"
mv "donnees/$SOLUTION/.env.restaure" "donnees/$SOLUTION/.env"
service/demarrer.sh
echo "restauré depuis $A"
