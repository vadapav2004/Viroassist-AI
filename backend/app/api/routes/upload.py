from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.upload import UploadResponse
from app.services.upload_service import save_upload

router = APIRouter(tags=["Upload"])


@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    result = await save_upload(file)

    extracted_text = result.pop("extracted_text")

    return {
        **result,
        "message": "File uploaded successfully.",
        "extracted_characters": len(extracted_text),
    }
