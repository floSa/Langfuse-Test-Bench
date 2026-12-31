"""Trois questions d'une même cliente, regroupées en une session."""
from agent_maison import agent
from langfuse import get_client, propagate_attributes

QUESTIONS = ["Bonjour, où en est ma commande C-101 ?",
             "Et combien pèse-t-elle ?",
             "Merci. La livraison à Nantes me coûterait combien ?"]

historique = []
for question in QUESTIONS:
    with propagate_attributes(session_id="conversation-0001", user_id="cliente-17", tags=["boutique"]):
        reponse = agent(question, historique=historique)
    historique += [{"role": "user", "content": question}, {"role": "assistant", "content": reponse}]
    print("-", question, "\n ", reponse)
get_client().flush()
