# 03. Premiers pas

> Ce chapitre apprend à créer son compte, son projet et sa clé, et se repérer dans l'écran.
> **Point de départ** : la page de connexion, à l'adresse `http://127.0.0.1:3210`.
> **Durée** : environ 10 minutes. **Avant** : chapitre 02.

## Ce qu'il faut savoir

Langfuse range tout sur deux niveaux. Une **organisation** regroupe des personnes : une équipe, une entreprise. Elle contient des **projets**, un par application suivie. Chaque projet a ses traces et ses clés.

Tant que l'adresse n'est ouverte que sur l'ordinateur, le compte ne sert qu'à soi. Il reste obligatoire.

## Créer le compte

**Étape 1. Demander un compte**
*Où* : page de connexion, en bas.
Cliquer sur « Sign up » (pastille 1).

![Sign in to your account](../img/03-premiers-pas/01-connexion.png)
*Écran : Sign in to your account.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Sign up » | ouvre le formulaire d'inscription |

*Résultat* : la page « Create new account » s'affiche.

**Étape 2. Remplir le formulaire**
*Où* : page « Create new account ».
Remplir les trois champs, puis cliquer sur « Sign up » (pastille 4). L'adresse électronique sert d'identifiant ; aucun message n'est envoyé.

![Create new account](../img/03-premiers-pas/02-creer-compte.png)
*Écran : Create new account.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Name » | nom affiché dans Langfuse |
| 2 | « Email » | identifiant de connexion |
| 3 | « Password » | mot de passe ; en choisir un long et le noter |
| 4 | « Sign up » | crée le compte et connecte |

*Résultat* : une page propose une lettre d'information.

**Étape 3. Passer la lettre d'information**
*Où* : page « Stay up to date ».
Cliquer sur « Skip » (pastille 1). « Subscribe » transmettrait l'adresse à l'éditeur.

![Stay up to date](../img/03-premiers-pas/03-abonnement.png)
*Écran : Stay up to date.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Skip » | continue sans s'abonner |

*Résultat* : l'écran « Setup » demande une organisation.

## Créer l'organisation et le projet

**Étape 1. Nommer l'organisation**
*Où* : écran « Setup », étape « 1. Create Organization ».
Écrire « Atelier Vélo », désactiver l'interrupteur (pastille 2), puis cliquer sur « Create ».

![Setup, création de l'organisation](../img/03-premiers-pas/04-organisation.png)
*Écran : Setup, création de l'organisation.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Organization name » | nom de l'équipe ou de l'entreprise |
| 2 | « Enable AI powered features » | activé au départ ; autorise Langfuse à envoyer des données du projet au modèle choisi par l'administrateur, pour ses fonctions d'assistance. À couper si ce n'est pas voulu |
| 3 | « Create » | crée l'organisation |

*Résultat* : l'étape « 2. Create Project » s'affiche.

**Étape 2. Nommer le projet**
*Où* : écran « Setup », étape « 2. Create Project ».
Écrire « assistant-atelier », puis cliquer sur « Create » (pastille 2).

![Setup, création du projet](../img/03-premiers-pas/05-projet.png)
*Écran : Setup, création du projet.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Project name » | nom de l'application suivie |
| 2 | « Create » | crée le projet |

*Résultat* : la page « Tracing » du projet s'ouvre, encore vide.

## Se repérer dans l'écran

**Étape 1. Repérer les zones**
*Où* : n'importe quelle page du projet.
Regarder les six zones ; le menu de gauche reste le même partout.

![page Tracing d'un projet neuf](../img/03-premiers-pas/06-ecran-general.png)
*Écran : page Tracing d'un projet neuf.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Atelier Vélo » | l'organisation ; le menu permet d'en changer |
| 2 | « assistant-atelier » | le projet ; le menu permet d'en changer |
| 3 | « Home » | chiffres d'ensemble du projet |
| 4 | « Tracing » | liste des traces : la page la plus utilisée |
| 5 | « Settings » | réglages du projet : clés, modèles, membres |
| 6 | nom de la personne et version | menu du compte : thème clair ou sombre, déconnexion |

Les autres entrées du menu, de haut en bas :

| Groupe | Entrée | À quoi elle sert | Chapitre |
|---|---|---|---|
| | « Go to... » | chercher une page par son nom (touches Ctrl et K) | |
| | « Dashboards » | tableaux de bord | 14 |
| Observability | « Sessions », « Users » | conversations et personnes | 08 |
| Observability | « Topics » | regroupement automatique par sujet, encore en essai (« BETA ») | non couvert |
| Observability | « Alerts » | alertes | 14 |
| Context management | « Skills » | fiches d'instructions pour agents | non couvert |
| Context management | « Prompts » | versions des consignes | 11 |
| Evaluation | « Playground » | essai de consignes | 10 |
| Evaluation | « Scores », « Evaluators », « Human annotation » | notes | 12 |
| Evaluation | « Datasets », « Experiments » | jeux de données et expériences | 13 |
| Infrastructure | « AI Gateway » | passerelle vers les modèles, non installée ici | non couvert |

## Créer une clé

Un programme a besoin de trois valeurs pour envoyer ses traces : une clé secrète, l'identifiant du projet et l'adresse de Langfuse.

**Étape 1. Ouvrir la page des clés**
*Où* : menu de gauche › « Settings » › « API Keys ».
Cliquer sur « Create new API keys » (pastille 2). La liste peut déjà contenir « onboarding-setup-key », une clé créée par l'écran d'accueil de Langfuse ; le chapitre 15 montre comment la supprimer.

![Project Settings, API Keys](../img/03-premiers-pas/07-cles.png)
*Écran : Project Settings, API Keys.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « API Keys » | page des clés du projet |
| 2 | « Create new API keys » | ouvre la fenêtre de création |

*Résultat* : la fenêtre « Create API key » s'ouvre.

**Étape 2. Nommer la clé**
*Où* : fenêtre « Create API key ».
Écrire « agents-de-camille », laisser le reste, puis cliquer sur « Create API key » (pastille 4).

![Create API key](../img/03-premiers-pas/08-creer-cle.png)
*Écran : Create API key.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Name » | nom qui dira plus tard à quoi sert la clé |
| 2 | « Expiration » | date de fin ; « No expiration » : jamais |
| 3 | « Permissions » | ce que la clé autorise ; « Developer » suffit pour tout ce manuel, mais pas pour supprimer des traces |
| 4 | « Create API key » | crée la clé |

*Résultat* : la clé s'affiche, en partie masquée.

**Étape 3. Ouvrir le fichier qui recevra la clé**
Laisser la fenêtre de Langfuse ouverte. Dans le terminal, depuis le dossier du dépôt :

```bash
cp banc-essai/exemples/.env.example banc-essai/exemples/.env
```

```bash
nano banc-essai/exemples/.env
```

*Résultat* : un petit éditeur de texte s'ouvre. Il s'utilise au clavier : flèches pour se déplacer, clic droit ou Ctrl+Maj+V pour coller, Ctrl+O puis Entrée pour enregistrer, Ctrl+X pour quitter.

**Étape 4. Copier la clé**
*Où* : fenêtre « API Keys ».
Cliquer sur l'icône de copie (pastille 1), la coller dans le fichier à la place de l'exemple `sk-lf-...`, et seulement ensuite cliquer sur « Done ». La clé secrète n'est montrée qu'une fois.

![API Keys, clé créée](../img/03-premiers-pas/09-cle-creee.png)
*Écran : API Keys, clé créée.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | icône de deux feuilles, à droite de la clé | copie la clé secrète complète |
| 2 | « Set your environment variables » | les trois lignes à donner au programme |
| 3 | « Done » | ferme la fenêtre ; la clé ne sera plus visible |

L'image vient d'un projet plus avancé : le nombre de clés et de permissions peut différer.

## Donner la clé aux programmes

**Étape 1. Compléter le fichier**
Dans le même fichier, remplacer aussi `identifiant-du-projet`, vérifier les trois lignes, puis enregistrer :

```text
LANGFUSE_SECRET_KEY=la clé copiée, qui commence par sk-lf-
LANGFUSE_PUBLIC_KEY=la valeur de LANGFUSE_PUBLIC_KEY dans le cadre « .env », en haut de la page « API Keys »
LANGFUSE_BASE_URL=http://127.0.0.1:3210
```

Dans cette version, la valeur de `LANGFUSE_PUBLIC_KEY` est l'identifiant du projet, et non plus un code qui commence par `pk-lf-`. Ne pas recopier la colonne « Public Key » du tableau : elle montre encore l'ancien code.

*Résultat* : le fichier contient les trois valeurs. Les lignes qui commencent par `LLM_` servent au chapitre 05.

## En cas de problème

Clé perdue avant d'avoir été copiée : en créer une autre et supprimer la première ([chapitre 15](15-comptes-et-cles.md)).

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
