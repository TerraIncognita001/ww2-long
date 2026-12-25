"""Rough pre-check of PHOTO_USES (<= 2 runs a photo): chapter shots (consecutive same photo = 1 run), beat shots,
promo shots, pre. Long holds that split into 2 shots are NOT modelled: keep a margin."""
import json, sys, re, collections
d = json.load(open(sys.argv[1], encoding="utf-8"))
norm = lambda f: re.sub(r"[ _]+", "_", f).lower()
n = collections.Counter()
for c in d["chapters"]:
    last = None
    for sh in sorted(c["shots"], key=lambda x: x["s"]):
        f = sh.get("file")
        if f and norm(f) != last: n[norm(f)] += 1
        last = norm(f) if f else None
    if (c.get("stamp_shot") or {}).get("file"): n[norm(c["stamp_shot"]["file"])] += 1
    for b in c.get("beats") or []:
        for sh in b.get("shots", []):
            if sh.get("file"): n[norm(sh["file"])] += 1
for p in []:  # promos are not counted by longform.variety
    for sh in p["shots"]:
        if sh.get("file"): n[norm(sh["file"])] += 1
for sh in d.get("pre") or []:
    if sh.get("file"): n[norm(sh["file"])] += 1
print({k: v for k, v in n.items() if v > 2} or "ok", "| at 2:", [k[:40] for k, v in n.items() if v == 2])
