
import chromadb
from backend.retrieval.embeddings import generate_embeddings


# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")

# Create or load the collection
collection = client.get_or_create_collection(
    name="research_papers"
)


def store_chunks(chunks):
    """
    Store text chunks, embeddings, and metadata in ChromaDB.
    """

    if not chunks:
        return

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    collection.add(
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
