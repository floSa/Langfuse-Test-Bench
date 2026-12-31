# 09. Suivre les coûts et les tokens

> Ce chapitre apprend à donner à Langfuse le prix d'un modèle et lire ce que coûte chaque réponse.
> **Point de départ** : la page « Settings » du projet.
> **Durée** : environ 10 minutes. **Avant** : chapitre 05.

## Ce qu'il faut savoir

Langfuse reçoit le nombre de tokens de chaque appel et le multiplie par un prix. Il connaît déjà les prix des modèles les plus répandus. Pour un modèle local ou peu connu, il affiche « no cost » jusqu'à ce qu'on lui donne un prix.

Un modèle qui tourne sur sa propre machine n'a pas de tarif. On peut lui donner un prix fictif, pour comparer deux façons de faire. Les prix de ce chapitre sont fictifs.

Le calcul se fait à l'arrivée de la trace : les traces déjà enregistrées restent sans prix.

## Déclarer un modèle et ses prix

**Étape 1. Ouvrir la page des modèles**
*Où* : menu de gauche › « Settings » › « Model Definitions ».
Cliquer sur « Add Model Definition » (pastille 2).

![Project Settings, Model Definitions](../img/09-couts-et-tokens/01-modeles.png)
*Écran : Project Settings, Model Definitions.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Model Definitions » | liste des modèles dont le prix est connu |
| 2 | « Add Model Definition » | ouvre la fenêtre de création |

*Résultat* : la fenêtre « Create Model » s'ouvre.

**Étape 2. Nommer le modèle**
*Où* : fenêtre « Create Model ».
Remplir les deux premiers champs, puis cliquer sur « OpenAI » (pastille 3) pour préparer la liste des prix.

![Create Model, nom](../img/09-couts-et-tokens/02-nouveau-modele.png)
*Écran : Create Model, nom.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Model Name » | nom affiché |
| 2 | « Match pattern » | règle qui reconnaît le nom du modèle dans les traces ; pour un nom exact, écrire `(?i)^(qwen3.5-4b)$` en remplaçant le nom |
| 3 | « OpenAI » | ajoute les lignes de prix habituelles |

**Étape 3. Saisir les prix**
*Où* : même fenêtre, partie « Prices ».
Écrire le prix d'**un** token, et non d'un million : 0,10 $ par million s'écrit `0.0000001`. Ajouter la dernière ligne avec « Add Price », puis cliquer sur « Submit » (pastille 5). Prix inventés pour l'exemple :

```text
input                     0.0000001
output                    0.0000004
input_cached_tokens       0.00000002
output_reasoning_tokens   0.0000004
input_cache_read          0.00000002
```

![Create Model, prix](../img/09-couts-et-tokens/03-prix.png)
*Écran : Create Model, prix.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « input » | prix d'un token envoyé |
| 2 | « output » | prix d'un token produit |
| 3 | « input_cached_tokens » | prix d'un token déjà connu du serveur, nom employé par le client OpenAI |
| 4 | « input_cache_read » | la même chose, nom employé par LangChain, donc par LangGraph et Deep Agents |
| 5 | « Submit » | enregistre le modèle |

*Résultat* : le modèle apparaît dans la liste.

Les noms de cette liste doivent être exactement ceux des traces. S'il manque une ligne, les tokens correspondants comptent pour zéro, sans avertissement.

## Lire un coût

**Étape 1. Envoyer de nouvelles traces**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/exemples/07_agent_maison_suivi.py
```

**Étape 2. Ouvrir le détail**
*Où* : « Tracing » › nouvelle ligne « agent-maison » › pleine page › premier « OpenAI-generation ».
Passer la souris sur le montant (pastille 2).

![trace, détail du coût](../img/09-couts-et-tokens/04-detail-du-cout.png)
*Écran : trace, détail du coût.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « OpenAI-generation » | l'appel, avec son coût exact : 0,000041 $ |
| 2 | « $0.00 » | le même coût, arrondi ; le survol ouvre le détail |
| 3 | « Input cost » | part des tokens envoyés |
| 4 | « Output cost » | part des tokens produits |

*Résultat* : ici, les tokens produits pèsent 77 % du coût, alors qu'ils sont bien moins nombreux.

## Lire les totaux

**Étape 1. Ouvrir l'accueil**
*Où* : menu de gauche › « Home ».
Choisir la période (pastille 2), puis lire les cadres.

![Home](../img/09-couts-et-tokens/05-accueil.png)
*Écran : Home.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Home » | chiffres d'ensemble du projet |
| 2 | « Past 1 day » | période |
| 3 | « Traces » | nombre de traces, par nom |
| 4 | « Model costs » | coût par modèle |
| 5 | « Model Usage » | coût et tokens au fil du temps |
| 6 | « Usage by type » | tokens par type : envoyés, en cache, produits |

*Résultat* : on voit le coût total de la période et l'agent le plus utilisé.

## Bon à savoir

Un petit montant s'affiche « $0.00 » dans l'en-tête d'une trace. L'arbre et la page « Home » donnent la valeur exacte.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
