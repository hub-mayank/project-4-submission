import argparse
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from split import load_pdf, split_text

DEFAULT_PERSIST_DIRECTORY = Path(__file__).parent / "chroma_db"
COLLECTION_NAME = "pdf_chunks"


def build_vector_store(
    pdf_path,
    persist_directory=DEFAULT_PERSIST_DIRECTORY,
):
    load_dotenv(Path(__file__).with_name(".env"))
    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError("Set GOOGLE_API_KEY in the environment or .env file.")

    pdf_path = Path(pdf_path)
    chunks = split_text(load_pdf(pdf_path))
    if not chunks:
        raise ValueError(f"No text could be extracted from {pdf_path}.")

    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(persist_directory),
    )
    source = str(pdf_path.resolve())
    vector_store.add_texts(
        texts=chunks,
        metadatas=[
            {"source": source, "chunk_index": index}
            for index in range(len(chunks))
        ],
        ids=[f"{source}:{index}" for index in range(len(chunks))],
    )
    return vector_store


def main():
    parser = argparse.ArgumentParser(description="Embed a PDF into a local Chroma store.")
    parser.add_argument("pdf_path", type=Path, help="PDF to embed")
    parser.add_argument(
        "--persist-directory",
        type=Path,
        default=DEFAULT_PERSIST_DIRECTORY,
    )
    args = parser.parse_args()

    build_vector_store(args.pdf_path, args.persist_directory)
    print(f"Stored PDF embeddings in {args.persist_directory}")


if __name__ == "__main__":
    main()
