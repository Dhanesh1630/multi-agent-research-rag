from backend.ingestion.metadata_extractor import extract_metadata


def test_pdf_extraction():
    from backend.ingestion.pdf_parser import extract_pdf_pages
    from pathlib import Path

    pdf_files = list(Path("research_papers").glob("*.pdf"))
    assert len(pdf_files) > 0

    pages = extract_pdf_pages(str(pdf_files[0]))

    assert len(pages) > 0
    assert "text" in pages[0]


def test_clean_text():
    from backend.ingestion.text_cleaner import clean_text

    text = "  Artificial   Intelligence  "
    result = clean_text(text)

    assert result == "Artificial Intelligence"


def test_chunk_text():
    from backend.ingestion.chunker import chunk_text

    text = "Artificial intelligence " * 100
    chunks = chunk_text(text, chunk_size=100, overlap=10)

    assert len(chunks) > 0


def test_create_chunks():
    from backend.ingestion.chunker import create_chunks

    pages = [
        {"page_number": 1, "text": "Artificial intelligence research."}
    ]

    chunks = create_chunks(pages, "test_paper", "Test Title")

    assert len(chunks) > 0


def test_extract_metadata():
    pages = [
        {
            "page_number": 1,
            "text": "Title: AI in Healthcare\nAuthors: John Smith"
        }
    ]

    metadata = extract_metadata(pages, "test_paper")

    assert metadata["document_id"] == "test_paper"
    assert metadata["title"] == "AI in Healthcare"
    assert metadata["authors"] == "John Smith"
