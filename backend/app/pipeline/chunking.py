from app.pipeline.cleaning import clean_test
from typing import List


def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100,
) -> List[str]:
    """
    Split text into overlapping chunks.
    """

    cleaned = clean_text(text)

    chunks = []

    start = 0

    while start < len(cleaned):

        end = start + chunk_size

        chunks.append(cleaned[start:end])

        start += chunk_size - overlap

    return chunks
