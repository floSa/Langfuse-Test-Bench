"""La consigne de l'agent vient de Langfuse : la changer à l'écran suffit, sans toucher au programme."""
from agent_maison import agent
from langfuse import get_client, propagate_attributes
from outils import CONSIGNE, QUESTION

prompt = get_client().get_prompt("consigne-atelier", label="production", fallback=CONSIGNE)
print("version utilisée :", prompt.version)
with propagate_attributes(prompt=prompt):          # relie chaque appel au modèle à cette version
    print(agent(QUESTION, consigne=prompt.compile()))
get_client().flush()
