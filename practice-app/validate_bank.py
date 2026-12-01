"""Mechanical checks on practice-app question files. Usage: python3 -I validate_bank.py <file>... [--merge out.json]"""
import json, sys, re, collections

ODD = {"1.1","1.3","1.5","1.7","2.1","2.3","2.5","3.1","3.3","3.5","4.1","4.3","4.5","5.1","5.3","5.5"}
EVEN = {"1.2","1.4","1.6","2.2","2.4","3.2","3.4","3.6","4.2","4.4","4.6","5.2","5.4","5.6"}
QUOTA = {"s1-a":(12,9,0,3,6),"s1-b":(12,9,0,3,6),"s2-a":(5,0,18,3,4),"s2-b":(5,0,18,3,4),
 "s3-a":(16,6,0,3,5),"s3-b":(16,6,0,3,5),"s4-a":(9,11,7,0,3),"s4-b":(9,11,7,0,3),
 "s5-a":(3,0,11,15,1),"s5-b":(3,0,11,15,1),"s6-a":(3,7,0,12,8),"s6-b":(3,6,0,13,8)}

def check(path):
    name = re.search(r"(s\d-[ab])\.json$", path).group(1)
    probs = []
    try:
        items = json.load(open(path))
    except Exception as e:
        return name, None, [f"INVALID JSON: {e}"]
    if not isinstance(items, list): return name, None, ["top level is not an array"]
    if len(items) != 30: probs.append(f"{len(items)} items, expected 30")
    dom = collections.Counter(); task = collections.Counter(); pos = collections.Counter(); multi = 0
    ids = set()
    for k, q in enumerate(items):
        tag = q.get("id", f"#{k}")
        for f in ("id","scenario","domain","task","type","select","stem","options","correct","explanation","whyWrong"):
            if f not in q: probs.append(f"{tag}: missing {f}")
        if tag in ids: probs.append(f"{tag}: duplicate id")
        ids.add(tag)
        if q.get("scenario") != name[:2].upper(): probs.append(f"{tag}: scenario {q.get('scenario')}")
        d, t = q.get("domain",""), str(q.get("task",""))
        dom[d] += 1; task[t] += 1
        if d and t and d[1] != t[0]: probs.append(f"{tag}: domain {d} vs task {t}")
        sample = q.get("source") == "exam-guide"
        if not sample and t not in (ODD if name.endswith("a") else EVEN): probs.append(f"{tag}: task {t} not allowed in {name}")
        opts, cor, sel = q.get("options",[]), q.get("correct",[]), q.get("select",1)
        if q.get("type") == "multi":
            multi += 1
            if len(cor) != sel: probs.append(f"{tag}: select {sel} but {len(cor)} correct")
            if len(opts) < 5 and not sample: probs.append(f"{tag}: multi with {len(opts)} options")
        else:
            if len(cor) != 1 or sel != 1: probs.append(f"{tag}: single needs 1 correct, select 1")
            if len(opts) != 4: probs.append(f"{tag}: {len(opts)} options")
            pos.update(cor)
        if any(not isinstance(c,int) or c < 0 or c >= len(opts) for c in cor): probs.append(f"{tag}: correct index out of range")
        wrong = {str(i) for i in range(len(opts)) if i not in cor}
        ww = set(map(str, (q.get("whyWrong") or {}).keys()))
        if wrong != ww: probs.append(f"{tag}: whyWrong keys {sorted(ww)} vs wrong options {sorted(wrong)}")
        if len(set(opts)) != len(opts): probs.append(f"{tag}: duplicate options")
    singles = [q for q in items if q.get("type") == "single" and q.get("source") != "exam-guide" and len(q.get("correct",[])) == 1]
    if singles:
        longest = sum(1 for q in singles if len(q["options"][q["correct"][0]]) > max(len(o) for i, o in enumerate(q["options"]) if i != q["correct"][0]))
        ratio = sum(len(q["options"][q["correct"][0]]) / (sum(len(o) for i, o in enumerate(q["options"]) if i != q["correct"][0]) / (len(q["options"]) - 1)) for q in singles) / len(singles)
        shortest = sum(1 for q in singles if len(q["options"][q["correct"][0]]) < min(len(o) for i, o in enumerate(q["options"]) if i != q["correct"][0]))
        if shortest > 10: probs.append(f"length giveaway: correct option strictly shortest in {shortest}/{len(singles)} single items (max 10)")
        if ratio < 0.85: probs.append(f"length giveaway: avg correct/distractor length ratio {ratio:.2f} (min 0.85)")
        if longest > 10: probs.append(f"length giveaway: correct option strictly longest in {longest}/{len(singles)} single items (max 10)")
        if ratio > 1.15: probs.append(f"length giveaway: avg correct/distractor length ratio {ratio:.2f} (max 1.15)")
    exp = dict(zip(("D1","D2","D3","D4","D5"), QUOTA[name]))
    for d, n in exp.items():
        if dom[d] != n: probs.append(f"domain {d}: {dom[d]} vs quota {n}")
    for t, n in task.items():
        if n > 6: probs.append(f"task {t}: {n} items (>6)")
    stats = dict(items=len(items), domains=dict(sorted(dom.items())), tasks=dict(sorted(task.items())),
                 multi=multi, correct_pos=dict(sorted(pos.items())))
    return name, stats, probs

if __name__ == "__main__":
    args = sys.argv[1:]; out = None
    if "--merge" in args:
        i = args.index("--merge"); out = args[i+1]; args = args[:i] + args[i+2:]
    allq = []; bad = False
    for p in args:
        name, stats, probs = check(p)
        print(f"== {name}: {'OK' if not probs else str(len(probs))+' problem(s)'}")
        if stats: print("   ", stats)
        for x in probs: print("   -", x)
        bad |= bool(probs)
        if stats: allq += json.load(open(p))
    if len(args) > 1:
        tot = collections.Counter(q["domain"] for q in allq); tt = collections.Counter(str(q["task"]) for q in allq)
        print("TOTAL", len(allq), dict(sorted(tot.items())), "tasks covered", len(tt), "min per task", min(tt.values()) if tt else 0)
        stems = collections.Counter(q["stem"].strip().lower()[:120] for q in allq)
        dup = [s for s, n in stems.items() if n > 1]
        if dup: print("DUPLICATE STEM OPENINGS:", dup)
    if out:
        json.dump(allq, open(out, "w"), ensure_ascii=False, separators=(",", ":"))
        print("merged ->", out, len(allq))
