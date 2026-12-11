from pathlib import Path

import pdfplumber


def extract_resume_text(file_path):
    """
    Extract plain text from a user-uploaded resume file.
    Supports .pdf and .txt.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        text_parts = []

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)

        text = "\n".join(text_parts)

    elif suffix == ".txt":
        text = file_path.read_text(encoding="utf-8", errors="ignore")

    else:
        raise ValueError(
            f"Unsupported file type: {suffix}. "
            "Supported types: .pdf, .txt"
        )

    if not text.strip():
        raise ValueError(
            f"No extractable text found in {file_path}. "
            "The file may be a scanned image without a text layer."
        )

    return text
