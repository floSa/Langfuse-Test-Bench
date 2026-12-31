"""La relecture humaine : une file avec les réponses où le juge et le correcteur ne sont pas d'accord.

Relire tout est trop long ; relire les désaccords suffit pour savoir lequel des deux se trompe.
Usage : 05_relire.py préparer       crée le type de note et la file, y met les désaccords de la version avec référence
        05_relire.py lire           relit les avis humains posés à l'écran
"""
import json
import sys

from commun import RESULTATS, client, depuis, pages

FILE, NOTE = "desaccords-du-juge", "relecture-juste"


def file(lf):
    return next((f for f in lf.api.annotation_queues.list_queues(limit=100).data if f.name == FILE), None)


def preparer(lf):
    config = next((c for c in lf.api.score_configs.get(limit=100).data if c.name == NOTE), None) or lf.api.score_configs.create(
        name=NOTE, data_type="BOOLEAN", description="Vrai si la réponse donne tous les chiffres et les noms attendus, arrondi demandé accepté")
    f = file(lf) or lf.api.annotation_queues.create_queue(name=FILE, score_config_ids=[config.id],
                                                          description="Le juge et le correcteur ne sont pas d'accord")
    deja = {i.object_id for i in lf.api.annotation_queues.list_queue_items(f.id, limit=100).data}
    ecarts = {x["id"] for x in json.loads((RESULTATS / "accord-du-juge.json").read_text())["avec-reference"]["desaccords"]}
    for i in pages(lf.api.experiments.list_items, from_start_time=depuis(24 * 30), experiment_name="juge avec-reference", fields="core", limit=100):
        if i.experiment_item_id.removeprefix("dda-") in ecarts and i.id not in deja:
            lf.api.annotation_queues.create_queue_item(f.id, object_id=i.id, object_type="OBSERVATION")
    items = lf.api.annotation_queues.list_queue_items(f.id, limit=100).data
    print(len(items), "réponses à relire dans la file", FILE, "|", sorted(ecarts))


def lire_avis(lf):
    for i in lf.api.annotation_queues.list_queue_items(file(lf).id, limit=100).data:
        print(i.object_id, i.status)
    for s in pages(lf.api.scores.get_many, from_timestamp=depuis(24 * 30), name=NOTE, limit=100):
        print(s.name, s.value, s.source, s.comment or "")


if __name__ == "__main__":
    {"préparer": preparer, "lire": lire_avis}[sys.argv[1]](client())
