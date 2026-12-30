
import re


def extract_claims(answer):
    """
    Extract individual factual claims from an AI-generated answer.
    """

    if not isinstance(answer, str):
        raise TypeError("Answer must be a string")

    if not answer.strip():
        return []

    # Split the answer into individual sentences
    sentences = re.split(r'(?<=[.!?])\s+', answer.strip())

    claims = []
    claim_number = 1

    for sentence in sentences:
        sentence = sentence.strip()

        if sentence:
            claims.append({
                "claim_id": f"claim_{claim_number}",
                "claim_text": sentence
            })

            claim_number += 1

    return claims
