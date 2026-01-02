from app.state import GraphState
from app.vectorstore import retrieve_documents
from app.core.llms import rag_llm

def dermatology_agent(state: GraphState):
    docs = retrieve_documents(
        query=state["query"],
        domain="dermatology"
    )

    if not docs:
        return {
            "answer": "Not available in the provided medical reference documents.",
            "source": "db_not_found",
            "confidence": 0.0
        }

    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
    Answer ONLY using the context below.
    If not present, say NOT IN REFERENCE.

    Context:
    {context}

    Question:
    {state['query']}
    """

    answer = rag_llm.invoke(prompt).content

    return {
        "answer": answer,
        "retrieved_chunks": context,
        "source": "vector_db"
    }
