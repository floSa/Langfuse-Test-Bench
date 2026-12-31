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
    s.ecran("04-une-utilisatrice", [(s.vu(motif("Total Tokens:")).first, "Total Tokens"), (s.vu("Sessions").first, "Sessions")])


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


def couts(s):
    """Chapitre 09, seconde partie : lire les coûts (après de nouvelles exécutions des agents)."""
    ouvrir_trace(s, racines("agent-maison")[-1].trace_id)
    noeud(s, "OpenAI-generation").click()
    s.pg.wait_for_timeout(1200)
    cout = s.vu(motif(r"^\$0\.00$")).last
    cout.hover()
    s.pg.wait_for_timeout(1200)
    s.ecran("04-detail-du-cout", [(noeud(s, "OpenAI-generation"), ""), (cout, "coût"), (s.vu("Input cost"), "Input cost"),
                                  (s.vu("Output cost"), "Output cost")])
    s.page("", s.vu("Model Usage"))
    s.pg.wait_for_timeout(2500)
    s.ecran("05-accueil", [(s.lien("Home").first, "Home"), (s.bouton(motif("Past 1 day"), False), "période"), (s.vu("Traces").first, "Traces"),
                           (s.vu("Model costs"), "Model costs"), (s.vu("Model Usage"), "Model Usage"),
                           (onglet(s, "Usage by type"), "Usage by type")])


def playground(s):
    """Chapitre 10, seconde partie."""
    s.page("/playground", s.bouton("Submit"))
    champs = s.pg.locator("main").locator("textarea, [contenteditable=true]")
    champs.nth(0).click()
    s.pg.keyboard.type("Tu es l'assistant de l'Atelier Vélo. Réponds en une phrase.")
    champs.nth(1).click()
    s.pg.keyboard.type("Quelle pression pour un pneu de 32 mm, pour un cycliste de {{poids}} kg ?")
    s.pg.wait_for_timeout(500)
    s.ecran("05-playground", [(s.vu(motif("modele-local")).first, "modèle"), (champs.nth(0), "System"), (champs.nth(1), "User"),
                              (s.bouton("Variables", False), "Variables"), (s.bouton("Submit"), "Submit")])
    s.bouton("Variables", False).click()
    s.pg.wait_for_timeout(700)
    v = s.pg.locator("[data-radix-popper-content-wrapper]").locator("textarea, input, [contenteditable=true]").last
    v.click()
    s.pg.keyboard.type("80")
    s.ecran("06-variable", [(v, "poids")])
    s.pg.keyboard.press("Escape")
    s.bouton("Submit").click()
    s.pg.wait_for_timeout(9000)
    s.ecran("07-reponse", [(s.vu("Output").last, "Output"), (s.bouton("Save as prompt"), "Save as prompt"), (s.bouton("New split window"), "New split window")])


def ecrire_consigne(s, texte):
    s.pg.locator(".cm-content").first.click()
    s.pg.keyboard.press("Control+a")
    s.pg.keyboard.insert_text(texte)


V1 = ("Tu es l'assistant de l'Atelier Vélo. Utilise les outils pour trouver les faits, n'invente rien. "
      "Réponds en français, en deux phrases au plus.")
V2 = V1 + ("\nAppelle un seul outil à la fois : lis d'abord la commande, puis calcule la livraison avec le poids lu dans cette commande.")


def consignes(s):
    s.page("/prompts")
    creer = s.bouton("Create Prompt").or_(s.lien("Create Prompt")).or_(s.lien("New prompt")).or_(s.bouton("New prompt")).first
    s.ecran("01-consignes", [(s.lien("Prompts").first, "Prompts"), (creer, "Create Prompt")])
    creer.click()
    nom = s.pg.get_by_placeholder("Name your prompt")
    nom.fill("consigne-atelier")
    ecrire_consigne(s, V1)
    s.ecran("02-nouvelle-consigne", [(nom, "Name"), (s.pg.locator(".cm-content").first, "Prompt"),
                                     (s.pg.get_by_role("checkbox").first, "production"), ])
    s.pg.get_by_placeholder("Add commit message...").fill("Première version")
    s.bouton("Create prompt").click()
    s.pg.wait_for_timeout(4000)
    s.ecran("03-version-1", [])


def consignes_v2(s):
    s.page("/prompts", s.lien("consigne-atelier"))
    s.lien("consigne-atelier").click()
    s.bouton("New version").or_(s.lien("New version")).first.wait_for()
    s.pg.wait_for_timeout(1500)
    s.ecran("03-version-1", [(s.bouton("New version").or_(s.lien("New version")).first, "New version"), (s.vu("production").last, "production"),
                             (onglet(s, "Linked Generations").or_(s.vu("Linked Generations")).first, "Linked Generations"),
                             (s.vu("Use Prompt").first, "Use Prompt")])
    s.bouton("New version").or_(s.lien("New version")).first.click()
    s.pg.locator(".cm-content").first.wait_for()
    s.pg.wait_for_timeout(1000)
    ecrire_consigne(s, V2)
    production = s.pg.get_by_role("checkbox").first
    if production.is_checked():
        production.click()
    message = s.pg.get_by_placeholder("Add commit message...")
    message.fill("Un seul outil à la fois")
    s.ecran("04-nouvelle-version", [(s.pg.locator(".cm-content").first, "Prompt"), (production, "production"), (message, "Commit message")])
    s.bouton("Review changes").click()
    s.bouton("Save new version").wait_for()
    s.pg.wait_for_timeout(800)
    s.ecran("05-relire-les-changements", [(s.vu(motif("^Previous content")), "Previous content"), (s.vu(motif("^New content")), "New content"),
                                          (s.bouton("Save new version"), "Save new version")])
    s.bouton("Save new version").click()
    s.pg.wait_for_timeout(4000)


def experiences(s):
    s.page("/datasets", s.lien("livraisons"))
    s.ecran("01-jeux", [(s.lien("Datasets").first, "Datasets"), (s.lien("livraisons"), "livraisons"), (s.bouton("New dataset"), "New dataset")])
    s.lien("livraisons").click()
    s.pg.get_by_role("columnheader", name="Expected Output").wait_for()
    s.pg.wait_for_timeout(1500)
    s.ecran("02-questions", [(s.pg.get_by_role("columnheader", name="Input"), "Input"), (s.pg.get_by_role("columnheader", name="Expected Output"), "Expected Output"),
                             (s.bouton("New item"), "New item"), (s.bouton("Upload CSV"), "Upload CSV"), (s.vu("Experiments").first, "Experiments")])


V3 = ("Tu es l'assistant de l'Atelier Vélo. Réponds en français, en deux phrases au plus.\n"
      "Pour un prix de livraison, il faut deux appels d'outils, l'un après l'autre : lire_commande pour connaître le poids, "
      "puis calculer_livraison avec ce poids. Ne réponds qu'après avoir reçu le résultat de calculer_livraison.")


def consignes_v3(s):
    """Troisième version (mêmes écrans que la deuxième, sans capture), puis mise en production."""
    s.page("/prompts", s.lien("consigne-atelier"))
    s.lien("consigne-atelier").click()
    s.bouton("New version").or_(s.lien("New version")).first.click()
    s.pg.locator(".cm-content").first.wait_for()
    s.pg.wait_for_timeout(1000)
    ecrire_consigne(s, V3)
    production = s.pg.get_by_role("checkbox").first
    if production.is_checked():
        production.click()
    s.pg.get_by_placeholder("Add commit message...").fill("Deux appels, l'un après l'autre")
    s.bouton("Save new prompt version").click()
    s.pg.wait_for_timeout(4000)


def mise_en_production(s):
    s.page("/prompts", s.lien("consigne-atelier"))
    s.lien("consigne-atelier").click()
    s.vu("# 3").first.wait_for()
    s.pg.wait_for_timeout(1500)
    s.bouton("Add label").click()
    s.pg.wait_for_timeout(800)
    production = s.pg.get_by_role("option", name="production", exact=True).or_(s.vu("production")).last
    s.ecran("06-etiquette-production", [(s.vu("# 3").first, "version 3"), (s.bouton("Add label"), "Add label"), (production, "production"),
                                        (s.bouton("Save"), "Save")])
    production.click()
    s.pg.wait_for_timeout(500)
    s.bouton("Save").click()
    s.pg.wait_for_timeout(2500)
    s.ecran("07-version-3-en-production", [(s.vu("production").last, "production")])
    s.vu("Metrics").first.click()
    s.pg.wait_for_timeout(3000)
    s.ecran("08-mesures-par-version", [(s.vu("Metrics").first, "Metrics")])


def comparer(s):
    s.page("/experiments", s.bouton("Run experiment"))
    s.pg.wait_for_timeout(1500)
    for i in (1, 2, 3):
        s.pg.get_by_role("row").nth(i).get_by_role("checkbox").click()
    s.ecran("03-experiences", [(s.lien("Experiments").first, "Experiments"), (s.vu("taux-de-prix-justes").first, "courbe"),
                               (s.pg.get_by_role("columnheader", name="Item Count"), "Item Count"), (s.vu(motif("^consigne v3 à")).last, "consigne v3"),
                               (s.bouton("Compare"), "Compare")])
    s.bouton("Compare").click()
    s.pg.wait_for_timeout(4000)
    s.ecran("04-comparer", [(s.vu("Baseline").first, "Baseline"), (s.vu("Compare").first, "Compare"), (s.vu(motif("SUMMARY")).first, "SUMMARY"),
                            (s.vu("false").first, "note")])
    ouvrir_trace(s, racines("agent-maison")[0].trace_id)
    s.bouton("Add to").first.click()
    s.pg.get_by_role("menuitem", name="Dataset").hover()
    s.pg.get_by_role("menuitem", name="Dataset").press("ArrowRight")
    s.pg.wait_for_timeout(1000)
    s.ecran("05-ajouter-une-trace", [(s.bouton("Add to").first, "Add to"), (s.pg.get_by_role("menuitem", name="Dataset"), "Dataset")])


def noter(s):
    ouvrir_trace(s, racines("agent-maison")[0].trace_id)
    s.bouton("Annotate").first.click()
    s.bouton("Add score").click()
    s.pg.wait_for_timeout(700)
    s.ecran("01-annoter", [(s.bouton("Annotate").first, "Annotate"), (s.bouton("Add score"), "Add score"), (s.vu("pass or fail"), "pass or fail"),
                           (s.vu("Add score config"), "Add score config")])
    s.vu("pass or fail").click()
    s.pg.keyboard.press("Escape")
    s.pg.wait_for_timeout(1000)
    s.pg.screenshot(path=str(RACINE / "donnees/annoter.png"))
    print([(b.inner_text(), b.get_attribute("role")) for b in s.pg.locator("main button").all() if b.is_visible()][-14:])


def notes(s):
    s.page("/settings/scores", s.bouton("Add new score config"))
    s.ecran("04-types-de-notes", [(s.lien("Scores Configs").first, "Scores Configs"), (s.bouton("Add new score config"), "Add new score config")])
    s.bouton("Add new score config").click()
    d = s.dialogue()
    nom = d.locator("input").first
    nom.fill("politesse")
    d.locator("input").nth(1).fill("1")
    d.locator("input").nth(2).fill("5")
    d.locator("textarea").first.fill("De 1 (sec) à 5 (très courtois)")
    s.ecran("05-nouveau-type-de-note", [(nom, "Name"), (d.get_by_role("combobox").first, "Data type"), (d.locator("input").nth(1), "Minimum"),
                                        (d.locator("input").nth(2), "Maximum"), (d.locator("textarea").first, "Description"),
                                        (d.get_by_role("button", name="Submit"), "Submit")])
    d.get_by_role("button", name="Submit").click()
    s.pg.wait_for_timeout(2000)
    s.page("/scores", s.pg.get_by_role("columnheader", name="Value"))
    s.ecran("06-toutes-les-notes", [(s.lien("Scores").first, "Scores"), (s.pg.get_by_role("columnheader", name="Name"), "Name"),
                                    (s.pg.get_by_role("columnheader", name="Value"), "Value"), (s.pg.get_by_role("columnheader", name="Trace"), "Trace"),
                                    (s.vu("Analytics").first, "Analytics")])


def tableaux(s):
    s.page("/dashboards", s.bouton("New dashboard"))
    s.bouton("New dashboard").click()
    s.pg.wait_for_timeout(1500)
    d = s.dialogue()
    s.ecran("01-nouveau-tableau", [(d.get_by_text("Agent Dashboard"), "Agent Dashboard"), (d.get_by_text("Cost Dashboard"), "Cost Dashboard"),
                                   (d.get_by_text("Blank dashboard"), "Blank dashboard")])
    d.get_by_text("Agent Dashboard").click()
    s.pg.wait_for_timeout(7000)
    print(s.pg.url)
    s.ecran("02-tableau-agents", [])
    s.page("/widgets/new")
    s.pg.wait_for_timeout(3000)
    s.pg.screenshot(path=str(RACINE / "donnees/widget.png"))


def alertes(s):
    s.page("/alerts/new", s.bouton("Create Alert"))
    s.pg.screenshot(path=str(RACINE / "donnees/alerte.png"))


def comptes(s):
    s.page("/settings/members", s.bouton("Add new member"))
    s.ecran("01-membres", [(s.lien("Members").first, "Members"), (s.bouton("Add new member"), "Add new member"),
                           (s.pg.get_by_role("columnheader", name=motif("Organization Role")), "Organization Role"),
                           (s.pg.get_by_role("columnheader", name=motif("Project Role")), "Project Role")])
    s.bouton("Add new member").click()
    d = s.dialogue()
    d.get_by_role("combobox").first.wait_for()
    courriel = d.locator("input[type=email], textarea, input").last
    courriel.fill("noe@atelier-velo.example")
    s.pg.wait_for_timeout(500)
    s.ecran("02-inviter", [(d.get_by_role("combobox").first, "Invite as"), (courriel, "Email addresses"), (d.get_by_role("button", name=motif("Send")), "Send invites")])
    d.get_by_role("button", name=motif("Send")).click()
    s.pg.wait_for_timeout(3000)
    s.pg.screenshot(path=str(RACINE / "donnees/invite.png"))


def cles(s):
    s.page("/settings/api-keys", s.bouton("Create new API keys"))
    ligne = s.pg.get_by_role("row").filter(has_text="onboarding-setup-key")
    menu = ligne.get_by_role("button", name="Open actions menu")
    menu.click()
    s.ecran("03-revoquer-une-cle", [(menu, "actions"), (s.pg.get_by_role("menuitem", name="Delete API key"), "Delete API key")])
    s.pg.get_by_role("menuitem", name="Delete API key").click()
    s.pg.wait_for_timeout(700)
    s.ecran("04-confirmer", [(s.bouton("Permanently delete"), "Permanently delete")])
    s.bouton("Permanently delete").click()
    s.pg.wait_for_timeout(2000)


SCENARIOS = {"04-premiere-trace": premiere_trace, "05-brancher-un-agent": brancher, "06-lire-une-trace": lire,
             "07-retrouver-une-erreur": erreur, "08-suivre-une-conversation": conversation,
             "09-couts-et-tokens": modele_et_prix, "10-donner-un-modele": connexion_au_modele,
             "09-couts-et-tokens/suite": couts, "10-donner-un-modele/suite": playground, "11-versions-de-consignes": consignes,
             "11-versions-de-consignes/v2": consignes_v2, "11-versions-de-consignes/v3": consignes_v3,
             "11-versions-de-consignes/production": mise_en_production, "13-jeux-de-donnees": experiences,
             "13-jeux-de-donnees/comparer": comparer, "12-noter-et-evaluer": noter, "12-noter-et-evaluer/types": notes,
             "14-tableaux-de-bord": tableaux, "14-tableaux-de-bord/alertes": alertes, "15-comptes-et-cles": comptes,
             "15-comptes-et-cles/cles": cles}

if __name__ == "__main__":
    with sync_playwright() as p:
        s = Langfuse(p)
        s.connexion()
        for nom in sys.argv[1:] or SCENARIOS:
            s.chapitre = nom.split("/")[0]
            try:
                SCENARIOS[nom](s)
            except Exception as e:  # le scénario suivant peut tourner ; l'erreur reste visible
                s.pg.screenshot(path=str(RACINE / f"donnees/echec-{s.chapitre}.png"))
                print("ÉCHEC", nom, str(e)[:900], flush=True)
        s.fermer()
