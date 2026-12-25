import os
from pypdf import PdfReader
from docx import Document


def load_document(file_path: str):
    file_extension = os.path.splitext(file_path)[1].lower()

    text = ""

    if file_extension == ".pdf":
        reader = PdfReader(file_path)

        for page in reader.pages:
            text += page.extract_text() or ""

    elif file_extension == ".docx":
        document = Document(file_path)

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    elif file_extension == ".txt":
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    else:
        raise ValueError("Unsupported file format")

    return text