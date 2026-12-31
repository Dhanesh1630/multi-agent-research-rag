
def extract_metadata(pages, document_id):
    """
    Extract basic metadata from research paper pages.
    """

    full_text = "\n".join(
        page["text"] for page in pages
    )

    title = None
    authors = None

    for line in full_text.splitlines():
        line = line.strip()

        if line.lower().startswith("title:"):
            title = line.split(":", 1)[1].strip()

        elif line.lower().startswith("authors:"):
            authors = line.split(":", 1)[1].strip()

    if title is None:
        for line in full_text.splitlines():
            line = line.strip()

            if line:
                title = line
                break

    metadata = {
        "document_id": document_id,
        "title": title,
        "authors": authors
    }

    return metadata
