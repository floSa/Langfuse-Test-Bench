# Journal

Une entrée par étape, la plus récente en bas. Sert à reprendre après une interruption : la dernière entrée dit où en est le travail et quelle est la prochaine étape.

## Décisions en attente

| N° | Décision | Option prudente retenue | Date |
|---|---|---|---|
| 1 | Dépôt GitHub | aucun dépôt distant créé, rien n'est poussé ; commits locaux seulement | 24 décembre 2026 |
| 2 | Passerelle de modèles (AI Gateway) | écartée : hors du besoin décrit, service non démarré | 24 décembre 2026 |
| 3 | Navigateur des captures | Playwright 1.66.0 avec le navigateur déjà présent, plutôt que la dernière version | 24 décembre 2026 |
| 4 | Fonctions d'IA de l'organisation (« Enable AI powered features ») | laissées à la valeur par défaut ; aucun modèle d'administration n'est configuré | 24 décembre 2026 |
| 5 | Langfuse 4.106.0 (27 décembre 2026) | version 4.105.0 gardée : les captures et les mesures la décrivent | 28 décembre 2026 |
| 6 | Règle « politesse-juge » du chapitre 12, sans filtre d'environnement | coupée : elle jugeait chaque réponse importée ; à réactiver à l'écran si besoin | 28 décembre 2026 |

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

### 28 décembre 2026 — Choix et suivi de modèles

- Fait, sur la branche `modeles-generatifs` : dix programmes dans `banc-essai/modeles/`, chapitres 20 à 25, annexe A7, fiche de sortie.
- Résultat : 46 et 57 retrouvés, écart nul sur 240 verdicts ; 47, 43 et 57 par l'adresse web ; comparaison en direct de trois modèles et deux consignes.
- Surprise : un juge créé avant sa connexion au modèle reste bloqué et ne note rien ; l'API ne le dit pas, l'écran si.
- Accord du juge local avec le correcteur : 51 sur 60 sans la bonne réponse, 59 sur 60 avec.
- Une relecture de lecteur novice : 25 remarques, traitées. Pas de seconde relecture.
- Non exécuté : l'option `--refaire` de `03_comparer_en_direct.py`, ajoutée après la mesure.
- Suite : trier `flint-v1.1` quand le quota gratuit revient ; juge indépendant gratuit ; monter à 4.106.0 avec sauvegarde des volumes.
