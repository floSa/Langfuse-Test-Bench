# 19. Glossaire

> Ce chapitre apprend à retrouver le sens d'un mot.
> **Point de départ** : n'importe quel chapitre.
> **Durée** : quelques secondes. **Avant** : rien.

| Mot | Sens |
|---|---|
| Agent | programme qui s'appuie sur un modèle de langage et peut se servir d'outils |
| Alerte (« alert ») | règle qui prévient quand un chiffre dépasse un seuil |
| API | façon dont un programme parle à un autre |
| Automation | dans une alerte, le service à prévenir |
| Baseline | expérience qui sert de référence dans une comparaison |
| Cache (tokens en) | texte déjà lu par le serveur, réutilisé à moindre prix |
| Callback, rappel | objet donné à un agent, prévenu à chaque étape |
| Clé d'API (« API key ») | code secret qui autorise un programme à envoyer ou lire des données |
| Commit message | courte phrase qui dit ce que change une version de consigne |
| Compatible OpenAI | se dit d'un serveur de modèles qui accepte les mêmes demandes que celui d'OpenAI |
| Consigne (« prompt ») | texte qui dit au modèle comment se comporter |
| Conteneur | paquet qui contient un programme et tout ce qu'il lui faut, lancé par Docker |
| CSV, JSON | formats de fichiers : tableau simple, données structurées |
| Décorateur (`@observe`) | ligne posée au-dessus d'une fonction Python pour lui ajouter un comportement |
| Deep Agents | bibliothèque d'agents construite sur LangGraph, avec outils et consigne intégrés |
| Dépôt | dossier de ce manuel, avec ses programmes |
| Empreinte | code qui identifie exactement une version d'image Docker |
| En-tête | information jointe à un envoi, par exemple la clé |
| Environnement | étiquette qui sépare les traces d'essai de celles de l'usage réel |
| Étiquette (« label ») | nom posé sur une version de consigne, par exemple « production » |
| Évaluateur (« evaluator ») | modèle ou programme qui note les réponses tout seul |
| Expérience (« experiment ») | passage d'un jeu de données entier dans l'agent |
| Fichier `.env` | fichier de texte qui contient les réglages et les clés d'un programme |
| File d'annotation (« annotation queue ») | liste de réponses à relire et à noter |
| `flush` | envoi immédiat des traces en attente, avant la fin du programme |
| Generation | étape qui est un appel au modèle |
| Image Docker | modèle à partir duquel un conteneur est créé |
| Jeu de données (« dataset ») | questions et réponses attendues |
| LangGraph | bibliothèque qui fait tourner un agent en boucle |
| Match pattern | règle de reconnaissance d'un nom de modèle, écrite en expression régulière |
| Middleware | étape ajoutée par une bibliothèque autour des appels au modèle |
| Modèle de langage (LLM) | IA qui lit et écrit du texte |
| Note (« score ») | jugement posé sur une réponse |
| Observation | une étape d'une trace |
| OpenTelemetry | norme commune pour envoyer des traces, quel que soit le langage |
| Organisation | groupe de personnes et de projets |
| Outil (« tool ») | fonction que le modèle peut demander à l'agent d'exécuter |
| Playground | page d'essai de consignes |
| Port | numéro qui termine une adresse, ici 3210 |
| Projet | espace d'une application suivie |
| ReAct | méthode où le modèle alterne réflexion et appel d'outil |
| Réseau Docker | lien qui permet à des conteneurs de se joindre par leur nom |
| Sampling | part des réponses traitées, par exemple une sur dix |
| SDK | bibliothèque fournie pour utiliser un service depuis un programme |
| Session | traces d'une même conversation |
| Span | nom donné à une étape ordinaire dans OpenTelemetry |
| Token | morceau de mot ; unité de compte et de prix des modèles |
| Trace | tout ce qui s'est passé pour une question |
| Volume | espace de rangement géré par Docker |
| Webhook | adresse web qu'un service appelle pour prévenir un programme |
| Widget | graphique d'un tableau de bord |
| Worker | programme de Langfuse chargé des tâches de fond |
| WSL2 | le Linux intégré à Windows 11 |

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
