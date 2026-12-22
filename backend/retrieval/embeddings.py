
from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(self, model_name="all-MiniLM-L6-v2"):
        """
        Load the Sentence Transformer model.
        """
        self.model = SentenceTransformer(model_name)

    def generate_embeddings(self, texts):
        """
        Convert text into numerical vectors.
        """
        if isinstance(texts, str):
            texts = [texts]

        if not isinstance(texts, list):
            raise TypeError("Input must be a string or a list of strings.")

        if not texts:
            return []

        if not all(isinstance(text, str) and text.strip() for text in texts):
            raise ValueError("All texts must be non-empty strings.")

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings.tolist()

    def generate_single_embedding(self, text):
        """
        Generate embedding for a single text.
        """
        result = self.generate_embeddings([text])
        return result[0]


if __name__ == "__main__":

    embedding_model = EmbeddingModel()

    sample_text = [
        "Artificial intelligence is transforming research."
    ]

    result = embedding_model.generate_embeddings(sample_text)

    print("Embedding generated successfully!")
    print("Vector dimensions:", len(result[0]))
