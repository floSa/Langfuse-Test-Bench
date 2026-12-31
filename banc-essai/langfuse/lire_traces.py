"""Relit les traces du projet par l'API et les affiche en arbre (contrôle des exemples).

Usage : uv run --env-file banc-essai/exemples/.env python banc-essai/langfuse/lire_traces.py [minutes] [champ de tri]
"""
import datetime as dt
import sys
from collections import defaultdict

from langfuse import get_client

lf = get_client()
minutes = int(sys.argv[1]) if len(sys.argv) > 1 else 15
depuis = dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=minutes)
page = lf.api.observations.get_many(from_start_time=depuis, limit=500, fields="core,basic,io,model,usage,metrics,trace_context")
par_trace = defaultdict(list)
for o in page.data:
    par_trace[o.trace_id].append(o)
for tid, obs in sorted(par_trace.items(), key=lambda kv: min(o.start_time for o in kv[1])):
    print(f"\n== trace {tid} : {len(obs)} observations")
    enfants = defaultdict(list)
    ids = {o.id for o in obs}
    for o in sorted(obs, key=lambda o: o.start_time):
        enfants[o.parent_observation_id if o.parent_observation_id in ids else None].append(o)

    def montrer(parent, niveau):
        for o in enfants[parent]:
            io = f" entrée={str(o.input)[:110]!r} sortie={str(o.output)[:110]!r}" if o.type in ("TOOL", "AGENT") else ""
            print("  " * niveau + f"- [{o.type}] {o.name} niveau={o.level} tokens={getattr(o, 'usage_details', None) or ''}{io}")
            montrer(o.id, niveau + 1)
    montrer(None, 0)
