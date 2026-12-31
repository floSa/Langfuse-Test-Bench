"""Banc de Langfuse : délai d'apparition d'une trace, débit, surcoût pour l'agent, comportement quand Langfuse est injoignable.

Usage : uv run --env-file banc-essai/exemples/.env python banc-essai/langfuse/banc.py [étiquette]
Les traces du banc portent l'environnement « banc » : elles restent séparées de celles du manuel.
Aucun modèle de langage n'est appelé. Résultat : banc-essai/resultats/langfuse/banc-<date>-<étiquette>.json
"""
import datetime as dt
import os
import subprocess
import sys
import time
import uuid
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RACINE / "banc-essai/communs/banc"), str(RACINE / "banc-essai/exemples")]
assert os.environ["LANGFUSE_BASE_URL"] == "http://127.0.0.1:3210", "mauvaise instance visée"
os.environ["LANGFUSE_TRACING_ENVIRONMENT"] = "banc"
from langfuse import get_client, observe, propagate_attributes  # noqa: E402
from mesures import Echantillonneur, ecrire_resultat, pct  # noqa: E402
from outils import calculer_livraison, lire_commande  # noqa: E402

lf = get_client()
DEPUIS = dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=1)
CONTENEURS = [f"banc-langfuse-{s}" for s in ("web", "worker", "clickhouse", "postgres", "redis", "minio")]


def devis():
    commande = lire_commande("C-102")
    return calculer_livraison("Lyon", commande["poids_kg"])


suivi = observe(name="mesure")(devis)


def visibles(session):
    filtre = f'[{{"type":"string","column":"sessionId","operator":"=","value":"{session}"}}]'
    return len(lf.api.observations.get_many(from_start_time=DEPUIS, limit=1000, filter=filtre, fields="core").data)


def attendre_visibles(session, n, delai=120):
    debut = time.perf_counter()
    while time.perf_counter() - debut < delai:
        if visibles(session) >= n:
            return round(time.perf_counter() - debut, 2)
        time.sleep(0.1)
    return None


def envoyer(n):
    session = f"banc-{uuid.uuid4().hex[:8]}"
    debut = time.perf_counter()
    with propagate_attributes(session_id=session):
        for _ in range(n):
            suivi()
    lf.flush()
    return session, round(time.perf_counter() - debut, 2)


def par_appel_us(f, n):
    debut = time.perf_counter()
    for _ in range(n):
        f()
    return round((time.perf_counter() - debut) / n * 1e6, 1)


memoire = Echantillonneur(CONTENEURS)
memoire.start()
delais = []
for _ in range(10):
    session, _ = envoyer(1)
    delais.append(attendre_visibles(session, 1))
session, envoi = envoyer(1000)
traitement = attendre_visibles(session, 1000)
nu, avec = par_appel_us(devis, 2000), par_appel_us(suivi, 2000)
lf.flush()
# cas négatifs : l'agent doit répondre même si Langfuse refuse ou ne répond pas
code = "from langfuse import observe, get_client\n@observe()\ndef f(): return 'réponse'\nprint(f()); get_client().flush()"
negatifs = {}
for nom, env in (("adresse sans serveur", {"LANGFUSE_BASE_URL": "http://127.0.0.1:3299"}), ("clé fausse", {"LANGFUSE_SECRET_KEY": "sk-lf-fausse"})):
    debut = time.perf_counter()
    r = subprocess.run([sys.executable, "-c", code], env={**os.environ, **env}, capture_output=True, text=True)
    negatifs[nom] = {"code de sortie": r.returncode, "réponse rendue": "réponse" in r.stdout, "durée s": round(time.perf_counter() - debut, 1),
                     "message": (r.stderr.strip().splitlines() or [""])[-1][:160]}
time.sleep(6)
memoire.stop.set()
memoire.join()
ecrire_resultat("langfuse", sys.argv[1] if len(sys.argv) > 1 else "defaut", {
    "config": {"version": "4.105.0", "sdk": "langfuse 5.3.0", "traces par délai": 10, "traces du débit": 1000, "appels du surcoût": 2000},
    "mesures": {"délai avant lecture p50 (s)": pct(delais, 50), "délai avant lecture p95 (s)": pct(delais, 95), "délais (s)": delais,
                "envoi de 1000 traces (s)": envoi, "puis lecture des 1000 (s)": traitement,
                "appel sans suivi (µs)": nu, "appel suivi (µs)": avec,
                "Langfuse injoignable": negatifs, "mémoire, pic (Mo)": memoire.pics, "mémoire, pic total (Mo)": round(sum(memoire.pics.values()))}})
