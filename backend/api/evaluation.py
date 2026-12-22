from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import EvaluationRunModel

router = APIRouter(
    prefix="/evaluation",
    tags=["Evaluation"]
)


# Get all evaluation results
@router.get("/results")
def get_evaluation_results(
    db: Session = Depends(get_db)
):
    results = db.query(EvaluationRunModel).order_by(
        EvaluationRunModel.id.desc()
    ).all()

    return results