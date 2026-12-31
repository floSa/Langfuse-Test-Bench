"""Scénarios du manuel : un par chapitre, chaque étape faite à la souris puis capturée et annotée.

Usage : uv run python banc-essai/langfuse/captures/manuel.py 04-premiere-trace 05-brancher-un-agent …
Les exemples de banc-essai/exemples/ doivent avoir tourné avant : les écrans montrent leurs traces.
"""
import sys

from commun_langfuse import RACINE, Langfuse, motif, noeud, ouvrir_trace, racines
from playwright.sync_api import sync_playwright


def onglet(s, nom):
    return s.pg.get_by_role("tab", name=nom, exact=True)


def premiere_trace(s):
    s.page("/traces", s.pg.get_by_role("columnheader", name="Start Time"))
    ligne = s.pg.get_by_role("row").filter(has_text="devis-livraison").last
    s.ecran("01-liste", [(s.lien("Tracing").first, "Tracing"), (s.bouton(motif("Past 1 day"), False), "période"),
                         (s.pg.get_by_role("columnheader", name="Start Time"), "Start Time"), (ligne, "devis-livraison")])
    ligne.click()
    s.bouton("Close").last.wait_for()
    s.pg.wait_for_timeout(2500)
    s.ecran("02-volet", [(noeud(s, "devis-livraison"), "arbre"), (s.vu("Input").last, "Input"),
                         (s.vu("Output").last, "Output"),
                         (s.bouton("Open in new tab").or_(s.lien("Open in new tab")).first, "pleine page"),
                         (s.bouton("Close").last, "Close")])


def brancher(s):
    ouvrir_trace(s, racines("agent-langgraph")[0].trace_id)
    s.ecran("01-langgraph", [(noeud(s, "agent-langgraph"), ""), (noeud(s, "ChatOpenAI"), ""), (noeud(s, "lire_commande"), ""),
                             (noeud(s, "calculer_livraison"), "")])
    onglet(s, "Graph").click()
    s.pg.wait_for_timeout(2500)
    s.ecran("02-langgraph-graphe", [(onglet(s, "Graph"), "Graph")])
    ouvrir_trace(s, racines("agent-deepagents")[0].trace_id)
    s.ecran("03-deepagents", [(noeud(s, "agent-deepagents"), ""), (noeud(s, "PatchToolCalls"), ""), (noeud(s, "ChatOpenAI"), ""),
                              (noeud(s, "lire_commande"), "")])
    maison = [o for o in racines("agent-maison") if "12,50" in (o.output or "")][0]
    ouvrir_trace(s, maison.trace_id)
    s.ecran("04-maison", [(noeud(s, "agent-maison"), ""), (noeud(s, "OpenAI-generation"), ""), (noeud(s, "lire_commande"), ""),
                          (noeud(s, "calculer_livraison"), ""), (s.vu(motif("12,50")).last, "réponse")])
    ouvrir_trace(s, racines("devis-opentelemetry")[0].trace_id)
    s.ecran("05-opentelemetry", [(noeud(s, "devis-opentelemetry"), ""), (noeud(s, "lire_commande"), "")])


def lire(s):
    ouvrir_trace(s, racines("agent-langgraph")[0].trace_id)
    s.ecran("01-trace", [(s.vu("3.25s").first, "durée"), (s.bouton(motif("tokens$"), False).first, "tokens"),
                         (onglet(s, "Tree"), "Tree"), (noeud(s, "agent-langgraph"), "racine"),
                         (onglet(s, "Preview"), "Preview"), (onglet(s, "Metadata"), "Metadata")])
    noeud(s, "ChatOpenAI").click()
    s.pg.wait_for_timeout(1500)
    s.ecran("02-appel-au-modele", [(noeud(s, "ChatOpenAI"), ""), (s.vu("qwen3.5-4b").first, "modèle"),
                                   (s.vu(motif("^system$")).last, "System"), (s.vu(motif("^user$")).last, "User"),
                                   (s.vu(motif("^assistant$")).last, "Assistant")])
    noeud(s, "calculer_livraison").click()
    s.pg.wait_for_timeout(1500)
    s.ecran("03-outil", [(noeud(s, "calculer_livraison"), ""), (s.vu("Input").last, "Input"),
                         (s.vu("Output").last, "Output")])
    noeud(s, "agent-langgraph").click()
    onglet(s, "Timeline").click()
    s.pg.wait_for_timeout(1500)
    s.ecran("04-chronologie", [(onglet(s, "Timeline"), "Timeline"), (s.bouton("Show labels"), "Show labels")])
    onglet(s, "Messages").click()
    s.pg.wait_for_timeout(1500)
    s.ecran("05-messages", [(onglet(s, "Messages"), "Messages"), (s.vu("lire_commande").last, "outil"),
                            (s.vu(motif("12,20")).last, "réponse")])


def erreur(s):
    s.page("/traces", s.pg.get_by_role("columnheader", name="Start Time"))
    champ = s.pg.get_by_role("combobox").or_(s.pg.locator("[contenteditable=true]")).first
    champ.click()
    s.pg.keyboard.type(" level:ERROR")
    s.pg.keyboard.press("Enter")
    s.pg.keyboard.press("Escape")
    s.pg.wait_for_timeout(3000)
    ligne = s.pg.get_by_role("row").filter(has_text="agent-langgraph").first
    s.ecran("01-filtrer-les-erreurs", [(champ, "recherche"), (ligne, "trace en erreur")])
    en_erreur = [o for o in racines("agent-langgraph") if "C-404" in str(o.input)][0]
    ouvrir_trace(s, en_erreur.trace_id)
    s.ecran("02-trace-en-erreur", [(noeud(s, "agent-langgraph"), ""), (noeud(s, "lire_commande"), ""),
                                   (s.vu(motif("commande inconnue")).last, "message")])
    noeud(s, "lire_commande").click()
    s.pg.wait_for_timeout(1500)
    s.ecran("03-outil-en-erreur", [(s.vu(motif("commande inconnue")).last, "Error"),
                                   (s.vu("Input").last, "Input")])
    maison = [o for o in racines("agent-maison") if "12,50" in (o.output or "")][0]
    ouvrir_trace(s, maison.trace_id)
    noeud(s, "OpenAI-generation").click()
    s.pg.wait_for_timeout(1500)
    s.ecran("04-deux-appels-a-la-fois", [(noeud(s, "OpenAI-generation"), ""), (s.vu(motif("^1. lire_commande|lire_commande$")).last, "appel 1"),
                                         (s.vu(motif("calculer_livraison$")).last, "appel 2")])
    noeud(s, "calculer_livraison").click()
    s.pg.wait_for_timeout(1500)
    s.ecran("05-poids-invente", [(noeud(s, "calculer_livraison"), ""), (s.vu("2.5").last, "poids_kg")])


def conversation(s):
    s.page("/sessions", s.pg.get_by_role("columnheader", name="Created At"))
    s.ecran("01-sessions", [(s.lien("Sessions").first, "Sessions"), (s.lien("conversation-0001"), "ID"), (s.lien("cliente-17"), "User IDs")])
    s.lien("conversation-0001").click()
    s.pg.wait_for_timeout(3000)
    s.bouton("Open in new tab").or_(s.lien("Open in new tab")).last.click()
    s.pg.wait_for_timeout(4000)
    s.pg = s.ctx.pages[-1]
    s.pg.set_default_timeout(15000)
    s.ecran("02-conversation", [(s.vu(motif("Et combien p")).last, "2e question"), (s.vu(motif("8,60")).last, "dernière réponse")])
    s.page("/users", s.lien("cliente-17"))
    s.ecran("03-utilisateurs", [(s.lien("Users").first, "Users"), (s.lien("cliente-17"), "User ID"),
                                (s.pg.get_by_role("columnheader", name=motif("Trace Count")), "Trace Count")])
    s.lien("cliente-17").click()
    s.pg.wait_for_timeout(4000)
    s.ecran("04-une-utilisatrice", [(s.vu(motif("Total Tokens:")).first, "Total Tokens"), (s.vu("Sessions").last, "Sessions")])


def modele_et_prix(s):
    """Chapitre 09, première partie : déclarer le modèle et ses prix (prix fictifs)."""
    s.page("/settings/models")
    s.pg.wait_for_timeout(1500)
    ajouter = s.bouton("Add Model Definition").or_(s.lien("Add Model Definition")).first
    s.ecran("01-modeles", [(s.lien("Model Definitions").first, ""), (ajouter, "Add Model Definition")])
    ajouter.click()
    d = s.dialogue()
    d.locator("[name=modelName]").fill("qwen3.5-4b")
    d.locator("[name=matchPattern]").fill("(?i)^(qwen3.5-4b)$")
    d.get_by_role("button", name="OpenAI").click()
    s.ecran("02-nouveau-modele", [(d.locator("[name=modelName]"), "Model Name"), (d.locator("[name=matchPattern]"), "Match pattern"),
                                  (d.get_by_role("button", name="OpenAI"), "OpenAI")])
    d.get_by_role("button", name="Add Price").click()
    lignes = [("input", "0.0000001"), ("output", "0.0000004"), ("input_cached_tokens", "0.00000002"),
              ("output_reasoning_tokens", "0.0000004"), ("input_cache_read", "0.00000002")]
    for i, (nom, prix) in enumerate(lignes):
        d.locator(f"[name='usageTypes.{i}.name']").fill(nom)
        d.locator(f"[name='pricingTiers.0.prices.u{i}']").fill(prix)
    s.pg.wait_for_timeout(500)
    s.ecran("03-prix", [(d.locator("[name='pricingTiers.0.prices.u0']"), "input"), (d.locator("[name='pricingTiers.0.prices.u1']"), "output"),
                        (d.locator("[name='pricingTiers.0.prices.u2']"), "input_cached_tokens"),
                        (d.locator("[name='pricingTiers.0.prices.u4']"), "input_cache_read"), (d.get_by_role("button", name="Submit"), "Submit")])
    d.get_by_role("button", name="Submit").click()
    s.pg.wait_for_timeout(2500)


def connexion_au_modele(s):
    """Chapitre 10 : donner un modèle à Langfuse (Playground, évaluations)."""
    s.page("/settings/llm-connections", s.bouton("Project Connection"))
    s.ecran("01-connexions", [(s.lien("LLM Connections").first, "LLM Connections"), (s.bouton("Project Connection"), "Project Connection")])
    s.bouton("Project Connection").click()
    d = s.dialogue()
    d.locator("[name=provider]").fill("modele-local")
    d.locator("[name=secretKey]").fill("sans-cle")
    d.get_by_text("Show advanced settings").click()
    s.pg.wait_for_timeout(500)
    s.ecran("02-nouvelle-connexion", [(d.get_by_role("combobox").first, "LLM adapter"), (d.locator("[name=provider]"), "Provider name"),
                                      (d.locator("[name=secretKey]"), "API Key"), (d.get_by_text("Hide advanced settings"), "advanced"),
                                      (d.get_by_role("combobox").nth(1), "API Base URL")])
    d.get_by_role("combobox").nth(1).click()
    s.pg.get_by_role("option", name="Custom URL").click()
    s.pg.wait_for_timeout(500)
    adresse = d.get_by_placeholder("https://proxy.example.com/v1")
    adresse.fill("http://banc-modele:8080/v1")
    d.get_by_role("switch").last.click()                 # pas de modèles par défaut d'OpenAI
    d.get_by_role("button", name="Add custom model name").click()
    s.pg.wait_for_timeout(500)
    modele = d.locator("[name^=customModels]").last
    modele.fill("qwen3.5-4b")
    adresse.evaluate("e => e.scrollIntoView({block: 'start'})")
    s.ecran("03-adresse-et-modele", [(adresse, "Custom URL"), (modele, "Custom models"), (d.get_by_role("switch").last, "Enable default models"),
                                     (d.get_by_role("button", name="Create connection"), "Create connection")])
    d.get_by_role("button", name="Create connection").click()
    s.pg.wait_for_timeout(8000)
    print(s.pg.get_by_role("dialog").count() and s.dialogue().inner_text()[-500:])
    s.ecran("04-connexion-creee", [(s.vu("modele-local").first, "modele-local")])


SCENARIOS = {"04-premiere-trace": premiere_trace, "05-brancher-un-agent": brancher, "06-lire-une-trace": lire,
             "07-retrouver-une-erreur": erreur, "08-suivre-une-conversation": conversation,
             "09-couts-et-tokens": modele_et_prix, "10-donner-un-modele": connexion_au_modele}

if __name__ == "__main__":
    with sync_playwright() as p:
        s = Langfuse(p)
        s.connexion()
        for nom in sys.argv[1:] or SCENARIOS:
            s.chapitre = nom
            try:
                SCENARIOS[nom](s)
            except Exception as e:  # le scénario suivant peut tourner ; l'erreur reste visible
                s.pg.screenshot(path=str(RACINE / f"donnees/echec-{nom}.png"))
                print("ÉCHEC", nom, str(e)[:900], flush=True)
        s.fermer()
