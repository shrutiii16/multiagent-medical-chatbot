from langgraph.graph import StateGraph, END
from app.state import GraphState

from app.agents.query_understanding import query_understanding_agent
from app.agents.router import router
from app.agents.web_search import websearch_agent

from app.agents.cardiology import cardiology_agent
from app.agents.pediatrics import pediatrics_agent
from app.agents.dermatology import dermatology_agent
from app.agents.gemini_fallback import gemini_fallback_agent
from app.agents.verifier import verification_agent
graph = StateGraph(GraphState)

graph.add_node("understand", query_understanding_agent)
graph.add_node("cardiology", cardiology_agent)
graph.add_node("pediatrics", pediatrics_agent)
graph.add_node("dermatology", dermatology_agent)
graph.add_node("web", websearch_agent)
graph.add_node("verify", verification_agent)

graph.set_entry_point("understand")

graph.add_conditional_edges(
    "understand",
    router,
    {
        "cardiology": "cardiology",
        "pediatrics": "pediatrics",
        "dermatology": "dermatology",
        "web": "web"
    }
)

graph.add_conditional_edges(
    "cardiology",
    lambda state: "web" if state.get("source") == "db_not_found" else "verify",
    {
        "web": "web",
        "verify": "verify",
    }
)

graph.add_conditional_edges(
    "pediatrics",
    lambda state: "web" if state.get("source") == "db_not_found" else "verify",
    {
        "web": "web",
        "verify": "verify",
    }
)

graph.add_conditional_edges(
    "dermatology",
    lambda state: "web" if state.get("source") == "db_not_found" else "verify",
    {
        "web": "web",
        "verify": "verify",
    }
)
graph.add_edge("web", "verify")
graph.add_edge("verify", END)

app_graph = graph.compile()
