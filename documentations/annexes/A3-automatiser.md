# A3. Automatiser par l'API ou la bibliothèque

> **Objet** : envoyer, lire et noter des traces par programme.
> **Prérequis** : une clé de projet dans `banc-essai/exemples/.env`.
> **Version décrite** : Langfuse 4.105.0, bibliothèque Python langfuse 5.3.0, essais du 24 décembre 2026.
> **Statut des informations** : **[Vérifié]** observé ici, renvoi au résultat brut ; **[Source]** lu dans la documentation officielle ; **[Estimation]** calcul non mesuré ; **[À tester]** non vérifié.
> **Précautions** : une clé donne accès en lecture à toutes les traces du projet.

## Sommaire

- [1. Exemples exécutés](#1-exemples-exécutés)
- [2. Lire les traces](#2-lire-les-traces)
- [3. Routes à connaître](#3-routes-à-connaître)
- [4. Droits des clés](#4-droits-des-clés)
- [Dépannage](#dépannage)
- [Sources](#sources)

## 1. Exemples exécutés

Tous sont dans [`banc-essai/exemples/`](../../banc-essai/exemples/). Leurs sorties sont dans [`sorties_verifiees.txt`](../../banc-essai/exemples/sorties_verifiees.txt). [Vérifié]

| Fichier | Ce qu'il montre |
|---|---|
| `01_premiere_trace.py` | une fonction suivie |
| `02` à `07` | les trois agents, seuls puis suivis |
| `08_opentelemetry.py` | envoi sans la bibliothèque Langfuse |
| `09_erreur.py` | une panne |
| `10_conversation.py` | session, personne, mots-clés |
| `11_notes.py` | note posée par programme |
| `12_consigne_langfuse.py` | consigne lue dans Langfuse |
| `13_jeu_de_donnees.py`, `14_experience.py` | jeu de données et expérience |

Les relancer tous :

```bash
banc-essai/exemples/lancer_tous.sh
```

Le script refuse de partir si l'adresse n'est pas celle de l'instance du dépôt.

## 2. Lire les traces

[`lire_traces.py`](../../banc-essai/langfuse/lire_traces.py) affiche en arbre les traces des dernières minutes. Il utilise `client.api.observations.get_many`, soit la route `/api/public/v2/observations`. [Vérifié]

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/langfuse/lire_traces.py 15
```

## 3. Routes à connaître

| Route | Rôle | Statut |
|---|---|---|
| `GET /api/public/health`, `/api/public/ready` | état du service, sans clé | [Vérifié] |
| `POST /api/public/otel/v1/traces` | réception OpenTelemetry | [Vérifié] |
| `GET /api/public/v2/observations` | lecture des étapes | [Vérifié] |
| `GET /api/public/v2/metrics` | chiffres agrégés | [Source] |
| `POST /api/public/ingestion`, `GET /api/public/traces`, `/observations`, `/sessions` | anciennes routes, refusées par une installation neuve en version 4 | [Source] [guide de passage à la version 4](https://langfuse.com/self-hosting/upgrade/upgrade-guides/upgrade-v3-to-v4) |

## 4. Droits des clés

Une clé « Developer » ne peut pas supprimer de trace : l'API répond 403 et nomme le droit manquant, `traces:delete`. [Vérifié] pendant les essais, sans fichier de résultat gardé. La suppression reste possible à l'écran.

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| 401 | clé fausse ou supprimée | créer une clé (chapitre 03) |
| La trace OpenTelemetry tarde | en-tête `x-langfuse-ingestion-version: 4` absent | l'ajouter |
| Deux expériences mélangées | même nom d'expérience | rendre le nom unique, comme dans `14_experience.py` |

## Sources

- [Bibliothèque Python](https://langfuse.com/docs/observability/sdk/overview), [OpenTelemetry](https://langfuse.com/integrations/native/opentelemetry), [API](https://api.reference.langfuse.com), consultées le 24 décembre 2026.
