#!/usr/bin/env bash
# Installe Langfuse 4.105.0 : secrets, démarrage, attente. Peut être relancé sans risque.
# Journal : banc-essai/resultats/langfuse/installation-<date>.log
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
D="$PWD/donnees/$SOLUTION"
LOG="banc-essai/resultats/$SOLUTION/installation-$(date +%F).log"
mkdir -p "$D" "$(dirname "$LOG")"
exec > >(tee -a "$LOG") 2>&1
echo "=== installation $(date -Iseconds)"
t0=$(date +%s)

# 1. le compose officiel est bien celui de la version décrite
OFF=service/officiel/docker-compose.yml
[ -f "$OFF" ] || curl -sSfL "https://raw.githubusercontent.com/langfuse/langfuse/v$VERSION/docker-compose.yml" -o "$OFF"
echo "a1abd7f9985171529fc61e473bbf447dfb49f3cc1c49a8573fca0427d86357ee  $OFF" | sha256sum -c -

# 2. secrets générés une seule fois, jamais affichés
if [ ! -f "$D/.env" ]; then
  # des données sans leurs secrets : en fabriquer de nouveaux rendrait l'installation existante inutilisable
  if docker volume ls -q | grep -q "^${PREFIXE}-${SOLUTION}_"; then
    echo "ÉCHEC : des données de Langfuse existent, mais donnees/$SOLUTION/.env manque. Rien n'a été modifié."
    echo "Restaurer une sauvegarde (service/restaurer.sh), ou tout supprimer avec banc-essai/communs/nettoyer.sh."
    exit 1
  fi
  umask 077
  PG=$(openssl rand -hex 16); CH=$(openssl rand -hex 16); MI=$(openssl rand -hex 16)
  cat > "$D/.env.partiel" <<EOT
NEXTAUTH_URL=$URL_UI
NEXTAUTH_SECRET=$(openssl rand -hex 32)
SALT=$(openssl rand -hex 32)
ENCRYPTION_KEY=$(openssl rand -hex 32)
POSTGRES_PASSWORD=$PG
DATABASE_URL=postgresql://postgres:$PG@postgres:5432/postgres
CLICKHOUSE_PASSWORD=$CH
REDIS_AUTH=$(openssl rand -hex 16)
MINIO_ROOT_PASSWORD=$MI
LANGFUSE_S3_EVENT_UPLOAD_SECRET_ACCESS_KEY=$MI
LANGFUSE_S3_MEDIA_UPLOAD_SECRET_ACCESS_KEY=$MI
LANGFUSE_S3_BATCH_EXPORT_SECRET_ACCESS_KEY=$MI
LANGFUSE_S3_MEDIA_UPLOAD_ENDPOINT=http://127.0.0.1:3211
LANGFUSE_S3_BATCH_EXPORT_ENABLED=true
LANGFUSE_S3_BATCH_EXPORT_EXTERNAL_ENDPOINT=http://127.0.0.1:3211
TELEMETRY_ENABLED=false
# serveurs de modèles privés que Langfuse a le droit d'appeler (Playground, évaluations)
LANGFUSE_LLM_CONNECTION_WHITELISTED_HOST=host.docker.internal,banc-modele
EOT
  mv "$D/.env.partiel" "$D/.env"
fi

# 3. réseau, démarrage, attente
docker network inspect "$RESEAU" >/dev/null 2>&1 || docker network create "$RESEAU" >/dev/null
service/compose.sh up -d --quiet-pull
pret=0
for _ in $(seq 150); do curl -s -m 5 -o /dev/null -w '%{http_code}' "$URL_UI/api/public/ready" | grep -q '^200$' && { pret=1; break; }; sleep 2; done
[ $pret = 1 ] || { echo "ÉCHEC : pas de réponse sur $URL_UI après 5 minutes"; service/compose.sh logs --tail 50; exit 1; }
# Au tout premier lancement, les tâches de fond démarrent avant que l'interface ait créé les tables : les prix des
# modèles et les modèles de tableaux de bord manquent alors. Un redémarrage du service « worker » les ajoute.
tableaux() { service/compose.sh exec -T postgres psql -U postgres -tAc "select count(*) from dashboards where project_id is null" 2>/dev/null || echo 0; }
if [ "$(tableaux)" = 0 ]; then
  echo "premier lancement : redémarrage des tâches de fond"
  service/compose.sh restart langfuse-worker >/dev/null 2>&1
  for _ in $(seq 60); do [ "$(tableaux)" != 0 ] && break; sleep 2; done
  [ "$(tableaux)" != 0 ] || echo "ATTENTION : modèles de tableaux de bord toujours absents ; relancer service/installer.sh"
fi
echo "modèles de tableaux de bord : $(tableaux)"
echo "santé : $(curl -s "$URL_UI/api/public/health")"
docker ps --filter "label=com.docker.compose.project=${PREFIXE}-${SOLUTION}" --format '{{.Names}} {{.Ports}}'
echo "durée : $(( $(date +%s) - t0 )) s"
echo "Langfuse est prêt : ouvrir $URL_UI dans le navigateur et créer le premier compte."
