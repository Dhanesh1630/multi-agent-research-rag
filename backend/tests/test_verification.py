
from backend.verification.claim_extractor import extract_claims


def test_extract_claims():
    answer = (
        "Artificial Intelligence helps doctors. "
        "Machine Learning supports disease prediction."
    )

    claims = extract_claims(answer)

    assert len(claims) == 2

    assert claims[0]["claim_id"] == "claim_1"
    assert claims[0]["claim_text"] == "Artificial Intelligence helps doctors."

    assert claims[1]["claim_id"] == "claim_2"
    assert claims[1]["claim_text"] == "Machine Learning supports disease prediction."


def test_empty_answer():
    assert extract_claims("") == []
