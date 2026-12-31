"""Agent Deep Agents, suivi par Langfuse."""
from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
from langfuse import get_client                                       # AJOUT
from langfuse.langchain import CallbackHandler                        # AJOUT
from outils import CLE_MODELE, CONSIGNE, MODELE, QUESTION, URL_MODELE, calculer_livraison, lire_commande

modele = ChatOpenAI(model=MODELE, base_url=URL_MODELE, api_key=CLE_MODELE)
agent = create_deep_agent(model=modele, tools=[lire_commande, calculer_livraison], system_prompt=CONSIGNE)

suivi = CallbackHandler()                                             # AJOUT
resultat = agent.invoke(
    {"messages": [{"role": "user", "content": QUESTION}]},
    config={"callbacks": [suivi], "run_name": "agent-deepagents"},    # AJOUT
)
print(resultat["messages"][-1].content)
get_client().flush()                                                  # AJOUT
