# Banc langfuse — defaut — 2026-12-24T20:59:05

| Mesure | Valeur |
|---|---|
| délai avant lecture p50 (s) | 0.93 |
| délai avant lecture p95 (s) | 1.37 |
| délais (s) | [1.37, 0.89, 0.85, 1.11, 0.82, 1.09, 0.86, 1.03, 0.97, 0.93] |
| envoi de 1000 traces (s) | 0.39 |
| puis lecture des 1000 (s) | 6.38 |
| appel sans suivi (µs) | 0.4 |
| appel suivi (µs) | 297.6 |
| Langfuse injoignable | {"adresse sans serveur": {"code de sortie": 0, "réponse rendue": true, "durée s": 4.8, "message": "Failed to export spans batch due to timeout, max retries or shutdown."}, "clé fausse": {"code de sortie": 0, "réponse rendue": true, "durée s": 2.5, "message": "Failed to export spans batch code: 401, reason: Unauthorized"}} |
| mémoire, pic (Mo) | {"banc-langfuse-web": 756, "banc-langfuse-worker": 742, "banc-langfuse-clickhouse": 1156, "banc-langfuse-postgres": 82, "banc-langfuse-redis": 22, "banc-langfuse-minio": 298} |
| mémoire, pic total (Mo) | 3056 |
