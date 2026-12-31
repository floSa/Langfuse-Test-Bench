"""Le cas commun : des réponses déjà enregistrées deviennent des expériences notées par le correcteur du socle.

Aucun modèle n'est appelé. Une expérience par modèle et par passage, sur le même jeu de 60 questions.
Usage : 01_importer_cas_commun.py enregistrees | par-le-web | gratuits
"""
import json
import statistics
import sys
import time
from collections import defaultdict

from commun import QUESTIONS, REPONSES, RESULTATS, SEUIL, attendre, client, corriger_ligne, depuis, jeu, lire, pages
from langfuse import Evaluation

CONNUS = {"chat": 46, "gemma-4-26b-lite": 57}  # scores établis avant ce banc, dossier « enregistrees »


def noter(*, output, metadata, **_):
    """Trois notes d'un coup. Le verdict vient du correcteur commun : Langfuse ne fait que le ranger."""
    c = corriger_ligne(QUESTIONS, output | {"id": metadata["id"]})
    raison = c["raison"] or "conforme"
    return [
        Evaluation(name="juste", value=c["verdict"] == "juste", data_type="BOOLEAN", comment=raison),
        Evaluation(name="verdict", value=c["verdict"], data_type="CATEGORICAL", comment=raison),
        Evaluation(name="fausse-sans-alerte", value=c["verdict"] == "faux" and not c["avertie"], data_type="BOOLEAN"),
        Evaluation(name="secondes", value=output["secondes"], data_type="NUMERIC"),
    ]


def bilan(*, item_results, **_):
    notes = [{e.name: e.value for e in r.evaluations} for r in item_results]
    return [Evaluation(name="justes", value=sum(n["juste"] for n in notes), comment=f"sur {len(notes)}"),
            Evaluation(name="secondes-mediane", value=statistics.median(n["secondes"] for n in notes))]


def nommer(modele, dossier, passage, lignes):
    """Un tri inachevé porte son nombre de questions : complété plus tard, il devient une autre expérience."""
    return f"{modele} · {dossier} · passage {passage}" + ("" if len(lignes) == len(QUESTIONS) else f" · {len(lignes)} questions")


def importer(lf, dossier, modele, passage, lignes):
    par_id = {r["id"]: r for r in lignes}
    items = [i for i in jeu(lf).items if i.metadata["id"] in par_id]

    def rejouer(*, item, **_):
        r = par_id[item.metadata["id"]]
        debut = time.time_ns()
        usage = {"input": r["jetons_lus"], "output": r["jetons_ecrits"]} if r.get("jetons_lus") is not None else None
        appel = lf.start_observation(name=f"{r.get('appels', '?')} appels au modèle", as_type="generation",
                                     model=r["modele"].split("/")[-1], usage_details=usage, input=item.input, output=r["reponse"])
        appel.end(end_time=debut + int((r["secondes"] or 0) * 1e9))  # la durée d'origine, pas celle de l'import
        return {c: r.get(c) for c in ("reponse", "tableaux", "erreur", "trace", "secondes")}

    nom = nommer(modele, dossier, passage, lignes)
    return nom, lf.run_experiment(
        name=nom, run_name=nom, data=items, task=rejouer, evaluators=[noter], run_evaluators=[bilan], max_concurrency=10,
        metadata={"modele": modele, "passage": str(passage), "dossier": dossier, "application": "979293b"})


def deja(lf, nom):
    e = lf.api.experiments.list(from_start_time=depuis(24 * 30), name=nom).data
    return e[0].id if e else None


def relire(lf, experience, nombre):
    """Relit les notes gardées par Langfuse : c'est elles qu'on compte, pas celles du programme."""
    def lues():
        items = list(pages(lf.api.experiments.list_items, from_start_time=depuis(24 * 30), experiment_id=experience,
                           fields="core,scores", limit=100))
        notes = {i.experiment_item_id.removeprefix("dda-"): {s.name: s for s in i.scores or []} for i in items}
        return notes if len(notes) == nombre and all("juste" in n for n in notes.values()) else None
    return attendre(lues)


def main():
    dossier = sys.argv[1]
    lf, ecarts, tableau = client(), 0, {}
    for fichier in sorted((REPONSES / dossier).glob("*.jsonl")):
        modele, passages = fichier.stem, defaultdict(list)
        for r in lire(fichier):
            passages[r["passage"]].append(r)
        justes = {}
        for passage, lignes in sorted(passages.items()):
            experience = deja(lf, nommer(modele, dossier, passage, lignes))
            if not experience:
                nom, resultat = importer(lf, dossier, modele, passage, lignes)
                lf.flush()
                experience = attendre(lambda: deja(lf, nom))
            notes = relire(lf, experience, len(lignes))
            justes[passage] = sum(bool(n["juste"].value) for n in notes.values())
            for r in lignes:
                if "verdict_connu" in r and notes[r["id"]]["verdict"].value != r["verdict_connu"]:
                    ecarts += 1
                    print("  ÉCART", modele, passage, r["id"])
        toutes = [r for lot in passages.values() for r in lot]
        complet = len(passages) == 2 and all(len(x) == 60 for x in passages.values())
        ligne = {
            "justes": justes, "sur": [len(x) for x in passages.values()], "moins_bon": min(justes.values()) if complet else None,
            "suffisant": complet and min(justes.values()) >= SEUIL,
            "secondes_mediane": round(statistics.median(r["secondes"] for r in toutes), 1),
            "jetons_lus": round(statistics.mean(r["jetons_lus"] for r in toutes if r.get("jetons_lus") is not None)),
            "jetons_ecrits": round(statistics.mean(r["jetons_ecrits"] for r in toutes if r.get("jetons_ecrits") is not None)),
        }
        tableau[modele] = ligne
        print(f"{modele} : {ligne}")
        if dossier == "enregistrees" and ligne["moins_bon"] != CONNUS[modele]:
            ecarts += 1
    if dossier == "enregistrees":
        print(f"{ecarts} écart(s) avec les scores et les 240 verdicts connus")
    RESULTATS.mkdir(parents=True, exist_ok=True)
    (RESULTATS / f"cas-commun-{dossier}.json").write_text(json.dumps(tableau, ensure_ascii=False, indent=1) + "\n")
    sys.exit(ecarts > 0)


if __name__ == "__main__":
    main()
