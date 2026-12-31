"""Une note posée par le programme : la livraison annoncée est-elle la bonne ?"""
from agent_maison import agent
from langfuse import get_client, observe
from outils import QUESTION


@observe(name="question-notee")
def question_notee():
    reponse = agent(QUESTION)
    juste = "12,20" in reponse or "12.20" in reponse or "12,2 " in reponse
    get_client().score_current_trace(name="prix-juste", value=1 if juste else 0, data_type="BOOLEAN",
                                     comment="prix attendu : 12,20 €")
    return reponse, juste


print(question_notee())
get_client().flush()
