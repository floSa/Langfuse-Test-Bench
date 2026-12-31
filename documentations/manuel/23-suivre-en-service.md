# 23. Suivre un modèle une fois l'application en service

> Ce chapitre apprend à repérer qu'un modèle répond moins bien, sans connaître les bonnes réponses.
> **Point de départ** : le terminal, dans le dossier du dépôt.
> **Durée** : environ 20 minutes. **Avant** : chapitres 08, 12 et 14.

## Ce qu'il faut savoir

Pendant les essais, la bonne réponse est connue. En service, elle ne l'est plus. Il reste des signes indirects :

| Signe | Qui le pose | Coût |
|---|---|---|
| L'avis de la personne (pouce) | l'application, par `create_score` | nul |
| Une règle simple : réponse trop lente, aveu d'ignorance, avertissement | un programme | nul |
| L'avis d'un modèle juge | Langfuse, sur une partie du trafic | un appel au modèle par réponse |

Ces signes disent où regarder. Ils ne remplacent pas un correcteur : le chapitre 21 montre qu'un juge privé de la bonne réponse laisse passer des erreurs.

Le trafic de ce chapitre est **rejoué** : 60 réponses réelles de `chat`, avec leurs vraies durées. Les quatre personnes, les conversations et les avis sont inventés.

## Noter à l'arrivée, par un programme rangé dans Langfuse

**Étape 1. Permettre ces programmes**
Ils sont coupés dans une installation ordinaire. Ce script les permet, et branche Langfuse sur LLM-Service, le serveur de modèles de la machine d'essai. Il s'arrête sans rien changer si ce serveur est absent. Les programmes n'ont pourtant besoin d'aucun modèle : sans LLM-Service, créer d'abord un réseau vide du même nom avec `docker network create llm-net` (non essayé, le réseau existait déjà).

```bash
service/brancher_modeles.sh
```

À relancer après chaque `service/demarrer.sh`, qui remet les réglages ordinaires.

Le réglage choisi, `insecure-local`, exécute le code **sans isolation**, et seulement du TypeScript. Il convient à une machine personnelle. À plusieurs, prendre un exécuteur isolé : [documentation](https://langfuse.com/self-hosting/configuration/code-evaluators). Pour revenir en arrière : `service/brancher_modeles.sh retirer`.

**Étape 2. Créer la règle**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/04_application_en_service.py regle
```

Elle exécute ce programme sur chaque réponse de l'environnement `production` :

```typescript
function evaluate(ctx: any) {
  const texte = String(ctx.observation.output ?? "");
  return { scores: [
    { name: "avec-avertissement", value: texte.includes("Avertissement sur"), dataType: "BOOLEAN",
      comment: "l'application a ajouté un avertissement à sa réponse" },
    { name: "longueur", value: texte.length, dataType: "NUMERIC" },
  ] };
}
```

Une règle ne note que ce qui arrive après elle : la créer avant d'envoyer les réponses. Ne pas écrire `export` devant `function` : la règle serait acceptée, puis échouerait sur chaque réponse sans rien afficher dans la trace.

**Étape 3. Envoyer le trafic**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/04_application_en_service.py trafic
```

*Résultat* : « 60 réponses envoyées ». Quelques secondes plus tard, chacune porte « avec-avertissement » et « longueur ».

**Étape 4. Lire une conversation**
*Où* : menu de gauche › « Sessions » › « conversation-02 ».
Cliquer sur « Session » (pastille 2) pour voir les notes ; « Messages » (pastille 1) montre la conversation en clair.

![Sessions, une conversation notée](../img/23-suivre-en-service/01-conversation.png)
*Écran : Sessions, une conversation notée.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Messages » | questions et réponses, à lire comme une discussion |
| 2 | « Session » | les cinq réponses, avec durée et coût |
| 3 | « avec-avertissement » | la note posée par la règle ; « +3 » ou « +4 » cache les autres |
| 4 | « user » | la personne, ici inventée |

## Noter après coup, par un programme à soi

Pour une règle ajoutée plus tard, ou écrite en Python avec ses propres bibliothèques, le programme relit les réponses déjà rangées :

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/04_application_en_service.py lot
```

*Résultat* : « 60 réponses relues, 120 notes posées, terminé : True ». Les notes sont « dit-ne-pas-savoir » et « plus-de-30-s ». Relancer pose de nouvelles notes : le lancer une fois par période.

## Faire juger une partie du trafic

La commande suivante crée un juge, le règle sur **la moitié** des réponses (`sampling=0.5`), envoie 20 réponses, puis coupe la règle. Elle demande la carte graphique et la connexion du chapitre 21.

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/04_application_en_service.py juge
```

*Résultat* : 8 réponses jugées sur 20, dont 5 acceptées. Le tirage se fait réponse par réponse : « la moitié » donne rarement 10 exactement.

Exemple de refus, avec la raison du juge ([toutes les raisons](../../banc-essai/resultats/modeles/chiffres-en-service.json)) : « L'assistant n'a pas fourni de résultat précis. Il indique une incapacité technique à répondre. » Ce juge repère bien une absence de réponse. Il l'écrit lui-même ailleurs : il ne peut pas vérifier un calcul sans les données.

## Lire les chiffres et le tableau de bord

**Étape 1. Demander les totaux**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/04_application_en_service.py chiffres
```

*Résultat*, sur les 80 réponses envoyées (60, puis 20 pour le juge) :

| Chiffre | Valeur |
|---|---|
| Durée, médiane | 12,5 s |
| Durée, 95 % des réponses en moins de | 25,9 s |
| Jetons lus, écrits | 2 343 078, 65 418 |
| Électricité de la carte | 0,008 $ |
| « dit-ne-pas-savoir » | 6,7 % de 60 réponses |
| « plus-de-30-s » | 3,3 % de 60 réponses |
| « avec-avertissement » | 2,5 % de 80 réponses |

**Étape 2. Créer le tableau de bord**

```bash
uv run --env-file banc-essai/exemples/.env python banc-essai/modeles/04_application_en_service.py tableau
```

L'API des tableaux de bord est annoncée comme instable par l'éditeur : elle peut changer à une mise à jour. À la main, voir le chapitre 14.

**Étape 3. Le lire**
*Où* : menu de gauche › « Dashboards » › « Application en service ».

![tableau de bord Application en service](../img/23-suivre-en-service/02-tableau.png)
*Écran : tableau de bord Application en service.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Réponses » | le volume |
| 2 | « Durée, 95 % des réponses » | 95 % des réponses arrivent en moins de cette durée |
| 3 | « Coût d'électricité » | somme des coûts envoyés (chapitre 22) |
| 4 | « Notes vraies, par type » | part de « vrai » pour chaque signe |
| 5 | « Jetons lus, par modèle » | un jour de changement de modèle, deux barres |

## Quand réagir

1. « dit-ne-pas-savoir » ou « plus-de-30-s » monte d'une semaine à l'autre : ouvrir les traces concernées.
2. Mettre les mauvaises réponses dans le jeu de données (chapitre 13).
3. Rejouer le chapitre 20 avant de changer de modèle.

Une alerte peut surveiller un de ces chiffres (chapitre 14). Son envoi réel n'est pas essayé ici.

## Bon à savoir

- **Les notes ont leur propre environnement.** Posées par un programme sans réglage, elles partent dans `default` et manquent dans un tableau limité à `production`. Le programme règle `LANGFUSE_TRACING_ENVIRONMENT=production`.
- **Une règle trop large coûte cher.** La règle du chapitre 12 vise toutes les traces : importer 600 réponses a déclenché autant d'appels au juge de politesse. Toujours limiter une règle à un environnement.

---
*Version décrite : Langfuse 4.105.0, essais du 28 décembre 2026. Détails et preuves : [annexe A7](../annexes/A7-choisir-un-modele.md).*
