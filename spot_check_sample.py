"""Draw the reproducible spot-check sample: 10 rules (seed 2026) from rules with any flag other than NO_OWNER.

Usage: python -I spot_check_sample.py raw/report.json
"""
import json
import random
import sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
pool = [a for a in d["alerts"] if any(f["code"] != "NO_OWNER" for f in a["flags"])]
random.seed(2026)
for a in random.sample(pool, 10):
    path = a["file"].replace("\\", "/").split("dist/rules/")[-1]
    print("##", a["name"], "|", path)
    print("   expr:", a["query"])
    print("   threshold:", a["threshold"], "| metrics:", a["metrics"], "| label keys:", a["label_keys"])
    for f in a["flags"]:
        if f["code"] != "NO_OWNER":
            print("   ", f["code"], f["action"], "::", f["detail"])
