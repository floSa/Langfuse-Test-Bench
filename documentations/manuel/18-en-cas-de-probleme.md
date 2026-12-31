# 18. En cas de problème

> Ce chapitre apprend à reconnaître une panne à son message et la réparer.
> **Point de départ** : l'écran ou le terminal où le message s'affiche.
> **Durée** : selon le cas. **Avant** : chapitre 02.

## À l'écran

### « Invalid credentials »

**Étape 1. Reconnaître le message**
*Où* : page de connexion.
Le message s'affiche sous le bouton.

![Sign in to your account, refus](../img/18-en-cas-de-probleme/01-mauvais-mot-de-passe.png)
*Écran : Sign in to your account, refus.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Invalid credentials » | adresse ou mot de passe faux |
| 2 | « Sign in » | essaie de nouveau |

**Cause** : adresse ou mot de passe faux ; le message ne dit pas lequel.
**Remède** : vérifier les majuscules, avec l'icône en forme d'œil pour relire le mot de passe. Le lien « (forgot password?) » envoie un courriel ; il ne sert donc à rien sans serveur de courrier.

### « The model returned no output »

**Étape 1. Reconnaître le message**
*Où* : menu de gauche › « Playground » › « Submit ».
Le message s'affiche à la place de la réponse.

![Playground, erreur](../img/18-en-cas-de-probleme/02-modele-injoignable.png)
*Écran : Playground, erreur.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | message d'erreur | le modèle n'a pas répondu |
| 2 | « Retry » | essaie de nouveau |

**Cause** : serveur de modèles éteint, ou adresse que Langfuse ne peut pas joindre. Le message parle de clé et de réglages, mais il est le même dans tous les cas.
**Remède** : démarrer le serveur, puis vérifier l'adresse dans « Settings » › « LLM Connections ». `127.0.0.1` n'y fonctionne pas ; voir le tableau du [chapitre 10](10-donner-un-modele.md).

### « This dashboard no longer exists. »

**Où** : « Dashboards » › « New dashboard » › un des quatre modèles.
**Cause** : au tout premier lancement, les tâches de fond ont démarré avant que les tables existent. Les modèles de tableaux et une partie des prix n'ont pas été créés.
**Remède** : l'installation de ce dépôt s'en occupe. Avec le fichier d'installation officiel, redémarrer une fois les tâches de fond :

```bash
docker compose restart langfuse-worker
```

Si le message apparaît quand même avec ce dépôt, la commande est `service/compose.sh restart langfuse-worker`.

## Dans le terminal

L'agent continue de répondre même quand Langfuse est injoignable. Le seul signe est un message au moment de l'envoi. Après un changement de clé ou d'adresse, toujours vérifier qu'une trace arrive.

| Message | Cause | Remède |
|---|---|---|
| `Failed to export spans batch code: 401, reason: Unauthorized` | clé secrète fausse ou supprimée | créer une clé et la copier dans `.env` (chapitre 03) |
| `Failed to export spans batch due to timeout` | Langfuse éteint, ou `LANGFUSE_BASE_URL` fausse | lancer `service/etat.sh`, puis corriger l'adresse |
| `Langfuse client initialized without secret_key. Client will be disabled` | fichier `.env` non lu ou incomplet | lancer avec `--env-file` et relire le fichier |
| `openai.APIConnectionError: Connection error.` | serveur de modèles éteint, ou `LLM_BASE_URL` fausse | refaire l'essai `curl` du chapitre 05 |
| `Access denied. The "traces:delete" permission is required` | la clé n'a pas le droit d'effacer | effacer à l'écran (chapitre 15) |

## Rien ne s'affiche, sans message

| Ce qu'on voit | Cause | Remède |
|---|---|---|
| la trace manque dans « Tracing » | période trop courte, ou filtre actif | élargir la période, vider le champ de recherche |
| la trace manque, programme très court | `flush()` oublié | l'ajouter à la fin (chapitre 04) |
| une trace OpenTelemetry arrive avec plusieurs minutes de retard | en-tête `x-langfuse-ingestion-version` absent | l'ajouter avec la valeur 4 (chapitre 05) |
| « no cost » | prix du modèle inconnu | le déclarer (chapitre 09), puis envoyer une nouvelle trace |
| connexion refusée sans raison depuis `localhost` | l'adresse prévue est `127.0.0.1` | ouvrir `http://127.0.0.1:3210` |

## Lire le journal

Quand rien d'autre n'aide, les dernières lignes écrites par Langfuse :

```bash
service/compose.sh logs --tail 50 langfuse-web langfuse-worker
```

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
