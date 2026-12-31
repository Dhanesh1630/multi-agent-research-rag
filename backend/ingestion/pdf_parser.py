
import pymupdf
import os


def extract_pdf_pages(file_path):
    """
    Extract text from every page of a PDF.

    Args:
        file_path: Path to the PDF file.

    Returns:
        A list of dictionaries containing page numbers and text.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    pages = []

    document = pymupdf.open(file_path)

    try:
        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text("text")

            pages.append({
                "page_number": page_number,
                "text": page_text
            })

    finally:
        document.close()

    return pages
