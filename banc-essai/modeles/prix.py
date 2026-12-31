"""Le prix d'un modèle local : ce qu'il faut calculer soi-même, puis donner à Langfuse.

Usage : prix.py        montre les trois cas : sans prix, prix par jeton, coût envoyé avec la réponse
"""
import json

from commun import RESULTATS, attendre, client, depuis, pages

# EDF, Tarif Bleu, option Base, 9 kVA, TTC, au 1er août 2026 :
# https://particulier.edf.fr/fr/accueil/guide-energie/electricite/prix-kwh-electricite.html
EUROS_PAR_KWH = 0.1985
# Banque centrale européenne, 24 décembre 2026, lu par https://api.frankfurter.dev : Langfuse affiche des dollars
DOLLARS_PAR_EURO = 1.0695


def watts(modele):
    """Puissance moyenne de la carte pendant les réponses, relevée par 03_comparer_en_direct.py, consigne v3."""
    return json.loads((RESULTATS / "comparaison-en-direct.json").read_text())[f"{modele} v3"]["watts_moyens"]


def dollars(modele, secondes):
    return watts(modele) * secondes / 3_600_000 * EUROS_PAR_KWH * DOLLARS_PAR_EURO


def main():
    lf = client()
    jetons, secondes = {"input": 29003, "output": 813}, 12.6  # une question moyenne de « chat », par l'adresse web
    # « demo-prix-par-jeton » a ses prix déclarés à l'écran (chapitre 09, ou captures/prix_par_jeton.py)
    cas = {"demo-sans-prix": None, "demo-prix-par-jeton": None, "demo-cout-envoye": {"total": dollars("chat", secondes)}}
    traces = {}
    for nom, cout in cas.items():
        o = lf.start_observation(name="prix", as_type="generation", model=nom, input="question", output="réponse",
                                 usage_details=jetons, cost_details=cout)
        o.end()
        traces[o.trace_id] = nom
    lf.flush()
    lues = attendre(lambda: (r := [o for o in pages(lf.api.observations.get_many, from_start_time=depuis(1), limit=100, name="prix",
                                                     fields="core,basic,model,usage") if o.trace_id in traces]) and len(r) == 3 and r)
    for o in sorted(lues, key=lambda o: traces[o.trace_id]):
        print(f"{traces[o.trace_id]:<22} jetons {o.usage_details}  coût {o.total_cost}  détail {o.cost_details}")
    print(f"à la main : prix par jeton {29003 * 1e-7 + 813 * 4e-7:.7f} ; électricité {dollars('chat', secondes):.7f}")
    for o in pages(lf.api.observations.get_many, from_start_time=depuis(24 * 30), limit=100, name="premier-mot", fields="core,basic,metrics,usage"):
        print(f"premier-mot            délai {o.time_to_first_token} s  jetons {o.usage_details}")  # appels faits par 03_comparer_en_direct.py


if __name__ == "__main__":
    main()
