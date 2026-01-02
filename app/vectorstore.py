from langchain_community.vectorstores import FAISS
from app.core.models import embeddings
from app.core.config import FAISS_INDEX_PATH

db = FAISS.load_local(
    FAISS_INDEX_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)


def retrieve_documents(query: str, domain: str, k: int = 4):
    """
    Retrieve documents from FAISS filtered by medical domain.
    """
    docs = db.similarity_search(
        query=query,
        k=k,
        filter={"domain": domain}
    )
    return docs
