# Langfuse : manuel utilisateur

Ce manuel apprend à installer et à utiliser Langfuse 4.105.0, un outil qui montre, étape par étape, ce que font des agents IA. Il s'adresse à un data scientist qui découvre l'outil. Les chapitres 20 à 25 montrent comment choisir un modèle, puis le suivre. La partie 1 se lit dans l'ordre et suffit pour s'en servir ; la partie 2 donne les mesures et les preuves.

| Version décrite | Date des essais | Machine d'essai | Langue de l'interface |
|---|---|---|---|
| Langfuse 4.105.0, version gratuite installée chez soi | 24 et 28 décembre 2026 | AMD Ryzen 5 9600X, 32 Go, RTX 4060 Ti 16 Go, WSL2 | anglais (seule langue proposée) |

## Partie 1. Manuel utilisateur

| N° | Chapitre | Ce qu'on saura faire |
|---|---|---|
| 01 | [Découvrir Langfuse](manuel/01-decouvrir-langfuse.md) | dire si l'outil convient et quelle machine il demande |
| 02 | [Installer Langfuse](manuel/02-installer-langfuse.md) | installer, démarrer, arrêter |
| 03 | [Premiers pas](manuel/03-premiers-pas.md) | créer compte, projet et clé ; se repérer |
| 04 | [Envoyer une première trace](manuel/04-premiere-trace.md) | voir une première trace, sans modèle |
| 05 | [Brancher Langfuse sur un agent](manuel/05-brancher-un-agent.md) | suivre LangGraph, Deep Agents, un agent écrit à la main, tout autre outil |
| 06 | [Lire une trace](manuel/06-lire-une-trace.md) | trouver ce que le modèle a reçu et où passe le temps |
| 07 | [Retrouver une erreur](manuel/07-retrouver-une-erreur.md) | trouver une panne et une erreur silencieuse |
| 08 | [Suivre une conversation](manuel/08-suivre-une-conversation.md) | relier les questions d'une même personne |
| 09 | [Suivre les coûts et les tokens](manuel/09-couts-et-tokens.md) | donner un prix à un modèle, lire les coûts |
| 10 | [Donner un modèle à Langfuse](manuel/10-donner-un-modele.md) | essayer une consigne à l'écran |
| 11 | [Gérer les versions d'une consigne](manuel/11-versions-de-consignes.md) | modifier une consigne sans toucher au programme |
| 12 | [Noter et évaluer les réponses](manuel/12-noter-et-evaluer.md) | noter à la main, par programme, par un modèle juge |
| 13 | [Tester un agent sur un jeu de données](manuel/13-jeux-de-donnees.md) | prouver qu'une consigne est meilleure |
| 14 | [Tableau de bord et alerte](manuel/14-tableaux-de-bord.md) | suivre l'activité d'un coup d'œil |
| 15 | [Comptes, rôles et clés](manuel/15-comptes-et-cles.md) | inviter, donner des droits, supprimer une clé ou des traces |
| 16 | [Sauvegarder, mettre à jour, désinstaller](manuel/16-sauvegarder-mettre-a-jour.md) | protéger et restaurer ses données |
| 17 | [Cas pratiques](manuel/17-cas-pratiques.md) | enchaîner les fonctions sur deux besoins réels |
| 18 | [En cas de problème](manuel/18-en-cas-de-probleme.md) | réparer à partir d'un message |
| 19 | [Glossaire](manuel/19-glossaire.md) | retrouver le sens d'un mot |

### Choisir et suivre un modèle

| N° | Chapitre | Ce qu'on saura faire |
|---|---|---|
| 20 | [Comparer plusieurs modèles](manuel/20-comparer-des-modeles.md) | dire quel est le plus petit modèle qui suffit |
| 21 | [Vérifier un juge](manuel/21-juge-et-relecture.md) | mesurer si un modèle juge mérite confiance, relire ses désaccords |
| 22 | [Donner un coût à un modèle local](manuel/22-cout-d-un-modele-local.md) | compter l'électricité |
| 23 | [Suivre un modèle en service](manuel/23-suivre-en-service.md) | repérer une baisse de qualité sans les bonnes réponses |
| 24 | [Recevoir les résultats d'un autre outil](manuel/24-recevoir-d-autres-resultats.md) | ranger ceux de promptfoo, DeepEval, EvalScope |
| 25 | [Quand choisir Langfuse](manuel/25-quand-choisir-langfuse.md) | décider entre Langfuse, MLflow et promptfoo ; savoir ce qui est payant |

## Partie 2. Évaluation et compléments

| N° | Annexe | Contenu |
|---|---|---|
| A1 | [Évaluation : mesures et performances](annexes/A1-evaluation.md) | délais, mémoire, effet des consignes |
| A2 | [Choisir son matériel](annexes/A2-choisir-son-materiel.md) | mémoire par conteneur, deux configurations |
| A3 | [Automatiser](annexes/A3-automatiser.md) | exemples exécutés, routes de l'API |
| A4 | [Exploitation](annexes/A4-exploitation.md) | sauvegarde, sécurité, fonctions sous licence |
| A5 | [Fonctionnement interne](annexes/A5-fonctionnement-interne.md) | services, ports, chemin d'une trace |
| A6 | [Rapport d'essais](annexes/A6-rapport-d-essais.md) | méthode, pièges, ce qui n'a pas été testé |
| A7 | [Choisir et suivre un modèle](annexes/A7-choisir-un-modele.md) | preuves des chapitres 20 à 25, pièges, non couvert |
| | [Fiche de sortie](annexes/fiche-de-sortie.md) | le résultat du cas commun, sur une page |
| | [Carte de l'interface](annexes/carte-interface.md) | chaque écran et le chapitre qui le couvre |

## Parcours conseillés

| Objectif | Lire |
|---|---|
| Savoir si l'outil convient | 01, puis A1 |
| Suivre son agent au plus vite | 02, 03, 04, 05 |
| Comprendre une mauvaise réponse | 06, 07 |
| Améliorer un agent avec méthode | 11, 12, 13 |
| Choisir un modèle | 25, puis 20 et la fiche de sortie ; 13 si les expériences sont nouvelles |
| Exploiter et dépanner | 15, 16, 18, A4 |

## Ce qui reste ouvert

| Point | Raison | Où c'est suivi |
|---|---|---|
| Windows 11 avec Docker Desktop | la machine d'essai utilise Docker installé dans Linux | [A6](annexes/A6-rapport-d-essais.md#5-non-testé) |
| Changement de version sur un grand volume | essayé seulement de 4.104.0 à 4.105.0, presque sans données | A6 |
| Envoi réel d'une alerte | ferait sortir des données de la machine | A6 |
| Topics, Skills, AI Gateway | hors du besoin décrit | [carte](annexes/carte-interface.md) |
