import uuid
from pathlib import Path

from fastapi import UploadFile

from app.parsers.pdf_parser import extract_text
from app.pipeline.chunking import chunk_text
from app.pipeline.embedding import create_embeddings
from app.vectorstore.chroma import store_document

# Upload directory
UPLOAD_DIR = Path("uploads/incoming")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


async def save_upload(file: UploadFile):
    """
    Save uploaded PDF, extract text, chunk it,
    generate embeddings, and store them in ChromaDB.
    """

    # Generate unique document ID
    document_id = str(uuid.uuid4())

    # Preserve original file extension
    extension = Path(file.filename).suffix

    # Destination path
    file_path = UPLOAD_DIR / f"{document_id}{extension}"

    # Read uploaded file
    contents = await file.read()

    # Save file to disk
    file_path.write_bytes(contents)

    # Extract text from PDF
    extracted_text = extract_text(str(file_path))

    # Split into chunks
    chunks = chunk_text(extracted_text)

    # Generate embeddings
    embeddings = create_embeddings(chunks)

    # Store in ChromaDB
    store_document(
        document_id=document_id,
        chunks=chunks,
        embeddings=embeddings,
    )

    return {
        "document_id": document_id,
        "filename": file.filename,
        "file_size": len(contents),
        "content_type": file.content_type,
        "extracted_text": extracted_text,
        "chunks": len(chunks),
    }
