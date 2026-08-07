import uuid
from pathlib import Path

from fastapi import UploadFile

from app.parsers.pdf_parser import extract_text

UPLOAD_DIR = Path("uploads/incoming")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


async def save_upload(file: UploadFile):

    document_id = str(uuid.uuid4())

    extension = Path(file.filename).suffix

    file_path = UPLOAD_DIR / f"{document_id}{extension}"

    contents = await file.read()

    file_path.write_bytes(contents)

    extracted_text = extract_text(str(file_path))

    return {
        "document_id": document_id,
        "filename": file.filename,
        "file_size": len(contents),
        "content_type": file.content_type,
        "extracted_text": extracted_text,
    }
