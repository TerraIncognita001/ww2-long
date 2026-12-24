"""Faint channel logos burnt into archive films: over key frames of the WHOLE film, what never moves stays, the rest averages out.
python tools/logo_scan.py <story> ...  -> work/logos_<n>.jpg (LOOK at the corners): one tile per film, whole frame; green = the story's crop.
Control: ju_506 (Stuka) has a round logo at the top right; a scan that does not show it proves nothing (Dec 24)."""
import json, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent
films = {}
for s in sys.argv[1:]:
    d = json.loads((R / f"stories/long/{s}.json").read_text(encoding="utf-8"))
    for k, f in d["films"].items(): films.setdefault(k, [f.get("crop") or "", set()])[1].add(s)
def one(k):
    crop, used = films[k]
    src = next(iter((R / "work/films").glob(k + ".*")), None)
    if not src: return None
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout.strip().split(",")
    w, h = int(q[0]), int(q[1])
    r = subprocess.run(["ffmpeg", "-v", "error", "-skip_frame", "nokey", "-i", str(src), "-vf", "scale=480:360,format=gray", "-fps_mode", "passthrough", "-frames:v", "900", "-f", "rawvideo", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.uint8); x = x[:len(x) // 172800 * 172800].reshape(-1, 360, 480)
    acc = [np.clip(f.astype(float) - np.asarray(Image.fromarray(f).filter(ImageFilter.GaussianBlur(10)), float), -12, 12) for f in x]
    if len(acc) < 20: return None
    m = np.mean(acc, axis=0); m -= np.median(m)
    im = Image.fromarray(np.clip(128 + m * 40, 0, 255).astype(np.uint8)).convert("RGB"); dr = ImageDraw.Draw(im)
    c = re.search(r"(\d+):(\d+):(\d+):(\d+)", crop)
    if c:
        cw, ch, cx, cy = map(int, c.groups()); dr.rectangle([cx * 480 / w, cy * 360 / h, (cx + cw) * 480 / w, (cy + ch) * 360 / h], outline=(0, 255, 0))
    dr.text((4, 346), f"{k} n={len(acc)} {','.join(sorted(used))}", fill=(255, 255, 0)); return im
with ThreadPoolExecutor(3) as ex: tiles = [t for t in ex.map(one, sorted(films)) if t]
for n in range(0, len(tiles), 16):
    o = Image.new("RGB", (1920, 1440)); [o.paste(t, (i % 4 * 480, i // 4 * 360)) for i, t in enumerate(tiles[n:n + 16])]; o.save(R / f"work/logos_{n // 16}.jpg")
print(len(tiles), "of", len(films), "films")
