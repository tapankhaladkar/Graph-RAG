import logging
logging.getLogger("pdfminer").setLevel(logging.ERROR)
import glob
import pdfplumber

MARKERS = ["class Config", "orm_mode", ".dict(", "session.query", "on_event"]

for path in sorted(glob.glob("data/pdfs/*.pdf")):
    with pdfplumber.open(path) as pdf:
        pages = [(p.extract_text() or "") for p in pdf.pages]
    text = "\n".join(pages)
    print(path)
    print("  pages:", len(pages), "| characters:", len(text))
    print("  markers found:", [m for m in MARKERS if m in text])
    print("  starts with:", text[:120].replace("\n", " "))