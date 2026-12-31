# 01. Découvrir Langfuse

> Ce chapitre apprend à savoir ce que fait Langfuse, à qui il sert et quelle machine il demande.
> **Point de départ** : aucun ; ce chapitre se lit sans rien installer.
> **Durée** : environ 5 minutes. **Avant** : rien.

## Ce que fait Langfuse

Un agent est un programme qui s'appuie sur un modèle de langage (une IA qui lit et écrit du texte) et qui peut se servir d'outils : chercher une commande, calculer un prix. Entre la question et la réponse, il enchaîne plusieurs étapes que l'on ne voit pas. Quand la réponse est fausse, rien n'indique laquelle a échoué.

Langfuse enregistre ces étapes et les montre dans une page web. Pour chaque question, on voit ce que l'agent a envoyé au modèle, ce que le modèle a répondu, quels outils ont été appelés, avec quelles valeurs, en combien de temps et pour quel prix.

Exemple suivi dans tout ce manuel : l'assistant d'un magasin de vélos fictif, l'Atelier Vélo. À la question « Où en est la commande C-102, et combien coûte sa livraison à Lyon ? », l'un des agents répond 12,50 €. La bonne réponse est 12,20 €. Aucune erreur ne s'affiche. Les chapitres suivants retrouvent la cause dans Langfuse, notent la réponse, corrigent la consigne et vérifient que la correction tient.

## Les mots à connaître

| Mot | Sens dans ce manuel |
|---|---|
| Trace | tout ce qui s'est passé pour une question, de la demande à la réponse |
| Observation | une étape d'une trace : un appel au modèle, un appel d'outil, une fonction |
| Session | plusieurs traces qui appartiennent à la même conversation |
| Token | morceau de mot ; les modèles comptent et facturent le texte en tokens |
| Consigne (« prompt ») | le texte qui dit au modèle comment se comporter |
| Note (« score ») | un jugement posé sur une réponse : juste ou faux, de 1 à 5… |
| Jeu de données (« dataset ») | une liste de questions avec la réponse attendue |
| Expérience (« experiment ») | le passage de tout un jeu de données dans l'agent |
| Projet | l'espace qui contient les traces d'une application, avec ses propres clés |
| Clé | un code secret qui autorise un programme à envoyer ses traces dans un projet |

Le [glossaire](19-glossaire.md) reprend tous les termes.

## Pour qui

| Adapté | Peu adapté |
|---|---|
| suivre un agent ou une application qui appelle un modèle de langage | surveiller un serveur, un réseau ou un site web ordinaire |
| comparer deux consignes ou deux modèles sur les mêmes questions | entraîner un modèle |
| garder les données chez soi, sur sa propre machine | une machine de 8 Go de mémoire ou moins |
| une équipe qui veut relire et noter des réponses | un besoin de droits différents d'un projet à l'autre sans payer de licence |

## Le projet

Langfuse est un logiciel libre, publié par la société ClickHouse. Le code est publié sur <https://github.com/langfuse/langfuse> et la documentation, en anglais, sur <https://langfuse.com/docs>. Le cœur est sous licence MIT : usage gratuit, y compris en entreprise. Certaines fonctions demandent une licence commerciale (tableau suivant). L'interface est en anglais ; ce manuel cite les libellés tels qu'ils s'affichent.

## Ce que l'on peut faire

| Fonction | Version gratuite installée chez soi | Chapitre |
|---|---|---|
| Suivre un agent LangGraph, Deep Agents ou écrit à la main | Oui | 05 |
| Recevoir les traces de tout outil compatible OpenTelemetry | Oui | 05 |
| Retrouver une erreur, suivre une conversation | Oui | 07, 08 |
| Compter les tokens et les coûts | Oui | 09 |
| Gérer les versions des consignes | Oui | 11 |
| Noter à la main, par programme ou par un modèle juge | Oui | 12 |
| Jeux de données et expériences | Oui | 13 |
| Tableaux de bord et alertes | Oui | 14 |
| Comptes et rôles pour toute l'organisation | Oui | 15 |
| Rôles différents selon le projet | Non : licence commerciale | 15 |
| Effacement automatique des vieilles données | Non : licence commerciale | 16 |
| Journal des actions de chacun (« Audit Logs ») | Non : licence commerciale | 15 |
| Étiquettes de consigne protégées | Non : licence commerciale | 11 |
| Masquage des données par le serveur | Non : licence commerciale | 15 |

## Quelle machine

| | Le plus simple | Avec un modèle sur la même machine |
|---|---|---|
| Mémoire vive | 16 Go, dont 8 pour Linux ; Langfuse en occupe un peu plus de 2 au repos, 3 en activité | 32 Go |
| Disque libre | une dizaine de Go pour un essai ; l'éditeur conseille 100 Go pour un usage durable | la même chose, plus 3 Go pour le modèle |
| Carte graphique | aucune | NVIDIA, environ 4 Go libres pour le petit modèle de ce manuel |
| Modèle de langage | un fournisseur en ligne ou un autre ordinateur | LM Studio, Ollama, llama.cpp ou vLLM |

Langfuse n'a besoin d'aucun modèle pour enregistrer des traces. Il en faut un pour les agents eux-mêmes, et pour deux fonctions de Langfuse : l'essai de consignes et le modèle juge.

## Ce que montrent les essais

- L'installation prend une minute et demie, une fois les images téléchargées.
- Suivre un agent LangGraph ou Deep Agents demande cinq lignes ; un agent écrit à la main, six.
- Les trois agents ont été suivis avec succès, y compris leurs appels d'outils.
- Si Langfuse est éteint ou si la clé est fausse, l'agent continue de répondre : seules les traces manquent.
- Avec la première consigne, l'agent donne 1 prix juste sur 6 ; avec la troisième, 6 sur 6.

---
*Version décrite : Langfuse 4.105.0, essais du 24 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
