import glob
import logging

import yaml

from src.ingest_pdfs import extract_text

logging.getLogger("pdfminer").setLevel(logging.ERROR)


def norm(s):
    return s.lower().replace(" ", "").replace("\n", "")


def load_text(pattern):
    return norm(" ".join(extract_text(p) for p in glob.glob(pattern)))


tier3 = load_text("data/pdfs/*.pdf")
tier2 = load_text("data/docs/*.pdf")
tier1 = norm(open("data/curated/api_status.yaml").read())
supported = tier1 + tier2

with open("eval/questions.yaml") as f:
    questions = yaml.safe_load(f)

for q in questions:
    issues = []
    if q["type"] != "unanswerable":
        for term in q["must_include"]:
            if norm(term) not in supported:
                issues.append(f"expected '{term}' not found in Tier 1 or Tier 2")
    if q["type"] == "conflict":
        if not any(norm(t) in tier3 for t in q["stale_terms"]):
            issues.append("no stale term found in Tier 3, so this is not a real conflict")
    print(q["id"], q["type"], "OK" if not issues else issues)