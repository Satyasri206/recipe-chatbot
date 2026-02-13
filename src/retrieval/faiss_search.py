import numpy as np
import faiss
from typing import List, Dict


def ingredient_overlap(query_ingredients: str, recipe_ingredients: str):
    """
    Computes ingredient overlap count and ratio.
    """
    q = set(i.strip().lower() for i in query_ingredients.split(","))
    r = set(i.strip().lower() for i in recipe_ingredients.split(","))

    common = q.intersection(r)
    overlap_count = len(common)
    overlap_ratio = overlap_count / max(len(q), 1)

    return overlap_count, overlap_ratio


def search_recipes(
    query_embedding: np.ndarray,
    faiss_index: faiss.Index,
    metadata: List[Dict],
    query_ingredients: str,
    top_k: int = 5,
    min_score: float = 0.3,
    min_overlap: int = 2,
    min_overlap_ratio: float = 0.4,
    
):
    """
    Hybrid retrieval:
    - FAISS semantic search
    - Ingredient overlap filtering
    """

    # Ensure query is a 2D float32 ndarray (FAISS expects shape (n_queries, dim))
    query_vec = np.asarray(query_embedding, dtype=np.float32)
    if query_vec.ndim == 1:
        query_vec = query_vec.reshape(1, -1)
    elif query_vec.ndim != 2:
        raise ValueError("query_embedding must be a 1D or 2D array-like")

    # Normalize query for cosine similarity
    faiss.normalize_L2(query_vec)

    # Search more initially, then filter
    scores, indices = faiss_index.search(query_vec, top_k * 3)

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx == -1 or score < min_score:
            continue

        recipe = metadata[idx]

        overlap_count, overlap_ratio = ingredient_overlap(
            query_ingredients,
            recipe["ingredients"]
        )

        # HARD FILTER (this fixes your red rice issue)
        if overlap_count < min_overlap and overlap_ratio < min_overlap_ratio:
            continue

        results.append({
            "name": recipe["name"],
            "ingredients": recipe["ingredients"],
            "instructions": recipe.get("instructions", ""),
            "score": float(score),
            "overlap_count": overlap_count,
        })

        if len(results) >= top_k:
            break

    return results
