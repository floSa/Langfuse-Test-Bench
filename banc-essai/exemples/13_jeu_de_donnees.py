"""Remplit le jeu de données « livraisons » : six questions et le prix attendu."""
from langfuse import get_client
from outils import COMMANDES, calculer_livraison

lf = get_client()
lf.create_dataset(name="livraisons", description="Prix de livraison attendu, commande par commande")
for numero in COMMANDES:
    for ville in ("Lyon", "Paris"):
        lf.create_dataset_item(
            dataset_name="livraisons", id=f"livraison-{numero}-{ville}",
            input={"question": f"Où en est la commande {numero}, et combien coûte sa livraison à {ville} ?"},
            expected_output={"prix": calculer_livraison(ville, COMMANDES[numero]["poids_kg"])})
print(len(lf.get_dataset("livraisons").items), "questions dans le jeu de données")
