from typing import TypedDict, List, Dict, Any

class GraphState(TypedDict):
    query: str
    route: str
    retrieved_chunks: List[str]
    answer: str
    source: str
    confidence: float
