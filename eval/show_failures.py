import json
import sys

mode = sys.argv[1] if len(sys.argv) > 1 else None
for x in json.load(open("eval/results.json")):
    if x["verdict"] != "pass" and (mode is None or x["mode"] == mode):
        print("=" * 70)
        print(x["id"], x["mode"], "run", x["run"], "->", x["verdict"])
        print("Q:", x["question"])
        print("A:", x["answer"])
