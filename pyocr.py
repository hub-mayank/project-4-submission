import html
import io
import shutil
import sys
from pathlib import Path

import pymupdf
from PIL import Image

try:
    import pytesseract
except ModuleNotFoundError as exc:
    raise SystemExit("pytesseract is not installed. Run: pip install pytesseract") from exc

DEFAULT_PDF = Path(__file__).resolve().parent / "DSA_Midterm_Reexam_Cpp14_Code_Pack.pdf"


def ocr_pdf(pdf_path: Path, dpi: int = 200) -> None:
    """Render each PDF page to an image and run Tesseract OCR on it."""
    if not shutil.which("tesseract"):
        raise SystemExit("Tesseract OCR binary not found. Run: brew install tesseract")

    doc = pymupdf.open(str(pdf_path))
    print(f"File: {pdf_path.name} ({len(doc)} pages)")

    for page_num, page in enumerate(doc, start=1):
        pix = page.get_pixmap(dpi=dpi)
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        text = html.unescape(pytesseract.image_to_string(img)).strip()
        print(f"\n--- Page {page_num} (OCR) ---")
        print(text)


def ocr_image(image_path: Path) -> None:
    """Run Tesseract OCR on a standalone image file."""
    if not shutil.which("tesseract"):
        raise SystemExit("Tesseract OCR binary not found. Run: brew install tesseract")

    img = Image.open(image_path)
    print(f"File: {image_path.name} ({img.size[0]}x{img.size[1]})")
    print(html.unescape(pytesseract.image_to_string(img)).strip())


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not target.is_file():
        raise SystemExit(f"Input file not found: {target}")

    if target.suffix.lower() == ".pdf":
        ocr_pdf(target)
    else:
        ocr_image(target)
