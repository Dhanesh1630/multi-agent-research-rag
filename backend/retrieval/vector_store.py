
import chromadb
from backend.retrieval.embeddings import generate_embeddings


# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")

# Create a new collection using cosine distance
collection = client.get_or_create_collection(
    name="research_papers_cosine",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks):
    """
    Store text chunks, embeddings, and metadata in ChromaDB.
    """

    if not chunks:
        return

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    collection.upsert(
        ids=[chunk["chunk_id"] for chunk in chunks],
        embeddings=embeddings.tolist(),
        documents=texts,
        metadatas=[
            {
                "document_id": chunk["document_id"],
                "title": chunk["title"],
                "page_number": chunk["page_number"]
            }
            for chunk in chunks
        ]
    )

    print("Chunks stored successfully!")


def get_collection():
    """
    Return the ChromaDB collection.
    """

    return collection


def delete_document(document_id):
    """
    Delete all chunks belonging to a particular document.
    """

    collection.delete(
        where={"document_id": document_id}
    )

    print(f"Document '{document_id}' deleted successfully!")
