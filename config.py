"""Single place for paths, model names and the library list."""

from pathlib import Path

# --- paths -------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
CURATED_FILE = DATA_DIR / "curated" / "api_status.yaml"   # Tier 1
DOCS_DIR = DATA_DIR / "docs"                              # Tier 2
PDFS_DIR = DATA_DIR / "pdfs"                              # Tier 3
CHROMA_DIR = DATA_DIR / "chroma_db"                       # generated

QUADS_FILE = DATA_DIR / "quads.jsonl"                     # quad store on disk

# --- models ------------------------------------------------------------
LLM_MODEL = "llama3.2"                        # served by local Ollama
EMBED_MODEL = "all-MiniLM-L6-v2"              # Chroma sentence-transformer

# --- retrieval ---------------------------------------------------------
N_RESULTS = 5                                 # chunks pulled per query

# --- libraries we track ------------------------------------------------
LIBRARIES = [
    "pydantic",
    "sqlalchemy",
    "fastapi",
]
