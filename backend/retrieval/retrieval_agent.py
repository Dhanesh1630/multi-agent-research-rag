
from backend.retrieval.semantic_search import SemanticSearch


class RetrievalAgent:

    def __init__(self):
        """
        Initialize the retrieval agent.
        """
        self.search_engine = SemanticSearch()

    def retrieve(self, query, top_k=5):
        """
        Retrieve relevant research paper passages.
        """
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Research query cannot be empty.")

        results = self.search_engine.search_documents(
            query=query,
            top_k=top_k
        )

        retrieved_chunks = []

        if not results or not results.get("documents"):
            return retrieved_chunks

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]
        ids = results["ids"][0]

        for i in range(len(documents)):
            retrieved_chunks.append({
                "chunk_id": ids[i],
                "document_id": metadatas[i]["document_id"],
                "title": metadatas[i]["title"],
                "page_number": metadatas[i]["page_number"],
                "text": documents[i],
                "similarity_score": 1 - distances[i]
            })

        return retrieved_chunks


if __name__ == "__main__":

    agent = RetrievalAgent()

    query = "What is artificial intelligence?"

    results = agent.retrieve(query)

    print("Retrieved passages:", len(results))

    for result in results:
        print("\nTitle:", result["title"])
        print("Page:", result["page_number"])
        print("Similarity:", result["similarity_score"])
        print("Text:", result["text"][:200])
