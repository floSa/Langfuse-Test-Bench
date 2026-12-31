# 02. Installer Langfuse

> Ce chapitre apprend à installer Langfuse sur son ordinateur, le démarrer et l'arrêter.
> **Point de départ** : une fenêtre de terminal Ubuntu (Windows 11 avec WSL2) ou Linux.
> **Durée** : environ 15 minutes, dont environ 1 Go à télécharger. **Avant** : chapitre 01.

## Ce qu'il faut savoir

Langfuse se compose de six programmes : l'interface web, les tâches de fond, et quatre services de rangement (deux bases de données, une file d'attente et un stockage de fichiers). Ils sont livrés sous forme de conteneurs : des paquets prêts à l'emploi que le logiciel Docker sait lancer. Une seule commande les installe tous.

WSL2 est le Linux intégré à Windows 11. Un terminal est la fenêtre où l'on tape des commandes ; chaque commande se valide avec la touche Entrée.

Cette installation est réservée à l'ordinateur sur lequel elle tourne : l'adresse `127.0.0.1` désigne la machine elle-même, et personne d'autre sur le réseau ne peut l'ouvrir. Le fichier d'installation fourni par Langfuse, lui, ouvre l'interface à tout le réseau, avec des mots de passe d'exemple connus de tous. Le dépôt de ce manuel corrige ces deux points.

## Vérifier la machine

**Étape 1. Vérifier Docker**
Dans le terminal :

```bash
docker version
```

*Résultat* : deux parties s'affichent, « Client » et « Server ». Si « Server » manque ou si la commande est inconnue, installer Docker : Docker Desktop sous Windows (<https://docs.docker.com/desktop/>), puis, dans ses réglages, activer l'intégration avec Ubuntu.

```bash
docker compose version
```

*Résultat* : le numéro doit être au moins 2.24.4.

**Étape 2. Vérifier la mémoire**

```bash
free -g
```

*Résultat* : la colonne « total » de la ligne « Mem » doit indiquer au moins 7. Sous Windows, WSL2 ne reçoit par défaut que la moitié de la mémoire de l'ordinateur. Pour lui en donner plus, créer dans son dossier personnel Windows (`C:\Users\<nom>`) un fichier `.wslconfig` avec ces deux lignes, puis taper `wsl --shutdown` dans PowerShell et rouvrir Ubuntu :

```text
[wsl2]
memory=12GB
```

**Étape 3. Vérifier uv**
L'outil uv lance les programmes Python de ce manuel et installe lui-même leurs bibliothèques.

```bash
uv --version
```

*Résultat* : un numéro de version. Sinon, suivre la page d'installation officielle : <https://docs.astral.sh/uv/>.

## Installer

**Étape 1. Entrer dans le dossier du dépôt**
Le dépôt est le dossier qui contient ce manuel, avec les programmes d'installation et les exemples. S'il est encore dans les fichiers de Windows, le copier dans son dossier personnel Ubuntu (dans l'Explorateur : « Linux » › « Ubuntu » › « home »). Puis y entrer ; s'il est ailleurs, écrire son chemin complet.

```bash
cd Langfuse-Test-Bench
```

**Étape 2. Lancer l'installation**

```bash
service/installer.sh
```

La commande fait quatre choses : elle fabrique des mots de passe au hasard et les range dans `donnees/langfuse/.env`, télécharge les programmes, les démarre, puis attend que Langfuse réponde. Au premier lancement, elle redémarre aussi les tâches de fond : sans ce second départ, les modèles de tableaux de bord et une partie des prix manquent.

*Résultat* : les dernières lignes ressemblent à ceci.

```text
santé : {"status":"OK","version":"4.105.0"}
Langfuse est prêt : ouvrir http://127.0.0.1:3210 dans le navigateur et créer le premier compte.
```

**Étape 3. Ouvrir Langfuse**
*Où* : navigateur web de l'ordinateur (Chrome, Edge ou Firefox), barre d'adresse.
Taper `http://127.0.0.1:3210` et valider. Écrire bien `127.0.0.1` et non `localhost` : la connexion n'est prévue que pour cette adresse.

![page de connexion de Langfuse](../img/03-premiers-pas/01-connexion.png)
*Écran : page de connexion de Langfuse.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Sign up » | crée un compte ; c'est le point de départ du chapitre 03 |

*Résultat* : la page « Sign in to your account » s'affiche. L'installation est terminée.

## Démarrer, arrêter, regarder l'état

Depuis le dossier du dépôt. Arrêter Langfuse ne supprime rien : tout est là au démarrage suivant.

```bash
service/arreter.sh
```

```bash
service/demarrer.sh
```

```bash
service/etat.sh
```

La dernière commande affiche les six conteneurs, leur mémoire et la réponse de l'interface (« HTTP 200 » quand tout va bien).

## Bon à savoir

- **Mémoire** : au repos, Langfuse occupe un peu plus de 2 Go. L'interface, la base ClickHouse et les tâches de fond en prennent presque tout.
- **Secrets** : le fichier `donnees/langfuse/.env` contient les mots de passe internes. Ne pas le partager, et ne pas le perdre : sans lui, l'installation existante ne redémarre plus et les clés enregistrées deviennent illisibles. Chaque sauvegarde en contient une copie.
- **Désinstaller** : voir le [chapitre 16](16-sauvegarder-mettre-a-jour.md#désinstaller).

## En cas de problème

- « pas de réponse sur http://127.0.0.1:3210 » : la machine est lente ou manque de mémoire. Fermer des programmes, puis relancer `service/demarrer.sh`.
- « port is already allocated » : un autre programme occupe déjà l'adresse 3210 ou 3211. L'arrêter, puis relancer.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
