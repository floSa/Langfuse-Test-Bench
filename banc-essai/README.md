# Banc d'essai

| Dossier | Contenu |
|---|---|
| `exemples/` | programmes du manuel ; `lancer_tous.sh` les relance et écrit `sorties_verifiees.txt` |
| `langfuse/banc.py` | mesures, sans modèle de langage |
| `langfuse/essai_sauvegarde.sh` | sauvegarde, puis restauration contrôlée |
| `langfuse/captures/` | `carte.py` (inventaire des écrans), `manuel.py` (étapes du manuel) |
| `modeles/` | chapitres 20 à 24 : cas commun, juge, coûts, suivi, imports ([détail](../documentations/annexes/A7-choisir-un-modele.md#1-programmes)) |
| `langfuse/captures/modeles.py` | captures des chapitres 20 à 24 |
| `communs/verifier_docs.py` | contrôle de la documentation |
| `resultats/` | résultats bruts |

`lancer_tous.sh` et `banc.py` refusent de travailler sur une autre adresse que `http://127.0.0.1:3210`. Les scénarios de `manuel.py` créent des objets : la plupart ne se rejouent que sur une installation neuve.

Résultats commentés : [annexe A1](../documentations/annexes/A1-evaluation.md).
