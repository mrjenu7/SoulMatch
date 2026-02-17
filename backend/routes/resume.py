from fastapi import APIRouter, UploadFile, File
from services.pdf_parser import extract_text_from_pdf

router = APIRouter()

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    text = extract_text_from_pdf(file.file)

    return {
        "filename": file.filename,
        "preview": text[:500]
    }