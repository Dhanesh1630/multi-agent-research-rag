
from backend.retrieval.embeddings import generate_embeddings
from backend.retrieval.vector_store import get_collection


def semantic_search(query, top_k=5, document_ids=None):
    """
    Search research papers using cosine similarity.
    """

    if top_k <= 0:
        raise ValueError("top_k must be greater than 0")

    collection = get_collection()

    query_embedding = generate_embeddings([query])

    # Support both NumPy arrays and Python lists
    if hasattr(query_embedding, "tolist"):
        query_embedding = query_embedding.tolist()

    # Apply document-specific filtering
    where_filter = None

    if document_ids:
        where_filter = {
            "document_id": {"$in": document_ids}
        }

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k,
        where=where_filter
    )

    search_results = []

    if results["documents"] and results["documents"][0]:

        for i in range(len(results["documents"][0])):

            distance = results["distances"][0][i]

            # Convert cosine distance into cosine similarity
            similarity_score = 1 - distance

            search_results.append({
                "chunk_id": results["ids"][0][i],
                "document_id": results["metadatas"][0][i]["document_id"],
                "title": results["metadatas"][0][i]["title"],
                "page_number": results["metadatas"][0][i]["page_number"],
                "text": results["documents"][0][i],
                "similarity_score": round(similarity_score, 4)
            })

    return search_results
