from fastapi import APIRouter
from pydantic import BaseModel

from src.embeddings.embedder import embed_text
from src.retrieval.faiss_search import search_recipes
from src.embeddings.index import load_faiss_index

router = APIRouter()

# Load once at startup
faiss_index, metadata = load_faiss_index()


class ChatRequest(BaseModel):
    ingredients: str
    top_k: int = 5


@router.post("/chat")
def chat(request: ChatRequest):
    query_text = request.ingredients.strip().lower()

    query_embedding = embed_text(query_text)

    results = search_recipes(
        query_embedding=query_embedding,
        faiss_index=faiss_index,
        metadata=metadata,
        query_ingredients=query_text,
        top_k=request.top_k
    )

    return {"recipes": results}
