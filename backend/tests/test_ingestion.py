
from pathlib import Path

import pytest

from backend.ingestion.text_cleaner import clean_text
from backend.ingestion.chunker import create_chunks
from backend.ingestion.pipeline import process_pdf_to_chunks


def test_clean_text():
    text = "  Research   Paper \n\n RAG  "

    result = clean_text(text)

    assert result == "Research Paper\n\nRAG"


def test_create_chunks():
    pages = [
        {
            "page_number": 1,
            "text": "This is a sample research paper. " * 50
        }
    ]

    chunks = create_chunks(
        pages=pages,
        document_id="test-document",
        title="Test Research Paper",
        chunk_size=100,
        overlap=20
    )

    assert len(chunks) > 0
    assert chunks[0]["document_id"] == "test-document"
    assert chunks[0]["title"] == "Test Research Paper"
    assert chunks[0]["page_number"] == 1
    assert chunks[0]["text"]


def test_process_pdf_to_chunks():
    sample_pdf = Path(
        "uploaded_papers/sample_research_paper_rag.pdf"
    )

    if not sample_pdf.exists():
        pytest.skip("Sample PDF not found in uploaded_papers folder.")

    chunks = process_pdf_to_chunks(
        file_path=str(sample_pdf),
        document_id="test-pdf-document",
        title="Sample Research Paper"
    )

    assert len(chunks) > 0

    for chunk in chunks:
        assert chunk["document_id"] == "test-pdf-document"
        assert chunk["text"]
