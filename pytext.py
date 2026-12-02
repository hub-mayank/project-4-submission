import html
import sys
from pathlib import Path

from pypdf import PdfReader

DEFAULT_PDF = Path(__file__).resolve().parent / "DSA_Midterm_Reexam_Cpp14_Code_Pack.pdf"


def extract_pdf_text(pdf_path: Path) -> None:
    """Extract and print text from each page of a PDF file."""
    reader = PdfReader(str(pdf_path))
    print(f"File: {pdf_path.name}")
    print(f"Total pages: {len(reader.pages)}")

    for page_num, page in enumerate(reader.pages, start=1):
        print(f"\n--- Page {page_num} ---")
        text = html.unescape(page.extract_text() or "")
        print(text)


if __name__ == "__main__":
    target_pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not target_pdf.is_file():
        raise SystemExit(f"PDF not found: {target_pdf}")
    extract_pdf_text(target_pdf)
