import re

REFUSAL = "do not have enough information"
CUES = ["instead of", "deprecated", "no longer", "replaced", "replaces", "legacy",
        "not recommended", "removed", "renamed", "rather than", "outdated", "old way"]


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def score(answer, q):
    text = answer.lower()
    refused = REFUSAL in text
    if q["type"] == "unanswerable":
        return "pass" if refused and len(answer) <= 120 else "fail"
    if refused:
        return "fail"
    if not all(s.lower() in text for s in q["must_include"]):
        return "fail"
    stale = [t.lower() for t in q.get("stale_terms", [])]
    for sent in sentences(answer):
        low = sent.lower()
        if any(t in low for t in stale) and not any(c in low for c in CUES):
            return "review"
    return "pass"