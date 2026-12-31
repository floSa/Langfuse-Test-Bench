# Journal

Une entrée par étape, la plus récente en bas. Sert à reprendre après une interruption : la dernière entrée dit où en est le travail et quelle est la prochaine étape.

## Décisions en attente

| N° | Décision | Option prudente retenue | Date |
|---|---|---|---|
| 1 | Dépôt GitHub | aucun dépôt distant créé, rien n'est poussé ; commits locaux seulement | 24 décembre 2026 |
| 2 | Passerelle de modèles (AI Gateway) | écartée : hors du besoin décrit, service non démarré | 24 décembre 2026 |
| 3 | Navigateur des captures | Playwright 1.66.0 avec le navigateur déjà présent, plutôt que la dernière version | 24 décembre 2026 |
| 4 | Fonctions d'IA de l'organisation (« Enable AI powered features ») | laissées à la valeur par défaut ; aucun modèle d'administration n'est configuré | 24 décembre 2026 |

## Entrées

### 24 décembre 2026 — Initialisation

- Fait : dépôt créé à partir du squelette (arborescence, outils de `banc-essai/communs/`, `banc.env`).
- Résultat : `verifier_docs.py` signale les pages encore à écrire.
- Suite : phase A (diagnostic de la machine), puis phase C (cadrage).

### 24 décembre 2026 — Service, exemples, captures

- Fait : Langfuse 4.105.0 installé avec le fichier Compose officiel et un override ; quatorze exemples exécutés ; captures des chapitres 03 à 18.
- Résultat : `banc-essai/exemples/sorties_verifiees.txt`, `documentations/img/`.
- Surprise : modèles de tableaux de bord absents au premier lancement ; corrigé dans `installer.sh`.

### 24 décembre 2026 — Mesures et sauvegarde

- Fait : banc (délai, débit, surcoût, pannes, mémoire), sauvegarde et restauration, installation depuis une copie neuve, désinstallation.
- Surprise : port publié muet après une recréation des conteneurs ; corrigé par `HOSTNAME: 0.0.0.0`.

### 24 décembre 2026 — Rédaction et relectures

- Fait : dix-neuf chapitres, six annexes, carte de l'interface. Une relecture de lecteur novice (30 remarques) et un contrôle des faits (38 remarques), traités.
- Fait ensuite : seconde relecture novice (aucun point bloquant, 13 remarques traitées), changement de version de 4.104.0 à 4.105.0.
- Suite : captures du chapitre 03 à rendre rejouables, Docker Desktop, alerte réelle.

