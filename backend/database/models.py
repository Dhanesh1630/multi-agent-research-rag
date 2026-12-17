
from sqlalchemy import (
    Boolean, Column, DateTime, Float, ForeignKey,
    Integer, String, Text, JSON
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


# 1. Documents table
class DocumentModel(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String(100), unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    file_path = Column(Text, nullable=False)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())


# 2. Queries table
class QueryModel(Base):
    __tablename__ = "queries"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(Text, nullable=False)
    selected_document_ids = Column(JSON, nullable=True)
    execution_mode = Column(String(50), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 3. Responses table
class ResponseModel(Base):
    __tablename__ = "responses"

    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, ForeignKey("queries.id"), nullable=False)
    answer = Column(Text, nullable=False)
    latency = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 4. Citations table
class CitationModel(Base):
    __tablename__ = "citations"

    id = Column(Integer, primary_key=True, index=True)
    response_id = Column(Integer, ForeignKey("responses.id"), nullable=False)
    document_id = String(100)
    chunk_id = String(100)
    page_number = Column(Integer)
    citation_text = Column(Text)


# 5. Verification results table
class VerificationResultModel(Base):
    __tablename__ = "verification_results"

    id = Column(Integer, primary_key=True, index=True)
    response_id = Column(Integer, ForeignKey("responses.id"), nullable=False)
    claim_id = Column(String(100), nullable=False)
    claim_text = Column(Text)
    status = Column(String(50))
    evidence_ids = Column(JSON)
    reason = Column(Text)
    citation_validity = Column(Boolean)


# 6. Agent runs table
class AgentRunModel(Base):
    __tablename__ = "agent_runs"

    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, ForeignKey("queries.id"), nullable=True)
    agent_name = Column(String(100), nullable=False)
    status = Column(String(50))
    input_data = Column(JSON)
    output_data = Column(JSON)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    finished_at = Column(DateTime(timezone=True))


# 7. Evaluation runs table
class EvaluationRunModel(Base):
    __tablename__ = "evaluation_runs"

    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, ForeignKey("queries.id"), nullable=True)
    metric_name = Column(String(100))
    score = Column(Float)
    details = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
