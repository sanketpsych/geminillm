
from pathlib import Path
from pypdf import PdfReader

from src.llm_client.exception import (
    PDFReadError,
    EmptyInputError
)


# Function to read the PDF
def read_resume_pdf(file_path: str) -> str:

    # Convert the given file path into a Path object
    pdf_path = Path(file_path)

    # Check whether the file exists
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    # Check whether the path points to a file
    if not pdf_path.is_file():
        raise PDFReadError("The provided path is not a file")

    try:
        # Create a PDF reader object
        reader = PdfReader(str(pdf_path))

        # Store extracted text from every page
        extracted_text = []

        # Iterate through all PDF pages
        for page in reader.pages:

            # Extract text from the current page
            page_text = page.extract_text()

            # Append text if the page contains readable text
            if page_text:
                extracted_text.append(page_text)

        # Combine text from all pages
        resume_text = "\n".join(extracted_text)

        # Check whether any readable text was extracted
        if not resume_text.strip():
            raise EmptyInputError("No readable text found in the PDF")

        return resume_text

    except EmptyInputError:
        raise

    except Exception as exc:
        raise PDFReadError("Failed to read the PDF resume") from exc
