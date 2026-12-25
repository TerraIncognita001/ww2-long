# CLAUDE.md — WW2 long videos (ww2-long)

Owner: Andrii (Ukrainian, short army-style answers, best free option). Reply in Ukrainian.
ANDRII'S LIST: `docs/tasks.md` (Ukrainian: schedule on top, open tasks by category with P1-P3, 'Зроблено' at the
bottom as '- ✅ ~~**text**~~'). Keep it current and show it to him (SendUserFile, display render) after a change.
State summary: `handoff.md`.
Base: the Shorts bot `ww2-bot` (Classified 1945), its CLAUDE.md is the source of every rule below.

## Decisions (Andrii, Oct 27)
- NEW YouTube channel (own `YT_REFRESH_TOKEN`), not Classified 1945.
- NEW PUBLIC repo `ww2-long` (unlimited Actions minutes; keys only in Secrets; no tokens in files).
- 10-15 min videos, 3 a week (Mon/Wed/Fri, ~1,800-2,300 words, 5-7 chapters).
- Style = MIX of jurgen + pastrak: the strongest moments of both (below).

## THREE GENRES, TWO VIDEOS A DAY (Andrii, Nov 24) - HARD RULE (replaces Mon/Wed/Fri)
- Releases every day at 21:00 and 02:00 LONDON (= 16:00 and 21:00 New York: workflow release_date = the NEW YORK day,
  publish_ny 16:00 / 21:00; London's 02:00 is the New York evening BEFORE). Teasers +30 min / +3 h as before.
- The genres take turns: 1 MACHINES (The Entire War: Sherman, Kamikaze, U-boats), 2 SEA DISASTERS (Wilhelm Gustloff, Operation
  Deadlight), 3 TRIALS AND POST-WAR SECRETS (Goering and his psychiatrist Kelley, the Ratlines).
- NO CRON since Nov 25 (Andrii): long.yml runs only by hand (story + release_date + publish_ny); no auto stories by themselves.
- The voice, the NEW FORMAT (Nov 23) and the video standards stay. Genres 2 and 3 tell ONE STORY: named title, `format`
  other than 'entire', the cover = the house photo + name + one fact.
- The plan's hooks (pasted, from an outside chat) are ideas, NOT facts: every claim is checked against the articles first.
- Plan: Tue 24.11 Sherman (out) | Wed 25.11 21:00 Kamikaze | Thu 26.11 02:00 Wilhelm Gustloff | then genre 3 (Kelley and
  Goering), genre 1, genre 2 (Deadlight), genre 3 (Ratlines) ...

## What we take from each format
| From | Kept |
|---|---|
| jurgen | ONE person / fate per video; title = known name first + fate/promise (named titles 1.2-3.3k vs unnamed 70-1.2k); opening = the title read aloud, 7-14 words; sentence 2 = date + place + person; re-hook every chapter; quiet closing fact; portrait + NAME when a person enters; Ken Burns on photos; dark drone music (music/jurgen), ducked, J_MUSIC_VOL 0.35, release 1.5 s; end question pinned (not a silent card) |
| pastrak | year + need/trap -> "the answer was X" -> ONE visible oddity -> "But" flaw before 1/3 -> fate with a number -> ironic verdict -> debate question; archive FILM (Wochenschau, Signal Corps, IA) with shot = exactly the words, cut every 2-4 s in action; SFX per shot (-27 LUFS, ducked) over low_rumble; cover = the vehicle big + flag + name plate |
| both | the film opening (v2.04: first ~15 s on moving film, not photos); numbers rule: max 3 numbers per ~12 s; no dead bodies (shotscan.py); no watermarks / modern / museum / NC-IWM; facts checked against the full Wikipedia text (numbers_ok, names_ok); retention_curves -> biggest drops -> lessons |

Per chapter the mix switches: people/decision chapters = jurgen pacing (photo 4-8 s, music); battle/machine
chapters = pastrak pacing (film 2-4 s, SFX up, music down). Story field `mode: "people" | "action"` per chapter.

## Long-form specifics (new code)
- 16:9 1920x1080, 30 fps; the archive picture fills the frame (pillarbox films: blurred copy behind).
- Structure: cold open 30-45 s (the most dramatic moment, film) -> title card -> chapters with on-screen chapter
  titles -> ending (fate + question). Chapter times go into the description = YouTube chapters (first 00:00).
- Retention beats: open loop in the first 30 s, payoff promised; re-hook at every chapter start; mid-roll-free.
- Maps: world-atlas land-10m.json (already in ww2-bot/map) -> animated route / front line, 1 per chapter max.
- Captions: NO burned karaoke (long viewers watch with sound) -> `.srt` uploaded as YouTube captions + 8 translated
  titles/descriptions. Lower-thirds for names and PLACE · DATE.
- Thumbnail 1280x720: the strongest frame (cover rule v1.89: biggest thing at the most intense moment, or the face),
  upscaled (esrgan), 2-4 words of big text + flag. A/B thumbnail later (YouTube "Test & compare" by hand).
- Voice: en-GB-RyanNeural +0% (~140 wpm -> 2,000 words ≈ 14 min); Azure fallback; Kokoro for sandbox renders.
- Sound: voice -16 LUFS dialog, music bed per chapter mode, SFX on film shots, final loudnorm -14 LUFS.
- Upload: categoryId 27 (Education), chapters in description, sources + licences credited, end screen
  (set by hand in Studio once), playlist per theatre, pinned question.

## Scripts
- Gemini free quota is used by the Shorts -> long scripts are READY STORIES written and fact-checked by Claude
  (scheduled task like 'Daily jurgen scripts': one long story every ~2 days), stories/long/*.json:
  topic, sources[], title, thumb{file, text, flags, x}, chapters[{title, mode, sentences[], shots[]}], films{},
  question, summary, tags, pronounce.
- Checks before render: facts against the full articles, max 3 numbers / ~12 s, a shot for every sentence,
  >= 1 different picture per 10 s, no bodies (shotscan sheet looked at by a person).

## BUILT (Oct 27, v0.01, not on GitHub yet)
- `longform.py` imports the Shorts bot's code as libraries from lib/ (shorts.py = S, jurgen.py = J, pastrak.py = P, copied
  unchanged from ww2-bot v2.06): voice (S.speak + S.respell + pronounce.json, J.calm_pauses), Commons licence
  check (J.free_item), films (P.film_file), flags (P.flag), loudness (P.lufs), upload/captions/comment (S.*).
- Story file `stories/long/*.json`: topic, sources[], title, thumb{file, text[], flags, x, y}, question, summary,
  tags, pronounce, films{key: {url, crop, credit}}, chapters[{title ('' for the cold open), mode people|action,
  sentences[], shots[{s (sentence in the chapter, 1-based), file | film+from+to, x, y, zoom, punch, card (document
  shown whole), sfx, name+role (lower-third), label (PLACE · DATE, top left)}]}].
- Timeline: cold open (chapter 0) -> title card 4.5 s -> per chapter: card 3.2 s ('PART II' + title) + narration
  (one TTS file per chapter) -> outro 12 s (end screen). Photos 1.3-2.3:1 fill the frame (push-in 7% people / 10%
  action), others whole on a blurred copy; a photo held > 1.25 x SHOT_MAX (people 7.5 s, action 4 s) splits into two
  shots, the 2nd a closer crop; films fill 16:9, slowed <= 1.3x, then a closer look at the clip's end.
- Sound: chapter voices + a jurgen drone per chapter (-29 LUFS people / -33 action) + sfx per shot (-27 / -31) +
  low_rumble under action chapters, all ducked under the voice (sidechain, release 1.5 s), loudnorm -14 LUFS.
- Outputs (work/): final.mp4, cover.png (1280x720 thumbnail: dark fade, Bebas Neue words, flag), captions.srt
  (sentence cues), metadata.json (title, description with YouTube chapters, sources, credits, categoryId 27).
- `python longform.py check story.json sources/*.txt` = facts hard against the FULL articles (numbers_ok, names_ok,
  OVERCLAIM), shots, numbers per ~12 s. In the run the facts are soft (the whole article since Nov 15: S.wiki_text limit 90,000).
- Workflow `.github/workflows/long.yml`: cron Mon/Wed/Fri 15:05 UTC (PROPOSAL, ask Andrii), manual dry_run ->
  artifact 'long-video' (final.mp4 is ~400-700 MB: too big for a branch), publish_run=<run id> uploads that exact
  video (L_PUBLISH=1), film cache, state commit (used.json, stats.json).
- First story: indianapolis (priority 1): 9 chapters, 113 sentences, ~1,660 words, ~11 min; facts from USS
  Indianapolis (CA-35), Charles B. McVay III, Mochitsura Hashimoto (check: 0 problems); films NARA NPC-8708
  (Indianapolis at Iwo Jima 1945, Nimitz aboard) and NPC-4888 (Guam/Tinian bombardment; burnt-in timecode at the
  bottom -> crop 996:560:142:0); ~45 Commons pictures (PD, one CC BY 2.0 BUMED photo credited).
- Story-level `trims` {file: [l,t,r,b]} and `whole` [files never cropped]. Charles_B_McVay_III_portrait.jpg (the
  only McVay photo on Commons) carries a 'gettyimages / Bettmann' mark at ~64% height: trimmed 42% from the bottom
  and shown whole. Check every portrait for agency marks at full size.
- LESSONS from the first render (Oct 28): pick film seconds from 1-SECOND sheets (5 s sheets put the cold open on
  empty sky); NPC-4888's good moments are short (turret 351-354.5, explosion 71-76.5, 438-444, cloud 445-450.5);
  NPC-16243 (PBY patrol, 720p PD) = radioman 120-150, plotting 185-215, pilot 250-300, men on the wing 352-366
  (its crash/fire part after 430 s is NOT used); don't reuse one clip more than ~3 times (the storm clip was 10x).
- Render on Andrii's PC: 10.7 min video in ~3-4 min (ultrafast shots, veryfast final), 214 MB, -14.1 LUFS.
- Local Windows test: ffmpeg 9 (-/filter_complex instead of -filter_complex_script: picked by version), Edge TTS
  works here (Oct 27), fonts/BebasNeue-Regular.ttf (OFL).

## QUEUE, RELEASE, AUTO STORY (Nov 9)
- QUEUE AHEAD (Andrii, Nov 19: 'став всі відео у чергу на вихід у ютуб'): workflow input `release_date` (New York
  'YYYY-MM-DD') + story = rendered and uploaded private NOW, YouTube releases it at 19:00 NY that day (teasers +30 min
  / +3 h); stats 'release'; the cron skips a day whose video already waits on YouTube. Queued: Dunkirk (Fri Nov 20),
  the atomic bomb (Mon Nov 23).
- Sound (Nov 19): ears heard true peaks of +0.7..+1.4 dBTP -> alimiter 0.8 after the final loudnorm and after the
  hush mix (peak -1.0 dBTP).
- Channel: TheWarStoryTeller (UCU0uYGfqYM33oRS4g2_aLag), OAuth via the shorts' Google Cloud project ww2p-510823
  (the new project ww2-long's uploads risked 'Private (locked)'); tools/auth_secrets.py sets YT_* secrets.
- Released: Indianapolis (y3sS2sn4dXU, Oct 29), Hitler (5ZzERzxmmuo, Oct 30), Nuremberg/Göring (YH8vVS2NOCs, Nov 9).
  Queue: midway (Wed Nov 11), yamato (Fri Nov 13). Nov 2-6 runs FAILED: 'no ready long story' (queue empty).
- Release time: every video at 19:00 New York (L_PUBLISH_NY; publish_at() handles DST): uploaded private with
  publishAt. YouTube refuses comments on it until then -> stats `comment_due`, pending_comments() at the next run.
- Story writing: Andrii (Nov 9) 'write the ready stories yourself; when they run out the bot writes its own'.
  Claude writes priority-ordered stories by hand (check against the full articles, local render, look at the
  sheet). Empty queue -> autostory.py (L_AUTO=1): topic = most-viewed unused SEED, Gemini script from the article,
  longform.check() + editor rounds, Commons pictures + jurgen.match_pictures, house case file, no film; saved as
  stories/long/auto-*.json (committed). NEEDS the GEMINI_API_KEY secret (not set on Nov 9: also translations
  are skipped); a separate free key from another Google project keeps the Shorts' quota.
- Films: story `films.<key>.mono: true` = black-and-white (Ford's 1942 Midway colour film is faded blue).
- Hand stories so far use: NARA NPC-8708/4888/16243 (Indianapolis), Wochenschau 755 + 111-ADC-4990 + Eva Braun
  reel 2 (Hitler), ADC-9927 + 1945/1946 newsreels (Nuremberg), USAF-16985 Ford (Midway), NPC-11213 (Yamato).

## THE ENTIRE WAR FORMAT (Andrii, Nov 10: 'clone everything except the animated clips: we use archive film') - HARD RULE
Model: youtube.com/@TheEntireWar (started Oct 25 2026, 12 videos in 2 weeks, 2.2k subs; Vietnam 99k, Afrika Korps
70k, Luftwaffe 49k, the rest 5-27k). We copy the FORMAT, never their scripts or pictures (ours: Wikipedia facts,
archive film + photos only, no AI pictures).
- Topic: a WHOLE subject from start to end, not one person's fate: an army / service (Afrika Korps, Luftwaffe,
  Red Army, US Marines, Kriegsmarine), a weapon (Tiger, Sherman, U-boat, Kamikaze), a whole war (Vietnam).
- Title: 'The ENTIRE History of the <X> in <N> Minutes' (N = the real length, rounded down), or 'The <War> Explained
  in <N> Minutes' for a whole war.
- Length 12-17 min, ~1,900-2,300 words, PRESENT tense ('In February 1941, a German general lands in Tripoli...').
- Cold open = the INTRO (below, HARD RULE): the most famous moment first, ending on 'This is the entire history of
  <X>.' said over the title card. Then 7-10 chapters in time order with on-screen titles ('Italy's Desert Collapse',
  'Rats of Tobruk'), from the creation to the end; each chapter opens on a re-hook.
- On screen: the key names and numbers in Bebas Neue (as the title card; Permanent Marker until Nov 14) with a red underline ('ERWIN ROMMEL',
  '130,000 PRISONERS'); simple maps (plain land, red route line) between the archive shots.
- THUMBNAIL (Andrii, Nov 10, 'A1' - after trying the Entire War look, a mix, colours and fonts) - HARD RULE:
  the house photo (thumbs.py `photo`) in BLACK AND WHITE (`mono`), the title in 3 lines of Bebas, white with a black
  edge: 'HISTORY OF THE' (96) / '<NAME>' (150, white on a red box) / 'IN {N} MINUTES' (96), top left; the name comes
  from the title ('The ENTIRE History of the B-29 Superfortress in 13 Minutes' -> 'B-29 SUPERFORTRESS'), {N} = the
  real minutes (longform.entire_cover + fill_minutes). RULE: the object of the video (the machine, the place) must
  NOT be under the words: crop the picture (cover x, y, zoom) so it sits below/right of them, and LOOK at it.
  Story: "cover": {"file", "x", "y", "zoom", "variants": [<= 2 other pictures for Test & compare]}.
  Tried and dropped: yellow stencil + person cut out (archive portraits cut out badly and hide the object), fact
  lines, yellow text/boxes, slab/square fonts. thumbs.py `entire` + fonts stay in the code, not used.
- Shorts: 2 PROMO TEASERS per long video (below; the old clips.py Shorts stopped Nov 14).

## AUTOPILOT (Andrii, Dec 24: 'кодного дня писав нові відео, впускав нові відео та мав запас як мінімум на 3 дня. раз на 15 днів переглядай перфоменс ... адаптовуйся ... працював без мого втручання') - HARD RULE
- Scheduled task `ww2-long-autopilot` (07:00, 13:00, 19:00 London; it replaces `ww2-long-storywriter-daily`) keeps the
  YouTube queue 4 days ahead, NEVER under 3 days (6 videos): `python tools/autopilot.py status` = reserve, empty slots
  (with release_date / publish_ny), review due?, lock. Videos wait on YouTube with publishAt, so a PC that is off for
  a day or two stops nothing.
- One worker at a time: `autopilot.py lock <who>` before any work (refresh at every step), `unlock` at the end.
  Local render = `bash tools/render_local.sh <who> <story>` (waits while Andrii plays, starts VoiceStudio, voice/ = cache).
- BEFORE any render: `bash tools/plan_check.sh <story> ...` (1 min, no voice, next to a running render): article not
  found (`topic` = a real Wikipedia title), photo > 10 s, > 2 showings, < 6 pictures a minute. Dec 24: 2 renders were lost.
- VOICE FIRST, RENDER NEXT TO IT: `.venv/Scripts/python tools/voice_story.py stories/long/<x>.json ...` voices the chapters into
  voice/ while another story renders (Dec 24: chosen-format voiced on the same VoiceStudio 11:30-15:17, a phrase took 10 min
  instead of < 1, a 900 s timeout killed the 4-hour Bunker render; a timeout is now asked again, 4 tries).
- PICTURE IN TIME (Dec 24): shots end on the 30 fps grid (each one was a frame too long: the picture 1.2 s late after 13 min, name
  plates over the wrong face). render.log 'picture against the plan at the last shot' must be within 0.15 s ('DRIFT' = look).
- PORTRAIT TILTS: `reveal` [from, to]: `to` = the height of the FACE's middle in the photo (0-1), read off a grid, never a guess.
- FAINT LOGOS (Dec 24): `python tools/logo_scan.py <story>` BEFORE a render, then LOOK at work/logos_*.jpg (green = our crop): the IA files
  'DWS-*.mp4' (newsreels 471, 506) carry a see-through channel logo at the top right and English subtitles: crop 504:284:4:60.
  After a render: `bash tools/review_sheets.sh <story>` = sheet, intro, teasers, blank pictures.
- LESSONS (Dec 25): photos with one long name shared one cache file (commons_photo now adds a hash); plan_check says PLAN OK even
  with 'period audio failed' in its output: read the lines above it (a stale download may sit in %TEMP%/ww2plan_<x>/work); two voice
  engines do not fit this PC (8 GB card): VoiceStudio crashes next to chosen-format's Qwen or CrushThroughTime's TTS, so wait for
  > 9 GB of free commit; a generic crowd / tank shot must not show a landmark of another city than the sentence's.
- STAMP PICTURES (Dec 25): chapter `stamp_shot` = the picture under the chapter's stamp, chosen by hand (without it the chapter's first
  film is taken: BUDAPEST stood on a US flag). A QUOTE's plate names the SPEAKER: its picture = the speaker, or no single face.
- EVERY 15 DAYS the results are reviewed (docs/plan/performance.md, 'LAST REVIEW:' line): stats workflow ->
  `autopilot.py perf <dir>` -> formats and topics that win get more slots, losers fewer -> topics.md + schedule.md.
- Why (Dec 24): 31 runs of the old task stopped at their first Bash command (no Auto permission mode: 49 min of waiting
  for 'Allow'), no video 18-24 Dec. A run never asks a question: it decides, or skips the step and reports it.

## AUTONOMOUS TOPICS AND FORMATS (Andrii, Dec 4: 'бот завжди пише нові відео сам ... вибирає актуальні теми та формати ... дозволяю тобі все') - HARD RULE
- The scheduled task (until Dec 24 `ww2-long-storywriter-daily`, now `ww2-long-autopilot`, above) fills every empty slot by
  itself (up to 4 videos a run): it CHOOSES topics and formats, writes, voices (VoiceStudio on this PC), renders, checks
  and queues them (long.yml by hand-trigger), and prepares Andrii's 30-minute engagement pack (work/engage/).
- Choice from data: docs/plan/topics.md (formats ranked + scored backlog + rotation rule), refreshed every Monday from
  OUR results (views 48 h / 7 d, CTR, 30-s retention) and the niche (yt-dlp outliers vs channel median, anniversaries,
  autocomplete). ~70 % proven winners, ~30 % tests; never one format or genre 3 times in a row. The three genres
  (below) stay as the default mix, no longer a strict turn.
- New formats are allowed; every video keeps the NEW FORMAT, VIDEO STANDARDS, facts, licence and teaser rules.
- Thumbnails: docs/thumbs/research_dec4.md = the layouts of the niche's top videos, copied as LAYOUTS only (never
  their images, words or logos).
- Dec 4 lesson: scheduled runs without a saved permission mode waited on approvals and stopped after ~49 min, 7 runs
  in a row (no videos 29.11-4.12). Andrii set the mode on Dec 4.

## NEW FORMAT (Andrii, Nov 23: 'зберігаємо це як новий формат. всі нові відео випускатимуться саме за ним') - HARD RULE
Model: `docs/retention/atomic_r.json` (built by tools/stories/atomic_retention.py), test render
`work/atomic_retention_test_720p.mp4`. Why: our retention curves (tools/yt_stats.py, Nov 23) lose HALF the viewers in
the first ~25 s (D-Day 50 % at 0:26, B-29 72 % at 0:23, Göring 46 % at 0:30); research (Rene Ritchie / YouTube,
George Blackman, Mario Joos, vidIQ: 0:30 intro target >= 60 %) = pay off the title in WORDS at once, no trailer of the
chapters, never restate the title, short wordless parts, a fast ending. It REPLACES the Nov 15 INTRO below where they
differ (the stamps, the speech, the reveal, the title card stay):
1. VOICE No. 3 = Andrii's own cloned voice (story `"voice": "andrii"`; voice_c5.py, VoiceStudio voxcpm2 on Andrii's
   PC, ref in D:/ytb_bots/voices/voice_andrii, NEVER in the repo; prompt for other bots: PROMPT_andrii_ww2.md there).
   Text for it: initials/ranks/U.S./a.m. without stops ('J. Smith' paused at the dot), numbers and years as words
   (voice_c5.spoken). VOICE PACK: GitHub has no VoiceStudio -> render the story LOCALLY first (dry run, L_PROMOS on:
   the teasers' sentences too); every narration lands in `voice/<hash>.mp3 + .json`; COMMIT voice/ -> the cron render
   takes it. No pack + no VoiceStudio = the run stops (no Ryan video by mistake).
   VoiceStudio is shared with Sixth Star: one request at a time; out-of-memory 500s -> POST /system/flush-memory, and
   local renders next to it use L_WORKERS=2 (RAM).
2. INTRO: `pre` = ONE 2.8 s film shot with the DATE stamp + a big SFX; the narrator speaks from ~3 s: sentence 1 = the
   moment with its date and place (the PLACE stamp on its shot: 'At 8:15 in the morning, one bomb destroys the city of
   Hiroshima.'); then the PERIOD SPEECH as a beat after sentence 1 (`intro_beats: true`, beat {after: 1, audio, shots
   with `source`}); sentence 2 = the scale in one fact, 3 = the key person (reveal + name), 4 = ONE open question a
   later chapter answers, LAST = a line leading into chapter 1 ('And it all begins with a letter to the president.')
   said over the title card. NO summary of every chapter, NO 'This is the entire history of X'. Intro ~40 s.
3. NAMES AND NOTES in the STAMP look: the dark red Bebas of the DATE/PLACE stamps (#A81A1A, alpha 18, growing):
   a note ('ONE BOMB', '130,000 PEOPLE') huge in the centre (fit 1600 px, <= 260); a name bottom left (<= 150) with
   the role small in white under it. No white text with a red underline, no yellow bar. Prompt for other bots:
   D:/ytb_bots/styles/PROMPT_stamps_ww2.md.
4. WORDLESS PARTS SHORT (the defaults now): title card >= 2.5 s (was 4.5), chapter stamp 2.0 s (was 3.2), outro 6 s
   (was 12: the end screen goes over the last seconds), silent FILM beats 5-8 s (were 10-20; papers keep one page,
   quotes and period recordings stay).
5. WRITING: chapter sentence 1 = a TURN or a PROBLEM ('But...'), never 'and then'; every chapter follows one named
   person and what he stands to lose (autostory's prompt says so).
check(): soft on the old intro, `pre` > 4 s, a silent beat > 8 s, no voice No. 3, a last intro line restating the title;
hard without the speech (pre or the intro beat). autostory writes this format (its speech = the intro beat).

## INTRO (Andrii, Nov 15: 'candidate 2' chosen) - HARD RULE (changed by the NEW FORMAT above, Nov 23)
Model: HISTORY 'The Minutes that Changed World War II' (WWII with Tom Hanks), first 75 s analysed second by second.
Built for B-29: `docs/intro/cand2_b29.json` (47 s); `python tools/intro_render.py <story or candidate>` renders only
the intro through longform's own code. Maket A (`docs/intro/maket_a_b29.json`, a 30 s summary) is archived.
1. `pre` (~12-15 s, NO narrator) = the story's most famous MOMENT as it happens, on archive FILM, cuts of 2.5-3.5 s:
   - 2.6 s film + a big SFX (explosion_far), no words;
   - `stamp` ['AUGUST 6', '1945'] = the DATE in huge dark-red Bebas over the film (2.8 s, SFX on);
   - `stamp` ['HIROSHIMA'] = the PLACE the same way (3.0 s) + `hush`: from here the music and SFX fade to nothing
     in 0.5 s and the PERIOD SPEECH plays alone (`audio` {src, from, to} of `period_audio` {key: {file, credit}}),
     its source in small letters at the bottom (`source`: 'PRESIDENT TRUMAN · NEWSREEL, AUGUST 1945'), over 1-2 more
     film shots of the moment; the sound comes back 1 s before the narrator.
   - SPEECHES WHEREVER POSSIBLE (Andrii): a recording of the time about THAT moment (a president, a general, a
     radio flash, a newsreel narrator) from Wikimedia Commons / NARA, public domain only; credit it. LOOK at a
     spectrogram before cutting (ffmpeg showspectrumpic): newsreel files often open on 20+ s of noise (Truman's
     words start at 23.6 s of his file: the first cut was pure hiss). One sentence, 6-9 s. No speech found: keep
     the stamps and the SFX, no hush.
2. The narrator (chapter 0, mode action, ~5-6 sentences, ~30 s): sentence 1 names what was just seen ('The airplane
   is a B-29 Superfortress, the Enola Gay.'), then goes back: ONE sentence per main chapter, each a fact the video
   shows (the raid, the man, the cost, the crash); the key person enters with a portrait REVEAL (`reveal`
   [0.72, 0.26]: a slow tilt from the medals up to the face, one shot, never split) + the lower-third name; Bebas
   notes with the red underline on 1-2 of them, PLACE · DATE labels.
3. LAST LINE 'This is the entire history of <X>.' is said OVER THE TITLE CARD that shows it ('THE ENTIRE HISTORY OF
   / THE B-29 SUPERFORTRESS'): `title_on_last` (default on with `pre`); the pictures of chapter 0 stop where it
   starts; the card stays until 1.2 s after the voice (min 4.5 s).
Every sentence and stamp = a fact of the story's own text (check() warns on a missing `pre` / stamps / speech / last
line). autostory: Gemini gives `intro` {date, year, place} (must be in the article) -> `pre` on the cold open's own
pictures with the stamps (no film, no speech: those are hand-picked). Tried and dropped (Nov 14-15): the 'From... to
..., in N minutes' last line (longform.say_minutes stays for '{N}' in sentences), the speech under the explosions from
second 0 (Andrii: keep the explosions, the speech alone in the silence at the PLACE).

## VIDEO STANDARDS (Andrii, Nov 15, after the bot's own Korean War test: 'така якість недопустима') - HARD RULES
In the code: a video that breaks them is NOT made (make_video / check() stop the run; autostory tries the next
topic, up to 4).
1. A PHOTO NEVER LONGER THAN 10 s on screen (its closer crops count): plan() fills a sentence without a picture with
   the chapter's other pictures (aim 8 s); photo_holds() refuses the render otherwise.
2. A PERIOD SPEECH IN EVERY VIDEO (Entire War format): a KNOWN person (head of state, general, minister, famous
   reporter) speaking DIRECTLY about the topic, in the intro (`pre`, `period_audio` with `speaker`). By hand: Commons /
   NARA + a spectrogram. Bot: speech.py (Commons audio search, Gemini LISTENS: who, about the topic, the seconds of one
   6-9 s sentence; loudness/silence check). No speech = no video on that topic (searched before the script).
3. VARIETY + THE RIGHT INTRO (rule 3 of the proposals): a photo at most 2 times per video (PHOTO_USES); at least 6
   different pictures in every minute of narration (PER_MIN; a film's moments 5 s apart and maps count); autostory
   wants ~1 picture per 10 s of a chapter (its own subject photos fill first). The intro's DATE/PLACE stamps = the
   moment of sentence 1, of the topic itself (the Korean War test showed 'AUGUST 15 1945 / HIROSHIMA').
Proposed, NOT chosen by Andrii (Nov 15): forbidden picture types (drawings, text pages, scanned maps, colour after
1950) as a hard Gemini filter; shortening a too-long teaser instead of dropping it; his OK before an auto story is
published; 30 % archive film. NOTE: without the OK rule a passing auto story is published by the cron by itself.

## THE HISTORY REFERENCE: 7 CHANGES (Andrii, Nov 15: 'беремо всі 7') - HARD RULE for new stories
Reference analysed whole: `docs/reference/minutes_that_changed_ww2.md` (102 words/min, 3.8 s shots, 5 stamps,
~15 % second voices). In longform (on by default for stories with `pre`):
1. STAMP OPENS A CHAPTER instead of the 'PART II' card: chapter `stamp` ['SEATTLE', '1943'] / ['MIDWAY'] (its place
   or date, written in its sentence 1) huge in red over the chapter's film (not the picture of sentence 1), 3.2 s;
   no stamp = the chapter title in stamp style; sized to fit (fit()); `chapter_stamps: false` brings the cards back.
   YouTube chapters in the description stay.
2. SILENT BEATS: chapter `beats` [{"after": n, "shots": [{dur, film/file, sfx}]}] = after sentence n the narrator
   stops; film + music + SFX (+ low rumble in action) for 10-20 s; the chapter's voice is cut there and goes on
   after it (voice segments with off/aend/first). Every action chapter gets one. Words: 1,600-2,100.
2a. NEWSPAPERS IN THE SILENCE (Andrii, Nov 15, at 1:10 of the B-29 test: 'після слів про те що літак розбився немає
   озвучки - вставити вирізки з газет тих часів') - HARD RULE: a silent beat right after a NEWS EVENT (a crash, a
   sinking, a raid, a bombing, a surrender, a landing) shows 1-3 FRONT PAGES / CLIPPINGS OF THOSE DAYS ABOUT THAT
   EVENT, not just film: each a beat shot {"file": the scan, "focus": [x0, y0, x1, y1] = its headline in 0-1 of the
   page, "dur": 4-5, "sfx": "typewriter"} -> render_paper(): the whole page on its blurred copy, then an eased push
   into the headline (80 % of the shot, then it holds); NO red frame round it (Andrii, Nov 17: the push-in
   isolates the headline already); a page photographed on a table or a flag takes `trim` [l, t, r, b] (cut
   away, 0-1; `focus` stays in the WHOLE picture's 0-1, Pearl Harbor's Star-Bulletin). Sources: public domain only
   (Wikimedia Commons front pages, Library of Congress Chronicling America, Internet Archive; credit them). Find the
   headline box on a grid (the 'Plain Dealer Aug 7 1945' test: '125 Superfortresses Pound Naval Arsenal' =
   [0.37, 0.59, 0.71, 0.64]); LOOK at the frames. NEVER a headline with a slur of the time ('Japs' etc., common in
   1941-45 US papers): choose another headline of the page or another paper. No paper of that event found: the film
   beat as before. Tools: Commons search '<event> front page <year>'; LoC's APIs refused automated requests on
   Nov 15 (503 / 403): the bot's own finder for autostory is still to build.
3. SECOND VOICES: a beat with `audio` {src, from, to} (a period recording of `period_audio`, with `source`) or with
   `quote` {text, name, role} = a participant's words QUOTED IN THE ARTICLE word for word (check() facts), read by
   QUOTE_VOICE (en-US-ChristopherNeural) with the name plate. 2-3 per video.
4. PORTRAITS: a photo with a name plate is coloured (DDColor, else the warm tone) and a REVEAL tilt when tall.
5. THE CLOCK: the decisive battle told by the clock ('At 6:30 a.m.'), a shot `stamp` ['6:30 A.M.'] over it.
6. MAPS OF TWO SIDES: routes [i, j, 'red'|'blue', bend] (bend 0.15-0.3 = an arc); place `side`; maps across the
   date line show the Pacific (lon shifted), not the world.
7. THE ENDING: a quiet verdict ('This is a turning point.'); the debate question only in the pinned comment.
autostory: Gemini writes stamp / stamps / beat / quote per chapter, shape() keeps only what is in the sentence or
the article. Local test: `work/test7/final.mp4` (B-29 cut to 3 chapters).

## SFX KIT + OPENVERSE + EARS (Andrii, Nov 17: 3 repos analysed -> 'впроваджуй всі три по черзі')
1. SFX KIT (github.com/wyzowl/sfx-kit, CC0, code-made, 320 sounds with sync points): 24 of them in `sfx/kit/`
   (+ kit.json: sync, level). longform.accents() places them on the EDIT'S OWN MOMENTS by each sound's sync point
   (start = moment - sync): DATE / PLACE / chapter stamps = a riser into `cinematic-drum-big`; a clock stamp =
   `time-clock(-fast)`; the title card = `riser-2s-soft` into `boom-hit-strong`; a newspaper = `foley-paper-slide` +
   `mechanical-shutter-heavy` when the push-in lands; a portrait reveal = `whoosh-slow-soft`; a map with routes =
   `writing-pen-draw`. Teasers: `reverse-whoosh-short-strong` into the cliff cut, `bass-sub-drop-medium` under the
   glitch, `whoosh-medium-soft` as the thumbnail slides up. NOT used: the UI clicks, phones, notifications, money
   (modern). `L_ACCENTS=0` turns them off.
2. OPENVERSE (api.openverse.org, `openverse.py`; no key: 20/min, 200/day): autostory.pictures() adds pictures from
   it when Commons gives a chapter fewer than its sentences (Flickr Commons / LOC / national archives / Smithsonian;
   free licences only: PDM, CC0, CC BY, CC BY-SA, credited; Commons skipped; modern ones dropped by title/tags:
   museum, re-enactors, replicas, air shows, models, 1960+); a shot's file 'ov:<id>' (longform.commons_photo).
   Speeches: none there (Commons / NARA stay). SFX: `python tools/sfx_fetch.py <name> "<query>" "<description>"` =
   Freesound CC0 / PD recordings ranked by earshot -> sfx/ov/<name>.mp3 (shot "sfx": "ov/<name>"), credits in
   sfx/ov/openverse.json; first 7: morse_code, machine_gun, ship_horn, crowd_cheer, church_bells, prop_plane,
   ocean_waves. sfx/kit + sfx/ov are IN the public repo (CC0 / PD); Mixkit's sfx/ still comes from ww2-bot.
3. EARS (github.com/Leonxlnx/earshot, MIT; CLAP + AST on the CPU; `ears.py`): installed in its own venv
   (%USERPROFILE%/.earshot-venv, torch CPU), LOCAL only (the runner skips it). After every full render
   ears.listen(final.mp4): holes in the sound (> 1.5 s under -45 dB, ffmpeg, runs everywhere) + earshot's listening
   summary and sheet PNG (work/ears_sheet.png: LOOK at it before showing Andrii); a period speech cut that has no
   voice in it is reported (Truman's first cut was hiss); sfx_fetch ranks downloads by the description.

## THE THUMBNAIL STANDARD (Andrii, Nov 10: 'format 2, text 3') - HARD RULE
Every video's thumbnail = ONE PHOTO + WORDS (thumbs.py `photo` / house_photo): the story's most dramatic picture
full-bleed (colorized, or color 'tone' when DDColor gives odd colours), darkened at the top, vignette; 1-2 lines of
Bebas Neue in the top third, white with a black edge, the topic's NAME on a red box. The words = the NAME + ONE
concrete fact of the story that makes the viewer ask why/how, <= 5 words, not the title again (the old
format); The Entire War stories write the title in short instead ('HISTORY OF B-29 IN 13 MINUTES'):
'NOBODY CAME FOR INDIANAPOLIS', 'STALIN HID HITLER'S BODY', 'GÖRING CHEATED THE ROPE', 'THE CODE THAT WON MIDWAY',
'YAMATO: NO FUEL, NO PLANES'. Story field:
  "cover": {"file", "x", "y", "zoom", "color", "text": ["line 1", "line 2"], "key": ["NAME"], "note" (the fact),
            "variants": [<= 2 overrides for Test & compare: other text/key on the same picture]}
check(): hard without cover file + text; soft when no key word is in the text or > 5 words.
Why (video 'thumbnail notes', Nov 10): TV shows only the TOP HALF of a thumbnail in the feed (the 50% test);
titles shrink next to thumbnails, so the thumbnail must make the viewer ask/feel on its own; no clutter; one main
subject; A/B the words. The case file (Oct 28 - Nov 10, `case` / house_case) was dropped: on TV only paper and
the label showed, on a phone the captions and label were unreadable. Old styles stay in thumbs.py, not used.
The 4 videos released with the case file keep it on YouTube unless the new cover is set by hand in Studio.

## SHORTS FROM EVERY LONG VIDEO - STOPPED (Andrii, Nov 14: 'Зупини вихід шорт відео для вв2лонг, їх треба переробити')
`L_SHORTS=0` by default: no Shorts are made or uploaded, clips_for refuses. The 2 Göring Shorts scheduled for Nov 14
were held private (tools/yt_hold.py), not deleted. The old rule below is kept for history.

## PROMO TEASERS (Andrii, Nov 15: 'обираю твій тизер; на один лонг - два тизера') - HARD RULE
The Shorts are ADS for the long video: 2 TEASERS per long video, each <= 15 s (promo.py refuses longer), each from a
DIFFERENT chapter (not the intro): the most surprising fact of that chapter told in 3 short narrator sentences
(present tense, facts of the story), CUT BEFORE THE ANSWER. Samples: `docs/promo/b29.json` (+ `*_src.json`):
'STALIN KEPT 3 B-29 BOMBERS' (PART V, 'WHAT DID HE BUILD?', 14.9 s), 'NO GUNS ON THE B-29?' (PART VII, LeMay
revealed, 'DID IT WORK?', 13.4 s), 'THE B-29: A BOMBER ON FIRE' (PART III, '150 BOMBERS IN 5 WEEKS. HOW?', 14.6 s).
- Source: a 16:9 piece rendered by `python tools/intro_render.py docs/promo/<x>_src.json` (story + 3 sentences +
  their shots, `title_on_last: false`; a person enters with `reveal` starting near the face so it shows in time);
  `cp work/captions.srt work/promo/<x>_src.srt`; cut from 0 to the voice's end (~10-12 s).
- THE SHORTS DESIGN (Andrii, Nov 15: 'хай відтепер шортс виглядають саме так' = the B-29 teasers, model
  `work/promo/b29_d_seattle.mp4`): `python promo.py docs/promo/<long>.json` -> 1080x1920, the 16:9 frame whole in the
  middle on its blurred copy; TOP WORDS 2 lines ('|' = new line) in the long video's STAMP font (Bebas Neue 150, no
  edge, slightly see-through, soft shadow) in WHITE, the topic's NAME in the stamps' RED (`key`, written without
  '?' or ':'); captions of up to 3 words in the same white Bebas with a dense shadow; then a 3 s END CARD: the frame
  dark + blurred, the long video's OWN THUMBNAIL in the middle, ABOVE it ONE hook (`cta`):
    number    {'big': '150', 'line': 'BOMBERS IN 5 WEEKS. HOW?'}  - a number of the answer, huge in red (the model);
    redacted  {'line': 'STALIN BUILDS THE', 'hidden': 'TU-4'}     - the answer blacked out, a red CLASSIFIED stamp;
    question  (`end`: 'WHAT DID HE BUILD?')                       - when the chapter has no number or name to hide;
    timestamp {'at': '6:18'}                                      - 'THE ANSWER: 6:18' (the chapter's time);
  the 2 teasers of one long video use 2 DIFFERENT hooks; under the thumbnail 'PART V · STALIN'S COPY' (where the
  answer is), 'FULL VIDEO · 13 MIN' (the minutes in red), 'LINK BELOW' + a red arrow down at YouTube's
  related-video link. Set 'Related video' = the long video in Studio BY HAND (no API).
- Dropped: the intro cut as a promo (A, Nov 15), the 25-60 s cuts of clips.py (Nov 10-14).
- CLIFFHANGER (Andrii, Nov 17: 'зацікавлювали, тримали інтригу і обривались переходом на лонг' -> 'беремо, зроби
  правилом') - HARD RULE: sentence 1 = the HOOK at second 0 (the stakes / the paradox, no date first: 'The largest
  seaborne invasion in history waits on one weather forecast.'); sentence 2 = the pressure rises ('The sea is too
  rough, and the next chance is two weeks away.'); sentence 3 = the ANSWER STARTS after a COLON ('Eisenhower gives
  his answer: the invasion goes ahead on 6 June.' / 'And its commander is a famous American general: George S.
  Patton.') and the narrator is CUT DEAD at its first syllable (promo.cliff_cut: the pause at the colon + 0.18 s,
  no fade); the caption shows the words before the colon + '...'; 0.3 s GLITCH (frozen frame, RGB split, noise,
  radio static); then the end card with the long video's thumbnail SLIDING UP. <= 30 words said (before the colon).
  check() is hard on a teaser without the colon; autostory drops one. `cliff: false` = the old ending.
  Model: `work/promo/v2_weather.mp4`, `v2_ghost.mp4` (D-Day, 13 s).
- AUTOMATIC (Nov 15): story field `promos` (2: id, chapter, 3 sentences <= 30 words, shots, top, key, cta, end,
  name; see promo.py). The run renders the 2 sources BEFORE the long video (promo.sources, L_INTRO_ONLY; the voice
  must end by 12 s, measured on voice00.mp3), the long, then the vertical teasers with its cover.png, real minutes and
  chapter times (promo.finish -> work/promo/*.mp4 + promos.json; in the dry-run artifact), uploaded after the long
  video: release +30 min and +3 h (promo.upload_all, stats 'promo': true). check() checks 2 teasers, 2 chapters,
  2 hooks, facts. autostory: Gemini writes them on the chapter's own pictures. Old video: workflow clips_for=<id> +
  story (+ clips_ny). `L_PROMOS=0` turns them off. The 'Related video' link is still set by hand in Studio.
## (old) SHORTS FROM EVERY LONG VIDEO (Andrii, Nov 10: 'the Yamato examples are ideal, keep this')
On the day a long video is released, 2 Shorts about it go out on the same channel: released +30 min and +3 h after
the long video (19:30 and 22:00 New York). clips.py cuts them from the rendered final.mp4 at the sentence times of
captions.srt (same voice, music, SFX): 1080x1920, the whole 16:9 frame in the middle on a blurred copy of itself,
2-5 words on top with the topic's NAME on red (Bebas), burned captions of up to 3 words under the picture, cut at a
CLIFFHANGER (sentence end just before the payoff), then 3.2 s of the last frame frozen, blurred and dark with
'FULL VIDEO / ON THE CHANNEL' and a low rumble; -14 LUFS. Story field (each clip inside ONE chapter, 50-150 words):
  "clips": [{"from": [chapter, sentence], "to": [chapter, sentence], "title": "YAMATO'S LAST MISSION",
             "key": ["YAMATO'S"], "name": "the Short's YouTube title (a fact)"}]
Short 1 = the cold open without 'This is the story of'; Short 2 = the most dramatic run of another chapter.
Yamato: cold open 1-5 (ends 'futile and wasteful'), 'Two Hours' 1-8 (ends 'stuck in a turn'); Midway: cold open
1-5, 'Station HYPO' 1-6 (ends before 'AF was short on water'). autostory: Gemini picks them ('shorts').
The upload: description = first sentence + 'Full video: <title>' + its link, #shorts; stats format 'short' with
'long': <id>. YouTube's 'Related video' link (Short -> long video) is NOT in the Data API: set it by hand in Studio.
Workflow input clips_for=<long video id> + story = only the Shorts of a long video already uploaded.
`python clips.py story.json` = local test from work/final.mp4 + captions.srt of THAT story.

## THUMBNAILS (research Oct 28: top 12 + 4 weakest long videos of 10 WW2 channels, yt-dlp lists + i.ytimg.com)
Channels: Mark Felton 2.4M subs (top 10M), Yarnhub 3.4M (33M), Simple History 5.1M, The Operations Room 1.45M
(14M), Dark Docs 1.2M (9.1M), Baz Battles 725k, History Hustle 313k, Kings and Generals, The History Guy, WW2TV.
- Hits are COLOUR: colorized archive photos (Felton, History Hustle, Dark Docs), 3D renders (Yarnhub), cartoons
  (Simple History). Grey = weak: Baz Battles' grey 'INDIANAPOLIS' got 90k vs 2-10M for its others.
- ONE clear subject, big: a face close up looking out (Himmler, Hitler, Goebbels), a group of faces with emotion
  (Soviet women POWs 10M, German POWs 2.6M), or the machine in action (Yarnhub: one plane/ship/tank, fire, smoke).
- Almost NO text: Felton, Dark Docs, Yarnhub, Simple History none; History Hustle a 2-4 word tag on a box; The
  Operations Room / Baz Battles the battle NAME only (their brand: maps). Never a sentence; the title says it.
- Felton's split: person | person (King | Saddam) or person | object (Heydrich | his dagger), thin seam.
- Dark Docs: red circle + fat red arrow on the one detail (the face, the burning tank, the man in the field).
- Weak ones: obscure objects (Felton's swords/medals 67-124k), busy compositions, grey.
- BUILT: story `thumbs` (max 3 = YouTube Studio 'Test & compare'): panels [{file, x, y, zoom, trim, color: true |
  'tone' | false, contrast, saturation}], widths, circle [cx, cy, rx, ry], arrow [x1, y1, x2, y2] (0-1 of 1280x720),
  tag (red box), flags. Pictures colorized (DDColor; when it gives up: S.warm_tone), upscaled (Real-ESRGAN),
  graded vivid (contrast 1.15, saturation 1.3), vignette. The bot uploads cover.png; cover_2/cover_3 go into the
  Studio test by hand (no public API for it). `python longform.py thumbs story.json` = only the thumbnails.
- Indianapolis: 1 survivors colorized + red circle/arrow (the strongest), 2 the ship colorized + 'NOBODY CAME' tag +
  US flag, 3 McVay | Hashimoto split (warm tone: DDColor gave McVay no colour and washed out the 303 px Hashimoto).
  `portrait: true` in colorize crops to the face when DDColor fails: don't use it for split panels.

## CLICKBAIT (research Oct 28: 11 channels outside the WW2 niche where clickbait works best)
Fern 5.6M (top 20M), MrBallen 11.3M (24M), JCS 5.6M (67M), The Infographics Show 15.5M, Magnates Media 1.9M (12M),
Barely Sociable 1.4M (13M), Wendigoon, OverSimplified, The Armchair Historian 2.5M (8.4M, WW2), History Scope.
- Fern: case board (corkboard, pinned photos, red strings, agency seals, red 'WANTED' stamp); rim-lit portrait with
  the antagonist dark behind + a question on a red box ('WORSE THAN HITLER?' 11M); one object + its NAME ('TSAR
  BOMBA', 'UNABOMBER'); red circle + red words ('CARTEL BOSS'). Weak: 'THEN/NOW', 'WHY?' + object.
- MrBallen: his reaction face + fat red arrows at the anomaly, CCTV/VHS frames (REC, timestamp). Weak: cute titles.
- Infographics: 2-3 words of STAKES on top ('NO ESCAPE', '23,000 FEET DOWN', 'TOTAL COLLAPSE'), a frightened face.
  Weak: episode-like labels ('OPTION #3', 'DAY #412', 'NIGHT #99').
- Magnates: hyper-saturated, fire/money/blood, 'DARK TRUTH'. Barely Sociable: near-black, ONE object, a handwritten
  question ('WHO IS HE?'); its weak ones are generic icons.
- Data (associations, not causes): Eden (507k videos): text on 86.6% of breakout thumbnails, text-free 25% more
  common among underperformers; a study of 1,043 channels: channels > 2M subs go text-free on 32% (smallest band
  19%) and use arrows less (9% vs 15%) - big channels can skip text, a new channel should not; vidIQ (500
  breakouts): faces on 69% of all, 80% of the top 50. YouTube's Test & compare picks the WINNER BY WATCH TIME
  SHARE, not CTR: a promise the video doesn't keep loses -> every word/stamp must be a fact of the story.
- NEW (none of the WW2 channels does these): `thumbs.py` styles case (Fern board on a 1945 manila file, polaroids,
  pins, strings, rubber stamp), glow (U2-Net-p cut-out, ~4.6 MB, red rim light, the other side huge and dark, red
  box question), mystery (pool of light on black, Permanent Marker question), headline (Infographics stakes, one
  key word on red). Fonts: Bebas Neue (OFL), Permanent Marker + Special Elite (Apache-2.0) in fonts/.
- Indianapolis Test & compare set (story `thumbs`): 1 '4 DAYS ADRIFT' over the colorized survivors, 2 McVay rim-lit
  + Hashimoto in the dark + 'SCAPEGOAT?', 3 case file with 'GUILTY' (true: convicted Nov 1945). `thumbs_more` keeps
  the earlier circle/arrow, ship+tag, split and the mystery one. `python longform.py thumbs story.json` renders all
  (cover.png ... cover_7.png).
- CASE variants (Oct 28, Andrii liked the case board): `board` manila | cork | desk (night lamp), `notes`
  (Permanent Marker, red, rotated), `circles` (hand-drawn), `arrows` (curved marker), `strikes`, `headline`.
  Story list `thumbs_case`: 1 cork, 2 GUILTY struck out + 'EXONERATED 2000', 3 night desk + Hashimoto circled 'NO
  WARNING', 4 web of blame (ship, the Navy, I-58, survivors -> McVay) + 'WHO WAS TO BLAME?', 5 'HE TESTIFIED'
  (Hashimoto at the court-martial). All facts of the story. `python longform.py thumbs story.json thumbs_case`.
- Ideas not built yet: the channel host's reaction face (MrBallen; we have no host), CCTV/REC framing for archive
  film stills, a recurring brand element (Fern's board is recognisable at a glance: our 1945 file could be ours).

## Plan
1. Repo skeleton: copy shared helpers from ww2-bot (voice, respell, Commons/IA download, dHash, upscale, upload,
   stats, retention) into `common.py`; `longform.py` = story -> 16:9 video; music/, sfx/, map/ copied.
2. First story by hand (a topic that is a hit as a Short already: Indianapolis 25k, Bormann, Göring) -> sandbox
   render with Kokoro -> Andrii watches.
3. Workflow `long.yml`: cron 3x/week, dry_run -> preview branch (video > 100 MB -> Actions artifact instead),
   publish_preview, stats_only.
4. New channel OAuth (`tools/auth_secrets.py`, Andrii runs once), secrets in ww2-long.
5. Daily story task + retention learning after ~10 videos.
