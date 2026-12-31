"""Captures des chapitres 20 à 24 (choix et suivi de modèles). Rejouables : elles ne créent rien, sauf mention.

Usage : uv run python banc-essai/langfuse/captures/modeles.py 20-comparer-des-modeles …
Les programmes de banc-essai/modeles/ doivent avoir tourné avant.
"""
import sys

from commun_langfuse import Langfuse, motif
from playwright.sync_api import sync_playwright


def chercher(s, page, texte, colonne):
    s.page(page, s.pg.get_by_role("columnheader", name=colonne).first)
    champ = s.pg.get_by_role("combobox").or_(s.pg.locator("[contenteditable=true]")).first
    champ.click()
    s.pg.keyboard.type(texte, delay=20)
    s.pg.keyboard.press("Enter")
    s.pg.keyboard.press("Escape")
    s.pg.wait_for_timeout(3500)
    return champ


def comparer(s):
    champ = chercher(s, "/experiments", "name:*par-le-web*", "Item Count")
    for modele in ("gemma-4-26b-lite", "chat", "gemma-4-e4b"):
        case = s.pg.get_by_role("row").filter(has_text=f"{modele} · par-le-web · passage 1").get_by_role("checkbox")
        while case.get_attribute("aria-checked") != "true":  # la liste se redessine : un premier clic peut se perdre
            case.click()
            s.pg.wait_for_timeout(1000)
    s.ecran("01-experiences", [(champ, "recherche"), (s.pg.get_by_role("columnheader", name="Item Count"), "Item Count"),
                               (s.bouton("Compare"), "Compare")])
    s.bouton("Compare").click()
    s.pg.wait_for_timeout(4000)
    par_page = s.pg.get_by_role("combobox").filter(has_text=motif("^20$")).last
    par_page.click()
    s.pg.wait_for_timeout(500)
    s.pg.get_by_role("option").last.click()  # 50, le plus grand choix
    s.pg.mouse.move(330, 700)
    s.pg.wait_for_timeout(5000)
    s.ecran("02-comparer", [(s.vu("Baseline").first, "Baseline"), (s.vu("Compare").first, "Compare"), (s.vu(motif("SUMMARY")).first, "SUMMARY"),
                              (s.pg.get_by_role("combobox").filter(has_text=motif(r"^\d+$")).last, "Rows per page")])


SCENARIOS = {"20-comparer-des-modeles": comparer}

if __name__ == "__main__":
    with sync_playwright() as p:
        for chapitre in sys.argv[1:]:
            s = Langfuse(p, chapitre)
            s.connexion()
            SCENARIOS[chapitre](s)
            s.fermer()
            print(chapitre, "terminé")
