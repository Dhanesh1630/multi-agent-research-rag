
from backend.ingestion.pdf_parser import extract_pdf_pages
from backend.ingestion.text_cleaner import clean_text
from backend.ingestion.chunker import create_chunks


def process_pdf(file_path):
    """
    Extract and clean text from a PDF.
    """

    pages = extract_pdf_pages(file_path)

    processed_pages = []

    for page in pages:
        cleaned_text = clean_text(page["text"])

        processed_pages.append({
            "page_number": page["page_number"],
            "text": cleaned_text
        })

    return processed_pages


def process_pdf_to_chunks(file_path, document_id, title):
    """
    Extract PDF text, clean it and create chunks.
    """

    pages = process_pdf(file_path)

    chunks = create_chunks(
        pages=pages,
        document_id=document_id,
        title=title,
        chunk_size=500,
        overlap=50
    )

    return chunks


if __name__ == "__main__":
    print("PDF ingestion and chunking pipeline is ready!")
