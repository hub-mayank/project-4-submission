import importlib
import shutil

import PIL
import pypdf

print("pypdf version:", pypdf.__version__)
print("PIL version:", PIL.__version__)

try:
    pytesseract = importlib.import_module("pytesseract")
    print("pytesseract version:", getattr(pytesseract, "__version__", "installed (no __version__)"))
    print("tesseract binary:", shutil.which("tesseract") or "NOT FOUND (run: brew install tesseract)")
except ModuleNotFoundError:
    pytesseract = None
    print("pytesseract: NOT INSTALLED (run: pip install pytesseract)")

print("\n--- dir(pypdf) ---")
print(dir(pypdf))
print("\n--- dir(PIL) ---")
print(dir(PIL))
if pytesseract is not None:
    print("\n--- dir(pytesseract) ---")
    print(dir(pytesseract))

if pytesseract is not None:
    print("\n--- dir(pytesseract) ---")
    print(dir(pytesseract))