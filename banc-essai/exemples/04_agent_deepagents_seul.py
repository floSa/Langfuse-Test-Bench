"""Agent Deep Agents, sans suivi."""
from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
from outils import CLE_MODELE, CONSIGNE, MODELE, QUESTION, URL_MODELE, calculer_livraison, lire_commande

modele = ChatOpenAI(model=MODELE, base_url=URL_MODELE, api_key=CLE_MODELE)
agent = create_deep_agent(model=modele, tools=[lire_commande, calculer_livraison], system_prompt=CONSIGNE)

resultat = agent.invoke({"messages": [{"role": "user", "content": QUESTION}]})
print(resultat["messages"][-1].content)
