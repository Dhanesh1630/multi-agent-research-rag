from typing import Optional
from langchain_core.tools import tool
from backend.retrieval.semantic_search import semantic_search


@tool
def retrieve_documents(
    query: str,
    document_ids: Optional[list[str]] = None,
    top_k: int = 5
) -> list:
    """
    Retrieve relevant research paper passages based on a question.

    Args:
        query: User's search question.
        document_ids: Optional list of document IDs to search.
        top_k: Maximum number of results.

    Returns:
        Relevant research paper chunks with metadata and similarity scores.
    """

    results = semantic_search(
        query=query,
        top_k=top_k,
        document_ids=document_ids
    )

    return results
