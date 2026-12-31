"""Déclare un serveur de modèles dans Langfuse, à l'écran, comme au chapitre 10.

La clé de projet « Developer » ne peut pas le faire par programme (droit « llmApiKeys:create » absent).
La clé du modèle est lue dans l'environnement (LLM_SERVICE_KEY), jamais affichée ni capturée.
Usage : uv run --env-file donnees/langfuse/llm-service.env python banc-essai/langfuse/captures/connexion_llm_service.py llm-service | faux-modele
"""
import os
import sys

from commun_langfuse import Langfuse
from playwright.sync_api import sync_playwright

NOM = sys.argv[1]
ADRESSE, CLE = {"llm-service": ("http://llm-central:8080/v1", os.environ.get("LLM_SERVICE_KEY")),
                "faux-modele": ("http://banc-modele:8080/v1", "sans-cle")}[NOM]

with sync_playwright() as p:
    s = Langfuse(p)
    s.connexion()
    s.page("/settings/llm-connections", s.bouton("Project Connection"))
    if s.vu(NOM).count():
        print(NOM, ": connexion déjà là")
        s.fermer()
        sys.exit()
    s.bouton("Project Connection").click()
    d = s.dialogue()
    d.locator("[name=provider]").fill(NOM)
    d.locator("[name=secretKey]").fill(CLE)
    d.get_by_text("Show advanced settings").click()
    d.get_by_role("combobox").nth(1).click()
    s.pg.get_by_role("option", name="Custom URL").click()
    d.get_by_placeholder("https://proxy.example.com/v1").fill(ADRESSE)
    d.get_by_role("switch").last.click()  # pas de modèles par défaut d'OpenAI
    d.get_by_role("button", name="Add custom model name").click()
    d.locator("[name^=customModels]").last.fill("gemma-4-26b-lite")
    d.get_by_role("button", name="Create connection").click()  # Langfuse interroge aussitôt le modèle pour vérifier
    s.vu(NOM).first.wait_for(timeout=120000)
    print(NOM, ": connexion créée")
    s.fermer()
