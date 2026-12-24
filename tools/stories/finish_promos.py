import sys, json, re
sys.path[:0] = [".", "lib"]
import longform as L, promo
d = json.load(open(sys.argv[1], encoding="utf-8"))
raw = open("work/metadata.json", encoding="utf-8").read()
marks = re.findall(r"\d+:\d\d [^\n\\\"]+", raw)
ends = dict((a.split("=")[0], float(a.split("=")[1])) for a in sys.argv[2:])
promo.finish(d, ends, marks, 12, L.W / "cover.png")
