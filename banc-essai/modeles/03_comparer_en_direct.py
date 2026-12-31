"""Trois modèles et deux versions de la consigne, côte à côte, sur les six questions du jeu « livraisons ».

Chaque réponse est vraiment demandée au modèle. La puissance de la carte est relevée pendant ce temps : c'est ce qu'il
faut fournir à Langfuse pour un coût d'électricité.
Prévoir le chapitre 11 (consigne-atelier, versions 1 et 3) et le chapitre 13 (jeu « livraisons »).
Usage : 03_comparer_en_direct.py              reprend là où il s'est arrêté ; ne fait rien si tout est déjà mesuré
        03_comparer_en_direct.py --refaire    recommence tout
"""
import json
import os
import statistics
import subprocess
import sys
import threading
import time

os.environ["LLM_BASE_URL"], os.environ["LLM_API_KEY"] = os.environ["LLM_SERVICE_URL"], os.environ["LLM_SERVICE_KEY"]
from commun import RACINE, RESULTATS, client  # noqa: E402

sys.path.insert(0, str(RACINE / "banc-essai/exemples"))
import agent_maison  # noqa: E402
from langfuse import Evaluation, propagate_attributes  # noqa: E402
from openai import OpenAI  # noqa: E402

MODELES = ["chat", "gemma-4-e4b", "gemma-4-26b-lite"]
VERSIONS = [1, 3]
SORTIE = RESULTATS / "comparaison-en-direct.json"


def carte():
    r = subprocess.run(["nvidia-smi", "--query-gpu=power.draw,memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True)
    return [float(x) for x in r.stdout.split(",")]


class Releve(threading.Thread):
    """Puissance de la carte, deux fois par seconde."""
    def __init__(self):
        super().__init__(daemon=True)
        self.watts, self.fini = [], False

    def run(self):
        while not self.fini:
            self.watts.append(carte()[0])
            time.sleep(0.5)


def prix_juste(*, output, expected_output, **_):
    import re
    prix = [float(p.replace(",", ".")) for p in re.findall(r"\d+(?:[.,]\d+)?", output)]
    return Evaluation(name="prix-juste", value=expected_output["prix"] in prix, data_type="BOOLEAN", comment=f"attendu {expected_output['prix']}")


def total(*, item_results, **_):
    return Evaluation(name="prix-justes", value=sum(e.value for r in item_results for e in r.evaluations), comment=f"sur {len(item_results)}")


def main():
    lf = client()
    direct = OpenAI(base_url=os.environ["LLM_BASE_URL"], api_key=os.environ["LLM_API_KEY"])  # pour chauffer, sans trace
    questions = [i for i in lf.get_dataset("livraisons").items if i.id.startswith("livraison-C-")]
    resultats = json.loads(SORTIE.read_text()) if SORTIE.exists() and "--refaire" not in sys.argv else {}
    for modele in MODELES:
        if all(f"{modele} v{v}" in resultats for v in VERSIONS):
            continue
        direct.chat.completions.create(model=modele, messages=[{"role": "user", "content": "Réponds : prêt."}], max_tokens=20)
        time.sleep(3)
        repos = statistics.median(carte()[0] for _ in range(5))
        agent_maison.MODELE = modele
        for version in VERSIONS:
            consigne = lf.get_prompt("consigne-atelier", version=version)
            durees = []

            def repondre(*, item, **_):
                debut = time.time()
                with propagate_attributes(prompt=consigne):
                    texte = agent_maison.agent(item.input["question"], consigne=consigne.compile())
                durees.append(time.time() - debut)
                return texte

            releve = Releve()
            releve.start()
            nom = f"{modele} · consigne v{version}"
            r = lf.run_experiment(name=nom, run_name=nom, data=questions, task=repondre, evaluators=[prix_juste], run_evaluators=[total],
                                  max_concurrency=1, metadata={"modele": modele, "consigne": str(version)})
            releve.fini = True
            resultats[f"{modele} v{version}"] = {
                "prix_justes": sum(e.value for x in r.item_results for e in x.evaluations), "sur": len(r.item_results),
                "secondes_mediane": round(statistics.median(durees), 2), "secondes_total": round(sum(durees), 1),
                "watts_moyens": round(statistics.mean(releve.watts), 1), "watts_au_repos": round(repos, 1), "carte_mio": carte()[1]}
            print(nom, resultats[f"{modele} v{version}"], flush=True)
            lf.flush()
            SORTIE.write_text(json.dumps(resultats, ensure_ascii=False, indent=1) + "\n")
        # Un appel en direct, reçu mot à mot : Langfuse en déduit le délai du premier mot
        flux = agent_maison.client.chat.completions.create(
            model=modele, messages=[{"role": "user", "content": "Explique en trois phrases à quoi sert un dérailleur."}], max_tokens=200,
            stream=True, stream_options={"include_usage": True}, name="premier-mot")
        for _ in flux:
            pass
        lf.flush()


if __name__ == "__main__":
    main()
