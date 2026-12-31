# 14. Construire un tableau de bord et préparer une alerte

> Ce chapitre apprend à voir d'un coup d'œil l'activité des agents et savoir ce que demande une alerte.
> **Point de départ** : la page « Dashboards » du projet.
> **Durée** : environ 10 minutes. **Avant** : chapitre 05.

## Ce qu'il faut savoir

La page « Home » montre les chiffres généraux. Un tableau de bord montre ceux que l'on choisit. Il se compose de graphiques (« widgets »). Langfuse fournit quatre tableaux tout prêts : activité des agents, coûts, durées, volumes.

## Partir d'un modèle

**Étape 1. Choisir le modèle**
*Où* : menu de gauche › « Dashboards » › « New dashboard ».
Cliquer sur « Agent Dashboard » (pastille 1).

![New dashboard](../img/14-tableaux-de-bord/01-nouveau-tableau.png)
*Écran : New dashboard.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Agent Dashboard » | outils appelés, erreurs, durées |
| 2 | « Cost Dashboard » | coûts |
| 3 | « Blank dashboard » | tableau vide |

**Étape 2. Lire le tableau**
*Où* : tableau qui vient de s'ouvrir.
Choisir la période et l'environnement.

![Langfuse Agent Dashboard](../img/14-tableaux-de-bord/02-tableau-agents.png)
*Écran : Langfuse Agent Dashboard.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Env » | environnement ; `sdk-experiment` contient les expériences du chapitre 13, `default` le reste |
| 2 | « Filters » | limite à un agent, une personne… |
| 3 | « Past 1 day » | période |

*Résultat* : on voit le nombre d'appels d'outils, les outils les plus utilisés et leur évolution. Retirer `sdk-experiment` pour ne compter que l'usage réel.

## Ajouter son propre graphique

**Étape 1. Choisir la forme**
*Où* : « New dashboard » › « Blank dashboard » › « Add your first widget ».
Cliquer sur « Bar chart » (pastille 1).

![Add widget](../img/14-tableaux-de-bord/03-choisir-un-graphique.png)
*Écran : Add widget.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Bar chart » | barres ; les autres formes sont sur la même ligne |
| 2 | « Start from a template » | graphiques tout prêts |

**Étape 2. Régler le graphique**
*Où* : fenêtre d'édition.
Donner un titre, choisir « Name » dans « Group by », puis cliquer sur « Add widget » (pastille 6).

![édition du graphique](../img/14-tableaux-de-bord/04-regler-le-graphique.png)
*Écran : édition du graphique.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | titre | nom du graphique |
| 2 | « From » | ce que l'on compte : ici les étapes |
| 3 | « Aggregate » | le calcul : ici un simple nombre ; aussi moyenne, somme, coût, durée |
| 4 | « Group by » | une barre par valeur : ici par nom d'étape |
| 5 | « Preview » | aperçu, mis à jour à chaque réglage |
| 6 | « Add widget » | place le graphique dans le tableau |

**Étape 3. Relire le tableau**
*Où* : tableau de bord.
Vérifier que le graphique est là.

![tableau de bord avec un graphique](../img/14-tableaux-de-bord/05-tableau-rempli.png)
*Écran : tableau de bord avec un graphique.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Add widget » | en ajoute un autre |
| 2 | graphique | le nombre d'étapes par nom |

*Résultat* : le tableau est enregistré tout seul.

## Préparer une alerte

Une alerte surveille un chiffre et prévient quand il dépasse un seuil. Elle a besoin d'un endroit où prévenir : sans « automation », le bouton « Create Alert » reste gris.

**Étape 1. Choisir le chiffre et le seuil**
*Où* : menu de gauche › « Alerts » › « New alert ».
Garder « Observations », ajouter un filtre avec « Add filter » : « Status », « any of », « ERROR ». Écrire 0 dans « Threshold » et garder « 5 minutes ».

![Alert Configuration](../img/14-tableaux-de-bord/06-nouvelle-alerte.png)
*Écran : Alert Configuration.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Observations » | ce que l'on surveille : ici le nombre d'étapes |
| 2 | « Status » | filtre : ici les étapes en erreur |
| 3 | « Threshold » | seuil ; au-dessus de 0, l'alerte part |
| 4 | « 5 minutes » | durée sur laquelle on compte |
| 5 | « Title » | nom de l'alerte |
| 6 | « Live Preview » | ce que la règle aurait donné récemment ; la zone rouge dépasse le seuil |
| 7 | « Create Alert » | gris tant qu'aucun destinataire n'est choisi |

**Étape 2. Choisir le destinataire**
*Où* : même page, « Automations » › « Automation ».
Choisir un service.

![Alert Configuration, Automation](../img/14-tableaux-de-bord/07-prevenir-quelqu-un.png)
*Écran : Alert Configuration, Automation.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Webhook » | adresse web d'un programme qui recevra l'alerte |
| 2 | « Slack » | messagerie d'équipe |
| 3 | « PagerDuty » | service d'astreinte |

La liste propose aussi « GitHub Dispatch », qui déclenche une tâche dans un dépôt GitHub.

La suite dépend du service choisi, par exemple une adresse web pour « Webhook ». « Create Alert » reste gris tant que ce réglage manque. Ce manuel s'arrête ici.

La liste ne propose pas le courriel. L'envoi vers ces services n'a pas été essayé pour ce manuel, car il fait sortir des données de la machine.

## En cas de problème

« This dashboard no longer exists. » en choisissant un modèle : voir le [chapitre 18](18-en-cas-de-probleme.md).

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
