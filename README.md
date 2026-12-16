# api-currency

Tiered RAG that answers "is this API still current?" by layering a curated
deprecation table over official migration docs and older tutorials.

## Tiers

| Tier | Source | Store | Built by |
|------|--------|-------|----------|
| 1 | curated deprecation table (`data/curated/api_status.yaml`) + PyPI release metadata | quad store | `src/ingest_curated.py`, `src/ingest_pypi.py` |
| 2 | official migration pages (`data/docs/*.md`) | quad store | `src/ingest_docs.py` |
| 3 | old tutorials as PDFs (`data/pdfs/`) | Chroma | `src/ingest_pdfs.py` |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

In VS Code: open this folder, then `Cmd+Shift+P` → "Python: Select Interpreter" → `.venv`.

## Source documents

The source PDFs are copies of third-party pages, so they are not in this repo.
To rebuild the index, save each page below as a PDF (browser print → Save as PDF)
into the folder shown, then run `python -m src.build_index`.

| Folder | Page |
|--------|------|
| `data/docs/` | [Pydantic: Migration Guide (v2)](https://pydantic.dev/docs/validation/latest/get-started/migration/) |
| `data/docs/` | [SQLAlchemy 2.0: Major Migration Guide](https://docs.sqlalchemy.org/en/20/changelog/migration_20.html) |
| `data/docs/` | [FastAPI: Lifespan Events](https://fastapi.tiangolo.com/advanced/events/) |
| `data/pdfs/` | [Pydantic 1.10: Models](https://pydantic.dev/docs/validation/1.10/usage/models/) |
| `data/pdfs/` | [SQLAlchemy 1.4: Object Relational Tutorial (1.x API)](https://docs.sqlalchemy.org/en/14/orm/tutorial.html) |
| `data/pdfs/` | [DEV Community: FastAPI Startup and Shutdown Events](https://dev.to/fastapitutorial/fastapi-startup-and-shutdown-events-177k) |

## Milestones

- **M1a** `src/quadstore.py` — the quad store
- **M1b** `src/ingest_pypi.py`, `src/ingest_curated.py` — Tier 1
- **M2** `src/ingest_docs.py`, `src/ingest_pdfs.py` — Tiers 2 and 3
- **M3** `src/retrieval.py`, `src/prompt.py`, `src/ask.py` — answering
- **M4** `eval/questions.yaml`, `eval/run_eval.py` — plain RAG vs tiered
