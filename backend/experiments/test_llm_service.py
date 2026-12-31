
from backend.services.llm_service import LLMService


def main():

    llm = LLMService()

    print("LLM Service initialized successfully")

    prompt = """
    Explain Retrieval-Augmented Generation (RAG)
    in three simple sentences.
    """

    response = llm.generate_response(prompt)

    print("\nGenerated Response:\n")
    print(response)


if __name__ == "__main__":
    main()
