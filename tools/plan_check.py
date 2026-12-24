"""The picture plan of a story WITHOUT a render (Dec 24): the checks that stop a run after 30 min of voicing (article
not found, a photo > 10 s, > 2 showings, < 6 pictures a minute), in about a minute. A chapter's voice comes from voice/
when it is there, else its length is guessed from the words. work/ is not touched (own copy with links to the caches):
    bash tools/plan_check.sh <story> [<story> ...]"""
import hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path.cwd()))
import longform as L


def voice(d, c, wps=2.45):
    """(path, words, duration, sentence starts): the pack's own timings, else the guess (0.45 s after a sentence)."""
    pron = d.get("pronounce") if isinstance(d.get("pronounce"), dict) else None
    text = L.S.respell(" ".join(L.plain(s) for s in c["sentences"]), pron)
    f = L.VOICE_PACK / f"{hashlib.sha1((d.get('voice', '') + '|' + text).encode()).hexdigest()[:16]}.json"
    if f.exists():
        w = [tuple(x) for x in json.loads(f.read_text(encoding="utf-8"))]
        dur = L.probe_duration(f.with_suffix(".mp3"))
        t = L.S.align([x for s in c["sentences"] for x in L.plain(s).split()], w, dur)
        st, i = [], 0
        for s in c["sentences"]:
            st.append(t[i] if i < len(t) else dur)
            i += len(L.plain(s).split())
        return f, w, dur, [0.0] + st[1:], True
    st, t = [], 0.0
    for s in c["sentences"]:
        st.append(t)
        t += len(L.plain(s).split()) / wps + 0.45
    return f, [], t, st, False


def main(story):
    d = json.loads(pathlib.Path(story).read_text(encoding="utf-8"))
    topic = L.load_topic(d)
    miss = len(d.get("sources") or []) + 1 - len(topic["articles"])
    films, got = L.fetch_media(d)
    try:
        L.period_cuts(d)
    except SystemExit as e:
        print("period audio:", e)
    vs = [voice(d, c) for c in L.chapters(d)]
    segs, total = L.timeline(d, [v[:4] for v in vs])
    shots = [s for s in L.plan(d, segs, films, got) if s["dur"] >= 0.04]
    holds, poor = L.photo_holds(shots), L.variety(shots, segs)
    bad = [f"photo > {L.PHOTO_MAX:.0f} s: {holds}"] * bool(holds) + poor
    print(f"{pathlib.Path(story).stem}: {total / 60:.1f} min, {len(shots)} shots, voiced chapters "
          f"{sum(v[4] for v in vs)}/{len(vs)}, articles not found {max(0, miss)} | " + ("BAD " + str(bad) if bad else "PLAN OK"))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
