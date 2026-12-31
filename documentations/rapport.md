# Rapport de mission : Langfuse

> Bilan de fin de mission. Chaque ligne renvoie à un fichier du dépôt ou à une sortie de commande.

## Ce qui est installé

Langfuse 4.105.0, version gratuite, en six conteneurs. Images, versions et empreintes : [fiche technique](fiche-technique.md).

## Où ouvrir la solution

Adresse : `http://127.0.0.1:3210`, après `service/demarrer.sh`. Identifiants : `donnees/IDENTIFIANTS-LOCAUX.txt` (fichier local, ignoré par git).

## Manuels écrits

Dix-neuf chapitres et six annexes : [sommaire](README.md).

## Résultats du banc en cinq lignes

1. Une trace est lisible environ une seconde après son envoi.
2. Suivre une fonction ajoute environ 0,3 ms.
3. Langfuse éteint ou clé fausse : l'agent répond quand même.
4. Une consigne corrigée grâce aux traces fait passer les prix justes de 1 sur 6 à 6 sur 6.
5. La mémoire atteint 3 Go en pic.

Détail et limites : [A1](annexes/A1-evaluation.md).

## Ce qui a été vérifié, ce qui ne l'a pas été

| Élément | Statut | Preuve ou raison |
|---|---|---|
| Installation depuis une copie neuve du dépôt, images déjà téléchargées | fait | [journal](../banc-essai/resultats/langfuse/installation-neuve-2026-12-24.txt) |
| Trois agents et OpenTelemetry | fait | [sorties](../banc-essai/exemples/sorties_verifiees.txt) |
| Sauvegarde, restauration | fait | [même installation](../banc-essai/resultats/langfuse/sauvegarde-2026-12-24.txt), [installation vide](../banc-essai/resultats/langfuse/restauration-machine-neuve-2026-12-24.txt) |
| Désinstallation | fait | même fichier |
| Changement de version de 4.104.0 à 4.105.0 | fait, sur deux traces | [résultat](../banc-essai/resultats/langfuse/changement-de-version-2026-12-24.txt) |
| Docker Desktop, alerte réelle, courriel, grand volume | non fait | [A6](annexes/A6-rapport-d-essais.md#5-non-testé) |

## Incidents rencontrés

| Incident | Cause | Remède | Où |
|---|---|---|---|
| Modèles de tableaux de bord absents | ordre de démarrage des services | second départ du worker par `installer.sh` | A6, piège 1 |
| Port publié muet après redémarrage | écoute sur un seul des deux réseaux | `HOSTNAME: 0.0.0.0` | A6, piège 2 |
| Réponse attendue fausse saisie dans le jeu de données | erreur de saisie pendant les captures | corrigée à 14,6, image refaite | chapitre 13 |

## Décisions en attente

| N° | Décision | Option prudente retenue |
|---|---|---|
| 1 | Dépôt GitHub | aucun dépôt distant créé, rien n'est poussé ; commits locaux seulement |
| 2 | Passerelle de modèles (AI Gateway) | écartée : hors du besoin décrit, service non démarré |
| 3 | Navigateur des captures | Playwright 1.66.0 avec le navigateur déjà présent, plutôt que la dernière version |
| 4 | Fonctions d'IA de l'organisation (« Enable AI powered features ») | laissées à la valeur par défaut ; aucun modèle d'administration n'est configuré |

## Ressources occupées

Environ 3 Go d'images et quelques centaines de Mo de volumes sur le disque. Langfuse arrêté n'occupe pas de mémoire. Mesures en marche : [A2](annexes/A2-choisir-son-materiel.md).

## Tout arrêter, tout supprimer

```bash
service/arreter.sh
```

```bash
banc-essai/communs/nettoyer.sh
```

## Proposition pour la suite

Essayer une alerte vers un service réel, puis Windows avec Docker Desktop.
