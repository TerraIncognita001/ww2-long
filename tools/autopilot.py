"""The autopilot's eyes (Andrii, Dec 24: 'мав запас як мінімум на 3 дня ... раз на 15 днів переглядай перфоменс').
  python tools/autopilot.py status          -> queue on YouTube, reserve in days, empty slots, review due?, lock
  python tools/autopilot.py lock <who>      -> takes / refreshes the lock (exit 1 = another run is working)
  python tools/autopilot.py unlock <who>
  python tools/autopilot.py perf <dir>      -> the 15-day table from the 'stats' workflow's artifact (yt_stats.json,
                                               yt_reach.json): every long video, medians per format, the hits
Reads stats.json (git pull first); touches nothing on YouTube."""
import json, pathlib, re, statistics as st, sys, time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parents[1]
NY, LON, UTC = ZoneInfo("America/New_York"), ZoneInfo("Europe/London"), timezone.utc
SLOTS = (16, 21)                       # New York hours = 21:00 and 02:00 London
MIN_DAYS, GOAL_DAYS = 3, 4             # never under 3 days; fill up to 4
REVIEW_DAYS = 15
LOCK, LOCK_MIN = ROOT / "work" / "autopilot.lock", 45     # minutes without a refresh = a dead run
PERF = ROOT / "docs" / "plan" / "performance.md"
sys.stdout.reconfigure(encoding="utf-8")


def longs():
    return [v for v in json.loads((ROOT / "stats.json").read_text(encoding="utf-8"))["videos"] if v.get("format") == "long"]


def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(UTC) if s else None


def lock_state():
    if not LOCK.exists():
        return None
    age = (time.time() - LOCK.stat().st_mtime) / 60
    return None if age > LOCK_MIN else (LOCK.read_text(encoding="utf-8").strip(), age)


def status():
    now = datetime.now(UTC)
    taken = {when(v.get("release")): v for v in longs() if when(v.get("release")) and when(v["release"]) > now}
    slots = []
    for d in range(-1, GOAL_DAYS + 2):
        day = now.astimezone(NY).date() + timedelta(days=d)
        for h in SLOTS:
            t = datetime(day.year, day.month, day.day, h, tzinfo=NY).astimezone(UTC)
            if now < t <= now + timedelta(days=GOAL_DAYS):
                slots.append((t, day, h))
    run = 0
    for t, *_ in slots:                # the reserve = videos in a row from the next slot on, without a hole
        if t not in taken:
            break
        run += 1
    print(f"NOW {now.astimezone(LON):%a %d.%m %H:%M} London | RESERVE {run / 2:g} days in a row ({len(taken)} videos on YouTube)"
          f" | minimum {MIN_DAYS}, goal {GOAL_DAYS} days")
    empty = []
    for t, day, h in slots:
        v = taken.get(t)
        print(f"  {t.astimezone(LON):%a %d.%m %H:%M} London  " + (f"OK    {v['id']}  {v['title']}" if v else
              f"EMPTY  release_date={day} publish_ny={h}:00"))
        if not v:
            empty.append(t)
    other = [v for t, v in taken.items() if t not in {s[0] for s in slots}]
    for v in other:
        print(f"  later / other time: {v['release']} {v['id']} {v['title']}")
    print("ACTION:", f"make {len(empty)} videos (nearest slot first)" if empty else "queue full: no new video needed now")
    m = re.search(r"LAST REVIEW: (\d{4}-\d\d-\d\d)", PERF.read_text(encoding="utf-8")) if PERF.exists() else None
    age = (now.date() - datetime.fromisoformat(m[1]).date()).days if m else None
    print("REVIEW:", "DUE NOW" if age is None or age >= REVIEW_DAYS else f"done {m[1]}, next in {REVIEW_DAYS - age} days")
    s = lock_state()
    print("LOCK:", f"{s[0]} works (refreshed {s[1]:.0f} min ago)" if s else "free")


def lock(who, take=True):
    s = lock_state()
    if s and s[0] != who:
        print(f"BUSY: {s[0]} works (refreshed {s[1]:.0f} min ago)")
        return 1
    if take:
        LOCK.parent.mkdir(exist_ok=True)
        LOCK.write_text(who, encoding="utf-8")
    elif LOCK.exists():
        LOCK.unlink()
    print("locked" if take else "unlocked", who)
    return 0


def kind(t):
    for name, rx in (("How Every X Died", r"^How Every .* Died"), ("ENTIRE History / Explained", r"ENTIRE History|Explained in"),
                     ("What Happened to X", r"^What Happened"), ("Last hours / final days", r"^The (Last|Final) ")):
        if re.search(rx, t):
            return name
    return "Named one-story"


def perf(folder):
    f = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in pathlib.Path(folder).rglob("*.json")}
    ys, reach = f.get("yt_stats.json", {}), f.get("yt_reach.json", {})
    reach = reach.get("videos", reach)
    rows = []
    for v in longs():
        o, r = ys.get(v["id"]) or {}, reach.get(v["id"]) or {}
        rel = when(v.get("release")) or datetime.fromisoformat(v["date"]).replace(tzinfo=UTC)
        if o.get("privacy") != "public" or o.get("views") is None:
            continue
        curve = {round(a, 2): b for a, b, _ in o.get("curve") or []}
        keep = curve.get(round(30 / v["seconds"], 2)) if v.get("seconds") else None
        rows.append(dict(id=v["id"], title=v["title"], kind=kind(v["title"]), days=(datetime.now(UTC) - rel).days,
                         views=o["views"], pct=o.get("averageViewPercentage"), subs=o.get("subscribersGained") or 0,
                         keep=keep, imp=r.get("impressions"), ctr=r.get("ctr")))
    if not rows:
        return print("no public long videos in", folder)
    med = st.median(r["views"] for r in rows)
    print(f"{len(rows)} public long videos, median {med:g} views, total {sum(r['views'] for r in rows)}\n")
    print("| Views | x median | Age, days | Watched | Left at 0:30 | Impr. | CTR | Subs | Video |\n|---|---|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: -r["views"]):
        print(f"| {r['views']} | {r['views'] / max(med, 1):.1f} | {r['days']} | {r['pct'] or 0:.0f}% | "
              f"{'-' if r['keep'] is None else format(r['keep'], '.0%')} | {r['imp'] or '-'} | {r['ctr'] or '-'} | {r['subs']} | {r['title']} ({r['id']}) |")
    print("\n| Format | Videos | Median views | Best | Median watched |\n|---|---|---|---|---|")
    for k in sorted({r["kind"] for r in rows}, key=lambda k: -st.median(r["views"] for r in rows if r["kind"] == k)):
        g = [r for r in rows if r["kind"] == k]
        print(f"| {k} | {len(g)} | {st.median(r['views'] for r in g):g} | {max(r['views'] for r in g)} | {st.median(r['pct'] or 0 for r in g):.0f}% |")


if __name__ == "__main__":
    a = sys.argv[1:] or ["status"]
    if a[0] in ("lock", "unlock"):
        sys.exit(lock(a[1], a[0] == "lock"))
    perf(a[1]) if a[0] == "perf" else status()
