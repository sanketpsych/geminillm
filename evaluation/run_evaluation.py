"""Run every PDF in test_cases/ through the extraction service and save one
JSON file per resume in actual_outputs/. No CSV, no gold comparison.

If extraction fails (empty PDF, provider error, timeout, invalid output),
the JSON file for that resume contains the error details instead.
"""

import json
import time
from pathlib import Path

from src.ingestion.pdf_reader import read_resume_pdf
from src.llm_client.client import LLMClient
from src.service.resume_extraction_service import ResumeExtractionService

BASE_DIR = Path(__file__).resolve().parent
RESUME_DIR = BASE_DIR / "test_cases"
OUTPUT_DIR = BASE_DIR / "actual_outputs"

MAX_FILES = None      # set to 1 for a quick test, None for all PDFs
DELAY_SECONDS = 5     # keeps requests under the free-tier RPM limit


def write_json(path: Path, data: dict):
    path.write_text(json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8")


def run_evaluation():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    pdf_files = sorted(RESUME_DIR.glob("*.pdf"))
    if not pdf_files:
        print("No PDF resumes found in", RESUME_DIR)
        return
    if MAX_FILES is not None:
        pdf_files = pdf_files[:MAX_FILES]

    print(f"Processing {len(pdf_files)} resume(s)")

    client = None
    succeeded, failed = 0, 0

    try:
        client = LLMClient()
        service = ResumeExtractionService(client)

        for index, pdf_path in enumerate(pdf_files):
            test_id = pdf_path.stem
            output_path = OUTPUT_DIR / f"{test_id}.json"
            print(f"\n[{index + 1}/{len(pdf_files)}] {pdf_path.name}")

            try:
                text = read_resume_pdf(str(pdf_path))
                if not text or not text.strip():
                    raise ValueError("PDF has no readable text.")

                result = service.extract(text)
                write_json(output_path, result.model_dump(mode="json"))
                succeeded += 1
                print("  saved:", output_path.name)

            except Exception as exc:
                write_json(output_path, {
                    "status": "error",
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                })
                failed += 1
                print(f"  failed: {type(exc).__name__}: {exc}")

            if index < len(pdf_files) - 1:
                time.sleep(DELAY_SECONDS)

    except Exception as exc:
        print("Initialization error:", exc)
    finally:
        if client is not None:
            try:
                client.close()
            except Exception as exc:
                print("Error closing client:", exc)

    print(f"\nDone. Succeeded: {succeeded}, Failed: {failed}")
    print("JSON files in:", OUTPUT_DIR)


if __name__ == "__main__":
    run_evaluation()