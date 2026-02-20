from fastapi import APIRouter, UploadFile, File
from app.services.pdf_loader import extract_text_from_pdf
from app.services.store import document_store
from app.services.preprocessing import normalize_pdf_text
import uuid

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if file.content_type not in ["application/pdf", "text/plain"]:
        return {"error": "Unsupported file type"}

    if file.content_type == "application/pdf":
        text = extract_text_from_pdf(file.file)
        # ✅ GENERIC PDF NORMALIZATION (IMPORTANT)
        text = normalize_pdf_text(text)
    else:
        text = (await file.read()).decode("utf-8")
        text = normalize_pdf_text(text)

    doc_id = str(uuid.uuid4())
    document_store.add_document(doc_id, text)

    return {
        "message": "Document uploaded successfully",
        "document_id": doc_id
    }
