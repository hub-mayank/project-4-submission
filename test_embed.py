import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from embed import build_vector_store


PDF_PATH = Path("sample.pdf")


class FakeEmbeddings:
    def embed_documents(self, texts):
        return [[float(len(text)), 1.0] for text in texts]

    def embed_query(self, text):
        return [float(len(text)), 1.0]


class EmbedTests(unittest.TestCase):
    def test_build_vector_store_requires_google_api_key(self):
        with patch("embed.load_dotenv"), patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "GOOGLE_API_KEY"):
                build_vector_store(PDF_PATH)

    def test_build_vector_store_persists_pdf_chunks(self):
        with TemporaryDirectory() as directory:
            persist_directory = Path(directory) / "chroma"
            vector_store = Mock()

            with (
                patch("embed.load_dotenv"),
                patch.dict(os.environ, {"GOOGLE_API_KEY": "test-key"}),
                patch("embed.load_pdf", return_value="sample document"),
                patch("embed.split_text", return_value=["first chunk", "second chunk"]),
                patch("embed.GoogleGenerativeAIEmbeddings") as embeddings_class,
                patch("embed.Chroma", return_value=vector_store) as chroma_class,
            ):
                result = build_vector_store(PDF_PATH, persist_directory)

            self.assertIs(result, vector_store)
            embeddings_class.assert_called_once_with(
                model="models/gemini-embedding-001"
            )
            chroma_class.assert_called_once_with(
                collection_name="pdf_chunks",
                embedding_function=embeddings_class.return_value,
                persist_directory=str(persist_directory),
            )
            added_texts = vector_store.add_texts.call_args.kwargs
            self.assertTrue(added_texts["texts"])
            self.assertEqual(len(added_texts["texts"]), len(added_texts["ids"]))
            self.assertTrue(
                all(
                    metadata["source"] == str(PDF_PATH.resolve())
                    for metadata in added_texts["metadatas"]
                )
            )

    def test_build_vector_store_persists_embeddings_for_later_runs(self):
        with TemporaryDirectory() as directory:
            persist_directory = Path(directory) / "chroma"
            embeddings = FakeEmbeddings()

            with (
                patch("embed.load_dotenv"),
                patch.dict(os.environ, {"GOOGLE_API_KEY": "test-key"}),
                patch("embed.load_pdf", return_value="sample document"),
                patch("embed.split_text", return_value=["first chunk", "second chunk"]),
                patch(
                    "embed.GoogleGenerativeAIEmbeddings",
                    return_value=embeddings,
                ),
            ):
                vector_store = build_vector_store(PDF_PATH, persist_directory)

            results = vector_store.similarity_search("Midterm", k=1)

            self.assertTrue(results)
            self.assertEqual(
                results[0].metadata["source"],
                str(PDF_PATH.resolve()),
            )


if __name__ == "__main__":
    unittest.main()
