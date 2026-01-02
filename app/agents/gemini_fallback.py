from app.state import GraphState
from app.core.llms import gemini_llm

def gemini_fallback_agent(state: GraphState):
    """
    Fallback agent when answer is not found in reference PDFs.
    Uses Gemini for general medical knowledge (no web search).
    """

    prompt = f"""
    The following medical question was NOT found in the provided
    reference documents.

    Answer using general medical knowledge.
    Clearly mention that this answer is NOT from the provided references.
    Avoid diagnosis and include a safety disclaimer.

    Question:
    {state['query']}
    """

    answer = gemini_llm.invoke(prompt).content

    return {
        "answer": answer,
        "source": "web"
    }
