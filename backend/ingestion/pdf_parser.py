import pymupdf
import os


def extract_pdf_pages(file_path):
    """
    Extract text from every page of a PDF.

    Returns a list of dictionaries containing page numbers and text.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    if not file_path.lower().endswith(".pdf"):
        raise ValueError("Only PDF files are supported.")

    pages = []

    try:
        document = pymupdf.open(file_path)

        try:
            if document.page_count == 0:
                raise ValueError("The PDF contains no pages.")

            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text("text").strip()

                pages.append({
                    "page_number": page_number,
                    "text": page_text
                })

        finally:
            document.close()

    except Exception as e:
        raise ValueError(f"Unable to read PDF: {e}") from e

    return pages
