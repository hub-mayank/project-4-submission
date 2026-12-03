import argparse
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader


def load_pdf(path):
    reader = PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def split_text(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    return splitter.split_text(text)


def main():
    parser = argparse.ArgumentParser(description="Extract and split text from a PDF.")
    parser.add_argument("pdf_path", type=Path, help="PDF to extract and split")
    args = parser.parse_args()

    chunks = split_text(load_pdf(args.pdf_path))
    print(f"Number of chunks: {len(chunks)}")
    if chunks:
        print(chunks[0])


if __name__ == "__main__":
    main()
