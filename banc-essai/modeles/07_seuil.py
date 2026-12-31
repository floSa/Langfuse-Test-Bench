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
lignes = [r for r in lire(REPONSES / f"par-le-web/{modele}.jsonl") if r["passage"] == 2]
_, resultat = cas_commun.importer(lf, "contrôle", modele, 2, lignes)
lf.flush()
justes = next(e.value for e in resultat.run_evaluations if e.name == "justes")
if justes < SEUIL:
    raise RegressionError(result=resultat, metric="justes", value=justes, threshold=SEUIL)
print(f"{modele} : {justes} justes, seuil {SEUIL} atteint")
