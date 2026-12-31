# 24. Recevoir les résultats d'un autre outil

> Ce chapitre apprend à ranger dans Langfuse des mesures faites avec promptfoo, DeepEval ou EvalScope.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 5 minutes. **Avant** : chapitre 20.

## Ce qu'il faut savoir

Langfuse n'a pas de bouton pour importer les résultats d'un autre outil. Mais une réponse et ses notes suffisent à refaire une expérience, sans appeler de modèle ni rien noter à nouveau. Le programme [`06_importer_resultats.py`](../../banc-essai/modeles/06_importer_resultats.py) lit quatre formats :

| Format | Ce qu'on lui donne | Essayé sur |
|---|---|---|
| `generique` | un fichier `.jsonl`, une réponse par ligne | l'exemple fourni, 10 réponses |
| `promptfoo` | le fichier de `promptfoo eval --output resultats.json` | 240 réponses, promptfoo 0.128.0 |
| `deepeval` | le fichier `.json` d'un essai | 60 réponses, DeepEval 4.3.7 |
| `evalscope` | le dossier de sortie, avec `predictions/` et `reviews/` | 60 réponses, EvalScope 1.16.0 |

## Importer

**Étape 1. Essayer avec l'exemple**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/06_importer_resultats.py generique banc-essai/modeles/resultats_exemple.jsonl
```

*Résultat* : deux lignes, une par modèle, avec 3 puis 4 réponses justes sur 5, relues dans Langfuse.

**Étape 2. Importer ses propres résultats**
Remplacer le format et le chemin. Pour un outil absent de la liste, écrire un fichier avec ces clés :

```json
{"outil": "mon-outil", "modele": "chat", "id": "question-1", "question": "…", "reponse": "…", "secondes": 12.5, "jetons_lus": 900, "jetons_ecrits": 40, "notes": {"juste": {"valeur": true, "raison": "…"}}}
```

`secondes`, `jetons_lus`, `jetons_ecrits` et `cout` sont facultatifs.

**Étape 3. Vérifier à l'écran**
*Où* : menu de gauche › « Experiments ».
Écrire `name:*importé*` dans la recherche (pastille 1).

![Experiments, résultats importés](../img/24-recevoir-d-autres-resultats/01-importes.png)
*Écran : Experiments, résultats importés.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | recherche | ne garde que les imports |
| 2 | « Item Count » | nombre de réponses reçues |
| 3 | « Dataset » | rempli quand les identifiants sont ceux d'un jeu déjà présent : l'expérience se compare alors aux autres |

*Résultat* : les scores des autres outils sont retrouvés : 46 et 57 avec promptfoo, 46 avec DeepEval, 57 avec EvalScope ([sortie brute](../../banc-essai/resultats/modeles/import-autres-outils.txt)).

## Bon à savoir

- La date affichée est celle de l'import, pas celle de la mesure.
- La durée d'origine est dans la note « secondes », pas dans la colonne « Latency ».
- Un second import crée une seconde expérience, il ne remplace pas la première.
- Dans l'autre sens, promptfoo sait lire une consigne rangée dans Langfuse (`langfuse://nom@production`), selon [sa documentation](https://www.promptfoo.dev/docs/integrations/langfuse/) ; ce n'est pas essayé ici.

---
*Version décrite : Langfuse 4.105.0, essais du 28 décembre 2026. Détails et preuves : [annexe A7](../annexes/A7-choisir-un-modele.md).*
