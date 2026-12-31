# 22. Donner un coût à un modèle local

> Ce chapitre apprend ce que Langfuse calcule seul, et ce qu'il faut lui donner quand le modèle tourne sur sa propre machine.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 10 minutes. **Avant** : chapitre 09.

## Ce qu'il faut savoir

| Mesure | Langfuse la donne seul ? | Ce qu'il faut fournir |
|---|---|---|
| Durée d'un appel | oui | rien, si l'appel passe par la bibliothèque |
| Délai du premier mot | oui, si la réponse arrive mot à mot (`stream=True`) : 0,12 à 0,17 s ici, modèle déjà chargé, réflexion comprise | rien de plus |
| Jetons lus et écrits | oui, si le serveur de modèles les renvoie | sinon, les compter ; Langfuse n'estime plus rien |
| Coût d'un modèle connu | oui, pour une liste de modèles d'OpenAI, Anthropic et Google | rien |
| Coût d'un modèle local | **non** : « no cost » | un prix par jeton, ou le coût calculé soi-même |
| Électricité, mémoire de la carte | **non** | les relever à part, avec `nvidia-smi` |

Un jeton (« token ») est un morceau de mot. Un modèle local n'a pas de tarif, mais il consomme de l'électricité pendant qu'il répond.

## Deux façons de donner un prix

| Façon | Quand la choisir |
|---|---|
| Un prix par jeton, déclaré une fois à l'écran (chapitre 09) | le fournisseur facture au jeton, ou pour comparer avec un tarif en ligne |
| Un coût envoyé avec chaque réponse | l'électricité, qui dépend de la durée et non des jetons |

Un coût envoyé passe toujours avant un prix déclaré.

## Calculer l'électricité

**Étape 1. Relever la puissance**
[`03_comparer_en_direct.py`](../../banc-essai/modeles/03_comparer_en_direct.py) lit la puissance de la carte deux fois par seconde pendant que le modèle répond.

*Résultat*, sur six questions, avec la consigne 3 :

| Modèle | Puissance moyenne en répondant | Carte au repos, modèle chargé |
|---|---|---|
| `chat` | 113,5 W | 24,5 W |
| `gemma-4-e4b` | 114,1 W | 25,3 W |
| `gemma-4-26b-lite` | 111,5 W | 31,0 W |

La puissance est presque la même pour les trois : c'est la durée qui fait la différence de coût.

Cette puissance est ensuite appliquée aux réponses de l'application du chapitre 20, dont la durée comprend aussi les requêtes à la base. Le coût obtenu est donc une **estimation**, plutôt haute.

**Étape 2. Convertir**
Le calcul tient en une ligne : puissance × durée × prix du kilowattheure.

```python
def dollars(modele, secondes):
    return watts(modele) * secondes / 3_600_000 * EUROS_PAR_KWH * DOLLARS_PAR_EURO
```

Prix retenu : 0,1985 € par kilowattheure, taxes comprises ([EDF, Tarif Bleu, option Base, 9 kVA, 1er août 2026](https://particulier.edf.fr/fr/accueil/guide-energie/electricite/prix-kwh-electricite.html)). Langfuse n'affiche que des dollars et ne convertit rien : le programme applique 1,0695 dollar pour un euro, cours du 24 décembre 2026.

**Étape 3. Envoyer le coût avec la réponse**

```python
lf.start_observation(name="prix", as_type="generation", model=nom, usage_details=jetons, cost_details={"total": dollars("chat", 12.6)})
```

**Étape 4. Voir les trois cas**
La même question moyenne de `chat` est envoyée trois fois : sans prix, avec un prix par jeton, avec un coût. Le modèle « demo-prix-par-jeton » se déclare à l'écran comme au chapitre 09, avec 0.0000001 en entrée et 0.0000004 en sortie.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/prix.py
```

*Résultat* ([sortie brute](../../banc-essai/resultats/modeles/prix.txt)) :

| Envoi | Coût affiché |
|---|---|
| sans prix | aucun |
| prix par jeton | 0,003226 $ |
| coût d'électricité envoyé | 0,000084 $, soit 0,006 $ pour 60 réponses (909 s à 113,5 W) |

Les deux coûts sont égaux au calcul fait à la main. Le prix par jeton est inventé pour l'exemple.

## Lire le coût

*Où* : menu de gauche › « Tracing », recherche `name:prix`.
Comparer la colonne « Cost ($) » (pastille 2) des trois lignes. La colonne « Provided Model Name » dit laquelle est laquelle.

![Tracing, trois façons de donner un prix](../img/22-cout-d-un-modele-local/01-trois-couts.png)
*Écran : Tracing, trois façons de donner un prix.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | recherche | ne garde que les trois envois |
| 2 | « Cost ($) » | vide sans prix |

## Bon à savoir

- La puissance relevée est celle de toute la carte. Le reste de l'ordinateur n'est pas compté, ni l'électricité au repos, ni le prix d'achat.
- **Un modèle qui réfléchit avant de répondre fausse « output ».** Langfuse range ses jetons de réflexion à part : un appel de 200 jetons écrits a affiché `output` à 0 et `output_reasoning_tokens` à 200. Un prix par jeton posé sur « output » seul les oublierait. Lire « total », ou additionner les lignes `output…`.
- Pour comparer un modèle local et un modèle en ligne, le coût seul trompe : ajouter l'achat de la machine et le temps d'entretien.
- Les programmes ne peuvent pas déclarer un prix avec une clé « Developer » : l'API répond 403. L'écran, lui, le permet.

---
*Version décrite : Langfuse 4.105.0, essais du 28 décembre 2026. Détails et preuves : [annexe A7](../annexes/A7-choisir-un-modele.md).*
