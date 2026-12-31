"""Suivre une application en service : traces, conversations, notes en continu, chiffres, tableau de bord.

Le trafic est rejoué : ce sont les 60 réponses de « chat » obtenues par l'adresse web, passage 1. Les personnes, les
conversations et les avis sont inventés ; les réponses, les durées et les jetons sont réels.

Usage : 04_application_en_service.py trafic      envoie les 60 réponses
                                     regle       une note par programme, posée par Langfuse à l'arrivée (TypeScript)
                                     lot         des notes par programme, posées après coup (Python)
                                     juge        un juge sur la moitié du trafic (carte graphique)   (--faux : sans carte)
                                     chiffres    les totaux, par l'API
                                     tableau     un tableau de bord créé par programme
"""
import json
import os
import re
import sys
import time

from commun import QUESTIONS, REPONSES, RESULTATS, client, corriger_ligne, depuis, lire, pages
from corriger import AJOUTS, AVEU, NOTE, PIED, a_plat
from langfuse import Evaluation, EvaluatorInputs, propagate_attributes
from langfuse.api.evaluation_commons import (
    EvaluationRuleBooleanFilterOperator,
    EvaluationRuleFilter_Boolean,
    EvaluationRuleFilter_StringOptions,
    EvaluationRuleOptionsFilterOperator,
    EvaluatorOutputDefinition_Boolean,
    PromptVariableMappingInput,
)
from langfuse.api.evaluation_rules import EvaluationRuleEvaluatorAssignmentInput
from langfuse.api.evaluators import CreateEvaluatorRequest_Code, CreateEvaluatorRequest_LlmAsJudge, EvaluatorModelConfig, UpdateCodeEvaluatorRequest
from prix import dollars

NOM = "data-analyst-agent"
PERSONNES = ["camille", "driss", "elodie", "farid"]  # inventées
TYPESCRIPT = """
function evaluate(ctx: any) {
  const texte = String(ctx.observation.output ?? "");
  return { scores: [
    { name: "avec-avertissement", value: texte.includes("Avertissement sur"), dataType: "BOOLEAN",
      comment: "l'application a ajouté un avertissement à sa réponse" },
    { name: "longueur", value: texte.length, dataType: "NUMERIC" },
  ] };
}
"""


def envoyer(lf, lignes, conversation="conversation"):
    for i, r in enumerate(lignes):
        with propagate_attributes(user_id=PERSONNES[i // 5 % 4], session_id=f"{conversation}-{i // 5 + 1:02}", environment="production",
                                  version="979293b", tags=["chat"], metadata={"question": r["id"]}):
            debut = time.time_ns()
            fin = debut + int(r["secondes"] * 1e9)
            racine = lf.start_observation(name=NOM, as_type="agent", input="\n".join(QUESTIONS[r["id"]]["messages"]), output=r["reponse"])
            appel = racine.start_observation(
                name=f"{r['appels']} appels au modèle", as_type="generation", model="chat",
                usage_details={"input": r["jetons_lus"], "output": r["jetons_ecrits"]} if r["jetons_lus"] is not None else None,
                cost_details={"total": dollars("chat", r["secondes"])})
            appel.end(end_time=fin)
            racine.end(end_time=fin)
            if i % 6 == 5:  # un avis de temps en temps, comme un pouce cliqué dans l'application ; ici, simulé
                juste = corriger_ligne(QUESTIONS, r)["verdict"] == "juste"
                lf.create_score(name="avis-utilisateur", value=int(juste), data_type="BOOLEAN", trace_id=racine.trace_id,
                                observation_id=racine.id, comment="avis simulé", environment="production")
    lf.flush()


def lignes_du_web():
    return [r for r in lire(REPONSES / "par-le-web/chat.jsonl") if r["passage"] == 1]


def filtres():
    return [EvaluationRuleFilter_StringOptions(column="environment", operator=EvaluationRuleOptionsFilterOperator.ANY_OF, value=["production"]),
            EvaluationRuleFilter_Boolean(column="isRootObservation", operator=EvaluationRuleBooleanFilterOperator.EQUALS, value=True)]


def creer_une_fois(liste, creer, nom):
    return next((x for x in liste if x.name == nom), None) or creer()


def regle(lf):
    """À lancer avant « trafic » : une règle ne note que ce qui arrive après elle."""
    e = creer_une_fois(lf.api.evaluators.list(limit=100).data, lambda: lf.api.evaluators.create(request=CreateEvaluatorRequest_Code(
        name="controles-reponse", source_code=TYPESCRIPT, source_code_language="TYPESCRIPT")), "controles-reponse")
    if e.source_code != TYPESCRIPT:
        e = lf.api.evaluators.update(e.id, request=UpdateCodeEvaluatorRequest(source_code=TYPESCRIPT, source_code_language="TYPESCRIPT"))
    r = creer_une_fois(lf.api.evaluation_rules.list(limit=100).data, lambda: lf.api.evaluation_rules.create(
        name="production : contrôles", enabled=True, filter=filtres(),
        evaluator_assignments=[EvaluationRuleEvaluatorAssignmentInput(evaluator_id=e.id)]), "production : contrôles")
    print(e.name, "version", e.version, "| règle active :", r.enabled)


def notes_de(lf, nom, minutes=10):
    return [s for s in pages(lf.api.scores.get_many, from_timestamp=depuis(minutes / 60), name=nom, environment="production", limit=100)]


def lot(lf):
    """Le SDK relit les traces déjà rangées, les passe à des fonctions Python, et renvoie les notes."""
    def ne_sait_pas(*, output, **_):
        phrase = AJOUTS.split((output or "").split(PIED)[0].partition(NOTE)[0])[0]  # sans les textes ajoutés par l'application
        return Evaluation(name="dit-ne-pas-savoir", value=bool(re.search(AVEU, a_plat(phrase))), data_type="BOOLEAN")

    def trop_lente(*, metadata, **_):
        return Evaluation(name="plus-de-30-s", value=metadata["latence"] > 30, data_type="BOOLEAN")

    r = lf.run_batched_evaluation(
        filter=json.dumps([{"type": "stringOptions", "column": "environment", "operator": "any of", "value": ["production"]},
                           {"type": "string", "column": "name", "operator": "=", "value": NOM}]),
        mapper=lambda *, item: EvaluatorInputs(input=item.input, output=item.output, expected_output=None, metadata={"latence": item.latency or 0}),
        evaluators=[ne_sait_pas, trop_lente], fields="core,basic,io,metrics")
    print(r.total_items_processed, "réponses relues,", r.total_scores_created, "notes posées, terminé :", r.completed)


def juge(lf, faux):
    """La moitié du trafic, tirée au sort par Langfuse, est jugée sans la bonne réponse : en service, elle n'existe pas."""
    fournisseur, nom = ("faux-modele", "juge-en-service-essai") if faux else ("llm-service", "juge-en-service")
    e = creer_une_fois(lf.api.evaluators.list(limit=100).data, lambda: lf.api.evaluators.create(request=CreateEvaluatorRequest_LlmAsJudge(
        name=nom, model_config_=EvaluatorModelConfig(provider=fournisseur, model="gemma-4-26b-lite"),
        prompt="Question posée à un assistant : {{question}}\n\nSa réponse : {{reponse}}\n\nLa réponse répond-elle à la question, avec un "
               "résultat précis ? Rends true si oui, false si elle est vide, hors sujet ou si l'assistant dit ne pas savoir.",
        variable_mapping=[PromptVariableMappingInput(variable="question", source="input"), PromptVariableMappingInput(variable="reponse", source="output")],
        output_definition=EvaluatorOutputDefinition_Boolean())), nom)
    r = lf.api.evaluation_rules.create(name=f"production : {nom}", enabled=True, sampling=0.5, filter=filtres(),
                                       evaluator_assignments=[EvaluationRuleEvaluatorAssignmentInput(evaluator_id=e.id)])
    try:
        envoyer(lf, lignes_du_web()[:20], conversation="jugee")
        vues, stable = 0, 0
        while stable < 20:  # la règle tire au sort : on ne sait pas d'avance combien de notes viendront
            time.sleep(2)
            n = len(notes_de(lf, nom))
            vues, stable = n, stable + 1 if n == vues else 0
        notes = notes_de(lf, nom)
        print(f"{len(notes)} réponses jugées sur 20 envoyées, dont {sum(bool(s.value) for s in notes)} acceptées")
    finally:
        lf.api.evaluation_rules.delete(r.id)


def chiffres(lf):
    fenetre = {"fromTimestamp": depuis(24).isoformat(), "toTimestamp": depuis(-1).isoformat()}
    production = [{"column": "environment", "operator": "=", "value": "production", "type": "string"}]

    def demander(vue, mesures, par=(), filtre=()):
        q = {"view": vue, "metrics": [{"measure": m, "aggregation": a} for m, a in mesures], "dimensions": [{"field": d} for d in par],
             "filters": production + list(filtre), **fenetre}
        return lf.api.metrics.metrics(query=json.dumps(q)).data

    racine = [{"column": "name", "operator": "=", "value": NOM, "type": "string"}]
    r = {"réponses": demander("observations", [("count", "count"), ("latency", "p50"), ("latency", "p95")], filtre=racine),
         "modèle": demander("observations", [("inputTokens", "sum"), ("outputTokens", "sum"), ("totalCost", "sum")], ["providedModelName"]),
         "notes vrai ou faux": demander("scores-boolean", [("count", "count"), ("value", "avg")], ["name"])}
    r["avis du juge"] = [{"accepte": bool(s.value), "raison": s.comment} for s in
                         pages(lf.api.scores.get_many, from_timestamp=depuis(24), name="juge-en-service", limit=100, fields="details")]
    print(json.dumps(r, ensure_ascii=False, indent=1))
    (RESULTATS / "chiffres-en-service.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")


def tableau(lf):
    env = {"column": "environment", "operator": "any of", "type": "stringOptions", "value": ["production"]}
    racine = {"column": "name", "operator": "any of", "type": "stringOptions", "value": [NOM]}
    appels = {"column": "type", "operator": "any of", "type": "stringOptions", "value": ["GENERATION"]}
    graphiques = [
        ("Réponses", "observations", [], ("count", "count"), [env, racine], "NUMBER"),
        ("Durée, 95 % des réponses", "observations", [], ("latency", "p95"), [env, racine], "NUMBER"),
        ("Coût d'électricité", "observations", ["providedModelName"], ("totalCost", "sum"), [env, appels], "HORIZONTAL_BAR"),
        ("Notes vraies, par type", "scores-boolean", ["name"], ("value", "avg"), [env], "HORIZONTAL_BAR"),
        ("Jetons lus, par modèle", "observations", ["providedModelName"], ("inputTokens", "sum"), [env, appels], "HORIZONTAL_BAR"),
    ]
    for ancien in lf.api.unstable.dashboards.list(limit=100).data:
        if ancien.name == "Application en service":
            lf.api.unstable.dashboards.delete(ancien.id)
    d = lf.api.unstable.dashboards.create(name="Application en service", description="Créé par programme, chapitre 23")
    for i, (nom, vue, par, (mesure, calcul), filtre, forme) in enumerate(graphiques):
        w = lf.api.unstable.dashboard_widgets.create(name=nom, view=vue, dimensions=[{"field": p} for p in par],
                                                     metrics=[{"measure": mesure, "agg": calcul}], filters=filtre, chart_type=forme)
        lf.api.unstable.dashboards.add_placement(d.id, request={"type": "widget", "widgetId": w.id, "x": 4 * i if i < 3 else 6 * (i - 3),
                                                                "y": 0 if i < 3 else 6, "width": 4 if i < 3 else 6, "height": 6})
    print("tableau de bord :", d.id)


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "lot":  # sans cela, les notes partent dans l'environnement « default », hors des tableaux de « production »
        os.environ["LANGFUSE_TRACING_ENVIRONMENT"] = "production"
    lf = client()
    if action == "trafic":
        envoyer(lf, lignes_du_web())
        print("60 réponses envoyées")
    elif action == "juge":
        juge(lf, "--faux" in sys.argv)
    else:
        {"regle": regle, "lot": lot, "chiffres": chiffres, "tableau": tableau}[action](lf)
