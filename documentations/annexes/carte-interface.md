# Carte de l'interface

Liste de contrôle de la couverture du manuel : chaque page, menu, onglet, fenêtre et réglage visible de l'interface de Langfuse 4.105.0, avec le chapitre de la partie 1 qui l'explique. Relevé le 24 décembre 2026 par Playwright, une fois connecté (scripts de `banc-essai/langfuse/captures/`, texte et inventaire de chaque page dans `banc-essai/resultats/langfuse/captures/carte/`). Une capture de repérage par page est gardée dans `../img/carte/`.

## Pages

| Page ou menu | Chemin d'accès | Éléments (boutons, onglets, réglages) | Manuel qui le couvre |
|---|---|---|---|
| Connexion, inscription | adresse de Langfuse | Email, Password, Sign in, Sign up, forgot password | [03](../manuel/03-premiers-pas.md), [18](../manuel/18-en-cas-de-probleme.md) |
| Setup | première connexion | Organization name, AI powered features, Project name | [03](../manuel/03-premiers-pas.md) |
| Menu principal | toutes les pages | organisation, projet, entrées du menu, compte | [03](../manuel/03-premiers-pas.md) |
| Go to... | menu › Go to..., Ctrl K | recherche d'une page | [03](../manuel/03-premiers-pas.md) (cité) |
| Home | menu › Home | période, environnement, Traces, Model costs, Model Usage, Scores | [09](../manuel/09-couts-et-tokens.md) |
| Home, modifier la page | Home › crayon | choix et disposition des cadres | Non couvert : même principe que les tableaux de bord |
| Dashboards | menu › Dashboards | New dashboard, modèles, tableau vide, Add widget | [14](../manuel/14-tableaux-de-bord.md) |
| Widgets | Dashboards › Widgets | liste des graphiques | Non couvert : même éditeur que depuis un tableau (chapitre 14) |
| Tracing, liste | menu › Tracing | recherche, période, filtres, colonnes | [04](../manuel/04-premiere-trace.md), [07](../manuel/07-retrouver-une-erreur.md) |
| Tracing, export | Tracing › flèche vers le bas | CSV, JSON, JSONL | [16](../manuel/16-sauvegarder-mettre-a-jour.md) |
| Tracing, sélection | Tracing › cases | Delete Traces ; Add to Dataset, Add to Annotation Queue et Evaluate en lot cités sur l'image seulement | [15](../manuel/15-comptes-et-cles.md) |
| Tracing, Chart, My Views, Ask AI | Tracing | graphique, vues enregistrées, aide à l'écriture d'un filtre | Non couvert : confort ; Ask AI demande un modèle d'administration |
| Trace | Tracing › une ligne | Tree, Timeline, Graph, Messages, Preview, Metadata, Log View | [06](../manuel/06-lire-une-trace.md) |
| Trace, actions | haut d'une trace | Add to, Annotate, Comment | [12](../manuel/12-noter-et-evaluer.md), [13](../manuel/13-jeux-de-donnees.md) |
| Trace, partage public | trois points d'une trace | lien public | Non couvert : risque signalé au chapitre 15, non essayé |
| Sessions | menu › Sessions | liste, conversation, Messages | [08](../manuel/08-suivre-une-conversation.md) |
| Users | menu › Users | liste, page d'une personne | [08](../manuel/08-suivre-une-conversation.md) |
| Topics (BETA) | menu › Topics | regroupement par sujet | Non couvert : fonction en essai, demande un modèle |
| Alerts | menu › Alerts | règle, seuil, aperçu, automation | [14](../manuel/14-tableaux-de-bord.md) (jusqu'au choix du destinataire) |
| Skills | menu › Skills | fiches d'instructions pour agents | Non couvert : hors du besoin décrit |
| Prompts | menu › Prompts | versions, étiquettes, comparaison, Metrics | [11](../manuel/11-versions-de-consignes.md) |
| Prompts, Automations, Export, Import, Duplicate | Prompts | échanges de fichiers et déclencheurs | Non couvert : usage avancé |
| Playground | menu › Playground | modèle, messages, variables, réponse, seconde fenêtre | [10](../manuel/10-donner-un-modele.md) |
| Playground, Tools et Schema | Playground | outils et format de sortie | Non couvert : un agent réel se teste avec les expériences |
| Scores | menu › Scores | liste, valeur, commentaire | [12](../manuel/12-noter-et-evaluer.md) |
| Scores, Analytics | Scores › Analytics | comparaison de notes | Non couvert : cité au chapitre 12, trop peu de notes pour une démonstration |
| Evaluators | menu › Evaluators | LLM-as-a-judge, essai, mise en service, Rules | [12](../manuel/12-noter-et-evaluer.md), [21](../manuel/21-juge-et-relecture.md) |
| Evaluators, Code et Decision model | New evaluator | juge écrit en code, modèle de décision | [23](../manuel/23-suivre-en-service.md) pour le code ; « Decision model » non couvert : demande un modèle spécialisé |
| Human annotation | menu › Human annotation | file, notes demandées, relecture | [12](../manuel/12-noter-et-evaluer.md) |
| Datasets | menu › Datasets | jeu, questions, New item, Upload CSV | [13](../manuel/13-jeux-de-donnees.md) (Upload CSV cité) |
| Experiments | menu › Experiments | liste, courbe, Compare | [13](../manuel/13-jeux-de-donnees.md), [20](../manuel/20-comparer-des-modeles.md) |
| Run experiment | Experiments › Run experiment | expérience sans programme, webhook | Non couvert : ne fait pas tourner l'agent ; expliqué au chapitre 13 |
| AI Gateway | menu › AI Gateway | passerelle vers les modèles | Non couvert : service non installé |
| Réglages du projet, General | Settings › General | nom, transfert, suppression | [16](../manuel/16-sauvegarder-mettre-a-jour.md) |
| API Keys | Settings › API Keys | création, permissions, suppression | [03](../manuel/03-premiers-pas.md), [15](../manuel/15-comptes-et-cles.md) |
| MCP & CLI | Settings › MCP & CLI | accès pour assistants de code | Non couvert : destiné aux assistants de code |
| LLM Connections | Settings › LLM Connections | connexion à un modèle | [10](../manuel/10-donner-un-modele.md) |
| Model Definitions | Settings › Model Definitions | modèles et prix ; Test Model Match non essayé | [09](../manuel/09-couts-et-tokens.md) |
| Scores Configs | Settings › Scores Configs | types de notes | [12](../manuel/12-noter-et-evaluer.md) |
| Members | Settings › Members | invitation, rôles | [15](../manuel/15-comptes-et-cles.md) |
| Groups | Settings › Groups | groupes | Non couvert : licence commerciale |
| Integrations | Settings › Integrations | PostHog, Mixpanel, Slack, stockage externe des médias, appels web | Non couvert : relient Langfuse à des services extérieurs |
| Exports | Settings › Exports | fichiers préparés | [16](../manuel/16-sauvegarder-mettre-a-jour.md) |
| Batch Actions | Settings › Batch Actions | suivi des actions groupées | Non couvert : simple journal |
| Audit Logs | Settings › Audit Logs | journal des actions | Non couvert : licence commerciale |
| Notifications | Settings › Notifications | courriels de mention, canaux (webhook et autres) | Non couvert : aucun serveur de courrier ; envoi extérieur non essayé |
| Réglages de l'organisation, General | Organization Settings › General | nom, AI Features, Public sharing, suppression | [15](../manuel/15-comptes-et-cles.md) (partage), [03](../manuel/03-premiers-pas.md) (AI Features) |
| Feature Previews | Organization Settings › Feature Previews | essais de nouveaux écrans | Non couvert : change à chaque version |
| LLM Connections, Models, Topics de l'organisation | Organization Settings › … | réglages communs à tous les projets ; pour Topics, limites de la fonction | Non couvert : ceux du projet suffisent |
| Members de l'organisation | Organization Settings › Members | changement de rôle | [15](../manuel/15-comptes-et-cles.md) |
| Groups de l'organisation | Organization Settings › Groups | groupes | Non couvert : licence commerciale |
| Usage | Organization Settings › Usage | volume enregistré, par projet | Non couvert : utile surtout à la version en ligne |
| Réglages du compte | nom en bas à gauche | nom, mot de passe, sessions, suppression | Non couvert : mot de passe expliqué au chapitre 15 ; le reste se comprend seul |

## Bilan

53 pages et réglages relevés : 30 couverts par un chapitre, 23 non couverts, avec la raison.
