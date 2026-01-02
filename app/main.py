from fastapi import FastAPI
from app.graph import app_graph

from dotenv import load_dotenv
load_dotenv()

from app.core.config import validate_config
validate_config()


app = FastAPI()

@app.get("/")
def health():
    return {"status": "Medical chatbot is running"}


@app.post("/chat")
def chat(query: str):
    state = {
        "query": query,
        "route": "",
        "retrieved_chunks": [],
        "answer": "",
        "source": "",
        "confidence": 0.0
    }

    result = app_graph.invoke(state)

    return {
        "answer": result["answer"],
        "source": result["source"],
        "confidence": result["confidence"]
    }
