"""Première trace : une fonction suivie, sans aucun modèle de langage."""
from langfuse import get_client, observe
from outils import calculer_livraison, lire_commande


@observe(name="devis-livraison")
def devis(numero, ville):
    commande = lire_commande(numero)
    return {"article": commande["article"], "livraison": calculer_livraison(ville, commande["poids_kg"])}


print(devis("C-102", "Lyon"))
get_client().flush()          # attendre que tout soit envoyé avant la fin du programme
print("trace envoyée")
