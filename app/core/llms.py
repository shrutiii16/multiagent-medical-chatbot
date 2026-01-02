from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import (
    GROQ_API_KEY,
    GOOGLE_API_KEY,
    RAG_LLM_MODEL,
    WEB_LLM_MODEL
)

rag_llm = ChatGroq(
    model=RAG_LLM_MODEL,
    temperature=0,
    api_key=GROQ_API_KEY
)

gemini_llm = ChatGoogleGenerativeAI(
    model=WEB_LLM_MODEL,
    temperature=0.2,
    google_api_key=GOOGLE_API_KEY
)
