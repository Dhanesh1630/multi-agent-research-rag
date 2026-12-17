
def chunk_text(text, chunk_size=500, overlap=50):
    """
    Split text into smaller chunks with overlap.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def create_chunks(pages, document_id, title, chunk_size=500, overlap=50):
    """
    Create text chunks while preserving document and page metadata.
    """

    all_chunks = []
    chunk_number = 1

    for page in pages:

        page_number = page["page_number"]
        text = page["text"]

        text_chunks = chunk_text(text, chunk_size, overlap)

        for chunk in text_chunks:

            all_chunks.append({
                "chunk_id": f"{document_id}_chunk_{chunk_number}",
                "document_id": document_id,
                "title": title,
                "page_number": page_number,
                "text": chunk
            })

            chunk_number += 1

    return all_chunks
