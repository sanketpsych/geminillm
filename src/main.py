from src.ingestion.pdf_reader import read_resume_pdf
from src.llm_client.client import LLMClient
from src.service.resume_extraction_service import (ResumeExtractionService)


def main():
    try:
     pdf_path = "sample.pdf"

     resume_text = read_resume_pdf(pdf_path)
     client = LLMClient()
     extraction_service = (ResumeExtractionService(client))

     result = extraction_service.extract(resume_text)

     print(result.model_dump_json(
        indent =4
    ))

    except Exception as error:
      print(f"application error: {error}")

if __name__ == "__main__":
  main()