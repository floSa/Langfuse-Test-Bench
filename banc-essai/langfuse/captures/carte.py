"""Carte de l'interface : ouvre chaque page, garde une capture de repérage et la liste de ses éléments.

Usage : banc-essai/communs/lancer_captures.sh banc-essai/langfuse/captures/carte.py [nom ...]
"""
import sys

from commun_langfuse import RACINE, Langfuse
from playwright.sync_api import sync_playwright

ORG = (RACINE / "donnees/langfuse/organisation.txt").read_text().strip()
PROJET = (RACINE / "donnees/langfuse/projet.txt").read_text().strip()
PAGES = {
    "accueil": PROJET, "tableaux-de-bord": PROJET + "/dashboards", "graphiques": PROJET + "/widgets",
    "tracing": PROJET + "/traces", "sessions": PROJET + "/sessions", "users": PROJET + "/users",
    "topics": PROJET + "/topics", "alerts": PROJET + "/alerts", "skills": PROJET + "/skills",
    "prompts": PROJET + "/prompts", "playground": PROJET + "/playground", "scores": PROJET + "/scores",
    "evaluators": PROJET + "/evals", "human-annotation": PROJET + "/annotation-queues",
    "datasets": PROJET + "/datasets", "experiments": PROJET + "/experiments",
    **{f"projet-{n}": f"{PROJET}/settings/{n}" for n in (
        "api-keys", "developer-tools", "llm-connections", "models", "scores", "members", "groups", "integrations", "exports",
        "batch-actions", "audit-logs", "notifications")},
    "projet-general": PROJET + "/settings",
    "organisation": ORG, "organisation-reglages": ORG + "/settings",
    **{f"organisation-{n}": f"{ORG}/settings/{n}" for n in ("feature-previews", "llm-connections", "models", "topics", "members", "groups", "usage")},
    "passerelle": ORG + "/ai-gateway", "compte": "/account/settings",
}

if __name__ == "__main__":
    with sync_playwright() as p:
        s = Langfuse(p, "carte")
        s.connexion()
        for nom in sys.argv[1:] or PAGES:
            s.aller(PAGES[nom])
            s.pg.wait_for_timeout(1000)
            s.ecran(nom)
            boutons = [(b.get_attribute("aria-label") or b.inner_text()).strip().replace("\n", " ")[:50]
                       for b in s.pg.locator("main").get_by_role("button").all() if b.is_visible()]
            onglets = [t.inner_text().strip() for t in s.pg.get_by_role("tab").all() if t.is_visible()]
            fichier = RACINE / f"banc-essai/resultats/langfuse/captures/carte/{nom}.txt"
            fichier.write_text(f"ADRESSE {s.pg.url}\nBOUTONS {boutons}\nONGLETS {onglets}\n\n" + s.pg.inner_text("main"))
            print(nom, s.pg.url.split("3210")[1][:90], boutons[:14], onglets)
        s.fermer()
