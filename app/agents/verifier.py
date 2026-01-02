from app.state import GraphState
from app.core.llms import rag_llm

def verification_agent(state: GraphState):
    source = state.get("source", "unknown")

    prompt = f"""
    You are a medical answer verification agent.

    Question:
    {state['query']}

    Answer:
    {state['answer']}

    Answer source:
    {source}

    Tasks:
    1. Evaluate how relevant and correct the answer is.
    2. Evaluate medical safety (no diagnosis, no prescriptions).
    3. Assign a confidence score between 0 and 1.

    Guidelines:
    - Start with a base confidence based on answer quality.
    - If the source is 'gemini_general_knowledge', reduce confidence
      to reflect lack of reference grounding.
    - Do NOT use fixed or hard-coded values.
    - The final confidence must be justified by answer quality.

    Output format (ONLY):
    CONFIDENCE:<number>
    """

    response = rag_llm.invoke(prompt).content.strip()

    try:
        confidence = float(response.split(":")[-1].strip())
    except Exception:
        confidence = 0.0

    return {
        "confidence": confidence
    }
