from fastapi import APIRouter
from pydantic import BaseModel

from app.services.store import document_store
from app.services.rag_engine import RAGEngine

router = APIRouter()
rag_engine = RAGEngine()


class QARequest(BaseModel):
    document_id: str
    question: str


@router.post("/ask")
def ask_question(request: QARequest):
    document = document_store.get_document(request.document_id)

    if not document:
        return {"error": "Document not found"}

    return rag_engine.answer(document, request.question)
