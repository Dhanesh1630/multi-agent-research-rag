
from langchain_core.tools import tool
from backend.retrieval.semantic_search import semantic_search


@tool
def retrieve_documents(query: str, top_k: int = 5, document_ids: list[str] = None) -> list:
    """
    Retrieve relevant research paper passages based on a question.

    Args:
        query: User's search question.
        top_k: Maximum number of results.
        document_ids: Optional list of document IDs to search.

    Returns:
        Relevant research paper chunks with metadata and similarity scores.
    """

    results = semantic_search(
        query=query,
        top_k=top_k,
        document_ids=document_ids
    )

    return results
