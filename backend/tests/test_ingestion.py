
from backend.ingestion.text_cleaner import clean_text
from backend.ingestion.chunker import chunk_text, create_chunks
from backend.ingestion.metadata_extractor import extract_metadata


def test_clean_text():
    text = "  Artificial Intelligence   \n\n\n helps doctors.  "

    result = clean_text(text)

    assert result == "Artificial Intelligence\n\nhelps doctors."


def test_chunk_text():
    text = " ".join(["AI"] * 1200)

    chunks = chunk_text(text, chunk_size=500, overlap=50)

    assert len(chunks) == 3
    assert len(chunks[0].split()) == 500


def test_create_chunks():
    pages = [
        {"page_number": 1, "text": "Artificial Intelligence helps doctors."},
        {"page_number": 2, "text": "Machine Learning supports healthcare."}
    ]

    chunks = create_chunks(
        pages,
        "paper_01",
        "AI in Healthcare",
        chunk_size=500,
        overlap=50
    )

    assert len(chunks) == 2
    assert chunks[0]["chunk_id"] == "paper_01_chunk_1"
    assert chunks[0]["page_number"] == 1
    assert chunks[1]["page_number"] == 2


def test_extract_metadata():
    pages = [
        {
            "page_number": 1,
            "text": "Title: AI in Healthcare\nAuthors: John Smith"
        }
    ]

    metadata = extract_metadata(pages, "paper_01")

    assert metadata["document_id"] == "paper_01"
    assert metadata["title"] == "AI in Healthcare"
    assert metadata["authors"] == "John Smith"
