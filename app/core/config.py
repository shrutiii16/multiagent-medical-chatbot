import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

RAG_LLM_MODEL = "llama-3.1-8b-instant"
WEB_LLM_MODEL = "models/gemini-2.5-flash"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

VECTORSTORE_PATH = "vectorstore"

FAISS_INDEX_PATH = os.getenv(
    "FAISS_INDEX_PATH",
    "vectorstore/faiss_index"
)

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

TOP_K = 4
SIMILARITY_THRESHOLD = 0.25 

SUPPORTED_DOMAINS = [
    "cardiology",
    "pediatrics",
    "dermatology"
]

DEFAULT_FALLBACK_DOMAIN = "web"
MIN_CONFIDENCE_THRESHOLD = 0.5

def validate_config():
    missing = []

    if not GROQ_API_KEY:
        missing.append("GROQ_API_KEY")
    if not GOOGLE_API_KEY:
        missing.append("GOOGLE_API_KEY")
    if missing:
        raise EnvironmentError(
            f"Missing environment variables: {', '.join(missing)}"
        )
