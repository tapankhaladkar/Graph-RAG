import re


def find_subjects(question, store):
    words = set(re.findall(r"[a-z_]+", question.lower()))
    matched = set()
    for subject in {q[0] for q in store.query()}:
        parts = subject.lower().replace("@", "").split(".")
        if parts[-1] in words:
            matched.add(subject)
    return matched


def federated_retrieve(question, store, docs, tutorials, n_results=2):
    subjects = find_subjects(question, store)
    facts = [quad for s in subjects for quad in store.query(subject=s)]
    doc_hits = docs.query(query_texts=[question], n_results=n_results)
    tutorial_hits = tutorials.query(query_texts=[question], n_results=n_results)
    return facts, doc_hits["documents"][0], tutorial_hits["documents"][0]