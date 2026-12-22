from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import QueryModel, ResponseModel
from backend.shared.schemas import ResearchQuery

router = APIRouter(
    prefix="/research",
    tags=["Research"]
)


# Submit a research question
@router.post("/query")
def submit_research_query(
    request: ResearchQuery,
    db: Session = Depends(get_db)
):
    query = QueryModel(
        question=request.question,
        selected_document_ids=request.selected_document_ids,
        execution_mode=request.execution_mode
    )

    db.add(query)
    db.commit()
    db.refresh(query)

    return {
        "message": "Research query saved successfully",
        "query_id": query.id,
        "question": query.question
    }


# Get research history
@router.get("/history")
def get_research_history(db: Session = Depends(get_db)):
    return db.query(QueryModel).order_by(
        QueryModel.id.desc()
    ).all()


# Get research results
@router.get("/results/{query_id}")
def get_research_results(
    query_id: int,
    db: Session = Depends(get_db)
):
    query = db.query(QueryModel).filter(
        QueryModel.id == query_id
    ).first()

    if not query:
        raise HTTPException(
            status_code=404,
            detail="Query not found"
        )

    response = db.query(ResponseModel).filter(
        ResponseModel.query_id == query_id
    ).first()

    return {
        "query": query,
        "response": response
    }