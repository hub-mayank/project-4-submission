import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from split import load_pdf, split_text


class SplitTests(unittest.TestCase):
    def test_load_pdf_joins_page_text_and_handles_empty_pages(self):
        pdf_path = Path("sample.pdf")
        first_page = Mock()
        first_page.extract_text.return_value = "First page"
        second_page = Mock()
        second_page.extract_text.return_value = None

        with patch("split.PdfReader") as pdf_reader:
            pdf_reader.return_value.pages = [first_page, second_page]
            text = load_pdf(pdf_path)

        self.assertEqual(text, "First page\n")
        pdf_reader.assert_called_once_with(pdf_path)

    def test_split_text_returns_text_chunks(self):
        chunks = split_text("A" * 2500)

        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(isinstance(chunk, str) for chunk in chunks))


if __name__ == "__main__":
    unittest.main()
