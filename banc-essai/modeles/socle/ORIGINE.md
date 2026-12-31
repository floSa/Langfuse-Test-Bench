# Origine de ces fichiers

Copie du socle commun aux bancs de modèles (promptfoo, DeepEval, EvalScope, MLflow, Langfuse), prise le 28 décembre 2026, sans changement. Clients, commandes et bases sont inventés.

| Fichier | Contenu |
|---|---|
| `questions/questions-60.jsonl` | 60 questions, leur réponse attendue, la règle de correction |
| `correcteur/corriger.py` | le correcteur commun : « juste », « faux » ou « ne sait pas » ; il fait foi |
| `reponses/enregistrees/` | réponses d'origine de `chat` et `gemma-4-26b-lite`, deux passages, avec leur verdict connu |
| `reponses/par-le-web/` | réponses de trois modèles, obtenues par l'adresse web de l'application, une question à la fois, deux passages |
| `reponses/gratuits/` | tri de trois modèles gratuits d'OpenRouter, sur 10 questions au plus, inachevé |

L'application interrogée est Data-Analyst-Agent, version `979293b` : elle choisit une base, écrit une requête, calcule et répond. Une réponse n'est donc pas celle d'un modèle seul. `chat` est le nom donné à Qwen3.5 4B sur le serveur local.
