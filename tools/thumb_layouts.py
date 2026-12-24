"""Thumbnail LAYOUTS copied from the most-viewed WW2 / military-history long videos (research: docs/thumbs/research_dec4.md).

Standalone (PIL + numpy; fonts/ of this repo). Copies a LAYOUT only (composition, text place, colour treatment):
never another channel's pictures, words or marks. Our pictures = public-domain / free archive photos.

Layouts (1280x720):
  name     NAME PLATE     topic name huge top-left + years line, the object big below/right   (machine / army 'ENTIRE History')
  nickname RED NICKNAME   portrait on the right third, one huge red word left + white strip    (one person's fate / a trial)
  arrow    ARCHIVE ARROW  full-bleed archive photo, one fat red arrow + ring on the detail      (sea disaster / an oddity)
  split    SPLIT          two photos side by side, thin seam, name plates, optional red tag     (trial or secret: then | now)

CLI:
  python tools/thumb_layouts.py <layout> <picture> <out.png> [--x .5 --y .5 --zoom 1] [--words "LINE1|LINE2"]
         [--key WORD] [--sub "small line"] [--years "1944 - 1945"] [--grade color|tone|mono|ddcolor]
         [--arrow x1,y1,x2,y2] [--circle cx,cy,rx,ry] [--pic2 file --x2 --y2 --zoom2 --grade2] [--plates "A|B"]
         [--side left|right] [--flip]
  python tools/thumb_layouts.py --spec mocks.json      # a list of {layout, pic, out, ...same keys...}
Coordinates are 0-1 of the 1280x720 frame (arrow, circle) or of the SOURCE picture (x, y = the crop centre).
"""
import argparse, json, math, pathlib, sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
BEBAS = FONTS / "BebasNeue-Regular.ttf"
TW, TH = 1280, 720
RED = (214, 28, 28)          # bright thumbnail red (reads on TV; the stamps' #A81A1A is too dark at 320 px)
YELLOW = (255, 196, 26)
WHITE = (255, 255, 255)
INK = (8, 8, 10)


# ---------- pictures ---------------------------------------------------------------------------------------------
def load(path, grade="tone"):
    path = pathlib.Path(path)
    if grade == "ddcolor":                       # DDColor of the main bot (local model), else warm tone
        try:
            sys.path.insert(0, str(ROOT / "lib")); sys.path.insert(0, str(ROOT))
            import shorts as S
            done = S.colorize(path)
            if done != path:
                return ImageEnhance.Color(Image.open(done).convert("RGB")).enhance(1.2)
        except Exception as e:                    # no model / no env: fall back
            print("ddcolor failed:", e)
        grade = "tone"
    im = Image.open(path).convert("RGB")
    if grade == "color":
        im = ImageEnhance.Contrast(im).enhance(1.12)
        return ImageEnhance.Color(im).enhance(1.25)
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    if grade == "mono":
        return ImageEnhance.Contrast(g.convert("RGB")).enhance(1.18)
    # tone: duotone, cold-dark shadows -> warm skin-like mids -> cream highlights (the 'colorized archive' feel)
    lut = []
    stops = [(0, (14, 16, 22)), (90, (78, 62, 50)), (170, (176, 140, 104)), (255, (248, 238, 220))]
    for c in range(3):
        for v in range(256):
            for (a, ca), (b, cb) in zip(stops, stops[1:]):
                if a <= v <= b:
                    t = (v - a) / (b - a); lut.append(int(ca[c] + (cb[c] - ca[c]) * t)); break
    rgb = Image.merge("RGB", [g.point(lut[i * 256:(i + 1) * 256]) for i in range(3)])
    return ImageEnhance.Contrast(rgb).enhance(1.1)


def cover(im, w, h, x=0.5, y=0.5, zoom=1.0):
    """Crop to w:h around (x, y) of the source (0-1), zoom >= 1 = closer."""
    sw, sh = im.size
    s = max(w / sw, h / sh) * max(1.0, zoom)
    cw, ch = w / s, h / s
    l = max(min(x * sw - cw / 2, sw - cw), 0); t = max(min(y * sh - ch / 2, sh - ch), 0)   # never -1e-13 (Dec 24)
    return im.resize((w, h), Image.LANCZOS, box=(l, t, min(l + cw, sw), min(t + ch, sh)))


def shade(im, side="left", strength=0.85, reach=0.6):
    """Darken one side (left/right/top/bottom) with a smooth ramp, so the words read."""
    w, h = im.size
    a = np.zeros((h, w), np.float32)
    if side in ("left", "right"):
        r = np.clip(1 - np.arange(w) / (reach * w), 0, 1) ** 1.6
        a[:] = r if side == "left" else r[::-1]
    else:
        r = np.clip(1 - np.arange(h) / (reach * h), 0, 1) ** 1.6
        a[:] = (r if side == "top" else r[::-1])[:, None]
    arr = np.asarray(im).astype(np.float32) * (1 - strength * a[..., None])
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def vignette(im, k=0.45):
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    m = 1 - k * np.clip(d - 0.55, 0, 1) ** 1.5
    return Image.fromarray((np.asarray(im).astype(np.float32) * m[..., None]).clip(0, 255).astype(np.uint8))


# ---------- text -------------------------------------------------------------------------------------------------
def font(size):
    return ImageFont.truetype(str(BEBAS), int(size))


def fit(text, max_w, top, bold=0):
    """Largest Bebas size <= top that keeps text within max_w px."""
    s = top
    while s > 20:
        f = font(s)
        if f.getbbox(text, stroke_width=bold)[2] <= max_w:
            return f
        s -= 4
    return font(s)


def words(im, text, xy, f, fill=WHITE, edge=8, bold=2, shadow=True, anchor="la"):
    """Bebas made heavy (stroke in its own colour) + a black edge + a soft drop shadow."""
    if shadow:
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), text, font=f, fill=200, stroke_width=edge + bold, anchor=anchor)
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        im.paste(Image.new("RGB", im.size, INK), (0, 0), sh)
    d = ImageDraw.Draw(im)
    if edge:
        d.text(xy, text, font=f, fill=INK, stroke_width=edge + bold, stroke_fill=INK, anchor=anchor)
    d.text(xy, text, font=f, fill=fill, stroke_width=bold, stroke_fill=fill, anchor=anchor)
    b = f.getbbox(text, stroke_width=bold + edge, anchor=anchor)
    return (xy[0] + b[0], xy[1] + b[1], xy[0] + b[2], xy[1] + b[3])


def strip(im, text, x, y, size=50, bg=RED, fg=WHITE, pad=(18, 8), right=False):
    """A plain colour bar with a short white line (name / fact). Returns its box."""
    f = font(size); b = f.getbbox(text)
    w, h = b[2] - b[0] + 2 * pad[0], size + 2 * pad[1]
    if right:
        x = x - w
    d = ImageDraw.Draw(im)
    d.rectangle((x + 5, y + 6, x + w + 5, y + h + 6), fill=INK)
    d.rectangle((x, y, x + w, y + h), fill=bg)
    d.text((x + pad[0] - b[0], y + pad[1] - b[1] + (size - (b[3] - b[1])) // 2), text, font=f, fill=fg)
    return (x, y, x + w, y + h)


# ---------- marks ------------------------------------------------------------------------------------------------
def arrow(im, a, b, width=46, color=RED, edge=6):
    """A fat block arrow from a to b (px), white edge + shadow (the 'look here' arrow of the top channels)."""
    (x1, y1), (x2, y2) = a, b
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
    hl, hw = width * 1.9, width * 1.45
    bx, by = x2 - ux * hl, y2 - uy * hl
    pts = [(x1 + px * width / 2, y1 + py * width / 2), (bx + px * width / 2, by + py * width / 2),
           (bx + px * hw, by + py * hw), (x2, y2), (bx - px * hw, by - py * hw),
           (bx - px * width / 2, by - py * width / 2), (x1 - px * width / 2, y1 - py * width / 2)]
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).polygon([(x + 7, y + 9) for x, y in pts], fill=170)
    im.paste(Image.new("RGB", im.size, INK), (0, 0), sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    d.line(pts + [pts[0]], fill=WHITE, width=edge * 2, joint="curve")
    d.polygon(pts, fill=color)


def ring(im, cx, cy, rx, ry, width=10, color=RED):
    d = ImageDraw.Draw(im)
    box = (cx - rx, cy - ry, cx + rx, cy + ry)
    d.ellipse(box, outline=INK, width=width + 6)
    d.ellipse(box, outline=color, width=width)


# ---------- layouts ----------------------------------------------------------------------------------------------
def L_name(o):
    """NAME PLATE: the topic's name huge top-left (1-2 words), the years under it in yellow; the object big
    lower/right (crop so it sits under or right of the words); colour/tone picture, left+top shaded."""
    im = cover(load(o["pic"], o.get("grade", "tone")), TW, TH, o.get("x", .5), o.get("y", .5), o.get("zoom", 1))
    if o.get("flip"):
        im = ImageOps.mirror(im)
    im = vignette(shade(shade(im, "left", .75, .62), "top", .55, .45))
    lines = o["words"].split("|")
    y = 34
    for i, ln in enumerate(lines):
        f = fit(ln, 720, 250 if len(lines) == 1 else 200, bold=3)
        b = words(im, ln, (48, y), f, fill=WHITE, edge=7, bold=3)
        y = b[3] - 8
    if o.get("years"):
        f = font(96)
        words(im, o["years"], (52, y + 10), f, fill=YELLOW, edge=6, bold=1)
    return im


def L_nickname(o):
    """RED NICKNAME: the face on the right ~45% (eyes at ~38% height), one huge red word (the nickname or the
    verdict, in quotes) on the left, a small white line over it, the real name/fact on a red strip under it."""
    side = o.get("side", "right")
    pw = int(TW * 0.52)
    face = cover(load(o["pic"], o.get("grade", "tone")), pw, TH, o.get("x", .5), o.get("y", .4), o.get("zoom", 1))
    bgp = o.get("pic2") or o["pic"]
    bg = cover(load(bgp, o.get("grade2", o.get("grade", "tone"))), TW, TH, o.get("x2", .5), o.get("y2", .5),
               o.get("zoom2", 1.0)).filter(ImageFilter.GaussianBlur(6 if not o.get("pic2") else 2))
    bg = ImageEnhance.Brightness(bg).enhance(.45)
    im = bg.copy()
    m = Image.new("L", (pw, TH), 255)                       # feathered left edge of the portrait
    ramp = np.clip(np.arange(pw) / 140.0, 0, 1)
    m = Image.fromarray((np.tile(ramp, (TH, 1)) * 255).astype(np.uint8))
    if side == "left":
        face, m = ImageOps.mirror(face), ImageOps.mirror(m)
    im.paste(face, (TW - pw if side == "right" else 0, 0), m)
    if side == "left":
        im = ImageOps.mirror(im)
    im = vignette(im, .35)
    if side == "left":
        im = ImageOps.mirror(im)
    x0 = 44 if side == "right" else TW - 44 - 640
    y = 40
    if o.get("sub"):
        f = fit(o["sub"], 620, 70, 1)
        b = words(im, o["sub"], (x0 + 4, y), f, fill=WHITE, edge=5, bold=1)
        y = b[3] + 4
    key = o.get("key") or o["words"]
    for ln in key.split("|"):
        f = fit(ln, 640, 260, bold=4)
        b = words(im, ln, (x0, y - 10), f, fill=RED, edge=7, bold=4)
        y = b[3] - 14
    if o.get("words") and o.get("key"):
        strip(im, o["words"], x0 + 4, y + 18, size=54)
    return im


def L_arrow(o):
    """ARCHIVE ARROW: the archive photo full-bleed (b&w 'mono' allowed: the only top layout where grey works),
    one fat red arrow + a red ring on the ONE detail that makes the viewer ask; 0-3 words top-left (key word red)."""
    im = cover(load(o["pic"], o.get("grade", "mono")), TW, TH, o.get("x", .5), o.get("y", .5), o.get("zoom", 1))
    im = vignette(im, .5)
    if o.get("words"):
        im = shade(im, "top", .6, .4)
    if o.get("circle"):
        cx, cy, rx, ry = o["circle"]
        ring(im, cx * TW, cy * TH, rx * TW, ry * TH)
    if o.get("arrow"):
        x1, y1, x2, y2 = o["arrow"]
        arrow(im, (x1 * TW, y1 * TH), (x2 * TW, y2 * TH), width=o.get("aw", 46))
    if o.get("words"):
        key = set((o.get("key") or "").split("|"))
        x, y = 44, 30
        for ln in o["words"].split("|"):
            f = fit(ln, 760, 150, bold=2)
            b = words(im, ln, (x, y), f, fill=RED if ln in key else WHITE, edge=7, bold=2)
            y = b[3] - 6
    return im


def L_split(o):
    """SPLIT: two pictures side by side (the person | the object, then | now, before | after), a thin white
    seam; a name plate at the foot of each half; optional 1-2 red words in a box at the top centre.
    words_pos 'bottom' = the red words at the foot and the plates at the top (faces at the top of the photos)."""
    low = o.get("words_pos") == "bottom"
    r = o.get("ratio", .5)
    lw = int(TW * r) - 4; rw = TW - lw - 8
    a = cover(load(o["pic"], o.get("grade", "tone")), lw, TH, o.get("x", .5), o.get("y", .5), o.get("zoom", 1))
    b = cover(load(o["pic2"], o.get("grade2", "mono")), rw, TH, o.get("x2", .5), o.get("y2", .5), o.get("zoom2", 1))
    im = Image.new("RGB", (TW, TH), WHITE)
    im.paste(vignette(a, .3), (0, 0)); im.paste(vignette(b, .3), (lw + 8, 0))
    if o.get("plates"):
        pa, pb = (o["plates"].split("|") + [""])[:2]
        for txt, cx in ((pa, lw / 2), (pb, lw + 8 + rw / 2)):
            if txt:
                f = font(58); bb = f.getbbox(txt); w = bb[2] - bb[0] + 36
                d = ImageDraw.Draw(im, "RGBA")
                y0 = 36 if low else TH - 104
                d.rectangle((cx - w / 2, y0, cx + w / 2, y0 + 68), fill=(8, 8, 10, 215))
                d.text((cx, y0 + 34), txt, font=f, fill=WHITE, anchor="mm")
    if o.get("words"):
        f = fit(o["words"], 900, 150, bold=3)
        bb = f.getbbox(o["words"], stroke_width=3); w = bb[2] - bb[0] + 60; h = bb[3] - bb[1] + 40
        x = (TW - w) / 2; y = TH - h - 40 if low else 28
        d = ImageDraw.Draw(im)
        d.rectangle((x + 7, y + 9, x + w + 7, y + h + 9), fill=INK)
        d.rectangle((x, y, x + w, y + h), fill=RED)
        d.text((TW / 2, y + h / 2), o["words"], font=f, fill=WHITE, stroke_width=3, stroke_fill=WHITE, anchor="mm")
    if o.get("arrow"):
        x1, y1, x2, y2 = o["arrow"]
        arrow(im, (x1 * TW, y1 * TH), (x2 * TW, y2 * TH), width=o.get("aw", 40))
    return im


LAYOUTS = {"name": L_name, "nickname": L_nickname, "arrow": L_arrow, "split": L_split}


def render(o):
    im = LAYOUTS[o["layout"]](o)
    out = pathlib.Path(o["out"]); out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out)
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("layout", nargs="?"); p.add_argument("pic", nargs="?"); p.add_argument("out", nargs="?")
    p.add_argument("--spec")
    for k in ("x", "y", "zoom", "x2", "y2", "zoom2", "ratio"):
        p.add_argument("--" + k, type=float)
    for k in ("words", "key", "sub", "years", "grade", "grade2", "pic2", "plates", "side"):
        p.add_argument("--" + k)
    p.add_argument("--arrow"); p.add_argument("--circle"); p.add_argument("--flip", action="store_true")
    a = p.parse_args(argv)
    if a.spec:
        for o in json.load(open(a.spec, encoding="utf-8")):
            print(render(o))
        return
    o = {k: v for k, v in vars(a).items() if v not in (None, False) and k != "spec"}
    for k in ("arrow", "circle"):
        if k in o:
            o[k] = [float(v) for v in o[k].split(",")]
    print(render(o))


if __name__ == "__main__":
    main()
