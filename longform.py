"""LONG format (Andrii, Oct 27): 10-15 minute WW2 documentaries, 16:9, for the long-video channel. The strongest parts
of the two Shorts formats, chosen per chapter (story field `mode`):
- jurgen ("people" chapters): one person or fate, the narrator calm, photos held 4-8 s with a slow push-in, the
  person's portrait with the NAME in big letters when they enter, a dark drone under the voice.
- pastrak ("action" chapters): moving archive film, a cut every 2-4 s, every shot shows exactly the words, sound
  effects on the film over a low rumble, the music lower.
- both: a cold open on the most dramatic moment (film first), facts checked against the articles, at most 3 numbers
  in ~12 s of speech, no dead bodies, no watermarks / modern / museum pictures.
What is new for long videos: 16:9 1920x1080 pictures filling the frame (others on their own blurred copy), a title
card after the cold open, a card per chapter (= YouTube chapters in the description), lower-thirds for names and
PLACE · DATE, no burned-in captions (exact .srt uploaded instead), a 1280x720 thumbnail with 2-4 big words + flag,
an outro for the end screen.
Run: python longform.py (L_STORY=stories/long/x.json, DRY_RUN=1 = no upload);
     python longform.py check stories/long/x.json sources/a.txt [b.txt ...]  -> story check against the full articles.
"""
import hashlib, json, math, os, pathlib, random, re, shutil, subprocess, sys

import requests

import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "lib"))  # shorts/jurgen/pastrak from ww2-bot
import shorts as S
import voicecut
import jurgen as J
import pastrak as P
from shorts import W, env, plain, stage, ff, probe_duration, pmap

SIZE = (1920, 1080)
S.VOICE = env("L_VOICE", "en-GB-RyanNeural")             # Andrii's narrator (jurgen): plain Ryan, natural pace
S.TTS_RATE = env("L_RATE", "+0%")
PAUSE = float(env("L_PAUSE", "0.75"))                   # pauses kept up to this (s): a documentary breathes
SHOT_MAX = {"action": float(env("L_SHOT_ACTION", "4.0")), "people": float(env("L_SHOT_PEOPLE", "7.5"))}
FIRST_MAX = 2.4                                         # the first shot of the video
PHOTO_MAX, PHOTO_FILL = 10.0, 8.0                       # Andrii, Nov 15 (HARD): a photo <= 10 s; plan() aims at 8
PHOTO_USES, PER_MIN = 2, 6                              # Andrii, Nov 15 (HARD, rule 3): a photo <= 2 times a video,
                                                        # >= 6 different pictures in every minute of narration
TITLE_S, CARD_S, GAP_S, OUTRO_S = 2.5, 2.0, 0.5, float(env("L_OUTRO", "6"))   # Nov 23 (retention): short wordless parts
WORDS_LO, WORDS_HI = 1400, 2600                         # ~140 words a minute: 10-18 min
NUM_WORDS, NUM_MAX = 33, 3                              # Andrii's standard: at most 3 numbers in ~12 s of speech
MUSIC_LUFS = {"people": -29.0, "action": -33.0}         # before the ducking under the voice
FX_LUFS = {"action": -27.0, "people": -31.0}
BED_LUFS = -38.0
GRADE = "eq=contrast=1.06:brightness=-0.01:saturation=1.0"
PUNCH = P.PUNCH
ENC = ["-r", "30", "-an", "-c:v", "libx264", "-preset", env("L_PRESET", "ultrafast"), "-crf", "18",
       "-pix_fmt", "yuv420p"]
WHIP = S.WHIP_VF.rstrip(",")
FONTS = pathlib.Path("fonts")
FONT = FONTS / "BebasNeue-Regular.ttf"                  # OFL, fonts/OFL.txt
STORIES = pathlib.Path("stories/long")
PHOTOS = W / "photos"
UPLOADED = []
SHORTS = env("L_SHORTS", "0") == "1"                   # Andrii, Nov 14: the old Shorts (clips.py) stopped
PROMOS = env("L_PROMOS", "1") == "1"                   # Andrii, Nov 15: 2 promo teasers per long video (promo.py)
ROMAN = "I II III IV V VI VII VIII IX X XI XII".split()


# ---- the story ----------------------------------------------------------------------------------------------
def chapters(d):
    return [c for c in d.get("chapters") or [] if c.get("sentences")]


def all_sentences(d):
    return [plain(s) for c in chapters(d) for s in c["sentences"]]


def check(d, text, facts_hard=True):
    """(hard, soft) problems; facts are hard against the FULL articles (the `check` command), reported in the run."""
    ss, hard, soft = all_sentences(d), [], []
    facts = hard if facts_hard else soft
    words = len(" ".join(ss).split())
    if not WORDS_LO <= words <= WORDS_HI:
        hard.append(f"{words} words (want {WORDS_LO}-{WORDS_HI})")
    body = " ".join(ss)
    if S.numbers_ok(body, text):
        facts.append(f"numbers not in the source: {S.numbers_ok(body, text)}")
    if S.names_ok(body, text):
        facts.append(f"names not in the source: {S.names_ok(body, text)}")
    if S.OVERCLAIM.search(body):
        facts.append(f"overclaim: {S.OVERCLAIM.search(body).group(0)}")
    films = d.get("films") or {}
    for k, c in enumerate(chapters(d)):
        have = {int(s["s"]) for s in c.get("shots") or [] if str(s.get("s", "")).isdigit()}
        if 1 not in have:
            hard.append(f"chapter {k}: sentence 1 has no shot")
        missing = [i for i in range(2, len(c["sentences"]) + 1) if i not in have]
        if missing:
            soft.append(f"chapter {k}: sentences without a shot (hold the last one): {missing}")
        bad = [s.get("film") for s in c.get("shots") or [] if s.get("film") and s["film"] not in films]
        if bad:
            hard.append(f"chapter {k}: shots of unknown films: {bad}")
        if c.get("mode") not in ("people", "action"):
            soft.append(f"chapter {k}: mode should be people or action")
        if k and not c.get("title"):
            hard.append(f"chapter {k}: no title (it is the chapter card and the YouTube chapter)")
    if not (d.get("thumb") or {}).get("file"):
        hard.append("no thumbnail picture")
    if d.get("format") == "entire":                    # Andrii, Nov 10: The Entire War format
        entire_cover(d)
        ct = " ".join((d.get("cover") or {}).get("text") or [])
        if not re.search(r"^HISTORY OF THE .+ IN \{N\} MINUTES$", ct):
            soft.append(f"entire: cover text '{ct}': 'HISTORY OF THE' / '<NAME>' / 'IN {{N}} MINUTES' (Andrii, Nov 10)")
        if "{N}" not in d["title"] or not re.search(r"ENTIRE History of|Explained in", d["title"]):
            soft.append("entire: title 'The ENTIRE History of the X in {N} Minutes' / 'The X Explained in {N} Minutes'")
        lo_, hi_ = (1600, 2100) if d.get("pre") else (1700, 2300)   # Nov 15: silent beats + quotes add the rest
        if not lo_ <= words <= hi_:
            soft.append(f"entire: {words} words (want ~{lo_:,}-{hi_:,})")
        past = sum(bool(re.search(r"\b(was|were|had)\b", s)) for s in ss)
        if past > len(ss) * 0.35:
            soft.append(f"entire: {past} of {len(ss)} sentences in the past tense (the format tells it in the present)")
    if d.get("format") == "entire" or d.get("pre"):    # INTRO rule (Andrii, Nov 15: candidate 2)
        pre = d.get("pre") or []
        v2 = bool(d.get("intro_beats"))                # Andrii, Nov 23: the NEW FORMAT (retention) for every new video
        stamps_ = [p for p in pre if p.get("stamp")] + [s for s in (chapters(d)[0].get("shots") or []) if s.get("stamp")]
        if not v2:
            soft.append("intro: the old intro (Nov 15); new videos use the Nov 23 format: `intro_beats`, the narrator "
                        "at ~3 s, the speech as a beat after sentence 1 (tools/stories/atomic_retention.py)")
        elif sum(float(p.get("dur", 0)) for p in pre) > 4.0:
            soft.append("intro: `pre` over 4 s: the narrator must speak by ~3 s (Nov 23)")
        if len(stamps_) < 2:
            soft.append("intro: wants 2 stamps: ['MONTH DAY', 'YEAR'] then ['PLACE'] (on `pre` / chapter 0's shots)")
        intro_audio = v2 and any(b.get("audio") and str(b.get("after")) == "1" for b in chapters(d)[0].get("beats") or [])
        if not any(p.get("audio") for p in pre) and not intro_audio:   # Andrii, Nov 15: HARD - no video without it
            hard.append("intro: no period speech (new format: a beat with `audio` after the intro's sentence 1)")
        if v2:
            for k_, c_ in enumerate(chapters(d)):
                for b_ in c_.get("beats") or []:
                    if not (b_.get("audio") or b_.get("quote")) and sum(float(s.get("dur", 0)) for s in b_.get("shots") or []) > 8.5:
                        soft.append(f"chapter {k_}: a silent beat over 8 s (Nov 23: ~6-8 s, viewers leave in silence)")
            if (d.get("voice") or env("L_TTS", "")) not in ("andrii",):
                soft.append("voice: new videos are read by voice No. 3 (story \"voice\": \"andrii\")")
        for k_, a_ in (d.get("period_audio") or {}).items():
            if not (a_.get("speaker") and a_.get("file")):
                hard.append(f"intro: period_audio '{k_}' needs file + speaker (a known person)")
        for p in pre:
            if p.get("film") and p["film"] not in films:
                hard.append(f"intro: `pre` shot of an unknown film: {p['film']}")
            if p.get("audio") and p["audio"].get("src") not in (d.get("period_audio") or {}):
                hard.append(f"intro: `pre` audio of an unknown recording: {p['audio'].get('src')}")
        flat = " ".join(re.sub(r"[^a-z0-9 ]+", "", re.sub(r"\s+", " ", text.lower())).split())  # "We … climbed": one space
        for k_, c_ in enumerate(chapters(d)):          # the HISTORY reference (Nov 15): stamps, beats, quotes
            if k_ and chapter_stamps(d) and not c_.get("stamp"):
                soft.append(f"chapter {k_}: no `stamp` (its place or date in red; the title is shown instead)")
            for b_ in c_.get("beats") or []:
                if not (str(b_.get("after", "")).isdigit() and 1 <= int(b_["after"]) < len(c_["sentences"])):
                    hard.append(f"chapter {k_}: beat 'after' must be a sentence number inside the chapter")
                q_ = (b_.get("quote") or {}).get("text")
                if q_ and " ".join(re.sub(r"[^a-z0-9 ]+", "", plain(q_).lower()).split()) not in flat:
                    facts.append(f"chapter {k_}: the quote is not word for word in the source: {q_[:50]}")
        if chapters(d) and len(chapters(d)) > 1 and plain(chapters(d)[-1]["sentences"][-1]).endswith("?"):
            soft.append("ending: the last line is a question; the HISTORY ending is a quiet verdict (the question "
                        "goes into the pinned comment)")
        last = plain(chapters(d)[0]["sentences"][-1]) if chapters(d) else ""
        if d.get("intro_beats"):                       # Nov 23: never restate the title (viewers skip it)
            if re.search(r"entire history of|explained", last, re.I):
                soft.append(f"intro: the last line '{last[:50]}' restates the title: lead into chapter 1 instead")
        elif not re.search(r"entire history of|explained", last, re.I):
            soft.append(f"intro: the last line '{last[:50]}' should be 'This is the entire history of <X>.' "
                        "(said over the title card)")
    c = d.get("cover") or {}                           # Andrii, Nov 10: one photo + the topic's name + a fact
    if not c.get("file") or not c.get("text"):
        hard.append("no house thumbnail: story `cover` needs file + text (thumbs.py photo)")
    for v in [c] + list(c.get("variants") or []):
        if not v.get("text"):
            continue
        t = v["text"] if isinstance(v["text"], str) else " ".join(v["text"])
        key = v.get("key") or c.get("key") or []
        if not set(w.strip("?!.,\":") for w in t.split()) & set([key] if isinstance(key, str) else key):
            soft.append(f"cover text '{t}': no key word (the topic's name on red)")
        if len(t.split()) > 5 and d.get("format") != "entire":
            soft.append(f"cover text '{t}': over 5 words")
    chs_ = chapters(d)                                 # Andrii, Nov 10: 2 Shorts per long video (clips.py)
    if not d.get("clips"):
        if SHORTS:
            soft.append("no `clips`: the 2 Shorts of the release day (clips.py)")
    for n, cl in enumerate(d.get("clips") or [], 1):
        try:
            (c0, s0), (c1, s1) = cl["from"], cl["to"]
            part = chs_[c0]["sentences"][s0 - 1:s1]
            ok_ = c0 == c1 and 1 <= s0 <= s1 <= len(chs_[c0]["sentences"])
        except (KeyError, IndexError, TypeError, ValueError):
            ok_, part = False, []
        if not ok_:
            hard.append(f"clip {n}: from/to must be [chapter, sentence] inside one chapter, in order")
            continue
        w = len(" ".join(plain(s) for s in part).split())
        if not 50 <= w <= 150:
            soft.append(f"clip {n}: {w} words (~{w / 2.33:.0f} s): keep 50-150 (Shorts of 25-60 s)")
        if not cl.get("title") or not set(x.strip("?!.,\":") for x in cl["title"].split()) & set(cl.get("key") or []):
            soft.append(f"clip {n}: top words without the key (the topic's name on red)")
    prs = d.get("promos") or []                        # Andrii, Nov 15: 2 promo teasers per long video (promo.py)
    if PROMOS and len(prs) != 2:
        soft.append(f"promos: {len(prs)} teasers (want 2, from 2 different chapters)")
    for n, p in enumerate(prs, 1):
        try:
            k = int(p["chapter"])
            ok_ = 1 <= k < len(chs_) and isinstance(p.get("sentences"), list) and p["sentences"] and p.get("id")
        except (KeyError, TypeError, ValueError):
            ok_ = False
        if not ok_:
            hard.append(f"promo {n}: needs id, chapter (1..{len(chs_) - 1}) and sentences")
            continue
        import promo as PR
        pb = " ".join(plain(s) for s in p["sentences"])
        said = PR.spoken(p["sentences"]).split()
        if len(said) > 30:
            soft.append(f"promo {n}: {len(said)} words said (~{len(said) / 2.4:.0f} s): the voice must end by 12 s")
        if not PR.is_cliff(p):                         # Andrii, Nov 17: every teaser breaks off on the answer
            hard.append(f"promo {n}: CLIFF: the last sentence must start the answer after a colon "
                        "('Eisenhower gives his answer: the invasion goes ahead...'), cut at its first syllable")
        if S.numbers_ok(pb, text):
            facts.append(f"promo {n}: numbers not in the source: {S.numbers_ok(pb, text)}")
        if S.names_ok(pb, text):
            facts.append(f"promo {n}: names not in the source: {S.names_ok(pb, text)}")
        if not any(int(s.get("s", 0)) == 1 for s in p.get("shots") or []):
            hard.append(f"promo {n}: sentence 1 has no shot")
        if not p.get("top") or not set(w.strip("?!.,\":") for w in p["top"].replace("|", " ").split()) & set(p.get("key") or []):
            soft.append(f"promo {n}: top words without the key (the topic's name in red)")
    if len({p.get("chapter") for p in prs}) < len(prs):
        soft.append("promos: the 2 teasers must come from 2 different chapters")
    if len({(p.get("cta") or {}).get("kind", "question") for p in prs}) < len(prs):
        soft.append("promos: the 2 teasers should use 2 different end-card hooks (number / redacted / question)")
    long = [i + 1 for i, s in enumerate(ss) if len(s.split()) > 30]
    if long:
        soft.append(f"sentences over 30 words: {long}")
    names = {f"{a} {b}" for x in ss for a, b in re.findall(r"(?<=\S\s)([A-Z][a-z]+)\s+(\d+)\b", plain(x))}
    spots, w0 = [], 0
    for i, x in enumerate(ss):
        spots += [(w0 + k, i + 1) for _, k in P.heard_numbers(x, names)]
        w0 += len(x.split())
    for a, i in spots:
        near = [j for p, j in spots if a <= p < a + NUM_WORDS]
        if len(near) > NUM_MAX:
            soft.append(f"{len(near)} numbers within ~12 s (sentences {i}-{near[-1]}): say some in words")
    return hard, soft


def ready_story():
    """The next hand-made story (lowest priority) not used yet."""
    for p in sorted(STORIES.glob("*.json"), key=lambda p: (json.loads(p.read_text(encoding="utf-8")).get("priority",
                                                                                                        99), p.name)):
        d = json.loads(p.read_text(encoding="utf-8"))
        if chapters(d) and not S.is_used(d.get("key") or d["title"]):
            return str(p)
    return None


# ---- media ----------------------------------------------------------------------------------------------
def commons_photo(name):
    """A hand-picked Commons file at up to 2400 px (16:9 at 1080p needs ~1900) -> (path, credit) or None."""
    if str(name).startswith("pics/"):                  # a picture kept in the repo (a Commons file, upscaled) + .credit
        own = pathlib.Path(__file__).resolve().parent / str(name)
        return own, own.with_name(own.name + ".credit").read_text(encoding="utf-8")
    name = str(name).replace(" ", "_")
    PHOTOS.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", name)
    if len(slug) > 120:      # five photos with one long name became ONE file (the beach photos, Dec 25)
        slug = hashlib.sha1(name.encode()).hexdigest()[:10] + "_" + slug[:109]
    if len(re.sub(r"[^A-Za-z0-9]", "", pathlib.Path(slug).stem)) < 6:    # a Cyrillic name leaves '_.jpg': two such
        slug = hashlib.sha1(name.encode()).hexdigest()[:10] + "_" + slug  # files took each other's place (Dec 24)
    out = PHOTOS / (slug + ".jpg")
    meta = PHOTOS / (out.name + ".credit")
    if out.exists() and out.stat().st_size > 5000:
        return out.resolve(), meta.read_text(encoding="utf-8") if meta.exists() else name
    if name.startswith("ov:"):                         # an Openverse picture (Nov 17): openverse.photo
        import openverse
        got = openverse.photo(name[3:], out)
        if got:
            meta.write_text(got[1], encoding="utf-8")
            return out.resolve(), got[1]
        return None
    item = None
    try:
        page = requests.get(S.COMMONS, headers=S.UA, timeout=60, params={
            "action": "query", "format": "json", "formatversion": 2, "titles": "File:" + name, "prop": "imageinfo",
            "iiprop": "url|size|extmetadata", "iiurlwidth": 2400}).json()["query"]["pages"][0]
        ii = (page.get("imageinfo") or [{}])[0]
        item = J.free_item(name, ii)
        if item and ii.get("width", 0) <= 2400:          # small originals: the file itself, not an upscaled thumb
            item = (ii.get("url") if not name.lower().endswith((".tif", ".tiff", ".pdf")) else item[0], item[1])
    except Exception as ex:
        print("picture info failed:", name[:70], type(ex).__name__)
    if not item:
        item = ("https://commons.wikimedia.org/w/thumb.php?w=2400&f=" + requests.utils.quote(name),
                f"{name.replace('_', ' ')} (Wikimedia Commons)")
    for k in range(4):
        try:
            r = requests.get(item[0], headers=S.UA, timeout=90)
            if r.status_code == 429:
                import time
                time.sleep(8 * (k + 1))
                continue
            r.raise_for_status()
            from PIL import Image
            import io
            Image.open(io.BytesIO(r.content)).convert("RGB").save(out, quality=95)
            meta.write_text(item[1], encoding="utf-8")
            return out.resolve(), item[1]
        except Exception as ex:
            print("picture download failed:", name[:70], str(ex)[:100])
    return None


def fetch_media(d):
    films = {k: {**f, "path": P.film_file(k, f)} for k, f in (d.get("films") or {}).items()}
    thumbs = [f for v in thumb_specs(d) for f in thumb_files(v)]
    names = list(dict.fromkeys([str(s["file"]) for c in chapters(d) for s in c.get("shots") or [] if s.get("file")]
                               + [str(p["file"]) for p in d.get("pre") or [] if p.get("file")]
                               + [str(s["file"]) for c in chapters(d) for b in c.get("beats") or []
                                  for s in b.get("shots") or [] if s.get("file")]
                               + [d["thumb"]["file"]] + thumbs))
    got = dict(zip(names, pmap(commons_photo, names, workers=3)))
    missing = [n for n in names if not got.get(n)]
    if missing:
        print("pictures missing:", missing)
    return films, got


ALONE = None


def alone():
    """Dec 24: on Andrii's PC two sessions may render: work/ and VoiceStudio are shared, so a render waits for the
    one before it. A lock of the system on work/render.lock: it is gone by itself when that render ends or dies."""
    global ALONE
    if os.name != "nt" or env("L_INTRO_ONLY") or env("GITHUB_ACTIONS"):
        return                                         # the teasers' sources run inside a render that has the lock
    import msvcrt, time
    ALONE, waited = open(W / "render.lock", "a+"), False
    while True:
        try:
            ALONE.seek(0)
            msvcrt.locking(ALONE.fileno(), msvcrt.LK_NBLCK, 1)
            break
        except OSError:
            if not waited:
                print("another render runs on this PC: waiting for it", flush=True)
            waited = True
            time.sleep(20)
    if waited:
        time.sleep(30)                                 # its script still copies the finished files out of work/


# ---- the voice ------------------------------------------------------------------------------------------
VOICE_PACK = pathlib.Path("voice")                     # committed: <hash>.mp3 + <hash>.json (the words' times)


def pack_voice(voice, text, path):
    """VOICE PACK (Andrii, Nov 23: voice No. 3 for every new video): the cloned voice is made by VoiceStudio on
    Andrii's PC only. A local render saves every narration it makes in voice/ (by the voice + text hash) and the
    pack is committed; the GitHub render takes the same file from there. No pack and no VoiceStudio = no video."""
    key = hashlib.sha1(f"{voice}|{text}".encode()).hexdigest()[:16]
    mp3, js = VOICE_PACK / f"{key}.mp3", VOICE_PACK / f"{key}.json"
    if mp3.exists() and js.exists():
        try:                                           # Dec 24: a PC that went off mid-write left both files full of
            words = [tuple(w) for w in json.loads(js.read_text(encoding="utf-8"))]      # zero bytes: voice it again
            with open(mp3, "rb") as f:
                if words and f.read(4096).strip(b"\0"):
                    shutil.copy(mp3, path)
                    return words
        except ValueError:
            pass
        print(f"voice pack: {key} is damaged, voicing it again: {text[:60]}")
    import voice_c5
    try:
        voice_c5.health()
    except Exception as e:
        raise SystemExit(f"voice '{voice}': no voice pack for '{text[:70]}' and no VoiceStudio here "
                         f"({type(e).__name__}): render the story on Andrii's PC first and commit voice/")
    words = voice_c5.speak(text, path, voice=voice)
    VOICE_PACK.mkdir(exist_ok=True)
    for dst, data in ((mp3, pathlib.Path(path).read_bytes()),
                      (js, json.dumps([[w, round(float(t), 3)] for w, t in words]).encode("utf-8"))):
        tmp = dst.with_suffix(dst.suffix + ".part")    # whole or not at all
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, dst)
    return words


def snap_starts(sentences, words, starts, near=3.0):
    """Nov 23 (U-boat intro): the letter-by-letter alignment drifts when the voice says more than the text ('14' is
    heard 'the 14th of'), so a beat cut the voice before 'Long Island' and it was said after Roosevelt. Each sentence
    start moves to the Whisper word that follows the previous sentence's LAST word (+ its own first word when it
    matches), the one nearest the estimate within `near` s; no such word = the estimate stays."""
    norm = lambda x: re.sub(r"[^0-9a-z]", "", x.lower())
    ws = [(norm(w), float(t)) for w, t, *_ in words if norm(w)]
    out = list(starts)
    for k in range(1, len(sentences)):
        prev, first = plain(sentences[k - 1]).split(), plain(sentences[k]).split()
        last, head = norm(prev[-1]) if prev else "", norm(first[0]) if first else ""
        if not last:
            continue
        cand = [(abs(ws[j + 1][1] - starts[k]) - (0.5 if ws[j + 1][0] == head else 0), ws[j + 1][1])
                for j in range(len(ws) - 1) if ws[j][0] == last and abs(ws[j + 1][1] - starts[k]) <= near]
        if cand:
            out[k] = min(cand)[1]
    for k in range(1, len(out)):                       # never out of order
        out[k] = max(out[k], out[k - 1])
    return out


def narrate(d):
    """One voice file per chapter (Edge's word timings stay exact on short texts), pauses calmed -> [(path, words,
    duration, sentence start times)]."""
    pron = d.get("pronounce") if isinstance(d.get("pronounce"), dict) else None

    speak = S.speak
    voice = env("L_TTS", "") or d.get("voice") or ""
    if voice in ("c5", "andrii"):                       # Andrii, Nov 23: cloned narrators (voice No. 3 = 'andrii')
        speak = lambda text, path: pack_voice(voice, text, path)

    def say(a):
        k, c = a
        path = W / f"voice{k:02d}.mp3"
        return path, speak(S.respell(" ".join(plain(s) for s in c["sentences"]), pron), path)

    def one(c, path, words):
        words = voicecut.calm_pauses(path, words, keep=PAUSE)   # sample-exact (ww2-bot v2.33/v2.42: captions ran ahead)
        dur = probe_duration(path)
        toks = [w for s in c["sentences"] for w in plain(s).split()]
        times = S.align(toks, words, dur)
        starts, i = [], 0
        for s in c["sentences"]:
            starts.append(times[i] if i < len(times) else dur)
            i += len(plain(s).split())
        starts[0] = 0.0
        return path, words, dur, snap_starts(c["sentences"], words, starts)
    said = pmap(say, list(enumerate(chapters(d))), workers=3)
    if speak is not S.speak:                           # free Whisper's ~1 GB before the shots are rendered
        import gc, voice_c5
        voice_c5._model.clear()
        gc.collect()
    return [one(c, p, w) for c, (p, w) in zip(chapters(d), said)]


# ---- the timeline ---------------------------------------------------------------------------------------
def timeline(d, voices):
    """Segments in order: [pre: the film with no narrator] -> cold open (chapter 0) -> title card -> [chapter card ->
    chapter]... -> outro. INTRO rule (Andrii, Nov 15): with `pre` the cold open's last line ('This is the entire
    history of X.') is said over the title card that shows it (`title_on_last`, default on with `pre`)."""
    segs, t = [], 0.0
    # retention test (Andrii, Nov 23: 'погане утримання'): a story may shorten the wordless parts
    card_s, title_s = float(d.get("card_s", CARD_S)), float(d.get("title_s", TITLE_S))
    if d.get("pre"):
        dur = sum(float(p["dur"]) for p in d["pre"]) + 0.3
        segs.append({"kind": "pre", "start": 0.0, "dur": dur, "chapter": 0})
        for p in d["pre"]:                             # a period voice heard over the film (not alone: no `hush`)
            if p.get("_cut") and not p.get("hush"):
                segs.append({"kind": "period", "start": p["_at"], "dur": p["_len"], "chapter": 0, "voice": p["_cut"]})
        t = dur
    on_last = d.get("title_on_last", bool(d.get("pre")))
    for k, (c, v) in enumerate(zip(chapters(d), voices)):
        if k == 1 and not on_last:
            segs.append({"kind": "title", "start": t, "dur": title_s, "chapter": 1})
            t += title_s
        if k >= 1:
            segs.append({"kind": "card", "start": t, "dur": card_s, "chapter": k})
            t += card_s
        # Andrii, Nov 15 (the HISTORY reference, change 2): `beats` = montages with NO narrator inside a chapter
        # (film + sound, or a period recording / a quote in a second voice): the chapter's voice is cut at the
        # sentence a beat follows and goes on after it
        n = len(c["sentences"])
        cuts = sorted({min(n, max(1, int(b_["after"]))) for b_ in c.get("beats") or [] if (k or d.get("intro_beats")) and str(b_.get("after", "")).isdigit()
                       and int(b_["after"]) < n})
        bounds = [0] + cuts + [n]
        for a_, b_ in zip(bounds, bounds[1:]):
            off = v[3][a_] if a_ else 0.0
            end = v[3][b_] if b_ < n else v[2]
            last = b_ == n
            g = {"kind": "voice", "start": t, "dur": end - off + (GAP_S if last else 0.2), "chapter": k, "voice": v[0],
                 "off": off, "aend": end, "first": a_, "sent": [t + x - off for x in v[3][a_:b_]],
                 "mode": c.get("mode", "people")}
            segs.append(g)
            t += g["dur"]
            if not last:
                for bt in [b for b in c.get("beats") or [] if str(b.get("after", "")).isdigit() and int(b["after"]) == b_]:
                    dur = sum(float(s_["dur"]) for s_ in bt.get("shots") or [])
                    if bt.get("_len"):
                        dur = max(dur, bt["_len"] + 0.9)
                    segs.append({"kind": "beat", "start": t, "dur": dur, "chapter": k, "beat": bt,
                                 "mode": c.get("mode", "people")})
                    if bt.get("_cut"):
                        segs.append({"kind": "period", "start": t + 0.45, "dur": bt["_len"], "chapter": k,
                                     "voice": bt["_cut"]})
                    t += dur
        if k == 0 and on_last:
            g["cut_at"] = g["sent"][-1]                # the pictures stop here: the title card takes the last line
            ttl = {"kind": "title", "start": g["cut_at"], "dur": max(title_s, t - g["cut_at"] + 1.2), "chapter": 1}
            segs.append(ttl)
            t = ttl["start"] + ttl["dur"]
        if env("L_INTRO_ONLY") == "1":                 # tools/intro_render.py: the intro + its title card only
            if not on_last:
                segs.append({"kind": "title", "start": t, "dur": title_s, "chapter": 1})
                t += title_s
            return segs, round(t, 3)
    outro = float(d.get("outro_s", OUTRO_S))
    segs.append({"kind": "outro", "start": t, "dur": outro, "chapter": len(voices) - 1})
    return segs, round(t + outro, 3)


def plan(d, segs, films, got):
    """Shots: per sentence its pictures share its time; a photo held longer than ~1.25 x the chapter's SHOT_MAX
    becomes two shots (the second a closer crop); the first shot of the video is short; cards/outro are shots too."""
    shots, chs = [], chapters(d)
    later = []                                         # (chapter, sentence, path) of every photo the script places:
    for ci, c in enumerate(chs):                       # a filler must leave room for the showings still to come
        for s in c.get("shots") or []:                 # (King Tiger, Dec 24: filler + script = a 3rd showing)
            if got.get(str(s.get("file"))):
                later.append((ci, int(s.get("s", 1)) - 1, str(got[str(s["file"])][0])))
        st = c.get("stamp_shot") or {}
        if got.get(str(st.get("file"))):
            later.append((ci, -0.5, str(got[str(st["file"])][0])))
        for bt in c.get("beats") or []:
            for s in bt.get("shots") or []:
                if got.get(str(s.get("file"))):
                    later.append((ci, int(bt.get("after", 0)) - 0.5, str(got[str(s["file"])][0])))
    for g in segs:
        if g["kind"] == "period":
            continue
        if g["kind"] == "pre":                         # the film before the narrator: each shot its own length
            t = g["start"]
            for n, p in enumerate(d["pre"]):
                m = media(p, films, got)
                dur = float(p["dur"]) + (g["start"] + g["dur"] - t - float(p["dur"]) if n == len(d["pre"]) - 1 else 0)
                if m:
                    shots.append({**m, "start": t, "dur": dur, "chapter": 0, "mode": "action",
                                  "stamp": p.get("stamp"), "source": p.get("source")})
                elif shots:
                    shots[-1]["dur"] += dur
                t += float(p["dur"])
            continue
        if g["kind"] == "beat":                        # a montage with no narrator: its own shots, stretched to fit
            bt, t = g["beat"], g["start"]
            ss = [(media(s_, films, got), s_) for s_ in bt.get("shots") or []]
            ss = [(m, s_) for m, s_ in ss if m]
            if not ss:                                 # no picture of the beat arrived: the last shot holds
                if shots:                              # (never a hole: the picture would run ahead of the sound)
                    shots[-1]["dur"] += g["dur"]
                print(f"beat in chapter {g['chapter']}: no picture, the previous shot holds")
                continue
            total = sum(float(s_["dur"]) for _, s_ in ss) or 1.0
            q = bt.get("quote") or {}
            for j, (m, s_) in enumerate(ss):
                dur = g["dur"] * float(s_["dur"]) / total
                shots.append({**m, "start": t, "dur": dur, "chapter": g["chapter"], "mode": g["mode"],
                              "stamp": s_.get("stamp"), "source": bt.get("source"),
                              "name": (q.get("name") if j == 0 and q else m.get("name")),
                              "role": (q.get("role") if j == 0 and q else m.get("role"))})
                t += dur
            continue
        if g["kind"] == "card" and chapter_stamps(d):  # change 1: a STAMP over the chapter's film opens it
            c = chs[g["chapter"]]
            opener = stamp_picture(d, c, films, got)
            if opener:
                shots.append({**opener, "start": g["start"], "dur": g["dur"], "chapter": g["chapter"],
                              "mode": c.get("mode", "people"), "stamp": c.get("stamp") or [c["title"].upper()],
                              "name": None, "label": None, "note": None, "sfx": opener.get("sfx") or "explosion_far"})
                continue
        if g["kind"] != "voice":
            shots.append({"kind": g["kind"], "start": g["start"], "dur": g["dur"], "chapter": g["chapter"]})
            continue
        c = chs[g["chapter"]]
        mode = g["mode"]
        by = {}
        for s in c.get("shots") or []:
            if s.get("file") in (d.get("trims") or {}) and not s.get("trim"):
                s = {**s, "trim": d["trims"][s["file"]]}   # per-file cut (watermarks, archive caption strips)
            if s.get("file") in (d.get("whole") or []):
                s = {**s, "whole": True}                   # portraits: always the whole picture, never a crop
            m = media(s, films, got)
            if m:
                by.setdefault(int(s["s"]) - 1, []).append(m)
        sent = g["sent"][:-1] if g.get("cut_at") else g["sent"]
        ends = sent[1:] + [g.get("cut_at") or g["start"] + g["dur"]]
        pool = []                                      # Andrii, Nov 15: a photo never longer than 10 s -> the
        for k_ in sorted(by):                          # chapter's other pictures fill the time instead
            pool += [m for m in by[k_] if all(m is not x for x in pool)]
        nxt, now = [0], [0]                            # now = the sentence being laid out

        def other(last, limit=PHOTO_USES):             # the next picture of the chapter that is not `last` and
            for _ in range(len(pool)):                 # not yet shown `limit` times in the video
                m = pool[nxt[0] % len(pool)]
                nxt[0] += 1
                p = str(m.get("path"))
                ahead = len({(c_, s_) for c_, s_, q_ in later if q_ == p and (c_, s_) > (g["chapter"], now[0])})
                if p != str(last) and (m["kind"] != "photo" or uses(shots, m) + ahead < limit):
                    return m
            return None
        for i, (a, b) in enumerate(zip(sent, ends), start=g.get("first", 0)):
            items = list(by.get(i) or [])
            now[0] = i
            if not items:
                last = shots[-1] if shots and shots[-1]["kind"] in ("film", "photo") else None
                if last and (last["kind"] == "film" or run_of(shots) + (b - a) <= PHOTO_FILL):
                    last["dur"] += b - a
                    continue
                m = other(last.get("path") if last else None) if pool else None
                if not m and last and run_of(shots) + (b - a) <= PHOTO_MAX:   # no fresh picture: hold up to 10 s
                    last["dur"] += b - a
                    continue
                m = m or (other(last.get("path") if last else None, 99) if pool else None)   # else a 3rd showing
                if m:
                    items = [m]
                elif last:
                    last["dur"] += b - a
                    continue
                else:
                    continue
            while pool and (b - a) / len(items) > PHOTO_FILL and items[-1]["kind"] == "photo":
                m = other(items[-1].get("path")) or \
                    (other(items[-1].get("path"), 99) if (b - a) / len(items) > PHOTO_MAX else None)
                if not m:
                    break
                items.append(m)
            cuts = [a + (b - a) * j / len(items) for j in range(len(items))] + [b]
            if not shots and len(items) > 1:
                cuts[1] = min(cuts[1], a + FIRST_MAX)
                rest = len(items) - 1
                cuts = cuts[:2] + [cuts[1] + (b - cuts[1]) * j / rest for j in range(1, rest)] + [b]
            for j, m in enumerate(items):
                if m["kind"] == "photo" and shots and str(shots[-1].get("path")) == str(m.get("path")) and \
                        run_of(shots) + cuts[j + 1] - cuts[j] > PHOTO_FILL and pool:
                    m = other(m.get("path")) or m      # the same photo again right after itself: another one
                sh = {**m, "start": cuts[j], "dur": cuts[j + 1] - cuts[j], "chapter": g["chapter"], "mode": mode}
                if sh["kind"] == "photo" and sh["dur"] > SHOT_MAX[mode] * 1.25 and not sh.get("card") \
                        and not sh.get("reveal"):
                    half = sh["dur"] / 2
                    z2 = round(float(m.get("zoom", 1.0)) * 1.22, 2)
                    shots += [{**sh, "dur": half, "name": m.get("name"), "label": m.get("label")},
                              {**sh, "start": sh["start"] + half, "dur": half, "zoom": z2, "name": None,
                               "label": None, "sfx": None, "note": None, "stamp": None}]
                else:
                    shots.append(sh)
    return shots


def portraits(d, shots):
    """Change 4 (Andrii, Nov 15; HISTORY's Nimitz / Yamamoto): a photo with a name plate (a person entering) is a
    REVEAL - a slow tilt from the medals up to the face - when it is tall enough, and coloured (DDColor; a print it
    cannot colour gets the warm hand-tinted grade). `portraits: false` in the story keeps the old look."""
    if not d.get("portraits", bool(d.get("pre"))):
        return
    from PIL import Image
    done = {}
    tone = tuple(re.sub(r"[^A-Za-z0-9.-]", "_", f) for f in d.get("tone") or [])   # story `tone`: files DDColor
    tone += tuple(hashlib.sha1(f.replace(" ", "_").encode()).hexdigest()[:10] + "_" for f in d.get("tone") or [] if len(f) > 110)  # long names
    for sh in shots:                                   # paints badly (Dönitz cyan/red, Nov 23): the warm grade
        if sh["kind"] != "photo" or not sh.get("name") or sh.get("card"):
            continue
        src = str(sh["path"])
        if src not in done:
            try:
                if tone and pathlib.Path(src).name.startswith(tone) and S.toned(src):
                    new = S.warm_tone(pathlib.Path(src))
                else:
                    new = S.colorize(pathlib.Path(src)) if S.toned(src) else pathlib.Path(src)
                if str(new) == src and S.toned(src):
                    new = S.warm_tone(pathlib.Path(src))
            except Exception as e:
                print("portrait colour failed:", pathlib.Path(src).name[:50], type(e).__name__)
                new = pathlib.Path(src)
            done[src] = new
        sh["path"] = done[src]
        try:
            w, h = Image.open(sh["path"]).size
        except Exception:
            continue
        if not (sh.get("reveal") or sh.get("whole") or sh.get("card")) and h >= w * 1.05 and sh["dur"] >= 3.0:
            sh["reveal"] = [0.62, 0.22]
    for sh in shots:                                   # the same portrait elsewhere (its closer crop too): coloured too
        if sh["kind"] == "photo" and str(sh.get("path")) in done:
            sh["path"] = done[str(sh["path"])]


def chapter_stamps(d):
    """Change 1 (Andrii, Nov 15): chapters open on a red STAMP over film instead of the 'PART II' card (default on
    for stories with `pre`, i.e. the new intro; `chapter_stamps: false` brings the cards back)."""
    return d.get("chapter_stamps", bool(d.get("pre")))


def stamp_picture(d, c, films, got):
    """The chapter's opening picture for its stamp: its first film, else its first map, else its 2nd photo (so the
    photo of sentence 1 does not show twice in a row)."""
    if c.get("stamp_shot"):                            # chosen by hand (Dec 25: the first film put a US flag under
        m = media(c["stamp_shot"], films, got)         # BUDAPEST and the Gran Sasso hotel under LAKE COMO)
        if m:
            return m
    ms = [m for m in (media(s, films, got) for s in c.get("shots") or [] if int(s.get("s", 0)) != 1) if m] or \
        [m for m in (media(s, films, got) for s in c.get("shots") or []) if m]   # not the picture of sentence 1
    for kind in ("film", "map"):
        m = next((x for x in ms if x["kind"] == kind), None)
        if m:
            return m
    return ms[1] if len(ms) > 1 else (ms[0] if ms else None)


def run_of(shots):
    """How long the last picture has been on screen (consecutive shots of the same photo, its closer crops too)."""
    if not shots or shots[-1]["kind"] != "photo":
        return 0.0
    p, t = str(shots[-1].get("path")), 0.0
    for sh in reversed(shots):
        if sh["kind"] != "photo" or str(sh.get("path")) != p:
            break
        t += sh["dur"]
    return t


def uses(shots, m):
    """How many times a photo has appeared so far (separate runs on screen; its closer crops are the same run)."""
    p, n, prev = str(m.get("path")), 0, None
    for sh in shots:
        cur = str(sh.get("path")) if sh["kind"] == "photo" else None
        if cur == p and prev != p:
            n += 1
        prev = cur
    return n


def variety(shots, segs):
    """Andrii, Nov 15 (HARD, rule 3): no photo shown more than PHOTO_USES times; every minute of narration at least
    PER_MIN different pictures (a film's moments count apart, maps count) -> list of problems."""
    out = []
    seen = {}
    for sh in shots:
        if sh["kind"] == "photo":
            seen[str(sh.get("path"))] = uses(shots, sh)
    over = [(pathlib.Path(p).name[:50], n) for p, n in seen.items() if n > PHOTO_USES]
    if over:
        out.append(f"photos shown more than {PHOTO_USES} times: {over[:6]}")
    talk = [sh for sh in shots if sh["kind"] in ("photo", "film", "map")]
    for g in [g for g in segs if g["kind"] == "voice" and g["dur"] >= 60]:
        t = g["start"]
        while t + 60 <= g["start"] + g["dur"] + 0.01:
            keys = {(str(sh.get("path")), round(sh.get("ss", 0)) // 5 if sh["kind"] == "film" else 0,
                     json.dumps(sh.get("spec"), sort_keys=True)[:80] if sh["kind"] == "map" else "")
                    for sh in talk if sh["start"] < t + 60 and sh["start"] + sh["dur"] > t}
            if len(keys) < PER_MIN:
                out.append(f"chapter {g['chapter']}: {len(keys)} pictures in the minute from {t / 60:.1f} min "
                           f"(want {PER_MIN})")
                break
            t += 30
    return out


def photo_holds(shots):
    """Andrii, Nov 15 (HARD): no photo on screen longer than PHOTO_MAX s -> [(start, seconds, file)] that break it."""
    bad, i = [], 0
    while i < len(shots):
        sh = shots[i]
        if sh["kind"] != "photo":
            i += 1
            continue
        j, t = i, 0.0
        while j < len(shots) and shots[j]["kind"] == "photo" and str(shots[j].get("path")) == str(sh.get("path")):
            t += shots[j]["dur"]
            j += 1
        if t > PHOTO_MAX + 0.05:
            bad.append((round(sh["start"], 1), round(t, 1), pathlib.Path(str(sh.get("path"))).name[:60]))
        i = j
    return bad


def media(s, films, got):
    if s.get("map"):                                   # The Entire War format: a 16:9 map (maps.py)
        return {"kind": "map", "spec": s["map"], "sfx": s.get("sfx"), "name": None, "label": s.get("label"),
                "note": s.get("note"), "stamp": s.get("stamp"), "credit": "Map: Natural Earth (public domain)"}
    if s.get("film"):
        f = films[s["film"]]
        return {"kind": "film", "path": f["path"], "ss": float(s["from"]), "to": float(s["to"]), "crop": f.get("crop"),
                "x": float(s.get("x", 0.5)), "y": float(s.get("y", 0.5)), "zoom": float(s.get("zoom", 1.0)),
                "sfx": s.get("sfx"), "punch": bool(s.get("punch")), "name": s.get("name"), "role": s.get("role"),
                "label": s.get("label"), "credit": f["credit"], "mono": bool(f.get("mono")), "note": s.get("note"),
                "stamp": s.get("stamp")}                # change 5: '7:00 A.M.' over the film in the climax
    g = got.get(str(s.get("file")))
    if not g:
        return None
    return {"kind": "photo", "path": g[0], "credit": g[1], "x": float(s.get("x", 0.5)), "y": float(s.get("y", 0.5)),
            "zoom": float(s.get("zoom", 1.0)), "trim": s.get("trim"), "sfx": s.get("sfx"), "card": bool(s.get("card")),
            "whole": bool(s.get("whole")), "reveal": s.get("reveal"),
            "name": s.get("name"), "role": s.get("role"), "label": s.get("label"), "note": s.get("note"),
            "stamp": s.get("stamp"), "focus": s.get("focus")}     # focus = a newspaper page pushed to its headline


# ---- shots ----------------------------------------------------------------------------------------------
def render_film(m, d, k):
    """A clip filling 16:9 (crop = the picture area), slowed max 1.4x; a clip shorter than its shot also pushes in
    slowly over the whole shot, so its held last frame still moves; `zoom` = a closer look."""
    out = W / f"s{k:04d}.mp4"
    avail = max(0.3, m["to"] - m["ss"])
    slow = min(1.4, d / avail) if d > avail else 1.0
    held = d > avail * slow + 0.05
    hold = f",tpad=stop_mode=clone:stop_duration={d:.2f}" if held else ""
    z = float(m.get("zoom", 1.0))
    pre = (f"crop={m['crop']}," if m.get("crop") else "") + (f"setpts={slow:.3f}*PTS," if slow > 1.0 else "")
    w, h = round(SIZE[0] * z / 2) * 2, round(SIZE[1] * z / 2) * 2
    if held:                                           # eased push-in of up to 8% across the shot
        ease = f"(1-cos(PI*min(t/{d:.3f},1)))/2"
        size = (f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=bicubic,"
                f"scale=w='trunc(iw*(1+0.08*{ease})/2)*2':h='trunc(ih*(1+0.08*{ease})/2)*2'"
                f":eval=frame:flags=bicubic,")             # both sides from the input: never under the frame
    else:
        size = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=bicubic,"
    fc = (f"[0:v]{pre}fps=30{hold},{size}"
          f"crop={SIZE[0]}:{SIZE[1]}:(iw-ow)*{m['x']:.2f}:(ih-oh)*{m['y']:.2f},"
          f"{'hue=s=0,' if m.get('mono') else ''}{PUNCH + ',' if m.get('punch') else ''}{GRADE},setsar=1,format=yuv420p{',' + WHIP if k else ''}[v]")
    ff("-ss", f"{m['ss']:.2f}", "-t", f"{avail + 0.3:.2f}", "-i", str(m["path"]), "-filter_complex", fc,
       "-map", "[v]", "-t", f"{d:.3f}", *ENC, out.name)
    return out


def frames_of(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip().strip(",")
    return int(r) if r.isdigit() else 0


def blurred(im):
    from PIL import ImageEnhance, ImageFilter, ImageOps
    bg = ImageOps.fit(im, (384, 216)).filter(ImageFilter.GaussianBlur(8)).resize(SIZE)
    return ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.6)).enhance(0.45)


def photo_frames(m, k):
    """(background, foreground, fg position): wide pictures fill the frame; tall, square, very wide ones and
    documents ("card") sit whole on their own dark blurred copy (portraits with a name a little to the right)."""
    from PIL import Image, ImageFilter, ImageOps
    im = P.still(m["path"], m.get("trim"))
    w, h = im.size
    a = w / h
    z = float(m.get("zoom", 1.0))
    if not m.get("card") and not m.get("whole") and 1.3 <= a <= 2.3:
        fg = ImageOps.fit(im, (round(SIZE[0] / z * 1.0), round(SIZE[1] / z)), centering=(m["x"], m["y"]),
                          method=Image.LANCZOS).resize((round(SIZE[0] * 1.1), round(SIZE[1] * 1.1)), Image.LANCZOS)
        if w < 1400:
            fg = fg.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
        return None, fg, None
    if z > 1.0:                                        # a closer look inside a portrait / document
        cw, ch = w / z, h / z
        cx, cy = m["x"] * (w - cw), m["y"] * (h - ch)
        im = im.crop((round(cx), round(cy), round(cx + cw), round(cy + ch)))
        w, h = im.size
    box_h = SIZE[1] * (0.92 if m.get("card") else 1.0)
    k_ = min(box_h / h, SIZE[0] * 0.9 / w)
    fg = im.resize((max(2, round(w * k_)), max(2, round(h * k_))), Image.LANCZOS)
    if w < 900:
        fg = fg.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    cx = 0.62 if m.get("name") and fg.width < SIZE[0] * 0.55 else 0.5
    pos = (round(SIZE[0] * cx - fg.width / 2), round((SIZE[1] - fg.height) / 2))
    return blurred(im), fg, pos


def render_photo(m, d, k):
    """A photo with a slow eased push-in (pull-out on every other shot): the jurgen look."""
    out = W / f"s{k:04d}.mp4"
    bg, fg, pos = photo_frames(m, k)
    fp = W / f"f{k:04d}.jpg"
    fg.save(fp, quality=94)
    ease = f"(1-cos(PI*min(t/{d:.3f},1)))/2"
    push = 0.07 if m.get("mode") == "people" else 0.10
    zexpr = f"(1.0+{push}*{ease})" if k % 2 == 0 else f"({1 + push}-{push}*{ease})"
    whip = "," + WHIP if k else ""
    if bg is None:                                     # fills the frame: fg is 110% of it, zoom inside that
        fc = (f"[0:v]scale=w='trunc({SIZE[0]}*{zexpr}/2)*2':h=-2:eval=frame:flags=bicubic,"
              f"crop={SIZE[0]}:{SIZE[1]},{GRADE},setsar=1,format=yuv420p{whip}[v]")
        ff("-loop", "1", "-framerate", "30", "-i", fp.name, "-filter_complex", fc, "-map", "[v]", "-t", f"{d:.3f}",
           *ENC, out.name)
        return out
    bp = W / f"b{k:04d}.jpg"
    bg.save(bp, quality=90)
    zs = f"(1.0+0.04*{ease})"
    fc = (f"[1:v]scale=w='trunc({fg.width}*{zs}/2)*2':h=-2:eval=frame:flags=bicubic,{GRADE}[fg];"
          f"[0:v][fg]overlay=x='{pos[0]}-(w-{fg.width})/2':y='{pos[1]}-(h-{fg.height})/2':eval=frame,"
          f"setsar=1,format=yuv420p{whip}[v]")
    ff("-loop", "1", "-framerate", "30", "-i", bp.name, "-loop", "1", "-framerate", "30", "-i", fp.name,
       "-filter_complex", fc, "-map", "[v]", "-t", f"{d:.3f}", *ENC, out.name)
    return out


def render_reveal(m, d, k):
    """INTRO rule (Nov 15, from HISTORY's Nimitz / Yamamoto): a tall portrait fitted to the width, tilting eased
    from y_from to y_to (`reveal`: [0.72, 0.26] = the medals up to the face) while the name is said."""
    from PIL import Image
    out = W / f"s{k:04d}.mp4"
    im = P.still(m["path"], m.get("trim"))
    wid = round(SIZE[0] * 1.12)
    im = im.resize((wid, round(im.height * wid / im.width)), Image.LANCZOS)
    if im.height < SIZE[1] + 40:                       # not tall enough to tilt: the usual push-in
        return render_photo({**m, "reveal": None}, d, k)
    fp = W / f"f{k:04d}.jpg"
    im.save(fp, quality=94)
    y0, y1 = (min(max(0, f * im.height - SIZE[1] / 2), im.height - SIZE[1]) for f in m["reveal"])
    ease = f"(1-cos(PI*min(t/{d:.3f},1)))/2"
    fc = (f"[0:v]crop={SIZE[0]}:{SIZE[1]}:{(wid - SIZE[0]) // 2}:'{y0:.0f}+({y1 - y0:.0f})*{ease}',"
          f"{GRADE},setsar=1,format=yuv420p{',' + WHIP if k else ''}[v]")
    ff("-loop", "1", "-framerate", "30", "-i", fp.name, "-filter_complex", fc, "-map", "[v]", "-t", f"{d:.3f}",
       *ENC, out.name)
    return out


def render_paper(m, d, k):
    """NEWSPAPERS (Andrii, Nov 15): a scanned front page / clipping of those days: the whole page on its blurred
    copy, then an eased push into the headline (`focus` [x0, y0, x1, y1] of the page, 0-1) that fills the frame
    (no red frame since Nov 17: the push-in isolates the headline)."""
    from PIL import Image
    out = W / f"s{k:04d}.mp4"
    im = Image.open(m["path"]).convert("RGB")         # the page as it is: the focus box is in its own fractions
    fx0, fy0, fx1, fy1 = m["focus"]
    if m.get("trim"):                                  # [l, t, r, b] cut off each side (a page photographed on a
        l, t, r, b = m["trim"]                         # museum table): the focus box (of the whole picture) follows
        im = im.crop((round(l * im.width), round(t * im.height), round((1 - r) * im.width), round((1 - b) * im.height)))
        fx0, fx1 = [(v - l) / (1 - l - r) for v in (fx0, fx1)]
        fy0, fy1 = [(v - t) / (1 - t - b) for v in (fy0, fy1)]
    CW, CH = SIZE[0] * 2, SIZE[1] * 2                  # 2x canvas: zoompan rounds to whole pixels (no jitter)
    bg = blurred(im).resize((CW, CH), Image.LANCZOS)
    s = min(CH * 0.96 / im.height, CW * 0.96 / im.width)
    page = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    px, py = (CW - page.width) // 2, (CH - page.height) // 2
    bg.paste(page, (px, py))
    x0, y0, x1, y1 = fx0, fy0, fx1, fy1
    bx0, by0, bx1, by1 = px + x0 * page.width, py + y0 * page.height, px + x1 * page.width, py + y1 * page.height
    # Andrii, Nov 17: NO red frame round the headline (the push-in isolates it already)
    fp = W / f"f{k:04d}.jpg"
    bg.save(fp, quality=93)
    zt = min(CW / (bx1 - bx0 + 80), CH / (by1 - by0 + 80), 6.0)
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
    n = max(1, round(d * 30))
    e = f"((1-cos(PI*min(on/{n * 0.8:.0f},1)))/2)"     # arrives at 80 % of the shot, then holds on the headline
    zp = (f"zoompan=z='1+({zt - 1:.4f})*{e}':x='({CW / 2:.1f}+({cx - CW / 2:.1f})*{e})-iw/zoom/2':"
          f"y='({CH / 2:.1f}+({cy - CH / 2:.1f})*{e})-ih/zoom/2':d={n}:s={SIZE[0]}x{SIZE[1]}:fps=30")
    ff("-i", fp.name, "-filter_complex", f"[0:v]{zp},{GRADE},setsar=1,format=yuv420p{',' + WHIP if k else ''}[v]",
       "-map", "[v]", "-frames:v", str(n), *ENC, out.name)
    return out


def period_cuts(d):
    """INTRO rule: the `pre` shots' period recordings (story `period_audio`: Commons files, public domain) cut
    from..to and levelled -> p['_cut'], p['_at'] (when it starts), p['_len']. Before cutting, LOOK at a spectrogram
    of the file: newsreel recordings often open on 20+ s of noise (Truman's starts at 23.6 s)."""
    t = 0.0
    for k, p in enumerate(d.get("pre") or []):
        if p.get("audio"):
            if cut_recording(d, p, f"period{k:02d}"):
                p["_at"] = t + (0.35 if p.get("hush") else 0.15)
            else:                                      # no speech: the intro still works on its film and SFX
                p.pop("hush", None)
        t += float(p["dur"])
    for k, c in enumerate(chapters(d)):                # change 3: second voices inside the chapters (beats)
        for n, bt in enumerate(c.get("beats") or []):
            if bt.get("audio"):
                cut_recording(d, bt, f"beat{k:02d}_{n}")
            elif bt.get("quote"):
                quote_voice(bt, f"quote{k:02d}_{n}")


def cut_recording(d, p, name):
    """A period recording of `period_audio` cut from..to and levelled -> p['_cut'], p['_len'], p['_credit']."""
    a = p["audio"]
    src = (d.get("period_audio") or {}).get(a.get("src")) or {}
    try:
        raw = W / ("period_" + re.sub(r"[^A-Za-z0-9._-]+", "_", src["file"]))
        keep = pathlib.Path(__file__).resolve().parent / "period" / raw.name   # the repo's copy (public domain)
        if not raw.exists() and keep.exists():          # Kamikaze, Nov 24: Commons answered 429 on the runner and
            raw.write_bytes(keep.read_bytes())          # the video went up without Hirohito's words
        for k in range(4):
            if raw.exists():
                break
            r = requests.get(src.get("url") or "https://commons.wikimedia.org/wiki/Special:FilePath/"   # url: NARA/IA
                             + requests.utils.quote(src["file"].replace(" ", "_")), headers=S.UA, timeout=300)
            if r.status_code == 429 and k < 3:          # too many requests: wait and try again
                print(f"period audio: 429, retry in {30 * (k + 1)} s")
                __import__("time").sleep(30 * (k + 1))
                continue
            r.raise_for_status()
            raw.write_bytes(r.content)
        cut = W / f"{name}.mp3"
        x, y = float(a["from"]), float(a["to"])
        ff("-ss", f"{x:.2f}", "-t", f"{y - x:.2f}", "-i", raw.name, "-af",
           "highpass=f=120,lowpass=f=6000,loudnorm=I=-16:TP=-2:LRA=7,afade=t=in:d=0.05,"
           f"afade=t=out:st={max(0.0, y - x - 0.15):.2f}:d=0.15", "-ar", "24000", "-ac", "1",
           "-c:a", "libmp3lame", "-b:a", "128k", cut.name)
        p["_cut"], p["_len"], p["_credit"] = cut, probe_duration(cut), src.get("credit")
        import ears                                    # EARS (Nov 17): a voice, not newsreel hiss (Truman's 1st cut)
        if ears.is_voice(cut) is False:
            print(f"EARS: period audio {name} ({src['file'][:50]} {x:.1f}-{y:.1f} s): no voice heard in the cut")
        return True
    except Exception as e:
        print("period audio failed:", a, type(e).__name__, str(e)[:100])
        if not S.DRY_RUN and not env("L_AUTO"):        # VIDEO STANDARDS 2: a hand story never goes out
            raise SystemExit("period audio missing: the video is NOT made (speech rule)")   # without its speech
        return False


QUOTE_VOICE = env("L_QUOTE_VOICE", "en-US-ChristopherNeural")   # change 3: a participant's words, a second voice


def quote_voice(bt, name):
    """A quote of a participant (its text from the article) read by the second voice -> bt['_cut'], bt['_len']."""
    path = W / f"{name}.mp3"
    keep = S.VOICE
    try:
        S.VOICE = QUOTE_VOICE
        words = S.speak(S.respell(plain(bt["quote"]["text"])), path)
        voicecut.calm_pauses(path, words or [], keep=PAUSE)
        bt["_cut"], bt["_len"] = path, probe_duration(path)
    except Exception as e:
        print("quote voice failed:", type(e).__name__, str(e)[:100])
    finally:
        S.VOICE = keep


def hush_mix(d, segs):
    """INTRO rule (Andrii, Nov 15): at the `hush` shot (the PLACE stamp) the music and SFX fade to nothing in 0.5 s
    and the period voice speaks alone; the sound comes back 1 s before the narrator."""
    pre = d.get("pre") or []
    at = sum(float(p["dur"]) for p in pre[:next((n for n, p in enumerate(pre) if p.get("hush")), len(pre))])
    alone = [p for p in pre if p.get("hush") and p.get("_cut")]
    if not alone:
        return
    a = at + 0.1
    b = next(g["start"] for g in segs if g["kind"] == "voice") - 1.0
    gain = f"clip(({a:.2f}-t)/0.5\\,0\\,1)+clip((t-{b:.2f})/0.8\\,0\\,1)"
    fc = [f"[0:a]volume='{gain}':eval=frame[bg]"]
    for n, p in enumerate(alone, 1):
        ms = int(p["_at"] * 1000)
        fc.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,volume=8.5dB,alimiter=limit=0.9,"
                  f"adelay={ms}|{ms}[p{n}]")
    fc.append("".join(["[bg]"] + [f"[p{n}]" for n in range(1, len(alone) + 1)])
              + f"amix=inputs={len(alone) + 1}:duration=first:normalize=0,"
              "alimiter=limit=0.65:attack=1:release=50:level=false[a]")
    ff("-i", "mix.m4a", *[x for p in alone for x in ("-i", p["_cut"].name)], "-filter_complex", ";".join(fc),
       "-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "mix_hush.m4a")
    (W / "mix_hush.m4a").replace(W / "mix.m4a")


def still_of(sh):
    """A PIL picture of a shot (a film's frame at its start) for the cards."""
    from PIL import Image
    if sh["kind"] == "photo":
        return P.still(sh["path"], sh.get("trim"))
    if sh["kind"] == "map":
        import maps
        return maps.still(sh)
    p = W / f"frame_{abs(hash((str(sh['path']), sh['ss']))) % 10 ** 8}.jpg"
    ff("-ss", f"{sh['ss'] + 0.5:.2f}", "-i", str(sh["path"]), "-frames:v", "1",
       *(["-vf", f"crop={sh['crop']}"] if sh.get("crop") else []), "-q:v", "2", p.name)
    return Image.open(p).convert("RGB")


def render_card(sh, d, k, pic):
    """Title / chapter card / outro: the picture dark and soft, slowly pushing in; the text comes from the ASS."""
    from PIL import ImageEnhance, ImageFilter, ImageOps
    out = W / f"s{k:04d}.mp4"
    cy = sh.get("pic_y", 0.12 if pic.height > 0.9 * pic.width else 0.5)   # Dec 24: a tall photo keeps its heads
    im = ImageOps.fit(pic, (round(SIZE[0] * 1.08), round(SIZE[1] * 1.08)), centering=(0.5, cy))
    if sh["kind"] == "card":
        im = im.filter(ImageFilter.GaussianBlur(6))
    im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.5)).enhance(0.42 if sh["kind"] == "card" else 0.55)
    fp = W / f"c{k:04d}.jpg"
    im.save(fp, quality=92)
    ease = f"(1-cos(PI*min(t/{d:.3f},1)))/2"
    fc = (f"[0:v]scale=w='trunc({SIZE[0]}*(1.0+0.05*{ease})/2)*2':h=-2:eval=frame,crop={SIZE[0]}:{SIZE[1]},"
          f"setsar=1,format=yuv420p,fade=t=in:st=0:d=0.5[v]")
    ff("-loop", "1", "-framerate", "30", "-i", fp.name, "-filter_complex", fc, "-map", "[v]", "-t", f"{d:.3f}",
       *ENC, out.name)
    return out


# ---- text on screen (ASS) -------------------------------------------------------------------------------
def ass_esc(t):
    return str(t).replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", " ")


def fit(text, size, width=1700):
    """The Bebas size (libass: ascent + descent) at which `text` is at most `width` px wide, at most `size`."""
    from PIL import ImageFont
    f = ImageFont.truetype(str(FONT), 100)
    w100 = f.getlength(ass_esc(str(text))) * 100 / sum(f.getmetrics()) + 2 * len(str(text))
    return int(min(size, width * 100 / max(1.0, w100)))


def build_ass(d, shots, segs):
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\n"
            "ScaledBorderAndShadow: yes\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
            "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, "
            "MarginL, MarginR, MarginV, Encoding\n"
            "Style: Name,Bebas Neue,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,0,3,1,0,0,0,1\n"
            "Style: Role,Bebas Neue,50,&H00F0F0F0,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,4,0,1,0,3,1,0,0,0,1\n"
            "Style: StampName,Bebas Neue,150,&H001A1AA8,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,3,0,1,0,3,1,0,0,0,1\n"
            "Style: StampNote,Bebas Neue,260,&H001A1AA8,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,4,0,1,0,4,5,0,0,0,1\n"
            "Style: Label,Bebas Neue,48,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,6,0,1,0,2,7,0,0,0,1\n"
            "Style: Part,Bebas Neue,60,&H0045B8E8,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,12,0,1,0,0,5,0,0,0,1\n"
            "Style: Card,Bebas Neue,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,6,0,1,0,4,5,0,0,0,1\n"
            "Style: Note,Bebas Neue,120,&H00FFFFFF,&H00FFFFFF,&H00141414,&H96000000,0,0,0,0,100,100,6,0,1,3,4,8,0,0,0,1\n"
            "Style: Sub,Bebas Neue,64,&H00E6E6E6,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,4,0,1,0,3,5,0,0,0,1\n"
            "Style: Stamp,Bebas Neue,190,&H001A1AA8,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,5,0,0,0,1\n"
            "Style: Stamp2,Bebas Neue,560,&H001A1AA8,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,0,0,5,0,0,0,1\n"
            "Style: Source,Bebas Neue,48,&H00F0F0F0,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,5,0,1,0,2,2,0,0,0,1\n"
            "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    t = S.ass_time
    ev, chs = [], chapters(d)
    for sh in shots:
        a, b = sh["start"], sh["start"] + sh["dur"]
        # Andrii, Nov 23: names and notes in the STAMP look (the dark red Bebas of the DATE / PLACE stamps, slightly
        # see-through, growing slowly), not white text with a red underline / a yellow bar.
        if sh.get("name"):
            a1, b1 = a + 0.35, min(b - 0.1, a + 5.0)
            grow = "\\t(0,{0},\\fscx103\\fscy103)".format(round((b1 - a1) * 1000))
            ev.append(f"Dialogue: 6,{t(a1)},{t(b1)},StampName,,0,0,0,,{{\\an1\\pos(100,958)"
                      f"\\fs{fit(str(sh['name']).upper(), 150, 1300)}\\alpha&H18&\\fad(120,300){grow}}}"
                      f"{ass_esc(str(sh['name']).upper())}")
            if sh.get("role"):
                ev.append(f"Dialogue: 6,{t(a1 + 0.15)},{t(b1)},Role,,0,0,0,,{{\\an1\\pos(108,1020)\\fad(250,300)}}"
                          f"{ass_esc(str(sh['role']).upper())}")
        if sh.get("note"):                             # a key name / number of the sentence ('ONE BOMB')
            txt = ass_esc(str(sh["note"]).upper())
            a1, b1 = a + 0.2, min(b - 0.1, a + 3.2)
            grow = "\\t(0,{0},\\fscx104\\fscy104)".format(round((b1 - a1) * 1000))
            ev.append(f"Dialogue: 6,{t(a1)},{t(b1)},StampNote,,0,0,0,,{{\\pos(960,560)\\fs{fit(txt, 260, 1600)}"
                      f"\\alpha&H18&\\fad(120,250){grow}}}{txt}")
        if sh.get("label"):
            a1, b1 = a + 0.25, min(b - 0.1, a + 4.5)
            ev.append(f"Dialogue: 3,{t(a1)},{t(b1)},Label,,0,0,0,,{{\\pos(96,72)\\fad(250,300)}}{ass_esc(sh['label'])}")
    for sh in shots:                                   # INTRO rule: the DATE / PLACE in huge dark red on the film
        lines = sh.get("stamp") or []
        a, b = sh["start"], sh["start"] + sh["dur"]
        grow = "\\t(0,{0},\\fscx104\\fscy104)".format(round(sh["dur"] * 1000))
        if len(lines) == 1:                            # sized to fit 1,700 px (a long place or chapter name)
            ev.append(f"Dialogue: 6,{t(a + 0.1)},{t(b)},Stamp2,,0,0,0,,{{\\pos(960,560)\\fs{fit(lines[0], 400)}\\alpha&H18&"
                      f"\\fad(120,0){grow}}}{ass_esc(lines[0])}")
        elif lines:
            ev.append(f"Dialogue: 6,{t(a + 0.1)},{t(b)},Stamp,,0,0,0,,{{\\pos(960,250)\\fs{fit(lines[0], 190)}\\alpha&H18&"
                      f"\\fad(120,0){grow}}}{ass_esc(lines[0])}")
            ev.append(f"Dialogue: 6,{t(a + 0.1)},{t(b)},Stamp2,,0,0,0,,{{\\pos(960,560)\\fs{fit(lines[1], 560)}\\alpha&H18&"
                      f"\\fad(120,0){grow}}}{ass_esc(lines[1])}")
    runs = []                                          # the period recording's source: one caption over its shots
    for sh in shots:
        if sh.get("source") and runs and runs[-1][2] == sh["source"] and abs(runs[-1][1] - sh["start"]) < 0.05:
            runs[-1][1] = sh["start"] + sh["dur"]
        elif sh.get("source"):
            runs.append([sh["start"], sh["start"] + sh["dur"], sh["source"]])
    for a, b, s in runs:
        ev.append(f"Dialogue: 6,{t(a + 0.4)},{t(b - 0.1)},Source,,0,0,0,,{{\\pos(960,1015)\\alpha&H10&\\fad(400,300)}}"
                  f"{ass_esc(s)}")
    for g in segs:
        a, b = g["start"], g["start"] + g["dur"]
        if g["kind"] == "title" and re.search(r"ENTIRE History of (.+?) in \d+ Minutes", d["title"]):
            nm = re.search(r"ENTIRE History of (.+?) in \d+ Minutes", d["title"]).group(1)
            ev.append(f"Dialogue: 4,{t(a + 0.3)},{t(b - 0.2)},Sub,,0,0,0,,{{\\pos(960,400)\\fad(500,400)}}"
                      "THE ENTIRE HISTORY OF")
            ev.append(f"Dialogue: 4,{t(a + 0.6)},{t(b - 0.2)},Card,,0,0,0,,{{\\pos(960,530)\\fad(500,400)}}"
                      f"{ass_esc(nm.upper())}")
        elif g["kind"] == "title" and re.search(r"The (.+?) Explained in \d+ Minutes", d["title"]):
            nm = re.search(r"The (.+?) Explained in \d+ Minutes", d["title"]).group(1)
            ev.append(f"Dialogue: 4,{t(a + 0.3)},{t(b - 0.2)},Card,,0,0,0,,{{\\pos(960,500)\\fad(500,400)}}"
                      f"{ass_esc(('THE ' + nm).upper())}")
            ev.append(f"Dialogue: 4,{t(a + 0.6)},{t(b - 0.2)},Sub,,0,0,0,,{{\\pos(960,640)\\fad(500,400)}}EXPLAINED")
        elif g["kind"] == "title":
            name, _, rest = plain(d["title"]).partition(":")
            ev.append(f"Dialogue: 4,{t(a + 0.3)},{t(b - 0.2)},Card,,0,0,0,,{{\\pos(960,500)\\fad(500,400)}}"
                      f"{ass_esc(name.upper())}")
            if rest.strip():
                ev.append(f"Dialogue: 4,{t(a + 0.8)},{t(b - 0.2)},Sub,,0,0,0,,{{\\pos(960,630)\\fad(500,400)}}"
                          f"{ass_esc(rest.strip().upper())}")
        elif g["kind"] == "card" and not chapter_stamps(d):
            k = g["chapter"]
            ev.append(f"Dialogue: 4,{t(a + 0.25)},{t(b - 0.15)},Part,,0,0,0,,{{\\pos(960,440)\\fad(400,300)}}"
                      f"PART {ROMAN[k - 1] if k <= len(ROMAN) else k}")
            ev.append(f"Dialogue: 4,{t(a + 0.45)},{t(b - 0.15)},Card,,0,0,0,,{{\\pos(960,560)\\fad(400,300)}}"
                      f"{ass_esc(chs[k]['title'].upper())}")
    path = W / "long.ass"
    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")
    return path


# ---- sound ----------------------------------------------------------------------------------------------
def music_plan(d, segs):
    """A dark drone per chapter (music/jurgen), from the chapter card to the chapter's end."""
    tracks = sorted(pathlib.Path("music/jurgen").glob("*.mp3"))
    rnd = random.Random(d["title"])
    rnd.shuffle(tracks)
    out, by = [], {}
    for g in segs:
        by.setdefault(g["chapter"], []).append(g)
    for k, gs in sorted(by.items()):
        a, b = gs[0]["start"], gs[-1]["start"] + gs[-1]["dur"]
        mode = next((g["mode"] for g in gs if g["kind"] == "voice"), "people")
        if any(g["kind"] == "outro" for g in gs):
            mode = "people"
        out.append({"path": tracks[k % len(tracks)], "start": a, "end": b, "mode": mode})
    return out


def _kit():
    p = pathlib.Path("sfx/kit/kit.json")
    try:                                               # ww2-bot's own sfx/kit/kit.json (flat {id: ...}) may land
        js = json.loads(p.read_text(encoding="utf-8"))   # here too (Nov 18: it overwrote ours and the run died)
        js = js.get("sounds", js)
        return {k: v for k, v in js.items() if isinstance(v, dict) and "sync" in v and "lufs" in v
                and (p.parent / f"{k}.wav").exists()}
    except (OSError, ValueError, AttributeError):
        return {}


KIT = _kit()                                           # SFX Kit by Wyzowl (CC0): 24 sounds + their sync points
ACCENTS = env("L_ACCENTS", "1") == "1"
CLOCK = re.compile(r"\d{1,2}:\d{2}")


def accents(d, segs, shots):
    """SFX KIT (Andrii, Nov 17: 'впроваджуй всі три'): designed accents placed on the edit's own moments by each
    sound's sync point -> [(kit id, moment s, level)] (level on the kit's loudest-150-ms LUFS scale; the bed is ducked
    under the voice as all SFX). DATE / PLACE / chapter stamps = a riser into a drum hit; a clock stamp ('6:30 A.M.')
    = ticking; the title card = a riser into a boom; a newspaper = paper sliding + a shutter when the push-in
    lands on the headline (80 % of the shot); a portrait reveal = a slow whoosh; a map with routes = a pen drawing."""
    if not (ACCENTS and KIT):
        return []
    out = []
    add = lambda kid, at, lv: out.append((kid, at, lv)) if kid in KIT and at >= 0 else None
    for g in segs:
        if g["kind"] == "title":
            add("riser-2s-soft", g["start"], -27)
            add("boom-hit-strong", g["start"], -22)
    last = -9.0
    for sh in shots:
        a, dur = sh["start"], sh["dur"]
        words = " ".join(sh.get("stamp") or [])
        if words and CLOCK.search(words):
            add("time-clock-fast" if sh.get("mode") == "action" else "time-clock", a, -30)
        elif words:
            if a - last > 2.0:                         # a run of stamps: one riser into the first
                add("riser-1s-soft", a, -29)
            add("cinematic-drum-big", a, -20)
            last = a + dur
        if sh.get("focus"):
            add("foley-paper-slide", a + 0.05, -30)
            add("mechanical-shutter-heavy", a + dur * 0.8, -28)
        elif sh.get("reveal"):
            add("whoosh-slow-soft", a + 0.6, -31)
        elif sh["kind"] == "map" and (sh.get("spec") or {}).get("routes"):
            add("writing-pen-draw", a + 0.4, -33)
    return out


def mix_audio(d, segs, shots, total):
    fmt = "aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo"
    args, fc, vo, mu, fx = [], [], [], [], []

    def inp(path, loop=False):
        args.extend((["-stream_loop", "-1"] if loop else []) + ["-i", str(pathlib.Path(path).resolve())])
        return sum(1 for x in args if x == "-i") - 1

    for g in segs:
        if g["kind"] in ("voice", "period"):           # period = a recording of the time heard over the film
            n = inp(g["voice"])
            ms = int(g["start"] * 1000)
            cut = (f"atrim={g['off']:.3f}:{g['aend']:.3f},asetpts=PTS-STARTPTS,"   # a chapter split by a beat
                   if g.get("off") or (g.get("aend") and g["kind"] == "voice" and g.get("first", 0) + len(g["sent"])
                                       < len(chapters(d)[g["chapter"]]["sentences"])) else "")
            fc.append(f"[{n}:a]{fmt},{cut}adelay={ms}|{ms}[v{n}]")
            vo.append(f"[v{n}]")
    fc.append(f"{''.join(vo)}amix=inputs={len(vo)}:duration=longest:normalize=0,apad,atrim=0:{total:.3f},"
              "highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=10:release=200,asplit=2[vo][key]")
    for m in music_plan(d, segs):
        n = inp(m["path"], loop=True)
        dur = m["end"] - m["start"] + 1.5
        g = MUSIC_LUFS[m["mode"]] - P.lufs(m["path"])
        ms = int(m["start"] * 1000)
        fc.append(f"[{n}:a]{fmt},atrim=0:{dur:.3f},asetpts=N/SR/TB,volume={g:.1f}dB,afade=t=in:d=2.5,"
                  f"afade=t=out:st={dur - 2.5:.2f}:d=2.5,adelay={ms}|{ms}[m{n}]")
        mu.append(f"[m{n}]")
    bed = pathlib.Path("sfx") / "low_rumble.mp3"
    for g in segs:
        if g["kind"] in ("voice", "beat") and g["mode"] == "action" and bed.exists():
            n = inp(bed, loop=True)
            ms = int(g["start"] * 1000)
            fc.append(f"[{n}:a]{fmt},atrim=0:{g['dur']:.3f},asetpts=N/SR/TB,volume={BED_LUFS - P.lufs(bed):.1f}dB,"
                      f"afade=t=in:d=1.5,afade=t=out:st={max(0.0, g['dur'] - 1.5):.2f}:d=1.5,adelay={ms}|{ms}[e{n}]")
            fx.append(f"[e{n}]")
    for sh in shots:
        f = pathlib.Path("sfx") / f"{sh.get('sfx')}.mp3" if sh.get("sfx") else None
        if not f or not f.exists():
            continue
        n = inp(f)
        dd = min(sh["dur"] + 0.4, 9.0)
        g = FX_LUFS.get(sh.get("mode"), -29.0) - P.lufs(f) + P.SFX_DB
        ms = int(sh["start"] * 1000)
        fc.append(f"[{n}:a]{fmt},atrim=0:{dd:.3f},asetpts=N/SR/TB,volume={g:.1f}dB,afade=t=in:d=0.08,"
                  f"afade=t=out:st={max(0.0, dd - 0.4):.2f}:d=0.4,adelay={ms}|{ms}[x{n}]")
        fx.append(f"[x{n}]")
    for kid, at, lv in accents(d, segs, shots):        # sfx-kit accents on the edit's own moments (Nov 17)
        k_ = KIT[kid]
        st = at - k_["sync"]                           # the kit's rule: start = the moment - its sync point
        n = inp(pathlib.Path("sfx/kit") / f"{kid}.wav")
        skip = max(0.0, -st)
        ms = int(max(0.0, st) * 1000)
        fc.append(f"[{n}:a]{fmt},atrim={skip:.3f},asetpts=N/SR/TB,volume={lv - k_['lufs']:.1f}dB,adelay={ms}|{ms}[k{n}]")
        fx.append(f"[k{n}]")
    back = mu + fx
    fc.append(f"{''.join(back)}amix=inputs={len(back)}:duration=longest:normalize=0,apad,atrim=0:{total:.3f}[bk]")
    fc.append("[bk][key]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=1500[bkd]")
    fc.append(f"[vo][bkd]amix=inputs=2:duration=longest:normalize=0,afade=t=out:st={total - 3:.2f}:d=3,"
              f"loudnorm=I={S.LOUDNESS}:TP=-1.5:LRA=11,aresample=44100,"
              "alimiter=limit=0.65:attack=1:release=50:level=false[a]")    # Nov 19: ears heard +0.7..+1.4 dBTP; Dec 16: 0.8 still gave +0.3 dBTP after AAC (Bulge drum hits) -> 0.65
    script = W / "mix.txt"
    script.write_text(";\n".join(fc), encoding="utf-8")
    ver = re.search(r"version n?(\d+)", subprocess.run(["ffmpeg", "-version"], capture_output=True,
                                                         text=True).stdout)
    opt = ["-/filter_complex", script.name] if ver and int(ver.group(1)) >= 7 else \
        ["-filter_complex_script", script.name]       # ffmpeg 7+ dropped -filter_complex_script (runner: 6.1)
    ff(*args, *opt, "-map", "[a]", "-t", f"{total:.3f}", "-c:a", "aac",
       "-b:a", "192k", "-ar", "44100", "-ac", "2", "mix.m4a")


# ---- thumbnail, captions, description -------------------------------------------------------------------
# Thumbnails (research Oct 28, top-12 long videos of 10 WW2 channels: Mark Felton 2.4M subs, Yarnhub 3.4M, Dark Docs
# 1.2M, The Operations Room, Simple History, History Hustle, Baz Battles...): the hits are COLOUR (colorized
# archive photos), ONE clear subject big (a face close up, or the machine in action), almost NO text (Felton,
# Dark Docs, Yarnhub: none; History Hustle: a 2-4 word tag in a box); Felton's split = person | person or object;
# Dark Docs = a red circle + arrow on the detail. Grey pictures under a big title are the weak ones (Baz Battles'
# grey 'INDIANAPOLIS' 90k vs its 2-10M). Story `thumbs` = up to 3 variants (YouTube Studio 'Test & compare' takes
# 3): cover.png (uploaded by the bot) and cover_2.png / cover_3.png for the test.
TW, TH = 1280, 720
RED = (230, 20, 30)


def thumb_panel(path, box, p):
    """One picture for a thumbnail panel: trimmed, colorized if black-and-white ("color", default on), upscaled,
    cropped to the box around x/y (zoom > 1 = closer), graded vivid."""
    from PIL import Image, ImageEnhance, ImageFilter, ImageOps
    src = pathlib.Path(path)
    if p.get("trim"):
        t = W / f"tt_{src.stem[:40]}_{abs(hash(tuple(p['trim']))) % 10 ** 6}.jpg"
        P.still(src, p["trim"]).save(t, quality=95)
        src = t
    if p.get("color", True) == "tone":                 # a hand-tinted-print grade instead of DDColor (small or
        src = S.warm_tone(src)                         # hard portraits: DDColor washes them out or gives up)
    elif p.get("color", True) and S.toned(src):
        done = S.colorize(src, portrait=bool(p.get("portrait")))
        src = S.warm_tone(src) if done == src else done
    src = S.upscale(src, most=int(p.get("most", 900)))
    im = P.still(src)
    z = float(p.get("zoom", 1.0))
    if z > 1.0:
        w, h = im.size
        cw, ch = w / z, h / z
        cx = min(max(0, p.get("x", 0.5) * w - cw / 2), w - cw)
        cy = min(max(0, p.get("y", 0.5) * h - ch / 2), h - ch)
        im = im.crop((round(cx), round(cy), round(cx + cw), round(cy + ch)))
    im = ImageOps.fit(im, box, centering=(float(p.get("x", 0.5)), float(p.get("y", 0.5))), method=Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(float(p.get("contrast", 1.15)))
    im = ImageEnhance.Color(im).enhance(float(p.get("saturation", 1.3)))
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))


def vignette(im, strength=0.45):
    from PIL import Image, ImageDraw, ImageFilter
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse((-TW * 0.15, -TH * 0.25, TW * 1.15, TH * 1.25), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(120))
    dark = Image.new("RGB", im.size, "black")
    return Image.composite(im, Image.blend(im, dark, strength), m)


def draw_arrow(dr, x1, y1, x2, y2, w=34):
    """A fat red arrow from (x1, y1) pointing at (x2, y2), with a black edge (Dark Docs)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    L = math.hypot(x2 - x1, y2 - y1)
    head = min(110, L * 0.45)
    pts = [(0, -w / 2), (L - head, -w / 2), (L - head, -w * 1.5), (L, 0), (L - head, w * 1.5), (L - head, w / 2),
           (0, w / 2)]
    ca, sa = math.cos(ang), math.sin(ang)
    poly = [(x1 + px * ca - py * sa, y1 + px * sa + py * ca) for px, py in pts]
    dr.polygon(poly, fill=RED, outline="black", width=4)


def thumb_files(v):
    """Every picture a thumbnail spec uses (panels, case items, glow background/subject/shadow)."""
    parts = (v.get("panels") or []) + (v.get("items") or []) + [v[k] for k in ("bg", "subject", "shadow", "person") if v.get(k)]
    return [p["file"] for p in parts + [v] if p.get("file")] + ([v["file2"]] if v.get("file2") else [])


def thumb_variant(v, got, k):
    from PIL import Image, ImageDraw, ImageFont
    import thumbs
    out = W / ("cover.png" if k == 0 else f"cover_{k + 1}.png")
    if v.get("style") == "layout":                     # Dec 4 (Andrii: copy the top thumbnails' layouts)
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "tools"))
        import thumb_layouts
        o = {k: v[k] for k in v if k not in ("style", "file", "file2", "text", "note", "key_words")}
        o.update(layout=v["layout"], pic=str(got[v["file"]][0]), out=str(out))
        if v.get("file2"):
            o["pic2"] = str(got[v["file2"]][0])
        return thumb_layouts.render(o)
    if v.get("style") in thumbs.STYLES:                # the clickbait styles (thumbs.py)
        return thumbs.render(v, got, out)
    panels = v.get("panels") or [{"file": v["file"], **{a: v[a] for a in ("x", "y", "zoom", "trim") if a in v}}]
    widths = v.get("widths") or [1 / len(panels)] * len(panels)
    im, x = Image.new("RGB", (TW, TH)), 0
    for p, wf in zip(panels, widths):
        w = round(TW * wf) if p is not panels[-1] else TW - x
        im.paste(thumb_panel(got[p["file"]][0], (w, TH), p), (x, 0))
        x += w
    im = vignette(im, float(v.get("vignette", 0.4)))
    dr = ImageDraw.Draw(im)
    x = 0
    for wf in widths[:-1]:                             # Felton's split: a thin dark seam
        x += round(TW * wf)
        dr.rectangle((x - 3, 0, x + 3, TH), fill=(10, 10, 10))
    if v.get("circle"):                                # [cx, cy, rx, ry] in 0-1 of the frame
        cx, cy, rx, ry = v["circle"]
        box = (TW * (cx - rx), TH * (cy - ry), TW * (cx + rx), TH * (cy + ry))
        dr.ellipse(box, outline="black", width=16)
        dr.ellipse(box, outline=RED, width=10)
    if v.get("arrow"):                                 # [x1, y1, x2, y2] in 0-1
        a = v["arrow"]
        draw_arrow(dr, TW * a[0], TH * a[1], TW * a[2], TH * a[3])
    if v.get("tag"):                                   # History Hustle: 2-4 words on a red box
        size = int(v.get("tag_size", 96))
        font = ImageFont.truetype(str(FONT), size)
        text = str(v["tag"]).upper()
        tw = font.getlength(text)
        tx, ty = (TW * v.get("tag_x", 0.04), TH * v.get("tag_y", 0.08))
        if v.get("tag_right"):
            tx = TW - tw - 60 - TW * v.get("tag_x", 0.04)
        dr.rectangle((tx - 22, ty - 10, tx + tw + 22, ty + size + 4), fill=RED)
        dr.text((tx, ty - size * 0.06), text, font=font, fill="white")
    fx = 40
    for c in v.get("flags") or []:
        f = P.flag(c, 120, 80)
        fy = TH - 120 if v.get("flags_bottom", True) else 40
        im.paste(f, (fx, fy))
        dr.rectangle((fx, fy, fx + 119, fy + 79), outline="black", width=3)
        fx += 140
    im.save(out)
    return out


def entire_cover(d):
    """The Entire War format's thumbnail (Andrii, Nov 10, 'A1'): the house photo in black and white with the title
    in 3 lines: 'HISTORY OF THE' / '<NAME>' (white on red, biggest) / 'IN {N} MINUTES'; the name comes from the title
    'The ENTIRE History of <the NAME> in {N} Minutes'. The story's `cover` gives the picture (file, x, y, zoom) and
    may override any of it. RULE: the object (the machine, the place) must not be under the words: pick the crop."""
    m = re.search(r"(?:ENTIRE History of (?:the )?(.+?)|The (.+?) Explained) in (?:\{N\}|\d+) Minutes",
                  d.get("key") or d["title"])               # 'The Korean War Explained in {N} Minutes' (a whole war)
    c = d.get("cover")
    if d.get("format") != "entire" or not m or not isinstance(c, dict):
        return
    name = (m.group(1) or m.group(2)).upper()
    c.setdefault("text", ["HISTORY OF THE", name, "IN {N} MINUTES"])
    c.setdefault("key", name.split())
    c.setdefault("sizes", [96, 150, 96])
    c.setdefault("mono", True)


def fill_minutes(d, n):
    """'{N}' in the title's short form on the thumbnail ('HISTORY OF B-29' + 'IN {N} MINUTES') -> the real minutes."""
    entire_cover(d)                                    # the words first (they come from the title)
    for c in [d.get("cover") or {}] + list((d.get("cover") or {}).get("variants") or []):
        if c.get("text"):
            c["text"] = [str(x).replace("{N}", str(n)) for x in c["text"]]


NUM_WORD = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
            "seventeen eighteen nineteen twenty").split()


def say_minutes(d, n):
    """Andrii, Nov 14: the intro ends 'From <first fact> to <last fact>, in {N} minutes.' -> the minutes in words.
    The story keeps '{N}' in `said_n` so the line can be said again with the real length."""
    for c in chapters(d):
        if any("{N}" in s for s in c["sentences"]) or c.get("said_n"):
            c.setdefault("said_n", list(c["sentences"]))
            c["sentences"] = [s.replace("{N}", NUM_WORD[n] if n < len(NUM_WORD) else str(n)) for s in c["said_n"]]


def minutes_guess(d):
    """The length before a render (the `thumbs` command): ~148 words a minute (B-29: 1,895 words = 13.4 min) + the cards and the outro."""
    words = len(" ".join(all_sentences(d)).split())
    return int((words / 148 * 60 + TITLE_S + CARD_S * (len(chapters(d)) - 1) + OUTRO_S) // 60)


def thumb_specs(d, more=False):
    """The 3 thumbnails of the video (Test & compare takes 3): the house photo (story `cover`) + up to 2 variants of
    it (`cover.variants`: other words); old stories: the case file (`case`); more=True adds `thumbs_more`."""
    import thumbs
    entire_cover(d)
    if d.get("thumb_entire"):                          # The Entire War format (Andrii, Nov 10)
        te = d["thumb_entire"]
        main = [{"style": "entire", **{k: v for k, v in te.items() if k != "variants"}}] + \
            [{"style": "entire", **{k: v for k, v in te.items() if k != "variants"}, **v} for v in te.get("variants") or []]
    elif (d.get("cover") or {}).get("layout"):         # Dec 4: the niche's top layouts (tools/thumb_layouts.py)
        c = {k: v for k, v in d["cover"].items() if k != "variants"}
        main = [{"style": "layout", **c}] + [{"style": "layout", **c, **v} for v in d["cover"].get("variants") or []]
    elif d.get("cover"):
        c = d["cover"]
        main = [thumbs.house_photo(c)] + [thumbs.house_photo(c, v) for v in c.get("variants") or []]
    elif d.get("case"):
        c = {k: v for k, v in d["case"].items() if k != "variants"}
        main = [thumbs.house_case(c)] + [thumbs.house_case(c, v) for v in d["case"].get("variants") or []]
    else:
        main = d.get("thumbs") or [d["thumb"]]
    return main[:3] + ((d.get("thumbs_more") or []) if more else [])


def thumbnail(d, got, more=False):
    """cover.png (+ cover_2.png, cover_3.png for YouTube's Test & compare) from the story's `thumbs`."""
    paths = []
    for k, v in enumerate(thumb_specs(d, more)):
        try:
            paths.append(thumb_variant(v, got, k))
        except Exception as e:
            print(f"thumbnail {k + 1} failed:", type(e).__name__, str(e)[:120])
            if k == 0 and not env("L_AUTO"):           # Dec 24: a hand story never goes out with a wrong cover
                raise SystemExit("the main thumbnail failed: the video is NOT made")
    return paths[0] if paths else None


def write_srt(d, segs, total):
    def ts(sec):
        ms = int(round(max(0.0, sec) * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    cues, chs = [], chapters(d)
    for g in segs:
        if g["kind"] != "voice":
            continue
        ss = [plain(s) for s in chs[g["chapter"]]["sentences"]][g.get("first", 0):g.get("first", 0) + len(g["sent"])]
        ends = g["sent"][1:] + [g["start"] + g["dur"] - GAP_S]
        for s, a, b in zip(ss, g["sent"], ends):
            words = s.split()                          # long sentences: two cues, split by the word share
            if len(words) > 16:
                h = len(words) // 2
                mid = a + (b - a) * h / len(words)
                cues += [(a, mid, " ".join(words[:h])), (mid, b, " ".join(words[h:]))]
            else:
                cues.append((a, b, s))
    out = [f"{i}\n{ts(a)} --> {ts(max(b, a + 0.5))}\n{t}\n" for i, (a, b, t) in enumerate(cues, 1)]
    (W / "captions.srt").write_text("\n".join(out), encoding="utf-8")


def chapter_marks(d, segs):
    """YouTube chapters: 0:00 first, every chapter card after it (at least 10 s apart)."""
    def mmss(t):
        t = int(t)
        return f"{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"
    chs = chapters(d)
    marks = [(0.0, "Intro")]
    for g in segs:
        if g["kind"] == "card" and g["start"] - marks[-1][0] >= 10:
            marks.append((g["start"], chs[g["chapter"]]["title"]))
    return [f"{mmss(a)} {name}" for a, name in marks]


def metadata(d, topic, credits, marks, translations):
    sources = ", ".join(f"https://en.wikipedia.org/wiki/{a.replace(' ', '_')}" for a in dict.fromkeys(topic["articles"]))
    desc = (f"{plain(d['summary'])}\n\n{plain(d.get('question', ''))} Tell me in the comments.\n\n"
            "Chapters:\n" + "\n".join(marks) + "\n\n"
            f"Sources: {sources}\n\nArchive film and photos (public domain / free licences):\n"
            + "\n".join(f"- {c}" for c in credits) +
            "\nMusic and sound effects: Mixkit (free licence). Narration: synthetic voice.\n\n"
            "#ww2 #history #documentary")
    mins = re.search(r"\b(\d+) Minutes", plain(d["title"]))
    loc = {l: {"title": v["title"].replace("{N}", mins.group(1) if mins else "")[:100],
               "description": (v.get("summary") or "")[:4900]}
           for l, v in (translations or {}).items() if v.get("title")}
    body = {"snippet": {"title": plain(d["title"])[:100], "description": S.cut_bytes(desc),
                        "tags": S.tag_list(d, topic) if d.get("tags") else [], "categoryId": "27",
                        "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": env("L_PRIVACY", "public"), "selfDeclaredMadeForKids": False,
                       "containsSyntheticMedia": False}}
    if loc:
        body["localizations"] = loc
    return body


# ---- the video ------------------------------------------------------------------------------------------
def make_video(d):
    from concurrent.futures import ThreadPoolExecutor
    said = minutes_guess(d)
    say_minutes(d, said)                               # '{N}' in the intro's last line: the guess first
    with stage("voice + pictures"), ThreadPoolExecutor(max_workers=1) as ex:
        voices = ex.submit(narrate, d)
        films, got = fetch_media(d)
        voices = voices.result()
    period_cuts(d)                                     # INTRO rule: the period speech of the pre film
    segs, total = timeline(d, voices)
    if any(c.get("said_n") for c in chapters(d)) and int(total // 60) != said:
        said = int(total // 60)                        # the guess was off: the line is said again with the real one
        say_minutes(d, said)
        print("minutes said again:", said)
        voices = narrate(d)
        segs, total = timeline(d, voices)
    if "{N}" in d["title"]:                            # The Entire War: '... in {N} Minutes' = the real length
        n = said if any(c.get("said_n") for c in chapters(d)) else int(total // 60)   # = what the narrator says
        d.setdefault("key", d["title"])
        d["title"] = d["title"].replace("{N}", str(n))
        fill_minutes(d, n)
        print("title:", d["title"])
    shots = plan(d, segs, films, got)
    shots = [s for s in shots if s["dur"] >= 0.04]     # Nov 27 (Liberty): a 0.0 s photo became an empty s0131.mp4
                                                       # and the concat stopped there: the picture ended at 8:32
    t_ = 0.0                                           # Nov 15: the shots must cover the timeline without a hole,
    for sh in shots:                                   # else the picture runs ahead of the sound from there on
        if abs(sh["start"] - t_) > 0.05:
            raise SystemExit(f"timeline hole at {t_:.1f}-{sh['start']:.1f} s (a shot without its picture)")
        t_ = sh["start"] + sh["dur"]
    portraits(d, shots)                                # change 4: a person enters through a coloured portrait tilt
    holds = photo_holds(shots)
    if holds:                                          # Andrii, Nov 15: such a video is not made at all
        raise SystemExit(f"a photo longer than {PHOTO_MAX:.0f} s (start s, seconds, file): {holds[:8]} -> "
                         "more pictures for these sentences")
    poor = variety(shots, segs) if env("L_INTRO_ONLY") != "1" else []
    if poor:                                           # Andrii, Nov 15 (rule 3): not made either
        raise SystemExit(f"too little variety: {poor[:6]} -> more pictures")
    chs = chapters(d)
    for sh in shots:                                   # cards: the chapter's first picture; title/outro: the thumb
        if sh["kind"] in ("title", "outro"):
            sh["pic"] = P.still(got[d["thumb"]["file"]][0])
            if "y" in d["thumb"]:
                sh["pic_y"] = float(d["thumb"]["y"])
        elif sh["kind"] == "card":
            first = next((x for x in shots if x["kind"] in ("film", "photo") and x["chapter"] == sh["chapter"]), None)
            sh["pic"] = still_of(first) if first else P.still(got[d["thumb"]["file"]][0])
    kinds = {k: sum(s["kind"] == k for s in shots) for k in ("film", "photo", "card")}
    print(f"length: {total / 60:.1f} min | shots: {len(shots)} {kinds} | average shot "
          f"{total / max(1, len(shots)):.1f} s")
    d["shot_list"] = [{"t": round(s["start"], 1), "dur": round(s["dur"], 1), "kind": s["kind"],
                       "picture": (f"{pathlib.Path(str(s['path'])).name} {s['ss']:.1f}-{s['to']:.1f}"
                                   if s["kind"] == "film" else pathlib.Path(str(s.get("path", ""))).name)}
                      for s in shots]
    cover = thumbnail(d, got) if env("L_INTRO_ONLY") != "1" else None
    write_srt(d, segs, total)

    def render(a):
        k, sh = a
        # Dec 24: every shot ends ON the 30 fps grid (its -t rounded up a frame: 200 shots = the picture 1.2 s late)
        end = shots[k + 1]["start"] if k + 1 < len(shots) else total + 0.1
        dur = (max(1, round(end * 30) - round(sh["start"] * 30)) - 0.3) / 30
        if sh["kind"] == "film":
            return render_film(sh, dur, k)
        if sh["kind"] == "photo" and sh.get("focus"):
            return render_paper(sh, dur, k)
        if sh["kind"] == "photo" and sh.get("reveal"):
            return render_reveal(sh, dur, k)
        if sh["kind"] == "photo":
            return render_photo(sh, dur, k)
        if sh["kind"] == "map":
            import maps
            return maps.render(sh, dur, k, ENC)
        return render_card(sh, dur, k, sh["pic"])
    with ThreadPoolExecutor(max_workers=1) as ex:
        audio = ex.submit(mix_audio, d, segs, shots, total)
        with stage("shots"):
            parts = pmap(render, list(enumerate(shots)), workers=int(env("L_WORKERS", "4")))
        audio.result()
    hush_mix(d, segs)                                  # INTRO rule: silence + the period voice alone
    late = sum(frames_of(W / p.name) for p in parts[:-1]) / 30 - shots[-1]["start"]
    print(f"picture against the plan at the last shot: {late:+.2f} s" + (" <- DRIFT" if abs(late) > 0.15 else ""))
    (W / "shots.txt").write_text("".join(f"file '{p.name}'\n" for p in parts), encoding="utf-8")
    ass = build_ass(d, shots, segs)
    fonts = pathlib.Path("..") / FONTS                 # ff runs inside work/: relative paths, no Windows drive colon
    with stage("final render"):
        ff("-f", "concat", "-safe", "0", "-i", "shots.txt", "-i", "mix.m4a", "-filter_complex",
           f"[0:v]ass={ass.name}:fontsdir={fonts.as_posix()},format=yuv420p[v]", "-map", "[v]", "-map", "1:a",
           "-t", f"{total:.3f}", "-r", "30", "-c:v", "libx264", "-preset", env("L_FINAL_PRESET", "veryfast"),
           "-crf", "20", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-c:a", "copy",
           "-movflags", "+faststart", "final.mp4")
    vlen = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration",
                           "-of", "csv=p=0", str(W / "final.mp4")], capture_output=True, text=True).stdout.strip()
    if not vlen or float(vlen) < total - 1.0:          # Nov 27: never upload a picture shorter than its sound
        raise SystemExit(f"final.mp4: the picture is {vlen or '?'} s, the sound {total:.1f} s (a broken shot)")
    if not env("L_INTRO_ONLY"):                        # EARS (Nov 17): holes in the sound + earshot's listening
        import ears
        with stage("ears"):
            d["_ears"] = ears.listen(W / "final.mp4", segs)
    credits = list(dict.fromkeys([s["credit"] for s in shots if s.get("credit")]
                                 + [p["_credit"] for p in d.get("pre") or [] if p.get("_credit")]
                                 + [b["_credit"] for c in chapters(d) for b in c.get("beats") or [] if b.get("_credit")]))
    d["seconds"] = round(total, 1)
    return credits, chapter_marks(d, segs), cover


def load_topic(d):
    got = S.wiki_text(d["topic"], limit=90000)        # the whole article: Entire War topics are long
    if not got[0]:
        raise SystemExit(f"article not found: {d['topic']}")
    topic = S.topic_of([got])
    for extra in d.get("sources") or []:
        title, text = S.wiki_text(extra, limit=90000)
        if title:
            topic["text"] += "\n" + text
            topic["articles"].append(title)
    return topic


def main():
    stats = S.load_stats()
    S.set_category("events")
    if not S.DRY_RUN:
        pending_comments(stats)
    if env("L_PUBLISH") == "1":                        # the reviewed dry run (its artifact unpacked into work/)
        meta = json.loads((W / "metadata.json").read_text(encoding="utf-8"))
        d = json.loads(pathlib.Path(meta["story"]).read_text(encoding="utf-8"))
        if not (W / "final.mp4").exists():
            raise SystemExit("publish: work/final.mp4 is missing")
        if S.is_used(d.get("key") or d["title"]):
            raise SystemExit(f"publish: {d['title']} is already on the channel")
        d["seconds"] = round(probe_duration(W / "final.mp4"), 1)
        if "{N}" in d["title"]:                        # the Entire format: the title with the real minutes
            d["key"], d["title"] = d["title"], meta["upload"]["snippet"]["title"]
        print("publishing the reviewed video:", meta["upload"]["snippet"]["title"])
        return publish(stats, meta["upload"], {**d, "headline": all_sentences(d)[0]}, d)
    if env("L_CLIPS_FOR"):                             # Shorts for a long video already on YouTube
        if PROMOS:                                     # Nov 15: the 2 promo teasers of an uploaded long video
            return promos_only(stats, env("L_CLIPS_FOR"), env("L_STORY"))
        if not SHORTS:
            raise SystemExit("Shorts are stopped (Andrii, Nov 14): set L_SHORTS=1 to make them again")
        return clips_only(stats, env("L_CLIPS_FOR"), env("L_STORY"))
    if env("GITHUB_EVENT_NAME") == "schedule":         # Nov 11: the cron starts up to 8 h late; when the release was
        from datetime import date, timedelta           # sent by hand meanwhile, the late run must not release the next
        since = (date.today() - timedelta(days=1)).isoformat()
        today_ny = ny_day()
        if any(v.get("format") == "long" and v.get("date", "") >= since and not v.get("release")
               for v in stats.get("videos", [])):
            print("a long video was uploaded in the last day: this scheduled run has nothing to do")
            return
        if any(v.get("format") == "long" and v.get("release") and ny_day(v["release"]) == today_ny
               for v in stats.get("videos", [])):          # Nov 19: queued on YouTube ahead for today's slot
            print("today's long video is already waiting on YouTube: this scheduled run has nothing to do")
            return
    story = env("L_STORY") or ready_story()
    if not story and env("L_AUTO", "1") == "1":       # Andrii, Nov 9: the queue is empty -> the bot writes one
        import autostory
        story = autostory.make()
    if not story:
        raise SystemExit("no ready long story")
    print("long story:", story)
    alone()
    d = json.loads(pathlib.Path(story).read_text(encoding="utf-8"))
    topic = load_topic(d)
    hard, soft = check(d, topic["text"], facts_hard=False)
    print("check: hard", hard, "| soft", soft)
    if hard:
        raise SystemExit(f"story check failed: {hard}")
    data = {**d, "headline": all_sentences(d)[0], "lines": all_sentences(d)[1:]}
    ends = make_promo_sources(d)                       # before the long video: both write work/final.mp4
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=1) as ex:
        translations = ex.submit(S.translate, plain(d["title"]), plain(d.get("question", "")),
                                 plain(d.get("summary", "")), "")
        credits, marks, cover = make_video(d)
        body = metadata(d, topic, credits, marks, translations.result())
    make_promos(d, ends, marks)
    if d.get("clips") and SHORTS:                      # Andrii, Nov 10: 2 Shorts from every long video (off Nov 14)
        import clips
        with stage("shorts"):
            clips.make(story)
    (W / "metadata.json").write_text(json.dumps({"upload": body, "story": story, "chapters": marks,
                                                 "tts": S.TTS_USED[0] if S.TTS_USED else None,
                                                 "shot_list": d.get("shot_list")},
                                                ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print("chapters:\n" + "\n".join(marks))
    if S.DRY_RUN:
        print("DRY RUN: nothing uploaded. Video: work/final.mp4, thumbnail: work/cover.png, work/metadata.json")
        return
    publish(stats, body, data, d)


def make_promo_sources(d):
    """PROMO TEASERS (Andrii, Nov 15): the story's 2 `promos` rendered 16:9 before the long video (promo.py)."""
    if not (PROMOS and d.get("promos")):
        return {}
    import promo
    with stage("promo teasers: sources"):
        return promo.sources(d)


def make_promos(d, ends, marks):
    if not ends:
        return
    import promo
    m = re.search(r"in (\d+) Minutes", d["title"])
    with stage("promo teasers"):
        promo.finish(d, ends, marks, int(m.group(1)) if m else int(d.get("seconds", 0) // 60), W / "cover.png")


def publish_at(local=None, zone="America/New_York", lead_min=20, day=None):
    """YouTube's scheduled release (Andrii, Oct 29: every video at 19:00 New York time): today's L_PUBLISH_NY in New
    York as UTC ISO; None when it is less than `lead_min` minutes away (then the video goes out as it is).
    L_RELEASE_DATE 'YYYY-MM-DD' (New York, Andrii Nov 19: 'став всі відео у чергу на вихід') = that day instead of
    today: the video waits on YouTube as private until then."""
    from datetime import date, datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    local = local if local is not None else env("L_PUBLISH_NY", "")
    if not local:
        return None
    day = day if day is not None else env("L_RELEASE_DATE", "")
    tz = ZoneInfo(zone)
    hh, mm = (int(x) for x in local.split(":"))
    t = datetime.now(tz).replace(hour=hh, minute=mm, second=0, microsecond=0)
    if day:
        t = t.replace(**{k: v for k, v in zip(("year", "month", "day"), date.fromisoformat(day).timetuple()[:3])})
    if t < datetime.now(tz) + timedelta(minutes=lead_min):
        return None
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def ny_day(utc_iso=None):
    """The New York date (YYYY-MM-DD) of a UTC ISO time, or of now."""
    from datetime import datetime, timezone
    from zoneinfo import ZoneInfo
    t = datetime.fromisoformat(utc_iso.replace("Z", "+00:00")) if utc_iso else datetime.now(timezone.utc)
    return t.astimezone(ZoneInfo("America/New_York")).date().isoformat()


def publish(stats, body, data, d):
    from datetime import date
    at = publish_at()
    if at:                                             # uploaded now as private, YouTube releases it at `at`
        body["status"] = {**body["status"], "privacyStatus": "private", "publishAt": at}
        print("scheduled release:", at, "UTC (19:00 New York)" if env("L_PUBLISH_NY") == "19:00" else "UTC")
    else:
        body["status"]["privacyStatus"] = env("L_PRIVACY", body["status"].get("privacyStatus", "public"))
    creds = S.credentials()
    yt = S.youtube(creds)
    with stage("upload"):
        vid = S.upload(yt, body)
    UPLOADED.append(vid)
    S.used.append(d.get("key") or d["title"])
    S.USED.write_text(json.dumps(S.used, ensure_ascii=False, indent=1), encoding="utf-8")
    stats["videos"].append({"id": vid, "date": date.today().isoformat(), "format": "long", "title": plain(d["title"]),
                            "topic": d["topic"], "seconds": d.get("seconds"),
                            "words": len(" ".join(all_sentences(d)).split()),
                            "tts": S.TTS_USED[0] if S.TTS_USED else None, **({"release": at} if at else {})})
    S.save_stats(stats)
    with stage("thumbnail, captions, comment"):
        stats["videos"][-1]["thumb"] = S.set_thumbnail(yt, vid, "cover.png")
        S.PLAYLIST = env("L_PLAYLIST", "WW2 Documentaries")
        S.add_to_playlist(yt, vid)
        S.upload_captions(yt, vid)
        if at:                                         # YouTube refuses comments on a private (scheduled) video:
            stats["videos"][-1]["comment_due"] = {"at": at, "q": plain(data.get("question", ""))}  # next run posts it
        else:
            S.post_comment(yt, vid, data)
    S.save_stats(stats)
    if PROMOS and (W / "promos.json").exists() and json.loads((W / "promos.json").read_text(encoding="utf-8")):
        import promo                                   # Andrii, Nov 15: the 2 teasers, release + 30 min and + 3 h
        from datetime import datetime, timezone
        rel = datetime.fromisoformat(at.replace("Z", "+00:00")) if at else datetime.now(timezone.utc)
        try:
            with stage("promo teasers upload"):
                promo.upload_all(yt, d, vid, stats, release=rel)
        except Exception as e:                         # the long video is out: a teaser failure must not fail the run
            print("promo teasers upload failed:", type(e).__name__, str(e)[:200])
        S.save_stats(stats)
    if SHORTS and d.get("clips") and (W / "clips.json").exists():  # the same day: release + 30 min and + 3 h
        import clips
        from datetime import datetime, timezone
        rel = datetime.fromisoformat(at.replace("Z", "+00:00")) if at else datetime.now(timezone.utc)
        with stage("shorts upload"):
            clips.upload_all(yt, d, vid, stats, release=rel)
        S.save_stats(stats)


def promos_only(stats, long_id, story):
    """workflow input clips_for (Nov 15): the 2 promo teasers of a long video already on YouTube: the story rendered
    again for its thumbnail, minutes and chapter times (no long upload), the teasers released +30 min / +3 h after
    the long video's release, or after clips_ny ('YYYY-MM-DD HH:MM' New York) for an old video."""
    if not story:
        raise SystemExit("clips_for needs the story file (input story)")
    d = json.loads(pathlib.Path(story).read_text(encoding="utf-8"))
    if not d.get("promos"):
        raise SystemExit(f"{story}: no `promos` in the story")
    ends = make_promo_sources(d)
    _, marks, _ = make_video(d)
    make_promos(d, ends, marks)
    if S.DRY_RUN:
        print("DRY RUN: teasers not uploaded: work/promo/*.mp4")
        return
    yt = S.youtube(S.credentials())
    release = None
    if env("L_CLIPS_NY"):
        from datetime import datetime
        from zoneinfo import ZoneInfo
        release = datetime.strptime(env("L_CLIPS_NY"), "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("America/New_York"))
    import promo
    with stage("promo teasers upload"):
        promo.upload_all(yt, d, long_id, stats, release=release)
    S.save_stats(stats)


def clips_only(stats, long_id, story):
    """workflow input clips_for: render the story again (no long upload), cut its Shorts and schedule them after
    that long video's release (read from YouTube)."""
    import clips
    if not story:
        raise SystemExit("clips_for needs the story file (input story)")
    d = json.loads(pathlib.Path(story).read_text(encoding="utf-8"))
    if not d.get("clips"):
        raise SystemExit(f"{story}: no `clips` in the story")
    make_video(d)
    with stage("shorts"):
        clips.make(story)
    if S.DRY_RUN:
        print("DRY RUN: Shorts not uploaded: work/clip_*.mp4")
        return
    yt = S.youtube(S.credentials())
    release = None
    if env("L_CLIPS_NY"):                              # an old video: the Shorts' day, 'YYYY-MM-DD HH:MM' New York
        from datetime import datetime
        from zoneinfo import ZoneInfo
        release = datetime.strptime(env("L_CLIPS_NY"), "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("America/New_York"))
    with stage("shorts upload"):
        clips.upload_all(yt, d, long_id, stats, release=release)
    S.save_stats(stats)
    if env("L_SET_THUMB") == "1":                      # the long video's thumbnail -> the house photo (work/cover.png)
        got = S.set_thumbnail(yt, long_id, "cover.png")
        for v in stats["videos"]:
            if v.get("id") == long_id:
                v["thumb"] = got
        print("long video thumbnail:", got)
        S.save_stats(stats)


def pending_comments(stats):
    """The pinned question of scheduled videos, posted by the first run after their release (Oct 29: a scheduled
    video is private until publishAt and YouTube refuses comments on it with 403)."""
    from datetime import datetime, timezone
    due = [v for v in stats["videos"] if v.get("comment_due")
           and v["comment_due"]["at"] <= datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")]
    if not due:
        return
    try:
        yt = S.youtube(S.credentials())
    except Exception as e:
        print("pending comments skipped:", type(e).__name__)
        return
    for v in due:
        S.post_comment(yt, v["id"], {"question": v["comment_due"]["q"]})
        v.pop("comment_due")
    S.save_stats(stats)


def check_cli(story, texts):
    d = json.loads(pathlib.Path(story).read_text(encoding="utf-8"))
    text = "\n".join(pathlib.Path(t).read_text(encoding="utf-8") for t in texts)
    hard, soft = check(d, text, facts_hard=True)
    ss = all_sentences(d)
    print(f"{len(chapters(d))} chapters, {len(ss)} sentences, {len(' '.join(ss).split())} words "
          f"(~{len(' '.join(ss).split()) / 140:.1f} min at 140 wpm)")
    print("HARD:", *hard, sep="\n  ") if hard else print("HARD: none")
    print("SOFT:", *soft, sep="\n  ") if soft else print("SOFT: none")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "check":
        check_cli(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) > 2 and sys.argv[1] == "thumbs":     # only the thumbnails (work/cover*.png)
        story = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
        fill_minutes(story, minutes_guess(story))      # a preview: the real minutes come with the render
        if len(sys.argv) > 3:                          # a named list of candidates: work/<key>_1.png ...
            import thumbs
            specs = story[sys.argv[3]]
            got = {f: commons_photo(f) for f in dict.fromkeys(f for v in specs for f in thumb_files(v))}
            for k, v in enumerate(specs, 1):
                print(thumbs.render(v, got, W / f"{sys.argv[3]}_{k}.png").name, "-", v.get("note", ""))
            sys.exit()
        files = [f for v in thumb_specs(story, more=True) for f in thumb_files(v)]
        got = {f: commons_photo(f) for f in dict.fromkeys(files)}
        thumbnail(story, got, more=True)
        print("thumbnails:", sorted(x.name for x in W.glob("cover*.png")))
    else:
        try:
            main()
        finally:
            S.summary()
