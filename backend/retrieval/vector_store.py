
import chromadb
from chromadb.config import Settings


class VectorStore:

    def __init__(self, collection_name="research_papers"):
        """
        Initialize ChromaDB persistent storage.
        """
        self.client = chromadb.PersistentClient(
            path="./chroma_db",
            settings=Settings(anonymized_telemetry=False)
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, chunks, embeddings):
        """
        Store document chunks and embeddings in ChromaDB.
        """
        if not chunks:
            return

        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings must have the same length.")

        ids = [chunk["chunk_id"] for chunk in chunks]
        documents = [chunk["text"] for chunk in chunks]

        metadatas = [
            {
                "document_id": chunk["document_id"],
                "title": chunk["title"],
                "page_number": chunk["page_number"]
            }
            for chunk in chunks
        ]

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

        print(f"Successfully stored {len(chunks)} chunks!")

    def search(self, query_embedding, top_k=5):
        """
        Search for relevant document chunks.
        """
        if not query_embedding:
            raise ValueError("Query embedding cannot be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be greater than 0.")

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        return results

    def delete_document(self, document_id):
        """
        Delete all chunks belonging to a document.
        """
        self.collection.delete(
            where={"document_id": document_id}
        )

        print(f"Deleted document: {document_id}")


if __name__ == "__main__":

    vector_store = VectorStore()

    print("ChromaDB vector store initialized successfully!")
