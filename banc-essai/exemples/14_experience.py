"""Passe le jeu de données dans l'agent, avec une version de la consigne, et note chaque réponse.

Usage : 14_experience.py <version de la consigne>
"""
import datetime
import re
import sys

from agent_maison import agent
from langfuse import Evaluation, get_client, propagate_attributes

version = int(sys.argv[1])
lf = get_client()
prompt = lf.get_prompt("consigne-atelier", version=version)


def repondre(*, item, **_):
    with propagate_attributes(prompt=prompt):
        return agent(item.input["question"], consigne=prompt.compile())


def prix_juste(*, output, expected_output, **_):
    prix = [float(p.replace(",", ".")) for p in re.findall(r"\d+(?:[.,]\d+)?", output)]
    return Evaluation(name="prix-juste", value=expected_output["prix"] in prix, data_type="BOOLEAN",
                      comment=f"attendu {expected_output['prix']}")


def taux(*, item_results, **_):
    notes = [e.value for r in item_results for e in r.evaluations]
    return Evaluation(name="taux-de-prix-justes", value=sum(notes) / len(notes))


# l'heure rend le nom unique : deux passages du même nom seraient mélangés dans une seule expérience
resultat = lf.get_dataset("livraisons").run_experiment(
    name="consigne-atelier", run_name=f"consigne v{version} à {datetime.datetime.now():%H:%M}", task=repondre,
    evaluators=[prix_juste], run_evaluators=[taux], max_concurrency=1)
print(f"consigne v{version} :", sum(e.value for r in resultat.item_results for e in r.evaluations),
      "prix justes sur", len(resultat.item_results))
lf.flush()
