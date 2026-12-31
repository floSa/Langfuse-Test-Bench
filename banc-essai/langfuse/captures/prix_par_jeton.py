"""Déclare à l'écran le modèle « demo-prix-par-jeton » et ses prix fictifs, comme au chapitre 09.

La clé de projet « Developer » n'a pas le droit de le faire par programme.
Usage : uv run python banc-essai/langfuse/captures/prix_par_jeton.py
"""
from commun_langfuse import Langfuse
from playwright.sync_api import sync_playwright

NOM = "demo-prix-par-jeton"
with sync_playwright() as p:
    s = Langfuse(p)
    s.connexion()
    s.page("/settings/models")
    ajouter = s.bouton("Add Model Definition").or_(s.lien("Add Model Definition")).first
    ajouter.click()
    d = s.dialogue()
    d.locator("[name=modelName]").fill(NOM)
    d.locator("[name=matchPattern]").fill(f"(?i)^({NOM})$")
    d.get_by_role("button", name="OpenAI").click()
    for i, (nom, prix) in enumerate([("input", "0.0000001"), ("output", "0.0000004")]):
        d.locator(f"[name='usageTypes.{i}.name']").fill(nom)
        d.locator(f"[name='pricingTiers.0.prices.u{i}']").fill(prix)
    d.get_by_role("button", name="Submit").click()
    s.pg.wait_for_timeout(2500)
    print(NOM, "déclaré :", s.vu(NOM).count() > 0)
    s.fermer()
