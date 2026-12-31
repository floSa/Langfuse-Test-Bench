# A6. Rapport d'essais

> **Objet** : dire comment le manuel a été vérifié, ce qui a échoué et ce qui n'a pas été essayé.
> **Prérequis** : aucun.
> **Version décrite** : Langfuse 4.105.0, bibliothèque Python langfuse 5.3.0, essais du 24 décembre 2026.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation officielle ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : une version nouvelle sort plusieurs fois par semaine ; les écrans peuvent avoir changé.

## Sommaire

- [1. Méthode](#1-méthode)
- [2. Couverture](#2-couverture)
- [3. Pièges rencontrés](#3-pièges-rencontrés)
- [4. Dépréciations](#4-dépréciations)
- [5. Non testé](#5-non-testé)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Méthode

- L'interface est pilotée par un navigateur automatique qui clique et saisit comme une personne : [`carte.py`](../../banc-essai/langfuse/captures/carte.py) pour l'inventaire des écrans, [`manuel.py`](../../banc-essai/langfuse/captures/manuel.py) pour les étapes.
- Installation, désinstallation et restauration ont été rejouées depuis une copie neuve du dépôt, sous un autre nom de projet Docker : [installation](../../banc-essai/resultats/langfuse/installation-neuve-2026-12-24.txt), [restauration](../../banc-essai/resultats/langfuse/restauration-machine-neuve-2026-12-24.txt).
- Les écrans du chapitre 03 (compte, organisation, projet, clé) ont été capturés lors de la première installation, par des scripts qui n'ont pas été gardés. Les rejouer demande une installation neuve.
- Les exemples de code sont recopiés dans le manuel depuis les fichiers exécutés. Leurs sorties : [`sorties_verifiees.txt`](../../banc-essai/exemples/sorties_verifiees.txt).
- Modèle : Qwen3.5-4B (Q4_K_M), serveur llama.cpp, température 0,2, réflexion coupée ; commande exacte dans [`modele.sh`](../../service/modele.sh). Les réponses varient d'un passage à l'autre.

## 2. Couverture

« Usage » désigne ici une page ou un réglage visible du menu. La [carte de l'interface](carte-interface.md) les liste un à un, avec le chapitre ou la raison de l'absence.

## 3. Pièges rencontrés

| N° | Symptôme | Cause | Correctif | Chapitre |
|---|---|---|---|---|
| 1 | « This dashboard no longer exists. » en choisissant un modèle de tableau ; 87 modèles tarifés au lieu de 269 | au premier lancement, `worker` démarre avant que `web` ait créé les tables ; son remplissage échoue et n'est pas rejoué | redémarrer `worker` une fois ; `installer.sh` le fait | 18 |
| 2 | « connection reset » sur le port 3210 après une recréation des conteneurs | avec deux réseaux, `web` n'écoute que sur l'un d'eux, pas toujours celui du port publié | `HOSTNAME: 0.0.0.0` dans l'override | A4 |
| 3 | l'agent, quelle que soit la bibliothèque, répond un prix faux, sans erreur | le modèle demande les deux outils à la fois et invente le poids | consigne version 3 | 07, 11 |
| 4 | une consigne plus précise ne change rien | le modèle lit la commande puis annonce un prix sans appeler le second outil | mesurer avant de mettre en service | 13 |
| 5 | Langfuse ne joint pas le modèle par `host.docker.internal` | avec Docker installé dans Linux, un serveur qui n'écoute que sur `127.0.0.1` est invisible des conteneurs | mettre le serveur dans un conteneur du réseau `banc-local` | 10 |
| 6 | tokens en cache comptés à zéro | le nom du type d'usage diffère : `input_cached_tokens` (client OpenAI), `input_cache_read` (LangChain) | déclarer les deux prix | 09 |
| 7 | « trace envoyée » alors que rien n'arrive | l'échec d'envoi n'interrompt pas le programme | lire le message d'erreur, vérifier à l'écran | 18 |
| 8 | deux expériences mélangées en une | même nom d'expérience | ajouter l'heure au nom | 13 |
| 9 | l'invitation annonce un courriel qui ne part pas | aucun serveur de courrier | prévenir la personne ; l'inscription avec la même adresse suffit | 15 |
| 10 | connexion impossible depuis `localhost` | `NEXTAUTH_URL` vaut `http://127.0.0.1:3210` | utiliser cette adresse | 02 |

Preuves : [Vérifié] pour les pièges 3 et 7 dans `sorties_verifiees.txt`, le [banc](../../banc-essai/resultats/langfuse/banc-2026-12-24-defaut.json) et les captures. Le nombre de tableaux du piège 1 et le redémarrage automatique figurent au [journal d'installation neuve](../../banc-essai/resultats/langfuse/installation-neuve-2026-12-24.txt). Les pièges 1 (chiffres d'avant), 2, 4 (cause), 5, 6, 8 et 9 ont été constatés pendant les essais, sans fichier de résultat gardé. Le piège 10 vient de la configuration : [À tester].

## 4. Dépréciations

[Source] Les routes `POST /api/public/ingestion`, `/api/public/traces` et `/api/public/sessions` ne sont plus acceptées par une installation neuve en version 4, au profit d'OpenTelemetry et de `/api/public/v2/`. L'écran donne désormais l'identifiant du projet comme `LANGFUSE_PUBLIC_KEY` ; le sort des anciennes clés `pk-lf-…` n'a pas été vérifié. [À tester]

## 5. Non testé

| Point | Raison |
|---|---|
| Installation sur une machine vierge, avec téléchargement complet | les images étaient déjà présentes |
| Windows 11 avec Docker Desktop | la machine d'essai utilise Docker installé dans Linux |
| Adresses de LM Studio, Ollama et vLLM (chapitre 05) | ports habituels de ces outils ; seul llama.cpp a été essayé |
| Changement de version avec beaucoup de données, ou vers une version majeure | essai fait seulement de 4.104.0 à 4.105.0, sur deux traces |
| Versions anciennes de Docker Compose | essais faits avec la 5.7.0 ; le minimum 2.24.4 indiqué au chapitre 02 n'a pas été essayé |
| Envoi réel d'une alerte | ferait sortir des données |
| Topics, Skills, AI Gateway, intégrations | hors du besoin décrit |
| Grand volume, plusieurs semaines d'usage | durée des essais |

Le SDK de capture (Playwright) est figé en 1.66.0, une version avant la dernière, pour réutiliser le navigateur déjà présent.

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Un scénario de capture échoue | libellé changé par une nouvelle version | comparer avec l'inventaire de `banc-essai/resultats/langfuse/captures/carte/` |

## Sources

- [Notes de version](https://github.com/langfuse/langfuse/releases), [documentation](https://langfuse.com/docs), consultées le 24 décembre 2026.
- [Versions relevées](../../banc-essai/resultats/langfuse/versions-2026-12-24.json), [identité du dépôt](../../banc-essai/resultats/langfuse/identite-github-2026-12-24.json).
