"""Scénarios du manuel : un par chapitre, chaque étape faite à la souris puis capturée et annotée.

Usage : uv run python banc-essai/langfuse/captures/manuel.py 04-premiere-trace 05-brancher-un-agent …
Les exemples de banc-essai/exemples/ doivent avoir tourné avant : les écrans montrent leurs traces.
"""
import sys

from commun_langfuse import COMPTE, RACINE, Langfuse, motif, noeud, ouvrir_trace, racines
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
    s.bouton("Save and promote to production").click()
    s.pg.wait_for_timeout(2500)
    s.ecran("07-version-3-en-production", [(s.vu("production").last, "production")])
    s.vu("Metrics").first.click()
    s.pg.wait_for_timeout(3000)
    s.ecran("08-mesures-par-version", [(s.vu("Metrics").first, "Metrics")])


def ecrire(s, zone, valeur):
    zone.click()
    s.pg.keyboard.press("Control+a")
    s.pg.keyboard.insert_text(valeur)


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
    jeu = s.pg.get_by_role("menuitem", name="Dataset", exact=True)
    jeu.hover()
    s.pg.wait_for_timeout(1000)
    livraisons = s.vu("livraisons").last
    s.ecran("05-ajouter-une-trace", [(s.bouton("Add to").first, "Add to"), (jeu, "Dataset"), (livraisons, "livraisons")])
    livraisons.click()
    s.pg.wait_for_timeout(2500)
    d = s.dialogue()
    ecrire(s, d.locator(".cm-content").nth(0), '{"question": "Où en est la commande C-102, et combien coûte sa livraison à Nantes ?"}')
    ecrire(s, d.locator(".cm-content").nth(1), '{"prix": 14.6}')
    s.ecran("06-corriger-la-question", [(d.get_by_text("Target datasets"), "Target datasets"), (d.locator(".cm-content").nth(0), "Input"),
                                        (d.locator(".cm-content").nth(1), "Expected output"), (d.get_by_role("button", name="Add to dataset"), "Add to dataset")])
    d.get_by_role("button", name="Add to dataset").click()
    s.pg.wait_for_timeout(2500)


def noter(s):
    ouvrir_trace(s, racines("agent-maison")[0].trace_id)
    s.bouton("Annotate").first.click()
    s.bouton("Add score").click()
    s.pg.wait_for_timeout(700)
    s.ecran("01-annoter", [(s.bouton("Annotate").first, "Annotate"), (s.bouton("Add score"), "Add score"), (s.vu("pass or fail"), "pass or fail"),
                           (s.vu("Add score config"), "Add score config")])
    s.vu("pass or fail").click()
    s.pg.wait_for_timeout(500)
    s.vu("Annotate").last.click()
    s.pg.wait_for_timeout(1000)
    echec = s.pg.get_by_role("radio", name="Fail").or_(s.bouton("Fail", False)).or_(s.vu("Fail")).first
    s.ecran("02-choisir-la-note", [(s.vu("pass or fail").first, "pass or fail"), (echec, "Fail")])
    echec.click()
    s.pg.wait_for_timeout(1500)


def commenter(s):
    ouvrir_trace(s, racines("agent-maison")[0].trace_id)
    s.bouton("Comment").first.click()
    s.pg.wait_for_timeout(1500)
    champ = s.pg.get_by_role("textbox").last
    champ.fill("Le modèle a inventé le poids : 2,5 kg au lieu de 2,4 kg.")
    s.ecran("03-commenter", [(s.vu(motif("^pass or fail")).first, "note"), (champ, "commentaire"), (s.bouton("Comment").last, "Comment")])
    s.bouton("Comment").last.click()
    s.pg.wait_for_timeout(1500)


JUGE = ("Note la politesse de la réponse faite à un client, de 0 (sèche) à 1 (très courtoise).\n\n"
        "Question : {{input}}\nRéponse : {{output}}")


def evaluateur(s):
    s.page("/evals/new", s.bouton("Create evaluator"))
    s.pg.wait_for_timeout(2500)
    s.bouton("Select a model", False).click()
    s.pg.wait_for_timeout(1200)
    s.vu("qwen3.5-4b").last.click()
    s.pg.keyboard.press("Escape")
    s.pg.wait_for_timeout(800)
    ecrire(s, s.pg.locator(".cm-content").first, JUGE)
    nom = s.pg.get_by_placeholder("Evaluator name")
    nom.fill("politesse-juge")
    s.pg.wait_for_timeout(1500)
    s.ecran("07-evaluateur", [(s.vu("LLM-as-a-judge").first, "Method"), (s.bouton("qwen3.5-4b", False).first, "Model"), (s.pg.locator(".cm-content").first, "Prompt"),
                              (s.vu("Return").first, "Return"), (nom, "Name"), (s.vu(motif("^Matching observations")).first, "Matching observations"), (s.bouton("Run test"), "Run test"),
                              (s.bouton("Create evaluator"), "Create evaluator")])
    s.bouton("Run test").click()
    s.pg.wait_for_timeout(15000)
    s.ecran("08-essai-de-l-evaluateur", [(s.vu("Test").last, "Test")])
    s.bouton("Create evaluator").click()
    s.pg.wait_for_timeout(4000)
    s.ecran("09-mettre-en-service", [(s.vu("Reuse the configured filters"), "Reuse the configured filters"),
                                     (s.vu("Run evaluator on past observations matching these filters"), "past observations"),
                                     (s.vu("Sampling"), "Sampling"), (s.bouton("Execute"), "Execute")])
    s.bouton("Execute").click()
    s.pg.wait_for_timeout(4000)
    s.page("/evals")
    s.pg.wait_for_timeout(3000)
    s.pg.screenshot(path=str(RACINE / "donnees/juge.png"))


def file_humaine(s):
    s.page("/annotation-queues", s.bouton("New queue").first)
    s.bouton("New queue").first.click()
    d = s.dialogue()
    d.locator("input").first.fill("reponses-a-relire")
    d.get_by_role("button", name="Add score").click()
    s.pg.wait_for_timeout(600)
    s.vu("pass or fail").last.click()
    s.pg.wait_for_timeout(400)
    d.get_by_text("New annotation queue").click()
    s.pg.wait_for_timeout(600)
    s.ecran("10-nouvelle-file", [(d.locator("input").first, "Name"), (d.get_by_text("Score configs"), "Score configs"),
                                 (d.get_by_role("button", name="Create queue"), "Create queue")])
    d.get_by_role("button", name="Create queue").click()
    s.pg.wait_for_timeout(2500)
    s.pg.screenshot(path=str(RACINE / "donnees/file.png"))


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
    s.pg.wait_for_timeout(8000)
    print(s.pg.url)
    s.ecran("02-tableau-agents", [(s.vu(motif("^Env$")).first, "Env"), (s.bouton("Filters"), "Filters"), (s.bouton("Past 1 day", False).first, "période")])
    s.page("/dashboards", s.bouton("New dashboard"))
    s.bouton("New dashboard").click()
    s.dialogue().get_by_text("Blank dashboard").click()
    s.bouton("Add your first widget").click()
    s.pg.wait_for_timeout(1500)
    d = s.dialogue()
    s.ecran("03-choisir-un-graphique", [(s.vu("Bar chart").last, "Bar chart"), (d.get_by_text("Start from a template"), "Start from a template")])
    d.get_by_text("Bar chart").click()
    s.pg.wait_for_timeout(3000)
    d = s.dialogue()
    d.get_by_placeholder("Widget name").fill("Réponses par nom d'observation")
    d.get_by_role("combobox").filter(has_text="None").click()
    s.pg.wait_for_timeout(700)
    s.pg.get_by_role("option", name="Observation Name").or_(s.pg.get_by_role("option", name="Name", exact=True)).first.click()
    s.pg.wait_for_timeout(2500)
    s.ecran("04-regler-le-graphique", [(d.get_by_placeholder("Widget name"), "Widget name"), (d.get_by_text("From", exact=True), "From"),
                                       (d.get_by_text("Aggregate", exact=True), "Aggregate"), (d.get_by_text("Group by", exact=True), "Group by"),
                                       (d.get_by_role("heading", name="Preview"), "Preview"), (d.get_by_role("button", name="Add widget"), "Add widget")])
    d.get_by_role("button", name="Add widget").click()
    s.pg.wait_for_timeout(3500)
    s.ecran("05-tableau-rempli", [(s.bouton("Add widget"), "Add widget"), (s.vu("Réponses par nom d'observation").first, "graphique")])


def alertes(s):
    s.page("/alerts/new", s.bouton("Create Alert"))
    s.pg.wait_for_timeout(1500)
    s.pg.locator("main button").filter(has_text=motif("^Column$")).first.click()
    s.vu("Status").last.scroll_into_view_if_needed()
    s.vu("Status").last.click()
    s.pg.wait_for_timeout(800)
    s.pg.locator("main button, main [role=combobox]").filter(has_text=motif("^Value$")).first.click()
    s.pg.wait_for_timeout(800)
    s.vu("ERROR").last.click()
    s.pg.keyboard.press("Escape")
    seuil = s.pg.get_by_placeholder("0", exact=True)
    seuil.fill("0")
    titre = s.pg.get_by_placeholder("Count of Observations", exact=False)
    titre.fill("Une erreur est arrivée")
    s.pg.wait_for_timeout(1500)
    s.ecran("06-nouvelle-alerte", [(s.vu("Observations").last, "Metric"), (s.vu("Status").first, "Status"), (seuil, "Threshold"),
                                   (s.vu("5 minutes").first, "Over the past"), (titre, "Title"), (s.vu("Live Preview"), "Live Preview"),
                                   (s.bouton("Create Alert"), "Create Alert")])
    s.bouton("Automation").scroll_into_view_if_needed()
    s.bouton("Automation").click()
    s.pg.wait_for_timeout(800)
    s.ecran("07-prevenir-quelqu-un", [(s.vu("Webhook").last, "Webhook"), (s.vu("Slack").last, "Slack"), (s.vu("PagerDuty").last, "PagerDuty")])


def juge_resultat(s):
    s.page("/evals", s.vu("politesse-juge").first)
    s.pg.wait_for_timeout(1500)
    s.ecran("13-evaluateurs", [(s.vu("politesse-juge").first, "politesse-juge"), (s.vu(motif("^healthy$")).first, "Status"), (s.vu("Rules").first, "Rules")])
    s.vu("Rules").first.click()
    s.pg.wait_for_timeout(1500)
    s.ecran("14-regle", [(s.pg.get_by_role("switch").first, "Enabled"), (s.vu(motif("^isRootObservation")).last, "Filters")])
    s.page("/scores", s.pg.get_by_role("columnheader", name="Value"))
    s.ecran("15-note-du-juge", [(s.vu("politesse-juge").first, "politesse-juge"), (s.pg.get_by_role("columnheader", name="Comment"), "Comment")])


def invitation(s):
    s.page("/settings/members", s.vu("Membership Invites"))
    s.ecran("02b-invitation-en-attente", [(s.vu("Membership Invites"), "Membership Invites"), (s.vu("noe@atelier-velo.example"), "adresse"), (s.vu("MEMBER").last, "rôle")])


def changer_un_role(s):
    s.aller((RACINE / "donnees/langfuse/organisation.txt").read_text().strip() + "/settings/members")
    ligne = s.pg.locator("tr").filter(has_text="noe@")
    ligne.wait_for()
    role = ligne.locator("[role=combobox]").first
    role.click()
    s.pg.wait_for_timeout(700)
    print([x.inner_text() for x in s.pg.get_by_role("option").all()])
    s.ecran("07-changer-un-role", [(role, "Organization Role"), (s.pg.get_by_role("option").filter(has_text="Viewer").first, "Viewer")])


def supprimer_des_traces(s):
    """Sélectionne les traces d'expérience et montre la confirmation, sans confirmer."""
    s.page("/traces")
    s.pg.wait_for_timeout(2000)
    champ = s.pg.get_by_role("combobox").or_(s.pg.locator("[contenteditable=true]")).first
    champ.click()
    s.pg.keyboard.type(" name:experiment-item-run env:sdk-experiment")
    s.pg.keyboard.press("Enter")
    s.pg.keyboard.press("Escape")
    s.pg.wait_for_timeout(3000)
    s.pg.mouse.click(465, 307)
    s.pg.wait_for_timeout(1200)
    s.ecran("05-supprimer-des-traces", [(champ, "recherche"), (s.vu(motif(r"^\d+ selected$")), "sélection"), (s.bouton("Delete Traces"), "Delete Traces")])
    s.bouton("Delete Traces").click()
    s.pg.wait_for_timeout(1000)
    s.ecran("06-confirmer-la-suppression", [(s.dialogue().get_by_role("button", name=motif("confirm")).last, "Confirm")])


def exporter(s):
    s.page("/traces", s.bouton("Export"))
    s.pg.wait_for_timeout(1500)
    s.bouton("Export").click()
    s.pg.wait_for_timeout(800)
    csv = s.pg.get_by_role("menuitem", name=motif("CSV")).first
    print([x.inner_text() for x in s.pg.get_by_role("menuitem").all()])
    s.ecran("01-exporter", [(s.bouton("Export"), "Export"), (csv, "CSV")])
    csv.click()
    s.pg.wait_for_timeout(15000)
    s.page("/settings/exports")
    s.pg.wait_for_timeout(2500)
    s.ecran("02-exports", [(s.lien("Exports").first, "Exports"), (s.pg.get_by_role("columnheader", name="Status"), "Status")])
    s.page("/settings")
    s.pg.wait_for_timeout(2000)
    supprimer = s.bouton("Delete Project", False)
    s.ecran("03-supprimer-un-projet", [(s.bouton("Transfer Project"), "Transfer Project"), (supprimer, "Delete Project")])


def pannes(s):
    """Écrans d'erreur provoqués exprès ; le serveur de modèle doit être arrêté."""
    s.page("/playground", s.bouton("Submit"))
    s.pg.wait_for_timeout(2000)
    zones = s.pg.locator(".cm-content")
    ecrire(s, zones.nth(0), "Réponds en une phrase.")
    ecrire(s, zones.nth(1), "Bonjour")
    s.bouton("Submit").click()
    s.pg.wait_for_timeout(20000)
    s.ecran("02-modele-injoignable", [(s.vu(motif("^The model returned no output")).first, "message"), (s.bouton("Retry"), "Retry")])


def porte_d_entree(s):
    """Sans connexion : mauvais mot de passe, puis inscription de la personne invitée."""
    s2 = Langfuse(s.p, "18-en-cas-de-probleme", connecte=False)
    s2.aller("/auth/sign-in")
    s2.pg.get_by_label("Email").fill(COMPTE["COMPTE_COURRIEL"])
    s2.pg.locator("input[type=password]").fill("mauvais-mot-de-passe")
    s2.bouton("Sign in").click()
    s2.pg.wait_for_timeout(3000)
    s2.ecran("01-mauvais-mot-de-passe", [(s2.vu(motif("invalid")).first, "message"), (s2.bouton("Sign in"), "Sign in")])
    s2.chapitre = "15-comptes-et-cles"
    s2.aller("/auth/sign-up")
    s2.pg.wait_for_timeout(1500)
    for libelle, valeur in (("Name", "Noé Petit"), ("Email", "noe@atelier-velo.example")):
        s2.pg.get_by_label(libelle).fill(valeur)
    s2.pg.locator("input[type=password]").fill(COMPTE["COMPTE_MOT_DE_PASSE"])
    s2.pg.screenshot(path=str(RACINE / "donnees/inscription.png"))
    s2.bouton("Sign up").click()
    s2.pg.wait_for_timeout(6000)
    s2.pg.screenshot(path=str(RACINE / "donnees/invite.png"))
    print(s2.pg.url)


def file_suite(s):
    ouvrir_trace(s, racines("agent-maison")[1].trace_id)
    s.bouton("Add to").first.click()
    menu = s.pg.get_by_role("menuitem", name="Annotation queue", exact=True)
    menu.hover()
    s.pg.wait_for_timeout(1000)
    file = s.vu("reponses-a-relire").last
    s.ecran("11-mettre-dans-la-file", [(s.bouton("Add to").first, "Add to"), (menu, "Annotation queue"), (file, "reponses-a-relire")])
    file.click()
    s.pg.wait_for_timeout(1500)
    s.pg.keyboard.press("Escape")
    s.page("/annotation-queues", s.lien("reponses-a-relire"))
    s.lien("reponses-a-relire").click()
    s.pg.wait_for_timeout(2500)
    s.pg.screenshot(path=str(RACINE / "donnees/file1.png"))
    s.bouton("Process queue", False).or_(s.lien("Process queue")).first.click()
    s.pg.wait_for_timeout(3500)
    s.ecran("12-relire", [(s.vu("Pass").first, "Pass"), (s.bouton("Mark Completed", False), "Mark Completed")])
    s.vu("Pass").first.click()
    s.pg.wait_for_timeout(1200)
    s.bouton("Mark Completed", False).click()
    s.pg.wait_for_timeout(2500)
    s.pg.screenshot(path=str(RACINE / "donnees/file2.png"))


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
             "12-noter-et-evaluer/evaluateur": evaluateur, "12-noter-et-evaluer/file": file_humaine,
             "12-noter-et-evaluer/juge": juge_resultat, "15-comptes-et-cles/invitation": invitation,
             "15-comptes-et-cles/role": changer_un_role, "15-comptes-et-cles/traces": supprimer_des_traces, "16-sauvegarder": exporter, "18-en-cas-de-probleme": pannes, "18-en-cas-de-probleme/porte": porte_d_entree,
             "12-noter-et-evaluer/commenter": commenter, "12-noter-et-evaluer/relire": file_suite,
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
