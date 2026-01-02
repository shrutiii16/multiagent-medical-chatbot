from app.state import GraphState
from app.core.models import rag_llm

def query_understanding_agent(state: GraphState):
    prompt = f"""
    Classify the medical query into one category:
    cardiology, pediatrics, dermatology.

    Query: {state['query']}
    Only return the category.
    """

    route = rag_llm.invoke(prompt).content.strip().lower()

    print("🧠 Query understanding → route:", route)

    return {
        "route": route
    }
