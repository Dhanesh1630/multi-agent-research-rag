
import pytest

from backend.retrieval.retrieval_agent import RetrievalAgent


class FakeSearchEngine:

    def __init__(self, results):
        self.results = results
        self.received_query = None
        self.received_top_k = None

    def search_documents(self, query, top_k):
        self.received_query = query
        self.received_top_k = top_k
        return self.results


def create_test_agent(results):
    agent = RetrievalAgent.__new__(RetrievalAgent)
    agent.search_engine = FakeSearchEngine(results)
    return agent


def create_sample_results():
    return {
        "documents": [
            ["This is sample retrieved research content."]
        ],
        "metadatas": [
            [{
                "document_id": "doc-1",
                "title": "Sample Research Paper",
                "page_number": 1
            }]
        ],
        "distances": [[0.2]],
        "ids": [["chunk-1"]]
    }


def test_retrieval_returns_passages():

    agent = create_test_agent(create_sample_results())

    results = agent.retrieve(
        query="What is RAG?",
        top_k=5
    )

    assert len(results) == 1
    assert results[0]["chunk_id"] == "chunk-1"
    assert results[0]["document_id"] == "doc-1"
    assert results[0]["title"] == "Sample Research Paper"
    assert results[0]["page_number"] == 1
    assert results[0]["text"] == "This is sample retrieved research content."
    assert results[0]["similarity_score"] == pytest.approx(0.8)


def test_retrieval_uses_correct_query_and_top_k():

    agent = create_test_agent({"documents": [], "metadatas": [], "distances": [], "ids": []})

    agent.retrieve(
        query="Explain semantic search",
        top_k=3
    )

    assert agent.search_engine.received_query == "Explain semantic search"
    assert agent.search_engine.received_top_k == 3


def test_retrieval_returns_empty_list():

    agent = create_test_agent({"documents": [], "metadatas": [], "distances": [], "ids": []})

    results = agent.retrieve(
        query="Unknown research topic",
        top_k=5
    )

    assert results == []


@pytest.mark.parametrize(
    "question",
    ["", "   ", "\n", None, 123]
)
def test_retrieval_rejects_invalid_query(question):

    agent = create_test_agent({})

    with pytest.raises(ValueError):
        agent.retrieve(query=question)
