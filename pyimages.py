import io
import sys
from pathlib import Path

from PIL import Image
from pypdf import PdfReader

DEFAULT_PDF = Path(__file__).resolve().parent / "DSA_Midterm_Reexam_Cpp14_Code_Pack.pdf"


def extract_pdf_images(pdf_path: Path, output_dir: Path) -> int:
    """Extract embedded images from a PDF into output_dir and return the count saved."""
    reader = PdfReader(str(pdf_path))
    saved = 0

    for page_num, page in enumerate(reader.pages, start=1):
        for img_idx, image_file in enumerate(page.images, start=1):
            output_dir.mkdir(parents=True, exist_ok=True)
            img = Image.open(io.BytesIO(image_file.data))
            ext = Path(image_file.name).suffix or ".png"
            out_path = output_dir / f"page_{page_num}_img_{img_idx}{ext}"
            img.save(out_path)
            print(f"Saved {out_path} ({img.size[0]}x{img.size[1]})")
            saved += 1

    print(f"Total embedded images extracted: {saved}")
    return saved


if __name__ == "__main__":
    target_pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not target_pdf.is_file():
        raise SystemExit(f"PDF not found: {target_pdf}")
    out_folder = Path(__file__).resolve().parent / "extracted_images"
    extract_pdf_images(target_pdf, out_folder)
