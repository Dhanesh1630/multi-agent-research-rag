
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import DocumentModel
from backend.ingestion.pipeline import process_pdf_to_chunks
from backend.retrieval.embeddings import EmbeddingModel
from backend.retrieval.vector_store import VectorStore


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

UPLOAD_DIR = Path("uploaded_papers")

# Reuse models instead of loading them for every request
embedding_model = None
vector_store = None


def get_embedding_model():
    global embedding_model

    if embedding_model is None:
        embedding_model = EmbeddingModel()

    return embedding_model


def get_vector_store():
    global vector_store

    if vector_store is None:
        vector_store = VectorStore()

    return vector_store


# Upload and process PDF
@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(content) > 50 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 50 MB."
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    document_id = uuid4().hex
    filename = Path(file.filename.replace("\\", "/")).name

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    file_path = UPLOAD_DIR / f"{document_id}_{filename}"

    vectors_saved = False

    try:
        # Save PDF
        file_path.write_bytes(content)

        # Extract text and create chunks
        chunks = process_pdf_to_chunks(
            file_path=str(file_path),
            document_id=document_id,
            title=filename
        )

        if not chunks:
            raise HTTPException(
                status_code=422,
                detail="No readable text found in the PDF."
            )

        # Generate embeddings
        model = get_embedding_model()

        texts = [chunk["text"] for chunk in chunks]

        embeddings = model.generate_embeddings(texts)

        if not embeddings:
            raise ValueError("Embedding generation failed.")

        # Store chunks in ChromaDB
        store = get_vector_store()

        store.add_documents(
            chunks=chunks,
            embeddings=embeddings
        )

        vectors_saved = True

        # Save metadata in PostgreSQL
        document = DocumentModel(
            document_id=document_id,
            title=filename,
            file_path=str(file_path.resolve())
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return {
            "message": "PDF uploaded and processed successfully!",
            "document_id": document_id,
            "title": filename,
            "total_chunks": len(chunks),
            "embedding_dimensions": len(embeddings[0])
        }

    except HTTPException:
        db.rollback()

        if vectors_saved:
            try:
                get_vector_store().delete_document(document_id)
            except Exception as cleanup_error:
                print("Vector cleanup failed:", cleanup_error)

        file_path.unlink(missing_ok=True)
        raise

    except Exception as error:
        db.rollback()

        if vectors_saved:
            try:
                get_vector_store().delete_document(document_id)
            except Exception as cleanup_error:
                print("Vector cleanup failed:", cleanup_error)

        file_path.unlink(missing_ok=True)

        print("PDF upload error:", error)

        raise HTTPException(
            status_code=500,
            detail="PDF processing failed. Check backend terminal."
        )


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
            detail="Document not found."
        )

    try:
        file_path = Path(document.file_path)

        # Delete vectors from ChromaDB
        get_vector_store().delete_document(document_id)

        # Delete metadata from PostgreSQL
        db.delete(document)
        db.commit()

        # Delete local PDF
        file_path.unlink(missing_ok=True)

        return {
            "message": "Document deleted successfully."
        }

    except Exception as error:
        db.rollback()
        print("Document deletion error:", error)

        raise HTTPException(
            status_code=500,
            detail="Document deletion failed."
        )
