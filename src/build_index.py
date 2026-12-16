import sys
from pathlib import Path

# Running this file directly puts src/ on the import path, not the project root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import CHROMA_DIR, DOCS_DIR, PDFS_DIR
from src.ingest_pdfs import build_collection

docs = build_collection(DOCS_DIR, "docs", chroma_path=str(CHROMA_DIR))
tutorials = build_collection(PDFS_DIR, "tutorials", chroma_path=str(CHROMA_DIR))
print(docs.count(), tutorials.count())

result = docs.query(query_texts=["What replaces the Config class in pydantic?"], n_results=2)
documents, metadatas = result["documents"], result["metadatas"]
assert documents is not None and metadatas is not None  # Chroma returns both by default
print(documents[0])
print(metadatas[0])
