"""La tâche commune aux trois agents : renseigner un client d'un atelier de vélos (données fictives).

Deux outils ordinaires, écrits en Python, sans rien de propre à Langfuse.
"""
import os

COMMANDES = {
    "C-101": {"article": "pneu 700x32", "prix": 34.90, "poids_kg": 0.9, "statut": "expédiée"},
    "C-102": {"article": "roue avant", "prix": 119.00, "poids_kg": 2.4, "statut": "en préparation"},
    "C-103": {"article": "selle confort", "prix": 49.50, "poids_kg": 0.7, "statut": "livrée"},
}
TARIF_AU_KILO = {"Lyon": 3.0, "Paris": 3.5, "Nantes": 4.0}

CONSIGNE = (
    "Tu es l'assistant de l'Atelier Vélo. Utilise les outils pour trouver les faits, n'invente rien. "
    "Réponds en français, en deux phrases au plus."
)
QUESTION = "Où en est la commande C-102, et combien coûte sa livraison à Lyon ?"

# le serveur de modèles, choisi dans le fichier .env
MODELE = os.environ.get("LLM_MODEL", "")
URL_MODELE = os.environ.get("LLM_BASE_URL", "")
CLE_MODELE = os.environ.get("LLM_API_KEY", "sans-cle")


def lire_commande(numero: str) -> dict:
    """Donne l'article, le prix, le poids en kilos et le statut d'une commande, par son numéro (exemple : C-101)."""
    if numero not in COMMANDES:
        raise ValueError(f"commande inconnue : {numero}")
    return COMMANDES[numero]


def calculer_livraison(ville: str, poids_kg: float) -> float:
    """Calcule le prix de la livraison en euros, pour une ville et un poids en kilos."""
    return round(5 + TARIF_AU_KILO[ville] * poids_kg, 2)
