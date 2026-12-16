import argparse
import json
from collections import defaultdict

import yaml

from eval.scoring import score
from src.ask import build_store, call_model, load_collections
from src.prompt import build_system_prompt, format_quads
from src.retrieval import federated_retrieve


def build_plain_prompt(facts, doc_chunks, tutorial_chunks):
    """Baseline: same retrieved material, but no tiers and no priority rules."""
    context = "\n\n".join([format_quads(facts)] + doc_chunks + tutorial_chunks)
    return (
        "Answer the question using only the context below. "
        'If the context does not answer it, say "I do not have enough information".\n\n'
        f"---\n{context}\n---"
    )


def run_eval(runs, questions_path="eval/questions.yaml"):
    with open(questions_path) as f:
        questions = yaml.safe_load(f)
    store = build_store()
    docs, tutorials = load_collections()
    results = []
    for q in questions:
        facts, doc_chunks, tutorial_chunks = federated_retrieve(
            q["question"], store, docs, tutorials
        )
        prompts = {
            "tiered": build_system_prompt(facts, doc_chunks, tutorial_chunks),
            "plain": build_plain_prompt(facts, doc_chunks, tutorial_chunks),
        }
        for mode, prompt in prompts.items():
            for run in range(runs):
                answer = call_model(prompt, q["question"])
                verdict = score(answer, q)
                results.append({
                    "id": q["id"], "type": q["type"], "mode": mode, "run": run,
                    "question": q["question"], "answer": answer,
                    "verdict": verdict,
                })
                print(f'{q["id"]} {mode} run {run}: {verdict}', flush=True)
    return results


def summarize(results):
    table = defaultdict(lambda: {"pass": 0, "review": 0, "fail": 0})
    for r in results:
        for key in (r["mode"], f'{r["mode"]} / {r["type"]}'):
            table[key][r["verdict"]] += 1
    for key in sorted(table):
        c = table[key]
        print(f'{key:28} pass {c["pass"]}  review {c["review"]}  fail {c["fail"]}  (of {sum(c.values())})')


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=3)
    args = parser.parse_args()
    results = run_eval(args.runs)
    print()
    summarize(results)
    with open("eval/results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("Saved eval/results.json")