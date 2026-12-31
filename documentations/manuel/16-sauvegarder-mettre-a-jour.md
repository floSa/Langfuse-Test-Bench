# 16. Sauvegarder, mettre à jour, désinstaller

> Ce chapitre apprend à protéger ses données, les restaurer, les exporter et changer de version.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 20 minutes. **Avant** : chapitre 02.

> **Attention** : une restauration remplace toutes les données actuelles ; une désinstallation les supprime.

## Ce qu'il faut savoir

Les données sont dans quatre volumes Docker, des espaces de rangement gérés par Docker : comptes et réglages, traces, fichiers, file d'attente. La sauvegarde les prend ensemble, avec le fichier des secrets. Langfuse est arrêté pendant l'opération, pour que les quatre parties correspondent.

## Sauvegarder

**Étape 1. Lancer la sauvegarde**

```bash
service/sauvegarder.sh
```

*Résultat* : le nom d'un fichier dans `donnees/sauvegardes/`, puis Langfuse redémarre. Compter environ deux minutes d'arrêt. Les traces envoyées pendant ce temps risquent d'être perdues ; les agents, eux, continuent.

**Étape 2. Mettre le fichier à l'abri**
Le copier sur un autre disque. Il contient toutes les données **et** les secrets : le protéger comme un mot de passe.

## Restaurer

Remplacer le nom par celui du fichier voulu. Les données actuelles sont d'abord sauvegardées à leur tour ; compter environ trois minutes. Sur un ordinateur neuf, copier le dépôt, y créer le dossier avec `mkdir -p donnees/sauvegardes`, y placer le fichier de sauvegarde, puis lancer la même commande : il n'est pas nécessaire d'installer avant.

```bash
service/restaurer.sh donnees/sauvegardes/langfuse-AAAAMMJJ-HHMMSS.tar.gz
```

*Résultat* : « restauré depuis… ». Vérifier à l'écran que les traces attendues sont là. Dans l'essai fait pour ce manuel, les traces et les consignes étaient revenues, et la trace ajoutée après la sauvegarde avait disparu.

## Exporter une liste

Pour travailler sur des traces dans un tableur ou un programme, l'export suffit. Il ne remplace pas une sauvegarde.

**Étape 1. Demander l'export**
*Où* : menu de gauche › « Tracing » › icône de flèche vers le bas, en haut à droite.
Filtrer si besoin, puis cliquer sur « As CSV » (pastille 2).

![Tracing, Export](../img/16-sauvegarder/01-exporter.png)
*Écran : Tracing, Export.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | icône de flèche vers le bas | ouvre les formats |
| 2 | « As CSV » | format des tableurs ; « As JSON » et « As JSONL » servent aux programmes |

**Étape 2. Télécharger le fichier**
*Où* : menu de gauche › « Settings » › « Exports ».
Attendre « Completed », puis cliquer sur « Download ».

![Project Settings, Exports](../img/16-sauvegarder/02-exports.png)
*Écran : Project Settings, Exports.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Exports » | fichiers préparés |
| 2 | « Status » | « Completed » : prêt ; le fichier expire au bout d'un jour |

## Faire de la place

Langfuse garde tout, sans limite. L'effacement automatique des vieilles traces demande une licence commerciale. Sans elle, effacer de temps en temps à la main ([chapitre 15](15-comptes-et-cles.md#effacer-des-traces)), ou supprimer un projet devenu inutile.

**Étape 1. Supprimer un projet**
*Où* : menu de gauche › « Settings » › « General », bas de la page.
Cliquer sur « Delete Project », puis suivre la confirmation. Action définitive.

![Project Settings, Danger Zone](../img/16-sauvegarder/03-supprimer-un-projet.png)
*Écran : Project Settings, Danger Zone.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Transfer Project » | donne le projet à une autre organisation |
| 2 | « Delete Project » | supprime le projet et toutes ses traces |

## Mettre à jour

Langfuse publie des versions très souvent. Il n'est pas utile de les suivre toutes.

1. Lire les notes de version : <https://github.com/langfuse/langfuse/releases>.
2. Faire une sauvegarde.
3. Dans `service/compose.override.yml`, remplacer le numéro de version et l'empreinte des deux images `langfuse/langfuse` et `langfuse/langfuse-worker`. Les deux doivent porter le même numéro. L'empreinte est le code qui suit `@sha256:` ; `docker buildx imagetools inspect langfuse/langfuse:<numéro>` l'affiche à la ligne « Digest ».
4. Lancer `service/demarrer.sh`. Langfuse adapte lui-même ses bases au premier démarrage.
5. Ouvrir une trace ancienne et en envoyer une nouvelle.

En cas d'échec, remettre les anciens numéros et restaurer la sauvegarde. Un passage à une version majeure (de 4 à 5, par exemple) demande de suivre le guide officiel. Pour ce manuel, le passage de la version 4.104.0 à la 4.105.0 a été essayé sur une installation presque vide : 36 secondes, traces conservées. Avec beaucoup de données, prévoir plus long.

## Désinstaller

La commande demande confirmation, puis supprime les conteneurs, toutes les données et les secrets. Les fichiers de `donnees/sauvegardes/` restent.

```bash
banc-essai/communs/nettoyer.sh
```

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
