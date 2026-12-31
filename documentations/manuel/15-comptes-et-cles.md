# 15. Gérer les comptes, les rôles et les clés

> Ce chapitre apprend à inviter une personne, choisir ses droits, supprimer une clé et effacer des traces.
> **Point de départ** : la page « Settings » du projet, avec le compte qui a créé l'organisation.
> **Durée** : environ 15 minutes. **Avant** : chapitre 03.

> **Attention** : supprimer une clé coupe tout de suite les programmes qui l'utilisent ; effacer des traces est définitif.

## Ce qu'il faut savoir

Un rôle s'applique à toute l'organisation, donc à tous ses projets :

| Rôle | Ce qu'il permet |
|---|---|
| « Owner » | tout, y compris supprimer l'organisation |
| « Admin » | lire et modifier tout le reste |
| « Member » | travailler dans les projets |
| « Viewer » | lire seulement |
| « None » | rien |

Donner un rôle différent selon le projet demande une licence commerciale : la colonne « Project Role » affiche « N/A on plan ». Sans licence, on sépare deux équipes en créant deux organisations. Les groupes et le journal des actions (« Audit Logs ») sont aussi réservés à la licence, tout comme le masquage des données par le serveur.

## Inviter une personne

**Étape 1. Ouvrir la page des membres**
*Où* : menu de gauche › « Settings » › « Members ».
Cliquer sur « Add new member » (pastille 2).

![Project Settings, Members](../img/15-comptes-et-cles/01-membres.png)
*Écran : Project Settings, Members.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Members » | personnes qui ont accès |
| 2 | « Add new member » | ouvre l'invitation |
| 3 | « Organization Role » | rôle dans toute l'organisation |
| 4 | « Project Role » | rôle propre au projet : licence commerciale |

**Étape 2. Envoyer l'invitation**
*Où* : fenêtre « Invite your team ».
Choisir le rôle, écrire l'adresse, puis cliquer sur « Send invites » (pastille 3).

![Invite your team](../img/15-comptes-et-cles/02-inviter.png)
*Écran : Invite your team.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Invite as » | rôle donné |
| 2 | « Email addresses » | une ou plusieurs adresses |
| 3 | « Send invites » | enregistre l'invitation |

**Étape 3. Voir l'invitation en attente**
*Où* : page « Members », tableau du bas.
Vérifier l'adresse. La fenêtre annonce un courriel, mais aucun ne part : cette installation n'a pas de serveur de courrier.

![Members, Membership Invites](../img/15-comptes-et-cles/02b-invitation-en-attente.png)
*Écran : Members, Membership Invites.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Membership Invites » | invitations en attente |
| 2 | adresse | la personne invitée |
| 3 | « MEMBER » | rôle qu'elle recevra |

*Résultat* : prévenir la personne soi-même. Elle ouvre Langfuse, clique sur « Sign up » et crée son compte **avec cette adresse exacte** : elle rejoint aussitôt l'organisation.

Tant que l'adresse de Langfuse n'est ouverte que sur l'ordinateur, la personne invitée doit utiliser cet ordinateur. L'inscription est ouverte : quiconque atteint la page peut créer un compte, mais sans invitation il ne voit aucune donnée des autres.

## Changer un rôle

**Étape 1. Choisir le nouveau rôle**
*Où* : « Settings » › « Organization Settings » › « Members ».
Ouvrir la liste sur la ligne de la personne et choisir. Dans les réglages du **projet**, cette liste est grise : le changement se fait dans ceux de l'organisation.

![Organization Settings, Members](../img/15-comptes-et-cles/07-changer-un-role.png)
*Écran : Organization Settings, Members.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Organization Role » | rôle actuel ; ouvre la liste |
| 2 | « Viewer » | lecture seule |

## Supprimer une clé

**Étape 1. Ouvrir le menu de la clé**
*Où* : menu de gauche › « Settings » › « API Keys ».
Sur la ligne « onboarding-setup-key », cliquer sur les trois points (pastille 1), puis sur « Delete API key ».

![API Keys, menu d'une clé](../img/15-comptes-et-cles/03-revoquer-une-cle.png)
*Écran : API Keys, menu d'une clé.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | trois points | actions sur la clé |
| 2 | « Delete API key » | demande la suppression |

**Étape 2. Confirmer**
*Où* : fenêtre « Delete API key ».
Cliquer sur « Permanently delete ».

![Delete API key](../img/15-comptes-et-cles/04-confirmer.png)
*Écran : Delete API key.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Permanently delete » | supprime la clé sans retour possible |

*Résultat* : les programmes qui l'utilisaient ne peuvent plus rien envoyer. Ils continuent de fonctionner.

Pour changer une clé sans coupure : créer la nouvelle, la donner aux programmes, puis supprimer l'ancienne.

## Effacer des traces

**Étape 1. Choisir les traces**
*Où* : menu de gauche › « Tracing ».
Écrire d'abord un filtre, par exemple `name:devis-livraison` pour les traces d'essai du chapitre 04. Sans filtre, **toutes** les traces affichées seraient prises. Cocher la case de l'en-tête, vérifier la liste et le nombre, puis cliquer sur « Delete Traces » (pastille 3).

![Tracing, sélection](../img/15-comptes-et-cles/05-supprimer-des-traces.png)
*Écran : Tracing, sélection.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | champ de recherche | filtre ; ici les traces d'expériences |
| 2 | « 24 selected » | nombre de lignes choisies ; le vérifier avant de continuer |
| 3 | « Delete Traces » | demande la suppression |

**Étape 2. Confirmer**
*Où* : fenêtre « Delete Traces ».
Relire le nombre, puis cliquer sur « Confirm ».

![Delete Traces](../img/15-comptes-et-cles/06-confirmer-la-suppression.png)
*Écran : Delete Traces.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Confirm » | efface définitivement les traces entières |

*Résultat* : l'effacement se fait en arrière-plan. Langfuse annonce jusqu'à 24 heures ; ici, moins d'une minute a suffi.

## Bon à savoir

- **Mot de passe** : le changer, ou le retrouver après un oubli, passe par un code envoyé par courriel. Sans serveur de courrier, ce n'est pas possible à l'écran. Le noter dans un gestionnaire de mots de passe.
- **Liens** : une trace peut être rendue lisible par toute personne qui a son lien. Interdire ce partage demande une licence commerciale.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
