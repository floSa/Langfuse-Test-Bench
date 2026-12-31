# 10. Donner un modèle à Langfuse

> Ce chapitre apprend à relier Langfuse à un serveur de modèles et essayer une consigne sans écrire de programme.
> **Point de départ** : la page « Settings » du projet.
> **Durée** : environ 10 minutes. **Avant** : chapitre 05.

## Ce qu'il faut savoir

Jusqu'ici, les agents parlaient au modèle et Langfuse se contentait d'enregistrer. Deux fonctions de Langfuse appellent elles-mêmes un modèle : le « Playground », un banc d'essai de consignes, et le modèle juge du chapitre 12. Il faut leur indiquer un serveur.

Langfuse tourne dans un conteneur. Pour lui, `127.0.0.1` désigne le conteneur, pas l'ordinateur. L'adresse à donner dépend donc de l'endroit où tourne le modèle :

| Où tourne le modèle | Adresse à écrire dans Langfuse |
|---|---|
| fournisseur en ligne | l'adresse de sa documentation |
| conteneur relié au réseau Docker `banc-local` | `http://nom-du-conteneur:port/v1` |
| programme de l'ordinateur, avec Docker Desktop | `http://host.docker.internal:port/v1` |
| programme de l'ordinateur, avec Docker installé directement dans Linux | `http://host.docker.internal:port/v1`, à condition que le programme n'écoute pas seulement sur `127.0.0.1` |

Par sécurité, Langfuse refuse d'appeler une adresse privée non autorisée. L'installation autorise `host.docker.internal` et `banc-modele`, le nom du conteneur des essais. Pour un autre nom, l'ajouter à la ligne `LANGFUSE_LLM_CONNECTION_WHITELISTED_HOST` du fichier `donnees/langfuse/.env`, puis lancer `service/demarrer.sh`.

## Créer la connexion

**Étape 1. Ouvrir la page des connexions**
*Où* : menu de gauche › « Settings » › « LLM Connections ».
Cliquer sur « Project Connection » (pastille 2).

![Project Settings, LLM Connections](../img/10-donner-un-modele/01-connexions.png)
*Écran : Project Settings, LLM Connections.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « LLM Connections » | serveurs de modèles que Langfuse peut appeler |
| 2 | « Project Connection » | ajoute un serveur pour ce projet seulement |

*Résultat* : la fenêtre « New LLM connection » s'ouvre.

**Étape 2. Remplir la première partie**
*Où* : fenêtre « New LLM connection ».
Remplir les champs, puis cliquer sur « Show advanced settings » (pastille 4).

![New LLM connection, première partie](../img/10-donner-un-modele/02-nouvelle-connexion.png)
*Écran : New LLM connection, première partie.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « LLM adapter » | le langage du serveur ; `openai` pour tout serveur compatible |
| 2 | « Provider name » | nom libre, par exemple `modele-local` |
| 3 | « API Key » | clé du serveur ; n'importe quel mot s'il n'en demande pas |
| 4 | « Hide advanced settings » | replie les réglages ; affiche « Show advanced settings » tant qu'ils sont repliés |
| 5 | « API Base URL » | l'adresse ; choisir « Custom URL » dans la liste |

**Étape 3. Indiquer l'adresse et le modèle**
*Où* : même fenêtre, plus bas.
Écrire l'adresse et le nom du modèle, couper les modèles par défaut, puis cliquer sur « Create connection » (pastille 4).

![New LLM connection, seconde partie](../img/10-donner-un-modele/03-adresse-et-modele.png)
*Écran : New LLM connection, seconde partie.*

Si aucun champ n'apparaît sous « Custom models », cliquer sur « Add custom model name ».

L'adresse de l'image, `http://banc-modele:8080/v1`, est celle du serveur lancé par `service/modele.sh` (chapitre 05), vue depuis Langfuse. Pour un autre serveur, prendre l'adresse du tableau au début de ce chapitre.

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Custom URL » | adresse du serveur, avec `/v1` à la fin |
| 2 | « Custom models » | nom exact du modèle |
| 3 | « Enable default models » | à couper : sinon la liste propose des modèles d'OpenAI que ce serveur n'a pas |
| 4 | « Create connection » | essaie la connexion, puis l'enregistre |

*Résultat* : la connexion apparaît dans la liste.

**Étape 4. Vérifier**
*Où* : page « LLM Connections ».
Relire l'adresse.

![LLM Connections, connexion créée](../img/10-donner-un-modele/04-connexion-creee.png)
*Écran : LLM Connections, connexion créée.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « modele-local » | la connexion créée |

## Essayer une consigne

**Étape 1. Écrire les messages**
*Où* : menu de gauche › « Playground ».
Choisir le modèle, écrire la consigne et la question. Une partie variable s'écrit entre doubles accolades : `{{poids}}`. Textes de l'exemple :

```text
System : Tu es l'assistant de l'Atelier Vélo. Réponds en une phrase.
User   : Quelle pression pour un pneu de 32 mm, pour un cycliste de {{poids}} kg ?
```

![Playground](../img/10-donner-un-modele/05-playground.png)
*Écran : Playground.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « modele-local: qwen3.5-4b » | le modèle essayé |
| 2 | « System » | la consigne |
| 3 | « User » | la question, avec sa variable |
| 4 | « Variables » | valeurs des variables |
| 5 | « Submit » | envoie au modèle |

**Étape 2. Donner une valeur à la variable**
*Où* : « Playground » › « Variables ».
Écrire 80, puis cliquer hors du cadre.

![Playground, Variables](../img/10-donner-un-modele/06-variable.png)
*Écran : Playground, Variables.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « poids » | remplacera `{{poids}}` dans la question |

**Étape 3. Lancer l'essai**
*Où* : bas de la page.
Cliquer sur « Submit » et attendre la réponse.

![Playground, réponse](../img/10-donner-un-modele/07-reponse.png)
*Écran : Playground, réponse.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Output » | la réponse du modèle |
| 2 | « Save as prompt » | enregistre la consigne (chapitre 11) |
| 3 | « New split window » | ouvre un second essai à côté, pour comparer deux consignes ou deux modèles |

*Résultat* : la réponse s'affiche. Son contenu vient du modèle : une pression de pneu donnée par un petit modèle se vérifie avant de s'en servir.

## En cas de problème

« The model returned no output » : le serveur est éteint ou l'adresse n'est pas joignable depuis Langfuse. Voir le [chapitre 18](18-en-cas-de-probleme.md).

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
