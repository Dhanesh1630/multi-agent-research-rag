
from backend.retrieval.embeddings import EmbeddingModel
from backend.retrieval.vector_store import VectorStore


class SemanticSearch:

    def __init__(self):
        """
        Initialize embedding model and vector database.
        """
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    def search_documents(self, query, top_k=5):
        """
        Search for relevant research paper chunks.
        """
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Search query cannot be empty.")

        # Generate embedding for the query
        query_embedding = self.embedding_model.generate_single_embedding(query)

        # Search in ChromaDB
        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results


if __name__ == "__main__":

    search_engine = SemanticSearch()

    query = "What is artificial intelligence?"

    results = search_engine.search_documents(query)

    print("Semantic search completed successfully!")
    print(results)
