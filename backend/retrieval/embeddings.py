
from sentence_transformers import SentenceTransformer


# Load the pre-trained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(texts):
    """
    Convert a list of text chunks into numerical embeddings.
    """

    if not texts:
        return []

    embeddings = model.encode(texts)

    return embeddings
