from pydantic import BaseModel
from typing import List


class Document(BaseModel):
    document_id: str
    title: str
    file_path: str


class Passage(BaseModel):
    chunk_id: str
    document_id: str
    page_number: int
    text: str
    similarity_score: float


class ResearchQuery(BaseModel):
    question: str
    selected_document_ids: List[str]
    execution_mode: str


class Claim(BaseModel):
    claim_id: str
    claim_text: str
    evidence_ids: List[str]


class VerificationResult(BaseModel):
    claim_id: str
    status: str
    evidence_ids: List[str]
    reason: str
    citation_validity: bool


class ResearchResponse(BaseModel):
    answer: str
    citations: List[str]
    claims: List[Claim]
    verification_results: List[VerificationResult]
    latency: float