
import re


def clean_text(text):
    """
    Clean extracted PDF text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Remove null characters
    text = text.replace("\x00", "")

    # Normalize line breaks
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove extra spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces before and after line breaks
    text = re.sub(r" *\n *", "\n", text)

    # Remove unnecessary blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
