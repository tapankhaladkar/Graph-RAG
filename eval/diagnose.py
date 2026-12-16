import sys

from src.ask import build_store, load_collections
from src.retrieval import find_subjects

store = build_store()
docs, tutorials = load_collections()
for question in sys.argv[1:]:
    print("=" * 70)
    print(question)
    print("subjects matched:", sorted(find_subjects(question, store)))
    for name, col in (("docs", docs), ("tutorials", tutorials)):
        r = col.query(query_texts=[question], n_results=2)
        for doc, dist, meta in zip(r["documents"][0], r["distances"][0], r["metadatas"][0]):
            print(f"[{name}] distance {dist:.3f}  source {meta['source']}")
            print("    ", doc[:200].replace("\n", " "))
