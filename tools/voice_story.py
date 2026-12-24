"""Voices a story's narration into voice/ (the pack) WITHOUT rendering, next to a running render:
    .venv/Scripts/python tools/voice_story.py stories/long/<x>.json [...]
Chapters, the teasers' sentences stay for the render (short). Goes on where it stopped (voice/ + work/c5cache)."""
import json, pathlib, sys, tempfile, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "lib")]
import longform as L

bad = 0
for f in sys.argv[1:]:
    d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    pron = d.get("pronounce") if isinstance(d.get("pronounce"), dict) else None
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="ww2voice_"))
    for k, c in enumerate(L.chapters(d)):
        t0, text = time.time(), L.S.respell(" ".join(L.plain(s) for s in c["sentences"]), pron)
        for n in range(3):
            try:
                L.pack_voice(d["voice"], text, tmp / f"{k:02d}.mp3")
                print(f"{time.strftime('%H:%M')} {pathlib.Path(f).stem} chapter {k}: ok, {time.time() - t0:.0f} s", flush=True)
                break
            except (Exception, SystemExit) as e:
                print(f"{time.strftime('%H:%M')} {pathlib.Path(f).stem} chapter {k}: {type(e).__name__} {e}"[:200], flush=True)
                time.sleep(30)
        else:
            bad = 1
sys.exit(bad)
