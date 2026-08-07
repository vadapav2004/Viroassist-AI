import fitz


def extract_text(pdf_path: str) -> str:
    """
    Extract all text from a PDF using PyMuPDF.
    """

    document = fitz.open(pdf_path)

    extracted_text = []

    for page in document:
        extracted_text.append(page.get_text())

    document.close()

    return "\n".join(extracted_text).strip()
