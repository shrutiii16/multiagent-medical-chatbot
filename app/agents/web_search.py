from app.state import GraphState
from app.core.llms import gemini_llm

def websearch_agent(state: GraphState):
    prompt = f"""
    Answer the medical question using general medical knowledge.
    Avoid diagnosis.
    Add a safety disclaimer.

    Question:
    {state['query']}
    """

    answer = gemini_llm.invoke(prompt).content

    return {
        "answer": answer,
        "source": "web",
        # "confidence": 0.5
    }
