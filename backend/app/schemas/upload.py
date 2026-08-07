from pydantic import BaseModel


class UploadResponse(BaseModel):
    document_id: str
    filename: str
    file_size: int
    content_type: str
    message: str
    extracted_characters: int
