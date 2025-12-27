from fastapi import APIRouter, Depends, HTTPException, status
from models import Document
from schemas import (
    SyncRequest,
    SyncResponse,
    CreateDocumentRequest,
    CreateDocumentResponse,
    DocumentResponse,
    RenameDocumentRequest,
)
from sqlalchemy.orm import Session
from database import get_db
from utils import apply_changes

router = APIRouter(prefix="/api")


@router.post(
    "/documents/create",
    response_model=CreateDocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_document(request: CreateDocumentRequest, db: Session = Depends(get_db)):
    doc = Document(title=request.title, content="")
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return {"id": doc.id, "title": request.title}


@router.put("/documents/{docId}/title", response_model=dict)
def rename_document(
    docId: int, request: RenameDocumentRequest, db: Session = Depends(get_db)
):
    doc = db.query(Document).filter(Document.id == docId).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    doc.title = request.title
    db.commit()

    return {"success": True}


@router.get("/documents/{docId}", response_model=DocumentResponse)
def get_document(docId: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == docId).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    return DocumentResponse(
        id=doc.id, title=doc.title, content=doc.content, version=doc.version
    )


@router.post("/sync", response_model=SyncResponse)
def sync_document(
    payload: SyncRequest,
    db: Session = Depends(get_db),
):
    doc = db.query(Document).filter(Document.id == payload.docId).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    # 🔒 Version check (important even for single device)
    if payload.baseVersion != doc.version:
        raise HTTPException(
            status_code=409,
            detail="Client out of sync",
        )

    # 🔹 Apply changes
    updated_content = apply_changes(doc.content, payload.changes)

    # 🔹 Update document
    doc.content = updated_content
    doc.version += len(payload.changes)

    db.commit()
    db.refresh(doc)

    return SyncResponse(
        success=True,
        newVersion=doc.version,
        content=doc.content,
    )
