#!/usr/bin/env bash
# Vérifie la sauvegarde et la restauration : sauvegarder, envoyer une trace de plus, restaurer, compter.
# La trace ajoutée après la sauvegarde doit avoir disparu ; tout le reste doit être là.
set -euo pipefail
cd "$(dirname "$0")/../.."
compte() { service/compose.sh exec -T clickhouse sh -c 'clickhouse-client -u "$CLICKHOUSE_USER" --password "$CLICKHOUSE_PASSWORD" -q "select uniqExact(trace_id) from events_full where name = '\''devis-livraison'\''"'; }
consignes() { service/compose.sh exec -T postgres psql -U postgres -tAc "select count(*) from prompts"; }
echo "avant : $(compte) traces « devis-livraison », $(consignes) versions de consigne"
t=$(date +%s); service/sauvegarder.sh | tee /tmp/banc-sauvegarde.$$; echo "sauvegarde : $(( $(date +%s) - t )) s"
A=$(cut -d' ' -f1 /tmp/banc-sauvegarde.$$); rm -f /tmp/banc-sauvegarde.$$
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/01_premiere_trace.py; sleep 15
echo "après une trace de plus : $(compte) traces"
t=$(date +%s); service/restaurer.sh "$A"; echo "restauration : $(( $(date +%s) - t )) s"
echo "après restauration : $(compte) traces « devis-livraison », $(consignes) versions de consigne"
