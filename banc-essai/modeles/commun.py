"""Ce que partagent les programmes de ce dossier : la clé Langfuse, le socle, l'attente des données."""
import datetime as dt
import os
import sys
import time
from pathlib import Path

from langfuse import Langfuse, get_client

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
RESULTATS = RACINE / "banc-essai/resultats/modeles"
REPONSES = ICI / "socle/reponses"
sys.path.insert(0, str(ICI / "socle/correcteur"))
from corriger import charger_questions, corriger_ligne, lire  # noqa: E402,F401

QUESTIONS = charger_questions(ICI / "socle/questions/questions-60.jsonl")
JEU = "data-analyst-60"
SEUIL = 54  # justes sur 60, au moins bon de deux passages : fixé avant toute mesure

# Une autre instance de Langfuse peut tourner sur la machine : ces programmes n'écrivent que dans celle du banc.
if os.environ.get("LANGFUSE_BASE_URL") != "http://127.0.0.1:3210":
    raise SystemExit("LANGFUSE_BASE_URL doit valoir http://127.0.0.1:3210 (uv run --env-file banc-essai/exemples/.env …)")


def client() -> Langfuse:
    lf = get_client()
    if not lf.auth_check():
        raise SystemExit("clé Langfuse refusée")
    return lf


def jeu(lf):
    """Le jeu des 60 questions ; les identifiants fixes évitent les doublons."""
    try:
        d = lf.get_dataset(JEU)
        if len(d.items) == len(QUESTIONS):
            return d
    except Exception as e:
        if getattr(e, "status_code", None) != 404:
            raise
        lf.create_dataset(name=JEU, description="60 questions chiffrées posées à Data-Analyst-Agent, version 979293b")
    for q in QUESTIONS.values():
        lf.create_dataset_item(dataset_name=JEU, id=f"dda-{q['id']}", input={"question": "\n".join(q["messages"])},
                               expected_output=q["attendu"], metadata={"id": q["id"], "genre": q["genre"]})
    return lf.get_dataset(JEU)


def depuis(heures=24):
    return dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=heures)


def pages(methode, **arguments):
    """Toutes les pages d'une lecture par curseur."""
    curseur = None
    while True:
        page = methode(cursor=curseur, **arguments)
        yield from page.data
        curseur = page.meta.cursor
        if not curseur:
            return


def attendre(condition, delai=120, pas=2):
    """Langfuse range les données en différé : relire jusqu'à ce qu'elles soient là."""
    fin = time.time() + delai
    while time.time() < fin:
        valeur = condition()
        if valeur:
            return valeur
        time.sleep(pas)
    raise SystemExit("données toujours absentes après l'attente")
