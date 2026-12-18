
from backend.retrieval import semantic_search as search_module


class FakeCollection:

    def query(self, **kwargs):
        return {
            "ids": [["paper_01_chunk_1"]],
            "documents": [["Artificial Intelligence helps doctors."]],
            "metadatas": [[
                {
                    "document_id": "paper_01",
                    "title": "AI in Healthcare",
                    "page_number": 1
                }
            ]],
            "distances": [[0.2]]
        }


def test_semantic_search(monkeypatch):

    monkeypatch.setattr(
        search_module,
        "generate_embeddings",
        lambda texts: [[0.1, 0.2, 0.3]]
    )

    monkeypatch.setattr(
        search_module,
        "get_collection",
        lambda: FakeCollection()
    )

    results = search_module.semantic_search(
        "How does AI help doctors?",
        top_k=3
    )

    assert len(results) == 1
    assert results[0]["chunk_id"] == "paper_01_chunk_1"
    assert results[0]["document_id"] == "paper_01"
    assert results[0]["page_number"] == 1
    assert results[0]["text"] == "Artificial Intelligence helps doctors."


def test_document_filter(monkeypatch):

    fake_collection = FakeCollection()

    monkeypatch.setattr(
        search_module,
        "generate_embeddings",
        lambda texts: [[0.1, 0.2, 0.3]]
    )

    monkeypatch.setattr(
        search_module,
        "get_collection",
        lambda: fake_collection
    )

    results = search_module.semantic_search(
        "How does AI help doctors?",
        document_ids=["paper_01"]
    )

    assert len(results) == 1
