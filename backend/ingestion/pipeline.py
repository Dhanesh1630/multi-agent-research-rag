
from backend.ingestion.pdf_parser import extract_pdf_pages
from backend.ingestion.metadata_extractor import extract_metadata
from backend.ingestion.text_cleaner import clean_text
from backend.ingestion.chunker import create_chunks
from backend.retrieval.vector_store import store_chunks


def ingest_document(file_path, document_id):
    """
    Complete PDF ingestion pipeline.

    Steps:
    1. Extract PDF pages
    2. Extract document metadata
    3. Clean extracted text
    4. Create text chunks
    5. Store chunks in ChromaDB
    """

    # Step 1: Extract PDF pages
    pages = extract_pdf_pages(file_path)

    # Step 2: Extract metadata
    metadata = extract_metadata(pages, document_id)

    # Step 3: Clean text on every page
    for page in pages:
        page["text"] = clean_text(page["text"])

    # Step 4: Create chunks
    chunks = create_chunks(
        pages,
        document_id,
        metadata["title"]
    )

    # Step 5: Store chunks in ChromaDB
    store_chunks(chunks)

    print(f"Document '{document_id}' ingested successfully!")

    return {
        "metadata": metadata,
        "total_pages": len(pages),
        "total_chunks": len(chunks)
    }
