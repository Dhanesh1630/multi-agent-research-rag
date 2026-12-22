
import pymupdf
import os


def extract_pdf_pages(file_path):
    """
    Extract text, font sizes and positions from every PDF page.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    pages = []

    document = pymupdf.open(file_path)

    try:
        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text("text")
            page_dict = page.get_text("dict")

            layout = []

            for block in page_dict["blocks"]:
                for line in block.get("lines", []):
                    for span in line.get("spans", []):

                        text = span["text"].strip()

                        if text:
                            layout.append({
                                "text": text,
                                "font_size": span["size"],
                                "bbox": span["bbox"]
                            })

            pages.append({
                "page_number": page_number,
                "text": page_text,
                "layout": layout
            })

    finally:
        document.close()

    return pages
