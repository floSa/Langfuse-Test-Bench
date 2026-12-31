"""Un contrôle automatique : échouer si un modèle passe sous le seuil, comme dans une intégration continue.

Rejoue des réponses enregistrées, donc sans modèle. Code de sortie : 0 si le seuil est atteint, 1 sinon.
Usage : 07_seuil.py chat | gemma-4-26b-lite | gemma-4-e4b
"""
import importlib
import sys

from commun import REPONSES, SEUIL, client, lire
from langfuse import RegressionError

cas_commun = importlib.import_module("01_importer_cas_commun")
modele, lf = sys.argv[1], client()
lignes, essais = lire(REPONSES / f"par-le-web/{modele}.jsonl"), []
for passage in (1, 2):
    _, resultat = cas_commun.importer(lf, "contrôle", modele, passage, [r for r in lignes if r["passage"] == passage])
    essais.append((next(e.value for e in resultat.run_evaluations if e.name == "justes"), resultat))
lf.flush()
justes, resultat = min(essais, key=lambda e: e[0])  # le moins bon des deux passages, comme dans la règle de choix
if justes < SEUIL:
    raise RegressionError(result=resultat, metric="justes", value=justes, threshold=SEUIL)
print(f"{modele} : {justes} justes, seuil {SEUIL} atteint")
