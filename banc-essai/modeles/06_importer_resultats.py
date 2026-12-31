"""Ranger dans Langfuse les résultats d'un autre outil : promptfoo, DeepEval, EvalScope, ou un fichier maison.

Langfuse n'a pas de bouton pour cela. Chaque groupe (outil, modèle, passage) devient une expérience, chaque réponse une
trace, chaque note une note. Rien n'est noté à nouveau et aucun modèle n'est appelé. Quand l'identifiant de la question est
celui du jeu « data-analyst-60 », l'expérience se compare aux autres ; sinon elle est rangée sans jeu de données.
Les quatre lecteurs sont ceux du banc MLflow.

Usage : 06_importer_resultats.py generique banc-essai/modeles/resultats_exemple.jsonl
        06_importer_resultats.py promptfoo | deepeval <fichier.json>
        06_importer_resultats.py evalscope <dossier de sortie>
"""
import json
import sys
import time
import uuid
from collections import Counter, defaultdict
from pathlib import Path

from commun import attendre, client, depuis, jeu, pages
from langfuse import Evaluation


def lire_generique(chemin):
    """Clés attendues : outil, modele, id, question, reponse, notes ; le reste est facultatif."""
    return [json.loads(x) for x in chemin.read_text(encoding="utf-8").splitlines() if x.strip()]


def lire_promptfoo(chemin):
    """Le même contenu, sorti du format de promptfoo."""
    lignes = []
    for r in json.loads(chemin.read_text(encoding="utf-8"))["results"]["results"]:
        reponse, avis = r.get("response") or {}, r.get("gradingResult") or {}
        jetons = r.get("tokenUsage") or reponse.get("tokenUsage") or {}
        sortie = reponse.get("output")
        lignes.append({
            "outil": "promptfoo",
            "modele": r["provider"].get("label") or r["provider"]["id"],
            "id": r["testCase"].get("description") or str(r["testIdx"]),
            "passage": r.get("repeatIndex", 0) + 1,
            "question": r["vars"],
            "reponse": sortie if isinstance(sortie, str) else json.dumps(sortie, ensure_ascii=False),
            "erreur": r.get("error") if sortie is None else None,
            "secondes": (r.get("latencyMs") or 0) / 1000 or None,
            "jetons_lus": jetons.get("prompt"),
            "jetons_ecrits": jetons.get("completion"),
            "cout": r.get("cost") or None,  # promptfoo écrit 0 quand il ne connaît pas le prix
            "notes": {"reussi": {"valeur": r["success"], "raison": avis.get("reason") or ""}}
            | {nom: {"valeur": note} for nom, note in (r.get("namedScores") or {}).items()},
        })
    return lignes


def lire_deepeval(chemin):
    """Un fichier par essai. Le modèle et le passage n'y sont que si l'essai les a déclarés."""
    essai = json.loads(chemin.read_text(encoding="utf-8"))
    reglages = essai.get("hyperparameters") or {}
    return [{
        "outil": "deepeval",
        "modele": reglages.get("modele") or reglages.get("model") or essai.get("identifier") or "inconnu",
        "passage": int(reglages.get("passage", 1)),
        "id": cas["name"],
        "question": cas["input"],
        "reponse": cas.get("actualOutput"),
        "secondes": cas.get("completionTime"),
        "jetons_lus": cas.get("inputTokenCount"),
        "jetons_ecrits": cas.get("outputTokenCount"),
        "cout": cas.get("tokenCost") or None,
        "notes": {m["name"]: {"valeur": m["score"], "raison": m.get("reason") or ""}
                  for m in cas["metricsData"] if m.get("score") is not None},
    } for cas in essai["testCases"]]


def lire_evalscope(dossier):
    """Deux fichiers par jeu de questions : les réponses d'un côté, les notes de l'autre."""
    lignes = []
    for fichier in sorted(dossier.glob("reviews/*/*.jsonl")):
        reponses = {p["index"]: p for p in lire_generique(dossier / "predictions" / fichier.relative_to(dossier / "reviews"))}
        for avis in lire_generique(fichier):
            sortie, score = reponses[avis["index"]]["model_output"], avis["sample_score"]["score"]
            usage = sortie.get("usage") or {}
            lignes.append({
                "outil": "evalscope",
                "modele": fichier.parent.name,
                "id": (avis["sample_score"].get("sample_metadata") or {}).get("id") or f"{fichier.stem}-{avis['index']}",
                "question": avis["messages"][-1]["content"],
                "reponse": score["prediction"],
                "erreur": sortie.get("error"),
                "secondes": sortie.get("time"),
                "jetons_lus": usage.get("input_tokens"),
                "jetons_ecrits": usage.get("output_tokens"),
                "notes": {nom: {"valeur": v, "raison": score.get("explanation") or ""} for nom, v in score["value"].items()},
            })
    return lignes


FORMATS = {
    "generique": lire_generique, "promptfoo": lire_promptfoo, "deepeval": lire_deepeval, "evalscope": lire_evalscope,
}


def importer(lf, titre, lignes, questions):
    """Le nom contient l'heure : un second import crée une seconde expérience, il n'écrase rien."""
    par_id = {str(r["id"]): r for r in lignes}
    if set(par_id) <= set(questions):
        donnees, cle = [questions[i] for i in par_id], lambda item: item.metadata["id"]
    else:
        donnees, cle = [{"input": r["question"], "metadata": {"id": i}} for i, r in par_id.items()], lambda item: item["metadata"]["id"]

    def rejouer(*, item, **_):
        r = par_id[cle(item)]
        usage = {"input": r["jetons_lus"], "output": r["jetons_ecrits"]} if r.get("jetons_lus") is not None and r.get("jetons_ecrits") is not None else None
        appel = lf.start_observation(name=r["outil"], as_type="generation", model=r["modele"], input=r["question"], output=r["reponse"],
                                     usage_details=usage, cost_details={"total": r["cout"]} if r.get("cout") is not None else None,
                                     level="ERROR" if r.get("erreur") else None, status_message=r.get("erreur"))
        appel.end(end_time=time.time_ns() + int((r.get("secondes") or 0) * 1e9))
        return r["reponse"] or ""

    def noter(*, metadata, **_):
        r = par_id[metadata["id"]]
        notes = [Evaluation(name=nom, value=n["valeur"], comment=n.get("raison") or None,
                            data_type="BOOLEAN" if isinstance(n["valeur"], bool) else "NUMERIC") for nom, n in r["notes"].items()]
        return notes + ([Evaluation(name="secondes", value=r["secondes"], data_type="NUMERIC")] if r.get("secondes") else [])

    nom = f"{titre} · importé à {time.strftime('%H:%M:%S')}"
    experience = uuid.uuid4().hex[:16]  # relire par identifiant : l'API coupe un nom à chaque virgule
    lf.run_experiment(name=nom, run_name=nom, experiment_id=experience, data=donnees, task=rejouer, evaluators=[noter], max_concurrency=10,
                      metadata={"outil": lignes[0]["outil"], "modele": lignes[0]["modele"]})
    lf.flush()

    def relues():
        items = list(pages(lf.api.experiments.list_items, from_start_time=depuis(1), experiment_id=experience, fields="core,scores", limit=100))
        attendues = sum(len(r["notes"]) + bool(r.get("secondes")) for r in par_id.values())
        return items if len(items) == len(par_id) and sum(len(i.scores or []) for i in items) == attendues else None

    totaux = Counter()
    for i in attendre(relues):
        for s in i.scores:
            if s.name != "secondes":
                totaux[s.name] += float(s.value)
    print(f"{nom} : {len(par_id)} réponses, relu dans Langfuse {dict(totaux)}", "| jeu commun" if donnees and not isinstance(donnees[0], dict) else "")


def main():
    lf, groupes = client(), defaultdict(list)
    for r in FORMATS[sys.argv[1]](Path(sys.argv[2])):
        groupes[r["outil"], r["modele"], r.get("passage", 1)].append(r)
    questions = {i.metadata["id"]: i for i in jeu(lf).items}
    for (outil, modele, passage), lignes in groupes.items():
        importer(lf, f"{outil} · {modele} · passage {passage}", lignes, questions)


if __name__ == "__main__":
    main()
