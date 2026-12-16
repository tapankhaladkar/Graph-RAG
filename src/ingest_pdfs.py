import glob
import logging
from pathlib import Path

import chromadb
import pdfplumber

from src.chunking import chunk_text

logging.getLogger("pdfminer").setLevel(logging.ERROR)


def extract_text(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        return "\n".join((page.extract_text() or "") for page in pdf.pages)


def build_collection(pdf_dir, collection_name, chroma_path="data/chroma_db"):
    client = chromadb.PersistentClient(path=chroma_path)
    collection = client.get_or_create_collection(name=collection_name)
    ids, documents, metadatas = [], [], []
    for pdf_path in sorted(glob.glob(f"{pdf_dir}/*.pdf")):
        name = Path(pdf_path).stem
        for i, chunk in enumerate(chunk_text(extract_text(pdf_path))):
            ids.append(f"{collection_name}-{name}-{i}")
            documents.append(chunk)
            metadatas.append({"source": name, "tier": collection_name})
    if documents:
        collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
    return collection