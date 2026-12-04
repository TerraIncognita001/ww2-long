# Thumbnails of the top WW2 / military-history long videos (Dec 4 2026)

Goal: copy the LAYOUT of the most-viewed thumbnails (composition, text place, colour treatment). Never their
pictures, words, logos or brand marks. Ours stay public-domain / free archive photos, no AI pictures.

## Data
- 21 channels (yt-dlp `--flat-playlist` on /videos, `youtubetab:approximate_date`; long = over 8 min):
  Mark Felton, The Operations Room, Yarnhub, Dark Docs, History Hustle, The Entire War, Simple History, Kings and
  Generals, WW2TV, Baz Battles, The History Guy, Military History Visualized, Real Time History, The Fat Electrician,
  Historigraph, Timeline. The 2025-26 breakouts found through `ytsearch50:` WW2 documentary searches: Unknown
  Frequencies (started Mar 2026, 98k subs, 14M views), WW2 Records (Dec 2025, 187k, 35M), Der Legionär English
  (Dec 2025, 27k, 10M), Beginning To Now (13 videos, 341k, 37M), Der Kommandant English (Dec 2024, 111k, 37M).
  'Imperial War Tales' was not found on YouTube.
- Per channel: the top 10 by all-time views + the top 5 of the last 6 months (since Jun 4 2026). That gives
  **284 videos and 1,134M views**. Thumbnails are in `work/thumbs_research/raw/`, contact sheets in
  `work/thumbs_research/sheet_00..17.jpg` (#n, T = all-time top, N = last 6 months, views, title).
- Every thumbnail was looked at and coded by hand (`work/thumbs_research/scripts/codes.py` -> `classified.json`):
  subject, colour, number of words, text position and marks. `stats.py` weights everything by views.
- Caveats: the dates are approximate ('5 months ago'), view counts are rounded, and channel size is a confound
  (big channels can go text-free). Yarnhub, Simple History, Kings and Generals, The Entire War, Unknown Frequencies,
  Beginning To Now and Der Legionär use 3D, drawn or AI pictures. Their layouts count, but their picture style
  can't be copied.

## Findings (share of thumbnails / share of VIEWS)
1. **Colour wins:** 86 % of thumbnails get 95 % of views. Black and white gets 4 % of views (real-photo channels
   7 %). The only b&w layout that works is WW2 Records (5.0M, 1.6M, 1.1M). It adds ONE small red arrow at a detail.
   Tinted/sepia looks are rare (1 %).
2. **Words depend on channel size.** Channels with 1M+ subscribers get 61 % of their views on text-free
   thumbnails (Felton, Dark Docs, Timeline, Yarnhub). Channels under 1M get only 16 % of views without text:
   **1-3 words 47 %**, 4+ words 37 %. On real-photo channels in the last 6 months, **1-3 words take 54 % of
   views**, 6+ words only 3 %. A new channel like ours needs 1-3 words.
3. **Words go at the TOP** (top / top-left / top-right = 58 % of the views of recent real-photo thumbnails with
   text). Our TV '50 % test' agrees: the words must sit in the top half.
4. **What the words say:** the topic's NAME in plain huge letters (Ops Room, Baz Battles, Kings and Generals,
   Beginning To Now 'BRITISH EMPIRE', The Entire War 'U-BOAT WAR' + '1939-1945' in yellow), or ONE red
   nickname/verdict word (Fat Electrician '"TERRIBLE"', 'UNKILLABLE', 'LEGEND': red word + face = 8 % of
   thumbnails, **33 % of the recent real-photo views**, the highest recent median at 3.1M). No top channel writes
   'HISTORY OF THE' on the thumbnail. Unknown Frequencies writes the NAME big and 'IN 13 MINUTES' small.
5. **Subjects on real-photo channels:** split / collage 24 % of views, a face 16 %, a group 15 %, a map 15 %, a
   place 14 %, a machine 12 %. The face sits on one third and looks into the frame (Real Time History 'Why Rommel
   Lost', 'Doomed to Fail?'; Fat Electrician).
6. **Marks:** a fat red arrow + a red ring (Dark Docs 5.1M, 3.8M, 3.7M; on real-photo channels arrows carry 8 % of
   views and circles 3 %). A text box on a red/white bar is common on small channels (26 % of their views:
   Military History Visualized, History Hustle). Big hits use plain letters with a black edge instead of boxes.
   Flags: 5-18 %, always small, in a corner.
7. **Breakouts vs old hits:** recent hits are more saturated (mean saturation 0.35 vs 0.31). They use more
   faces (21 % of recent thumbnails vs 10 %) and the 1-3 word name/nickname. Old maps-only styles (Baz Battles,
   Historigraph, Kings and Generals) fell hard: their recent medians are 0.08-0.8M against 2-10M for their old
   hits.

## What our current style does wrong (A1: b&w house photo + 'HISTORY OF THE / <NAME> / IN N MINUTES' + red box)
- **Black and white**, which gets 4 % of the niche's views. Colour (DDColor) or at least a warm tone is needed.
- **3 lines and 5-7 words that repeat the title.** The top uses 1-2 words: the NAME or ONE nickname/fact.
- **The name sits on a red box.** That is the small-channel look. Big hits use plain huge letters with a black
  edge, and the box is kept for a 1-2 word tag.
- **The stamp red #A81A1A is too dark** at 320 px and on a TV. Bright red #D61C1C reads better.
- **No single focus.** The object is often small, and nothing points at the detail that makes the viewer ask.

## The 4 layouts (built: `tools/thumb_layouts.py`, 1280x720, Bebas Neue from fonts/)
All layouts: colour = `--grade ddcolor` (the main bot's DDColor-tiny, local model; warm tone when it finds no
colour), else `tone` (warm duotone) or `mono`. Words = Bebas Neue made heavy (a stroke in its own colour) +
a 7 px black edge + a soft drop shadow. Red #D61C1C, yellow #FFC41A, white. Every word must be a fact of the story.

### 1. NAME PLATE (machines, armies, 'ENTIRE History': genre 1)
Models: Beginning To Now, The Entire War, Kings and Generals, Ops Room, Baz Battles.
- Photo full-bleed. Crop so the OBJECT is big at x 0.55-0.80 and in the lower 2/3, never under the words
  (`--x --y --zoom`; `--flip` mirrors when the object faces the wrong way, but only for pictures without lettering).
- The left 62 % and the top 45 % are shaded (ramp), with a vignette.
- NAME at the top left (x 48, y 34): 1 line fitted to 720 px, size up to 250 (2 lines up to 200), white.
- Years / date line under it: Bebas 96, yellow #FFC41A, black edge.
- No box, no 'HISTORY OF', no minutes (the title says it).

### 2. RED NICKNAME (one person's fate, trials, post-war secrets: genre 3, and the person stories)
Models: The Fat Electrician (no host here: the subject's face takes his place), Real Time History.
- Portrait on the right 52 % (eyes at about 38 % of the height, face 55-65 % of the frame height), its left edge
  feathered over a dark, blurred backdrop (`--pic2` = a second picture of the story, brightness 45 %).
- Left column, 640 px wide from x 44: a small white line (Bebas up to 70), then ONE red word or nickname in
  quotes, fitted up to 260 px (2 lines allowed), then the real name + one fact as white Bebas 54 on a red strip.
- The red word must be readable in the top half.

### 3. ARCHIVE ARROW (sea disasters, an oddity on a machine: genre 2)
Models: Dark Docs (fat arrow + ring), WW2 Records (b&w + one red arrow).
- The archive photo full-bleed, with a vignette. `mono` is allowed only here; colour is still better.
- ONE fat red arrow (shaft 46 px, head 1.9x, 6 px white edge, shadow) pointing at ONE detail + a red 10 px ring
  around it. The detail must be in the top 60 %.
- 0-3 words at the top left (Bebas up to 150, white, key word red). Shade only the top.

### 4. SPLIT (then | now, person | object, the ship | the U-boat: trials, secrets, disasters)
Models: Felton (person | object), Der Kommandant (b&w mugshot | colour), Dark Docs, History Hustle.
- Two pictures 50/50 (`--ratio`), 8 px white seam. The left one in colour, the right one mono (the contrast tells
  'then / now').
- A name plate at the foot of each half: Bebas 58 white on black at 85 %, centred, 36 px from the bottom.
- Optional 1-2 red words on a red box at the top centre (Bebas up to 150, black shadow block). This is the only
  layout with a box.

(5th, not built: MAP + FLAGS + 3 words, from Historigraph, Ops Room and Real Time History 'face + red arrows on a map'.
Maps are 15 % of real-photo views but are other channels' brand. It could reuse longform's land-10m map later.)

## Which layout fits which video
| Video type | First choice | Test & compare |
|---|---|---|
| Machine / army 'ENTIRE History' (Sherman, V-2, Kamikaze) | NAME PLATE | ARCHIVE ARROW on the oddity |
| Sea disaster (Laconia, Gustloff, Deadlight) | ARCHIVE ARROW | SPLIT ship / U-boat, NAME PLATE |
| Trial / post-war secret (Toguri, Kelley-Göring, Ratlines) | RED NICKNAME | SPLIT then / now |
| One person's fate | RED NICKNAME | SPLIT person / object |

## Recommendation
Make **RED NICKNAME** the main layout. Two of our three genres (sea disasters, trials and secrets) tell ONE
named story, and the jurgen rule is to put the known name first (named titles got 1.2-3.3k vs 70-1.2k). It is the
single best-performing layout on real-photo channels in the last 6 months: 8 % of thumbnails took 33 % of the
views, with a 3.1M median. It also passes the TV test, because the red word sits in the top half.
For machine / 'ENTIRE History' videos use **NAME PLATE** in colour. It replaces A1 and keeps the house red and
Bebas. In Studio's Test & compare, run ARCHIVE ARROW or SPLIT as the second variant, since YouTube picks by
watch-time share.

## Mock-ups (`work/thumbs_research/mock/`, spec `mock/spec.json`, sheet `mockups_sheet.jpg`, TV test `tv_top_half.jpg`)
Pictures (Wikimedia Commons, all public domain):
- U-156 / U-507 with Laconia survivors, 15 Sep 1942 (Leopold Schuhmacher).
- RMS Laconia, Cunard postcard c. 1921.
- Iva Toguri at Sugamo Prison, 7 Mar 1946 ('Iva Ikuko Toguri D'Aquino 04', mugshot).
- Correspondents interview 'Tokyo Rose', Sep 1945 (NARA HD-SN-99-02967).
- V-2 lift-off and V-2 on its Meillerwagen, Operation Backfire, Cuxhaven, Oct 1945.

The V-2 photos are British test firings of German V-2s in October 1945, not a wartime German launch; the only
wartime launch photos found are Bundesarchiv, CC BY-SA 3.0 de, 600 px. The V-2 NAME PLATE photo is mirrored.
DDColor gives the Toguri pictures a purple cast on the clothes and finds no colour in the U-156 and lift-off photos
(the warm tone is used there).
