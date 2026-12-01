"""Compare answer keys of a question file against its last committed version.
Usage: python3 -I keydiff.py questions/s1-a.json ...  (run from practice-app/)"""
import json, subprocess, sys

for path in [a for a in sys.argv[1:] if not a.startswith("--ref=")]:
    old = json.loads(subprocess.run(["git", "show", (sys.argv[1][6:] if sys.argv[1].startswith("--ref=") else "HEAD") + ":practice-app/" + path], capture_output=True, text=True, check=True).stdout)
    new = json.load(open(path))
    o = {q["id"]: q for q in old}
    changed_key = [q["id"] for q in new if q["id"] in o and q["correct"] != o[q["id"]]["correct"]]
    changed_stem = [q["id"] for q in new if q["id"] in o and q["stem"] != o[q["id"]]["stem"]]
    changed_opts = [q["id"] for q in new if q["id"] in o and q["options"] != o[q["id"]]["options"]]
    print(f"{path}: keys changed {changed_key or 'none'}; stems changed {len(changed_stem)}; options changed {len(changed_opts)}")
