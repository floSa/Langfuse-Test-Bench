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


def couts(s):
    champ = chercher(s, "/traces", "name:prix", "Start Time")
    cout = s.pg.get_by_role("columnheader", name="Cost ($)").first
    cout.scroll_into_view_if_needed()
    s.pg.wait_for_timeout(800)
    s.ecran("01-trois-couts", [(champ, "recherche"), (cout, "Cost ($)")])


def juge(s):
    s.page("/evals", s.vu("juge-chiffres").first)
    s.vu(motif("^juge-chiffres$")).first.click()
    s.pg.wait_for_timeout(4000)
    s.ecran("01-juge", [(s.pg.get_by_text("llm-service / gemma-4-26b-lite").first, "Model"), (s.vu("Prompt").first, "Prompt"),
                        (s.vu(motif("maps to")).first, "Map variables"), (s.bouton("Version history", False), "Version history")])


def relire(s):
    """Pose un vrai avis : le premier de la file, jugé « True » (vérifié à la main : « ST-097 » et « 84 » sont les bonnes valeurs)."""
    s.page("/annotation-queues", s.lien("desaccords-du-juge"))
    s.lien("desaccords-du-juge").click()
    s.pg.wait_for_timeout(2500)
    s.bouton("Process queue", False).or_(s.lien("Process queue")).first.click()
    s.pg.wait_for_timeout(4000)
    vrai = s.vu(motif("^True")).first
    s.ecran("02-relecture", [(vrai, "True"), (s.vu(motif("^juge-chiffres")).first, "juge-chiffres"), (s.bouton("Mark Completed", False), "Mark Completed")])
    vrai.click()
    s.pg.wait_for_timeout(1500)
    s.bouton("Mark Completed", False).click()
    s.pg.wait_for_timeout(2500)


def en_service(s):
    s.page("/sessions", s.vu("conversation-02").first)
    s.vu("conversation-02").first.click()
    s.pg.wait_for_timeout(2500)
    s.pg.get_by_role("tab", name="Session").first.click()
    s.pg.wait_for_timeout(3000)
    s.ecran("01-conversation", [(s.vu("Messages").last, "Messages"), (s.vu("Session").last, "Session"),
                                (s.vu(motif("^avec-avertisseme")).first, "note"), (s.vu(motif("user:")).first, "user")])
    s.page("/dashboards", s.vu("Application en service").first)
    s.vu("Application en service").first.click()
    s.pg.wait_for_timeout(7000)
    s.ecran("02-tableau", [(s.vu("Réponses").first, ""), (s.vu("Durée, 95 % des réponses").first, ""), (s.vu("Coût d'électricité").first, ""),
                           (s.vu("Notes vraies, par type").first, ""), (s.vu("Jetons lus, par modèle").first, "")])


def importes(s):
    champ = chercher(s, "/experiments", "name:*importé*", "Item Count")
    s.ecran("01-importes", [(champ, "recherche"), (s.pg.get_by_role("columnheader", name="Item Count"), "Item Count"),
                            (s.pg.get_by_role("columnheader", name="Dataset"), "Dataset")])


SCENARIOS = {"20-comparer-des-modeles": comparer, "21-juge-et-relecture": juge, "21-juge-et-relecture/relire": relire, "22-cout-d-un-modele-local": couts,
              "23-suivre-en-service": en_service,
             "24-recevoir-d-autres-resultats": importes}

if __name__ == "__main__":
    with sync_playwright() as p:
        for chapitre in sys.argv[1:]:
            s = Langfuse(p, chapitre.split("/")[0])
            s.connexion()
            SCENARIOS[chapitre](s)
            s.fermer()
            print(chapitre, "terminé")
