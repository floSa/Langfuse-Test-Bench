# 25. Quand choisir Langfuse

> Ce chapitre aide à décider entre Langfuse, MLflow et promptfoo pour choisir puis suivre un modèle.
> **Point de départ** : aucun.
> **Durée** : environ 5 minutes. **Avant** : chapitre 20.
<!-- sans-capture : comparaison -->

## La réponse courte

| Situation | Outil |
|---|---|
| Une application répond déjà à de vraies personnes : il faut voir ce qui se passe, noter, relire à plusieurs | **Langfuse** |
| Changer une consigne en service sans toucher au programme, puis savoir quelle version a répondu | **Langfuse** |
| Des modèles classiques (prévision, classement) et des modèles de langage à suivre au même endroit | **MLflow** |
| Peu de mémoire disponible, un seul service à entretenir | **MLflow** |
| Comparer des consignes et des modèles cet après-midi, sans rien installer de permanent | **promptfoo** |
| Chercher les failles d'une application | **promptfoo** |

Un assemblage raisonnable : promptfoo pour décider avant la mise en service, Langfuse **ou** MLflow pour garder et observer ensuite. Prendre les deux derniers ensemble ferait double emploi.

## Face à face

| | Langfuse 4.105.0 | MLflow 3.19.0 | promptfoo 0.128.0 |
|---|---|---|---|
| Métier | suivre une application en service | garder des essais et des modèles | comparer et attaquer |
| À installer | six conteneurs, environ 2,2 Go de mémoire au repos | un serveur et sa base, environ 0,9 Go au repos dans le banc voisin | un programme Node.js, rien de permanent |
| Comparer des modèles côte à côte | oui, essayé ; bilan limité à 50 questions par page | oui | oui, point fort |
| Correcteur en code | oui, essayé | oui | oui |
| Juge par un modèle, lancé par le serveur sur ce qui arrive | oui, essayé | oui, avec un réglage et de la mémoire en plus | non : il ne surveille pas une application |
| Relecture par des humains | files de relecture, essayé | avis sur une trace | non étudié |
| Consignes versionnées | oui, essayé | oui | des fichiers |
| Modèles classiques, registre, promotion d'un modèle | non | oui, point fort | non |
| Comptes et droits | oui ; droits par projet payants | aucun dans la configuration du banc voisin | aucun dans la version libre |
| Licence | MIT, sauf les dossiers `ee/` | Apache 2.0 | MIT ; appartient à OpenAI |

La colonne Langfuse vient des essais de ce dépôt. Les deux autres viennent des bancs voisins `MLflow-Test-Bench` et `Promptfoo-Test-Bench`, sans essai des trois en parallèle.

## Quand ne pas choisir Langfuse

- **Pour un essai d'une heure.** Six conteneurs pour comparer deux consignes, c'est trop.
- **Pour savoir combien d'utilisateurs une machine supporte.** Il range des durées, il ne simule personne. Prendre EvalScope.
- **Pour mesurer la carte graphique ou l'électricité.** À relever soi-même (chapitre 22).
- **Pour décider seul du modèle.** Il range et compare des notes ; la règle « 54 sur 60 au moins bon passage » reste à calculer à côté.

## Gratuit ou payant

Les fonctions utilisées dans ce manuel sont toutes dans la version libre. La page des prix le dit pour les traces, les jeux de données, les expériences, les juges, les files de relecture, les tableaux de bord et les alertes.

Il faut une licence « Enterprise », dont le prix est sur devis, pour :

| Réservé à la licence | Conséquence sans elle |
|---|---|
| Rôles différents selon le projet | un rôle vaut pour toute l'organisation |
| Étiquettes de consigne protégées | tout membre peut mettre une consigne en production |
| Effacement automatique après une durée | à faire à la main |
| Masquage des données par le serveur | masquer dans l'application, avant l'envoi |
| Journal d'audit | aucune trace de qui a fait quoi |
| Création automatique des comptes (SCIM), API de gestion | comptes créés à la main |
| Personnalisation de l'interface, stockage externe des médias, assistance dédiée | interface et entraide standard |

Pour des données de santé ou de clients, l'effacement automatique, le masquage et l'audit sont les trois manques à peser d'abord.

## Sources

Consultées le 28 décembre 2026 : [prix en auto-hébergement](https://langfuse.com/pricing-self-host), [clé de licence](https://langfuse.com/self-hosting/license-key), [licence du dépôt](https://github.com/langfuse/langfuse/blob/main/LICENSE), [promptfoo avec Langfuse](https://www.promptfoo.dev/docs/integrations/langfuse/).

---
*Version décrite : Langfuse 4.105.0, essais du 28 décembre 2026. Détails et preuves : [annexe A7](../annexes/A7-choisir-un-modele.md).*
