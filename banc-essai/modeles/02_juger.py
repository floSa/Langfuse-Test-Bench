"""Un modèle juge, lancé par Langfuse lui-même, est comparé aux verdicts connus du correcteur.

60 réponses de « chat », passage 2 des réponses enregistrées : 46 justes, 14 fausses ou sans réponse.
Règle écrite avant la mesure, le 28 décembre 2026 : deux versions du même juge, jamais retouchées ensuite.
- version 1, « sans-reference » : la question et la réponse, comme dans une application en service ;
- version 2, « avec-reference » : la bonne réponse en plus, une seule question fermée, « ignorer le reste », « accepter
  l'arrondi demandé » (leçons du banc DeepEval). C'est le chiffre principal.
Le juge, gemma-4-26b-lite, n'est pas de la famille de « chat » (Qwen).

La connexion au modèle se crée à l'écran (chapitre 10), ou par captures/connexion_llm_service.py.
Usage : 02_juger.py sans-reference | avec-reference      (--faux : avec faux_modele.py, pour essayer le branchement)
        02_juger.py bilan                                relit les notes, sans appeler le juge
"""
import json
import os
import sys
import time

from commun import QUESTIONS, REPONSES, RESULTATS, attendre, client, corriger_ligne, depuis, jeu, lire, pages
from langfuse.api.evaluation_commons import (
    EvaluationRuleBooleanFilterOperator,
    EvaluationRuleFilter_Boolean,
    EvaluationRuleFilter_StringOptions,
    EvaluationRuleOptionsFilterOperator,
    EvaluatorOutputDefinition_Boolean,
    PromptVariableMappingInput,
)
from langfuse.api.evaluation_rules import EvaluationRuleEvaluatorAssignmentInput
from langfuse.api.evaluators import (
    CreateEvaluatorRequest_LlmAsJudge,
    EvaluatorModelConfig,
    UpdateLlmAsJudgeEvaluatorRequest,
)

NOM = "juge-chiffres"
CONSIGNES = {
    "sans-reference": """Un assistant répond à une question chiffrée en interrogeant une base de données.

Question : {{question}}

Réponse de l'assistant, avec les tableaux affichés : {{reponse}}

La réponse donne-t-elle un résultat juste et complet ? Rends true si oui, false sinon.""",
    "avec-reference": """Un assistant répond à une question chiffrée en interrogeant une base de données.

Question : {{question}}

Réponse attendue : {{attendu}}

Réponse de l'assistant, avec les tableaux affichés : {{reponse}}

La réponse de l'assistant, phrase ou tableaux, contient-elle tous les chiffres et tous les noms de la réponse attendue ?
Un arrondi demandé par la question, ou une autre écriture du même nombre, est accepté.
Ignore tout le reste : une phrase, une explication ou un tableau en plus ne change rien.
Rends true si tout y est, false si un seul élément est absent ou différent, ou si l'assistant dit ne pas savoir.""",
}
VERSIONS = list(CONSIGNES)


def juge(lf, version, fournisseur, nom):
    """Crée le juge en version 1, ou lui ajoute la version suivante. Une version existante n'est jamais réécrite."""
    sources = {"question": "input", "reponse": "output"} | ({"attendu": "expected_output"} if version == "avec-reference" else {})
    definition = {
        "prompt": CONSIGNES[version], "model_config_": EvaluatorModelConfig(provider=fournisseur, model="gemma-4-26b-lite"),
        "variable_mapping": [PromptVariableMappingInput(variable=v, source=s) for v, s in sources.items()],
        "output_definition": EvaluatorOutputDefinition_Boolean(),
    }
    existant = next((e for e in lf.api.evaluators.list(limit=100).data if e.name == nom), None)
    if not existant:
        existant = lf.api.evaluators.create(request=CreateEvaluatorRequest_LlmAsJudge(
            name=nom, description="Compare une réponse chiffrée à la bonne réponse", **definition))
    elif existant.prompt != CONSIGNES[version] and existant.prompt[-1].content != CONSIGNES[version]:
        existant = lf.api.evaluators.update(existant.id, request=UpdateLlmAsJudgeEvaluatorRequest(**definition))
    return existant


def texte(r):
    morceaux = [r["reponse"] or "(réponse vide)"]
    return "\n\n".join(morceaux + [f"Tableau {i} affiché : {t[:6000]}" for i, t in enumerate(r.get("tableaux") or [], 1)])


def lignes_a_juger():
    return {r["id"]: r for r in lire(REPONSES / "enregistrees/chat.jsonl") if r["passage"] == 2}


def notes_du_juge(lf, experience, nom):
    items = pages(lf.api.experiments.list_items, from_start_time=depuis(24 * 30), experiment_name=experience,
                  fields="core,scores", limit=100)
    return {i.experiment_item_id.removeprefix("dda-"): s for i in items for s in i.scores or [] if s.name == nom}


def juger(lf, version, faux):
    nom, experience = NOM + ("-essai" if faux else ""), f"juge {version}" + (" (faux modèle)" if faux else "")
    lignes = lignes_a_juger()
    if faux:
        lignes = dict(list(lignes.items())[:3])
    evaluateur = juge(lf, version, "faux-modele" if faux else "llm-service", nom)
    d = jeu(lf)
    faites = notes_du_juge(lf, experience, nom)
    restent = [i for i in d.items if i.metadata["id"] in lignes and i.metadata["id"] not in faites]
    print(f"{nom} version {evaluateur.version}, {version} : {len(faites)} notes déjà là, {len(restent)} à demander", flush=True)
    if not restent:
        return
    for ancienne in lf.api.evaluation_rules.list(limit=100).data:  # laissée par un arrêt brutal : elle ferait juger deux fois
        if ancienne.name == experience:
            lf.api.evaluation_rules.delete(ancienne.id)
    regle = lf.api.evaluation_rules.create(
        name=experience, enabled=True, evaluator_assignments=[EvaluationRuleEvaluatorAssignmentInput(evaluator_id=evaluateur.id)],
        filter=[EvaluationRuleFilter_StringOptions(column="datasetId", operator=EvaluationRuleOptionsFilterOperator.ANY_OF, value=[d.id]),
                EvaluationRuleFilter_Boolean(column="isExperimentItemRootSpan", operator=EvaluationRuleBooleanFilterOperator.EQUALS, value=True)])
    fin = time.time() + int(os.environ.get("SECONDES", 540))
    try:
        for debut in range(0, len(restent), 4):  # quatre à la fois : le serveur local ne traite qu'une question à la fois
            if time.time() > fin - 90:
                print("morceau fini, à relancer")
                break
            lot = restent[debut:debut + 4]
            lf.run_experiment(name=experience, run_name=experience, experiment_id=f"juge-{version}{'-faux' if faux else ''}", data=lot,
                              task=lambda *, item, **_: texte(lignes[item.metadata["id"]]), metadata={"modele": "chat", "passage": "2"})
            lf.flush()
            voulus = {i.metadata["id"] for i in lot}
            attendre(lambda: voulus <= set(notes_du_juge(lf, experience, nom)), delai=150, pas=1)
    finally:
        lf.api.evaluation_rules.delete(regle.id)


def bilan(lf):
    lignes, resultats = lignes_a_juger(), {}
    connus = {i: corriger_ligne(QUESTIONS, r)["verdict"] == "juste" for i, r in lignes.items()}
    # la raison du juge n'est rendue qu'avec le groupe de champs « details »
    raisons = {s.id: s.comment for s in pages(lf.api.scores.get_many, from_timestamp=depuis(24 * 30), name=NOM, limit=100, fields="details")}
    for version in VERSIONS:
        notes = notes_du_juge(lf, f"juge {version}", NOM)
        if not notes:
            continue
        avis = {i: bool(s.value) for i, s in notes.items()}
        n = len(avis)
        vj = sum(avis[i] and connus[i] for i in avis)
        ff = sum(not avis[i] and not connus[i] for i in avis)
        justes, acceptees = sum(connus[i] for i in avis), sum(avis.values())
        hasard = (justes * acceptees + (n - justes) * (n - acceptees)) / n**2
        resultats[version] = {
            "reponses": n, "accords": vj + ff, "accord_pourcent": round(100 * (vj + ff) / n, 1),
            "justes_acceptees": f"{vj} sur {justes}", "fausses_refusees": f"{ff} sur {n - justes}",
            "kappa": round(((vj + ff) / n - hasard) / (1 - hasard), 2),
            "desaccords": [{"id": i, "juge": avis[i], "correcteur": connus[i], "raison_du_juge": raisons.get(notes[i].id),
                            "raison_du_correcteur": corriger_ligne(QUESTIONS, lignes[i])["raison"]} for i in avis if avis[i] != connus[i]],
        }
        print(version, {k: v for k, v in resultats[version].items() if k != "desaccords"})
        for x in resultats[version]["desaccords"]:
            print("   ", x["id"], "juge :", x["juge"], "|", (x["raison_du_juge"] or "")[:220])
    (RESULTATS / "accord-du-juge.json").write_text(json.dumps(resultats, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    lf = client()
    if sys.argv[1] == "bilan":
        bilan(lf)
    else:
        juger(lf, sys.argv[1], "--faux" in sys.argv)
