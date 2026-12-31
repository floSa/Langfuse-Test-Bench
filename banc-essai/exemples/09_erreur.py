"""Une panne provoquée : le client donne un numéro de commande qui n'existe pas."""
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langfuse import get_client
from langfuse.langchain import CallbackHandler
from outils import CLE_MODELE, CONSIGNE, MODELE, URL_MODELE, calculer_livraison, lire_commande

modele = ChatOpenAI(model=MODELE, base_url=URL_MODELE, api_key=CLE_MODELE)
agent = create_agent(modele, tools=[lire_commande, calculer_livraison], system_prompt=CONSIGNE)
try:
    agent.invoke({"messages": [{"role": "user", "content": "Où en est la commande C-404 ?"}]},
                 config={"callbacks": [CallbackHandler()], "run_name": "agent-langgraph"})
except ValueError as erreur:
    print("échec de l'agent :", erreur)
get_client().flush()
