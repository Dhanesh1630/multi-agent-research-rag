from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import DocumentModel
from backend.shared.schemas import Document

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


# Save document details
@router.post("/upload")
def upload_document(
    document: Document,
    db: Session = Depends(get_db)
):
    existing_document = db.query(DocumentModel).filter(
        DocumentModel.document_id == document.document_id
    ).first()

    if existing_document:
        raise HTTPException(
            status_code=409,
            detail="Document already exists"
        )

    new_document = DocumentModel(
        document_id=document.document_id,
        title=document.title,
        file_path=document.file_path
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return {
        "message": "Document saved successfully",
        "document_id": new_document.document_id
    }


# Get all documents
@router.get("/")
def get_documents(db: Session = Depends(get_db)):
    return db.query(DocumentModel).all()


# Delete document
@router.delete("/{document_id}")
def delete_document(
    document_id: str,
    db: Session = Depends(get_db)
):
    document = db.query(DocumentModel).filter(
        DocumentModel.document_id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    db.delete(document)
    db.commit()

    return {
        "message": "Document deleted successfully"
    }