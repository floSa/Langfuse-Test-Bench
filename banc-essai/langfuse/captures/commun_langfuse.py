"""Outils communs aux scénarios de captures de Langfuse (voir banc-essai/communs/session_playwright.py)."""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RACINE / "banc-essai/communs"))
from session_playwright import ENV, URL, Session, lire_env  # noqa: E402,F401

COMPTE = lire_env(RACINE / "donnees/langfuse/compte.env")
ETAT = RACINE / "donnees/langfuse/session-navigateur.json"
CLES = RACINE / "banc-essai/exemples/.env"
assert URL == "http://127.0.0.1:3210", f"mauvaise instance visée : {URL}"


class Langfuse(Session):
    """Navigateur connecté ; la session est gardée dans donnees/ pour ne pas se reconnecter à chaque scénario."""

    def __init__(self, p, chapitre=None, connecte=True):
        self.p = p
        self.b = p.chromium.launch()
        etat = str(ETAT) if connecte and ETAT.exists() else None
        self.ctx = self.b.new_context(viewport={"width": 1440, "height": 900}, locale="fr-FR",
                                      timezone_id="Europe/Paris", storage_state=etat,
                                      permissions=["clipboard-read", "clipboard-write"])
        self.pg = self.ctx.new_page()
        self.pg.set_default_timeout(15000)
        self.chapitre = chapitre

    def connexion(self):
        self.aller("/auth/sign-in")
        if "/auth/" not in self.pg.url:
            return
        self.pg.get_by_label("Email").fill(COMPTE["COMPTE_COURRIEL"])
        self.pg.locator("input[type=password]").fill(COMPTE["COMPTE_MOT_DE_PASSE"])
        self.pg.get_by_role("button", name="Sign in", exact=True).click()
        self.pg.wait_for_url(lambda u: "/auth/" not in u, timeout=30000)
        self.garder()

    def garder(self):
        self.ctx.storage_state(path=str(ETAT))
        ETAT.chmod(0o600)

    # raccourcis
    def bouton(self, nom, exact=True):
        return self.pg.get_by_role("button", name=nom, exact=exact)

    def lien(self, nom, exact=True):
        return self.pg.get_by_role("link", name=nom, exact=exact)

    def texte(self, t, exact=True):
        return self.pg.get_by_text(t, exact=exact)

    def vu(self, t):
        """Textes visibles à l'écran (certains existent aussi en version cachée)."""
        return self.pg.get_by_text(t, exact=isinstance(t, str)).filter(visible=True)

    def dialogue(self):
        return self.pg.get_by_role("dialog").last

    @property
    def projet(self):
        """Adresse /project/<identifiant> du projet du manuel, relevée à sa création."""
        return (RACINE / "donnees/langfuse/projet.txt").read_text().strip()

    def page(self, chemin, attendre=None):
        self.aller(self.projet + chemin, attendre)


def motif(t):
    return re.compile(t, re.I)



def racines(nom, jours=2):
    """Observations racines portant ce nom, de la plus ancienne à la plus récente (lues par l'API)."""
    import datetime as dt
    from langfuse import Langfuse as Client
    cles = lire_env(CLES)
    assert cles["LANGFUSE_BASE_URL"] == URL
    client = Client(secret_key=cles["LANGFUSE_SECRET_KEY"], public_key=cles["LANGFUSE_PUBLIC_KEY"], base_url=URL)
    depuis = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=jours)
    page = client.api.observations.get_many(from_start_time=depuis, limit=1000, fields="core,basic,io,trace_context")
    return sorted((o for o in page.data if o.name == nom and not o.parent_observation_id), key=lambda o: o.start_time)


def ouvrir_trace(s, trace_id):
    """Ouvre une trace en pleine page."""
    s.page(f"/traces/{trace_id}", s.pg.get_by_role("tab", name="Tree"))


def noeud(s, texte, rang=0):
    """Ligne de l'arbre d'une trace."""
    return s.pg.get_by_role("button", name=motif("^" + texte)).nth(rang)
