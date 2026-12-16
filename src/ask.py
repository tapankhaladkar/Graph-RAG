import sys
from pathlib import Path

import chromadb
import requests

# Running this file directly puts src/ on the import path, not the project root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import CHROMA_DIR, CURATED_FILE
from src.ingest_curated import add_curated_facts
from src.ingest_pypi import add_pypi_facts
from src.prompt import build_system_prompt
from src.quadstore import QuadStore
from src.retrieval import federated_retrieve

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2"
LIBRARIES = ["pydantic", "sqlalchemy", "fastapi"]


def build_store():
    store = QuadStore()
    for package in LIBRARIES:
        add_pypi_facts(store, package)
    add_curated_facts(store, path=str(CURATED_FILE))
    return store


def load_collections(path=str(CHROMA_DIR)):
    client = chromadb.PersistentClient(path=path)
    return client.get_collection("docs"), client.get_collection("tutorials")


def call_model(system_prompt, question):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "stream": False,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ],
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def ask(question, store, docs, tutorials):
    facts, doc_chunks, tutorial_chunks = federated_retrieve(question, store, docs, tutorials)
    system_prompt = build_system_prompt(facts, doc_chunks, tutorial_chunks)
    return call_model(system_prompt, question)


if __name__ == "__main__":
    store = build_store()
    docs, tutorials = load_collections()
    for question in [
        "How do I convert a pydantic model to a dict?",
        "What replaces Config in pydantic?",
        "Is on_event still recommended in FastAPI?",
        "What is the latest version of pydantic?",
    ]:
        print(f"\nQ: {question}\nA: {ask(question, store, docs, tutorials)}")