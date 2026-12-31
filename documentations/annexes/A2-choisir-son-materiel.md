# A2. Choisir son matériel

> **Objet** : dimensionner la machine.
> **Prérequis** : chapitre 01.
> **Version décrite** : Langfuse 4.105.0, bibliothèque Python langfuse 5.3.0, essais du 24 décembre 2026.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation officielle ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : seule la machine d'essai a été mesurée ; les autres profils sont des estimations.

## Sommaire

- [1. Machine d'essai](#1-machine-dessai)
- [2. Mémoire par conteneur](#2-mémoire-par-conteneur)
- [3. Deux configurations](#3-deux-configurations)
- [4. Disque](#4-disque)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Machine d'essai

Processeur AMD Ryzen 5 9600X, 32 Go de mémoire donnés à Linux sous WSL2, carte NVIDIA RTX 4060 Ti 16 Go. [Vérifié] ([diagnostic](../../banc-essai/resultats/machine/)).

## 2. Mémoire par conteneur

| Conteneur | Au repos | Pic pendant le banc | Plafond fixé |
|---|---|---|---|
| Interface (`web`) | 901 Mo | 756 Mo | 3 Go |
| Tâches de fond (`worker`) | 520 Mo | 742 Mo | 2 Go |
| ClickHouse | 638 Mo | 1 156 Mo | 4 Go |
| PostgreSQL | 64 Mo | 82 Mo | voir `compose.override.yml` |
| MinIO | 84 Mo | 298 Mo | 1 Go |
| Redis | 8 Mo | 22 Mo | 512 Mo |

Les pics sont [Vérifié] ([banc](../../banc-essai/resultats/langfuse/banc-2026-12-24-defaut.json)). Les valeurs au repos ont été relevées à la main avec `docker stats` juste après l'installation, sans fichier de résultat : à prendre comme [Estimation]. L'interface occupe plus juste après son démarrage qu'ensuite.

## 3. Deux configurations

| | Sans modèle local | Avec un modèle local |
|---|---|---|
| Mémoire | 16 Go, dont 8 pour Linux | 32 Go |
| Carte graphique | aucune | environ 4 Go libres pour Qwen3.5-4B en Q4_K_M |
| Statut | [Estimation] : 3 Go mesurés en pic, plus le système et la marge | [Estimation] : 3,7 Go de mémoire graphique relevés avec un contexte de 24 576 tokens |

L'éditeur demande au moins 4 cœurs, 16 Gio de mémoire et 100 Gio de disque pour une installation Docker Compose. [Source] Aucun essai n'a été fait sur une machine plus petite que celle décrite ici. [À tester]

## 4. Disque

Images : environ 3 Go sur le disque, d'après `docker image ls`, et environ 1 Go téléchargé. [Estimation] Données : une centaine de traces pèse très peu ; l'essentiel des quelques centaines de Mo du volume ClickHouse vient de ses propres journaux internes. La place prise à long terme n'a pas été mesurée. [À tester]

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| Un conteneur redémarre sans cesse | plafond de mémoire atteint | relever `mem_limit` dans `service/compose.override.yml` |
| Tout est lent | la machine utilise sa mémoire d'échange | `free -m`, puis fermer des programmes |

## Sources

- [Installation Docker Compose, documentation officielle](https://langfuse.com/self-hosting/deployment/docker-compose), consultée le 24 décembre 2026.
