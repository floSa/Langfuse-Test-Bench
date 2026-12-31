# A1. Évaluation : mesures et performances

> **Objet** : dire ce que Langfuse coûte à la machine et à l'agent, et s'il aide vraiment à corriger un agent.
> **Prérequis** : avoir lu le chapitre 01.
> **Version décrite** : Langfuse 4.105.0, bibliothèque Python langfuse 5.3.0, essais du 24 décembre 2026.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation officielle ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : mesures faites sur une seule machine, partagée avec d'autres programmes ; les durées en sont allongées. Les notes des expériences dépendent du modèle.

## Sommaire

- [1. Mesures](#1-mesures)
- [2. Cas négatifs](#2-cas-négatifs)
- [3. Langfuse aide-t-il à corriger un agent ?](#3-langfuse-aide-t-il-à-corriger-un-agent-)
- [4. Ce que consomme chaque façon d'écrire l'agent](#4-ce-que-consomme-chaque-façon-décrire-lagent)
- [5. Fiche de synthèse](#5-fiche-de-synthèse)
- [6. Auto-critique](#6-auto-critique)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Mesures

Script : [`banc.py`](../../banc-essai/langfuse/banc.py). Résultat brut : [`banc-2026-12-24-defaut.json`](../../banc-essai/resultats/langfuse/banc-2026-12-24-defaut.json). Aucun modèle n'est appelé.

| Mesure | Valeur | Statut |
|---|---|---|
| Délai entre l'envoi d'une trace et sa lecture par l'API, médiane de 10 | 0,93 s | [Vérifié] |
| Même délai, valeur la plus haute | 1,37 s | [Vérifié] |
| 1 000 traces envoyées d'un coup, puis toutes lisibles | 0,39 s, puis 6,38 s | [Vérifié] |
| Temps ajouté à une fonction suivie | environ 0,3 ms par appel | [Vérifié] |
| Mémoire, pic additionné des six conteneurs pendant le banc | 3 056 Mo | [Vérifié] |
| Installation, images déjà téléchargées | 94 s | [Vérifié] ([journal](../../banc-essai/resultats/langfuse/installation-2026-12-24.log)) |

Le temps ajouté est négligeable devant un appel au modèle, qui dure ici de 0,6 à 2 secondes.

## 2. Cas négatifs

| Cas provoqué | L'agent répond | Code de sortie | Durée du programme |
|---|---|---|---|
| Adresse où rien n'écoute | oui | 0 | 4,8 s |
| Clé secrète fausse | oui | 0 | 2,5 s |

[Vérifié], même fichier. Langfuse ne fait jamais tomber l'agent, mais l'échec d'envoi ne change pas le code de sortie : une surveillance fondée sur ce code ne verra rien.

## 3. Langfuse aide-t-il à corriger un agent ?

Même agent, même modèle (Qwen3.5-4B quantifié en Q4_K_M, serveur llama.cpp), mêmes six questions. Seule la consigne change. Script : [`14_experience.py`](../../banc-essai/exemples/14_experience.py).

| Consigne | Premier passage | Second passage |
|---|---|---|
| Version 1, d'origine | 1 sur 6 | 1 sur 6 |
| Version 2, « un seul outil à la fois » | 0 sur 6 | 1 sur 6 |
| Version 3, « deux appels, l'un après l'autre » | 6 sur 6 | 6 sur 6 |

[Vérifié] pour la version 3, relancée sur sept questions : 7 sur 7 ([`sorties_verifiees.txt`](../../banc-essai/exemples/sorties_verifiees.txt)). Le premier passage a été supprimé de Langfuse ; le second se lit sur la [capture de comparaison](../img/13-jeux-de-donnees/03-experiences.png).

La formulation des questions compte autant que la consigne : à la question courte « Combien coûte la livraison de la commande… », la version 1 réussissait 6 fois sur 6 (constaté pendant les essais ; ces traces ont été supprimées, à revérifier : [À tester]). Un jeu de données doit reprendre les questions telles que les clients les posent.

La version 3 a été choisie après avoir comparé trois formulations sur ces mêmes six questions. Son score est donc optimiste ; une septième question ajoutée ensuite est aussi réussie, ce qui reste un contrôle très court.

## 4. Ce que consomme chaque façon d'écrire l'agent

| Agent | Appels au modèle | Tokens au total | Réponse |
|---|---|---|---|
| LangGraph | 3 | environ 2 000 | juste sur la capture |
| Deep Agents | 3 | environ 9 000 | juste sur la capture |
| Écrit à la main, consigne 1 | 2 | environ 1 000 | fausse sur la capture |

[Vérifié] sur les captures du [chapitre 05](../manuel/05-brancher-un-agent.md). Une question, un essai affiché par agent ; dans [`sorties_verifiees.txt`](../../banc-essai/exemples/sorties_verifiees.txt), LangGraph donne une fois 12,20 € et une fois 12,50 €. Trois autres essais par agent, avec la même consigne : prix juste 1 fois sur 3 pour LangGraph, 2 sur 3 pour Deep Agents, 0 sur 3 pour l'agent écrit à la main ([`trois-essais-par-agent-2026-12-24.txt`](../../banc-essai/resultats/langfuse/trois-essais-par-agent-2026-12-24.txt)). Aucun n'est fiable avec cette consigne et ce modèle, et trois essais ne permettent pas de les départager. [Vérifié] ce tableau montre un ordre de grandeur, pas un classement des bibliothèques.

## 5. Fiche de synthèse

| Critère | Constat |
|---|---|
| Installation | une commande, six conteneurs |
| Mémoire | environ 2,2 Go au repos, 3 Go en charge légère |
| Brancher un agent | 5 à 6 lignes |
| Retrouver une panne | un filtre |
| Retrouver une erreur silencieuse | lecture de la trace, puis notes et expériences |
| Interface | en anglais seulement |
| Limites de la version gratuite | rôles par projet, journal d'audit, effacement automatique, étiquettes protégées |

## 6. Auto-critique

- Un seul modèle, petit, et une seule tâche.
- Débit mesuré sur 1 000 traces très courtes ; rien n'a été mesuré sur des millions de traces ni sur plusieurs jours.
- Les mesures de mémoire viennent d'une machine chargée par d'autres conteneurs.

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Le banc s'arrête sur « mauvaise instance visée » | `LANGFUSE_BASE_URL` ne vaut pas `http://127.0.0.1:3210` | corriger `banc-essai/exemples/.env` |
| « puis lecture des 1000 » vaut `null` | plus de deux minutes de traitement | libérer de la mémoire et relancer |

## Sources

- Résultats bruts : [`banc-essai/resultats/langfuse/`](../../banc-essai/resultats/langfuse/banc-2026-12-24-defaut.md).
