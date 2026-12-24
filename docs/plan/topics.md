# Topics and formats plan (research, 4 Dec 2026)

Data: public only (yt-dlp flat lists of channel `/videos` tabs with approximate upload dates, YouTube search, Google
suggest; User-Agent ResearchClient/1.0). 35 channels, the 220 newest uploads each; kept only LONG videos (> 8 min)
uploaded 7-365 days ago. Each video's views are divided by its channel's median views over the same period
(= multiplier; 1.0x = normal for that channel). 2,051 long videos, 914 of them WW2 by title. Limits: views are rounded
(82K), dates approximate (months), regex title tags are rough, small channels make huge multipliers. So the MEDIAN
multiplier of a cluster and the share of videos at 2x or more mean more than the single top numbers.
Raw files (scratchpad, not in the repo): rows.json, analysis.txt, clusters.txt, channels.txt, demand.txt.

> **24.12.2026: ваги форматів і порядок тем — у [performance.md](performance.md) (перегляд раз на 15 днів) і [schedule.md](schedule.md).
> Де вони розходяться з цим файлом (4.12), діють вони.** F5 «How Every X Died» тепер ДОВЕДЕНИЙ формат, не тест.

## (a) Findings

### Our own channel (public view counts, 4 Dec)
| Format | Videos | Views |
|---|---|---|
| The ENTIRE History of X in N Minutes | B-29 194, D-Day 110, Kamikaze 108, Sherman 104, U-boats 35, Dunkirk 23, Tiger 21 (6 days), Liberty 13, Pearl Harbor 13 | median **35** |
| Named one-story ('Name: what happened') | Göring 20, Hitler 14, Ratlines 11, Kelley 8, Deadlight 9, Midway 9, Yamato 9, Indianapolis 6, Gustloff 5 | median **9** |

The Entire War format does ~4x better than named stories here. Machines are the best (B-29, Sherman, Kamikaze);
the sea disasters (Gustloff 5, Deadlight 9) and trials (Kelley 8, Ratlines 11) are the weakest. Impressions are
the bottleneck (CTR ~3 %): browse/suggested traffic came only to B-29 and D-Day.

### The Entire War (9.6k subs, our model): the title shape matters more than the topic
- Short clean title 'The ENTIRE History of the X in N Minutes' / 'The X War Explained in N Minutes':
  Vietnam 985k (41x), Korea 291k (12x), Afghanistan 110k, Afrika Korps 108k, Luftwaffe 105k, Huey 50k.
- A long sentence title + '| Explained in 17 Minutes' on the SAME kinds of topic: Tiger 25k, Sherman 24k,
  U-boats 37k, Kamikaze 10k, Stalingrad 1.5k, Italian Army 1.3k.
- The biggest hits are WHOLE WARS / whole armies. Same pattern elsewhere: Unknown Frequencies 'The ENTIRE History
  of WW2 Explained' 2.5M (6.9x), Historically 'The ENTIRE History of ROME' 11M (3.4x).
- Rule: keep the title short and clean, and for a whole-war or whole-army topic make it as big as it can be.

### Title formats across all WW2 long videos (median multiplier, n, share >= 2x)
| Format / title pattern | Median | n | >= 2x | Examples (titles as data) |
|---|---|---|---|---|
| Last days / final 24 hours / minute by minute | **3.27x** | 18 (7 ch) | 56 % | 'Color Footage: Witness the Final Days of Nazi Germany' 30x; 'Hiroshima A-Bomb: Minute-By-Minute Account' 23x; 'Bismarck's Last 24 Hours' 16x |
| UNCENSORED / rare footage / in colour | 3.00x | 59 (8 ch) | 56 % | '3 Hours Of Uncensored WW2 Footage' 809x; 'Downfall of the Third Reich: UNCENSORED' 102x; '1945: The Brutal Truth About the End of WWII' 60x. NOT for us: 1-3 h compilations, dead bodies |
| The Man / General Who... / 'so dangerous' | 2.07x | 9 (5 ch) | 56 % | 'The German Major Who Saw D Day First' 448x; 'Hitler Called Him the Most Dangerous Man in the World' 9x; 'The Man Who Taught America True Violence' 22x (Dark Docs: 6 of its top 7 use this shape) |
| Last stand / holdouts | 1.95x | 6 (4 ch) | 50 % | 'Holdouts: The 36 WWII Pockets That Kept Fighting' 14x (6M); 'Wake Island: The Last Stand That Stunned Japan' 2.7x (19M) |
| German / Japanese perspective | 1.40x | 25 (1 ch) | 40 % | 'THE ENTIRE World War II From The JAPANESE Perspective' 21x; 'The COMPLETE Battle of Kursk From the Waffen-SS Perspective' 24x |
| What Happened to X (after the war) | 1.20x | 18 (4 ch) | 39 % | 'What Happened to German Soldiers Who Refused to Execute Civilians' 20x; 'What Happened to the 10 MILLION German Soldiers when WWII ENDED?' 20x; 'How Did Germany Get Rid of the Nazis after the End of WWII?' 53x |
| When X - he Y (one man's feat, dash title) | 1.07x | 70 (2 ch) | 36 % | 'Germans Captured Him - He Laughed, Then Killed 21...' 2952x; 'When Germans Cut His B-17 in Half at 24,000 Feet' 19x. Two channels only, swings wildly |
| ENTIRE / complete history / explained | 1.02x | 58 (10 ch) | 36 % | mixed WW2 set; see The Entire War note above for the clean-title effect |
| Why X... | 1.01x | 43 | 26 % | 'Why the Americans were so feared by The Japanese' 15x (Simple History) |
| How Every X Died | 0.95x | 12 (1 ch) | 33 % | 'How Every Major Nazi General Died' 12.6x (3.3M), 'How History's Most Wanted Died' 10.7x |
| Ship sunk / sinking | **0.58x** | 14 | 21 % | only 'Sink The Bismarck: The Final 24 Hours' works (15x); plain sinking stories are below normal |

### Topics (WW2 long videos, median multiplier)
| Topic cluster | Median | n | Note |
|---|---|---|---|
| Footage compilations | 2.80x | 60 | off-format for us |
| End of the Reich / last days / disasters | 1.47x | 69 | 1945, Berlin, the bunker, post-war Germany: World at War 57-60x, Felton 'Eagle's Nest' 4.8x |
| Battles / operations | 1.20x | 140 | Anthropoid 9.7x (4.7M), 'How Patton Won the Most Pivotal Tank Battle' 29x, Peiper 2.3x |
| Trials / crimes / aftermath | 1.19x | 66 | Nuremberg psychiatrist titles 15-20x (Der Kommandant) back our Kelley idea, but our own titles flopped |
| Machines / weapons | 1.02x | 184 | low median, high ceiling: Blue Paw Print 'Inside the Sturmtiger' 8M, Schwerer Gustav 6.5M, Maus, T-34, Stuka; World War Two's 'Nazi Rearmament' (Panzer IV, StuG, Stuka, 88, MG 42) all 2.1-3.5x; History Guy 'B-32' 11x |
| Person's fate / feats | 1.00x | 163 | strong only with the 'The Man Who...' title shape |
| Nazi leaders / Hitler's private world | 1.00x | 183 | crowded |
| Eichmann / hunt for Nazis | weak | - | Battle Guide 'Capture of Adolf Eichmann' 0.06x, 'Hunting Eichmann' 0.04x; our Ratlines 11 |
| US strikes back after Pearl Harbor | high | - | Yarnhub 'When the US Hit Tokyo After Pearl Harbor' 20M (2.8x), Wake Island 19M (2.7x); Ops Room 'Doolittle Raid' 1.4x, 'Tokyo, Operation Meetinghouse' 2.0x |

### Demand probe (YouTube search '<topic> documentary', median views of the top 10 long results)
Highest: Simo Häyhä 3.5M, Auschwitz liberation 2.8M, B-17 2.8M, Battle of Berlin 2.6M, Red Army 2.5M, Mengele
2.3M, Waffen-SS 2.1M, King Tiger 2.0M, P-51 2.0M, Leyte Gulf 2.0M, Samar/Taffy 3 1.9M, Easy Company 1.7M, Kursk
1.7M, Barbarossa 1.3M, Unit 731 1.3M, Me 262 1.2M, Bastogne 1.2M, T-34 1.2M, Guadalcanal 1.1M.
Low (< 0.1M): Leopoldville, Rohna, Bari, Lancastria, Cap Arcona, Exercise Tiger, Port Chicago, Juneau, Glenn Miller,
Lord Haw-Haw, Navajo code talkers, Higgins boat, Night Witches. This matches the 'sea disasters are weak' signal.

### What is current (next 60 days and media)
- Anniversaries: 5 Dec Moscow counter-offensive (85th) · **7 Dec Pearl Harbor 85th** · 8-23 Dec Wake Island (85th)
  · 9 Dec Patton's crash, 21 Dec his death (81st) · 10 Dec Prince of Wales and Repulse (85th) · 15 Dec Glenn Miller
  vanishes · **16 Dec Battle of the Bulge** · 17 Dec Malmedy · 20 Dec Stigler-Brown incident · 22 Dec 'NUTS' at
  Bastogne · 24 Dec Leopoldville · 25 Dec Fall of Hong Kong (85th) · 26 Dec Battle of North Cape (Scharnhorst) ·
  1 Jan Operation Bodenplatte · 3 Jan Lord Haw-Haw hanged · 13 Jan Operation Drumbeat (85th) · 17 Jan Monte
  Cassino · **20 Jan Wannsee (85th)** · 27 Jan Leningrad freed / **Auschwitz liberated** (Holocaust Remembrance Day)
  · 30 Jan Cabanatuan raid · **2 Feb Stalingrad surrender** · then 13 Feb Dresden, **15 Feb Fall of Singapore
  (85th)**, **19 Feb Iwo Jima**.
- Media 2026: 'World War II with Tom Hanks' (History, 20 parts, May-Jul 2026); 'Lucky Strike' (Battle of the Bulge
  film, June 2026); 'Pressure' (D-Day film, Brendan Fraser); 'Band of Brothers: Legacy' (HBO Max, 9 Sep 2026, the
  series' 25th anniversary: Easy Company / 101st / Bastogne); games: Sudden Strike 5, Theatre of War: Rearmed
  (9 Dec), Company of Heroes Definitive Edition. YouTube suggest for 'ww2 christmas' gives 'christmas truce',
  'christmas eve'; 'why the germans' gives 'feared patton', 'feared the americans'.

## (b) Formats, ranked

| # | Format (title pattern) | Structure note | Genre | Why | Risk |
|---|---|---|---|---|---|
| F1 | **The ENTIRE History of the <X> in N Minutes** / **The <War> Explained in N Minutes** | current NEW FORMAT, 12-14 min, 7-9 chapters; keep the title CLEAN and short (no sentence before it) | 1 machines + armies + whole battles/wars | our best (median 35 vs 9); The Entire War 4.5-41x with clean titles, 0.1-1x with sentence titles | The Entire War does the same topics; whole-war topics need wide film coverage |
| F2 | **The Last 24 Hours of <ship / city / army>** / **The Final Days of <X>** | the clock format (HISTORY change 5): a time stamp per chapter, one day or one week told hour by hour, the end in the cold open | battles, sea (replaces the plain sea disaster) | best median of all patterns (3.27x, 56 % at 2x+) across 7 channels; it fits our stamps | Bismarck was done twice in the last 30 days (War Stories, Timeline): wait until spring |
| F3 | **The <Man / General / Pilot> Who <paradox>** | one person, our jurgen-style one-story video, but the title leads with the paradox, the name goes in the thumbnail | person (new genre 4) | 2.07x median; Dark Docs uses it for 6 of its top 7; our 'Name: subtitle' titles got 5-20 views | small sample; must stay 100 % fact |
| F4 | **What Happened to <X> After the War** | aftermath: 1945 -> the fate; 'where are they now' ending | 3 trials and post-war secrets (re-titled) | 1.20x median, outliers 20-53x; one question title and no unknown names | the hunt-for-Nazis topics are weak (Eichmann 0.04-0.06x) |
| F5 | **How Every <Hitler's General / Nazi Leader / ace> Died** | an ensemble countdown, 8-12 people, 1 min each, a portrait reveal per person | 3 | Brofessor Stein 12.6x (3.3M) on Nazi generals | one channel only; many portraits needed (Commons has them) |
| F6 | **The Last Stand of <X>** / holdouts | a siege counted in days, the end promised in the cold open | battles | 1.95x; Calum's holdouts 6M, Yarnhub's Wake 19M | few topics with PD film |

Dropped: footage compilations / 'UNCENSORED' (1-3 h, dead bodies break our rules), plain 'Why X' and 'How X'
(about 1x), plain ship-sinking titles (0.58x).

## (c) Backlog (ranked by expected interest; not done or in work)
Score 1-10 = demand probe + competitor outliers + our own results by format + anniversary + how doable it is.
Film: NARA / Signal Corps / USN / USMC / Universal Newsreel / Wochenschau on IA / Soviet newsreels (PD-Russia on
Commons) / British MoI (Crown copyright expired). Speech = a period recording idea, still to be found and checked by
spectrogram. Release a dated topic 1-3 days BEFORE its date.

| # | Topic | Format | Genre | Date hook | Film / speech | Score |
|---|---|---|---|---|---|---|
| 1 | The ENTIRE History of the Battle of the Bulge | F1 | battle | 16 Dec (release 14-15 Dec); 'Lucky Strike' film | film: likely (Signal Corps Ardennes, Universal Newsreel Jan 1945) · speech: Eisenhower / newsreel narrator, Churchill 18 Jan 1945 (check) | 9.5 |
| 2 | The ENTIRE History of the 101st Airborne ('Screaming Eagles', NUTS at Bastogne) | F1 | army | 22 Dec 'NUTS'; Band of Brothers 25 yrs | film: likely (Normandy drops, Market Garden, Bastogne) · speech: Eisenhower's D-Day order (audio exists) | 9 |
| 3 | The ENTIRE History of the B-17 Flying Fortress | F1 | machine | - (B-29 is our best video) | film: very likely (Wyler's 'Memphis Belle' 1944, USAAF) · speech: FDR / Eaker / newsreel | 9 |
| 4 | The ENTIRE History of the Battle of Stalingrad | F1 | battle | 2 Feb surrender (release 31 Jan) | film: likely (Wochenschau, Soviet newsreels, Capra 'Battle of Russia') · speech: Göring's 'Thermopylae' radio speech 30 Jan 1943 | 9 |
| 5 | The ENTIRE History of the Doolittle Raid / 'When America Hit Tokyo' | F1 | machine/battle | Pearl Harbor 85th week; 18 Apr | film: likely (B-25s off USS Hornet, USN) · speech: FDR 'Shangri-La' / fireside chat 28 Apr 1942 (check) | 8.5 |
| 6 | The ENTIRE History of the Mitsubishi Zero | F1 | machine | 7 Dec (Pearl Harbor 85th) | film: likely (Japanese newsreels, NARA film of the captured Akutan Zero) · speech: Tojo radio 8 Dec 1941 / Imperial rescript (check) | 8.5 |
| 7 | The Strange Death of General Patton | F3 | person/secret | crash 9 Dec, death 21 Dec 1945 | film: likely (Patton newsreels) · speech: Patton's own recorded 1945 homecoming speech (newsreel) | 8.5 |
| 8 | The ENTIRE History of the Red Army in WW2 | F1 | army | 23 Feb Red Army Day | film: likely (Soviet newsreels, Capra) · speech: Stalin 7 Nov 1941 parade speech | 8.5 |
| 9 | The Final Days of Berlin, 1945 | F2 | battle | 16 Apr-2 May | film: likely (Soviet newsreel, last Wochenschau Mar 1945 with Hitler) · speech: Goebbels' last broadcasts Apr 1945 | 8.5 |
| 10 | The ENTIRE History of Iwo Jima | F1 | battle | 19 Feb (82nd) | film: very likely (USMC colour film, Genaust flag raising) · speech: newsreel / Forrestal (check) | 8.5 |
| 11 | The Winter War Explained in N Minutes (Simo Häyhä in it) | F1 | war | 30 Nov 1939 - 13 Mar 1940 | photos: excellent (Finnish SA-kuva on Commons) · film: some · speech: Molotov radio / Finnish newsreel (check) | 8 |
| 12 | The ENTIRE History of Operation Barbarossa | F1 | battle | 22 Jun | film: likely · speech: Molotov's 22 Jun 1941 radio speech | 8 |
| 13 | The ENTIRE History of the T-34 | F1 | machine | - | film: likely (Soviet, Wochenschau) · speech: Stalin | 8 |
| 14 | The ENTIRE History of the Me 262 | F1 | machine | Jul | film: likely (Wochenschau, USAAF captured jets) · speech: Göring (check) | 8 |
| 15 | The ENTIRE History of the US Marines in WW2 | F1 | army | Iwo Jima Feb | film: very likely (USMC combat film, 'With the Marines at Tarawa') · speech: FDR / Nimitz newsreel | 8 |
| 16 | The ENTIRE History of the King Tiger | F1 | machine | after Tiger's results | film: likely (Wochenschau) · speech: Wochenschau narrator / Speer | 8 |
| 17 | The German Ace Who Spared a B-17 (Stigler-Brown) | F3 | person | 20 Dec 1943; Christmas | film: B-17 footage likely · speech: none of the two men (period) -> Göring / newsreel | 8 |
| 18 | What Happened to Hitler's Scientists (Operation Paperclip) | F4 | post-war | after V-2 (5 Dec) | film: likely (NARA) · speech: von Braun recordings (NASA, PD) | 8 |
| 19 | The ENTIRE History of the Battle of Kursk | F1 | battle | Jul | film: likely · speech: Hitler / Soviet newsreel | 8 |
| 20 | The Worst Disaster in British History: the Fall of Singapore | F3/F2 | battle | 15 Feb (85th) | film: Japanese newsreel, Commons photos (Percival surrender) · speech: Churchill broadcast 15 Feb 1942 | 8 |
| 21 | The ENTIRE History of the P-51 Mustang | F1 | machine | - | film: likely (USAAF) · speech: newsreel / Arnold (check) | 8 |
| 22 | The Destroyers That Charged Yamato (Battle off Samar) | F3/F6 | sea/battle | 25 Oct | film: likely (USN film of Gambier Bay under fire) · speech: MacArthur 'I have returned' 20 Oct 1944 | 7.5 |
| 23 | The ENTIRE History of the Battle of Britain | F1 | battle | Jul-Oct | film: likely (MoI films) · speech: Churchill 'so much owed' (recorded version, check) | 7.5 |
| 24 | How Every Major Nazi Leader Died | F5 | 3 | - | photos: many portraits; film: ADC Nuremberg (have) · speech: Göring at the trial (have) | 7.5 |
| 25 | The Last Hours of the Scharnhorst (Battle of North Cape) | F2 | sea | 26 Dec | film: Wochenschau (Channel Dash) · speech: Wochenschau narrator | 7.5 |
| 26 | The Last Soldiers of WW2 (Japanese holdouts, Onoda) | F6 | post-war | Onoda Mar 1974 | film: 1944-45 Japanese newsreels; 1974 film not PD · speech: Hirohito's surrender broadcast (the order they never heard) | 7.5 |
| 27 | The ENTIRE History of the Stuka | F1 | machine | 1 Sep | film: likely (Wochenschau) · speech: Hitler 1 Sep 1939 | 7.5 |
| 28 | Hitler's Super Gun (Schwerer Gustav) | F1 | machine | Sevastopol Jun | film: some Wochenschau · speech: Hitler / Krupp (check) | 7.5 |
| 29 | The Man Hitler Feared (Rommel's forced suicide) | F3 | person | 14 Oct | film: Wochenschau Rommel · speech: Rommel's own 1942 Berlin press words (Wochenschau) | 7.5 |
| 30 | The ENTIRE History of the Siege of Leningrad | F1 | battle | 27 Jan 1944 lifted | film: Soviet newsreels · speech: Soviet radio / Zhdanov (check) | 7.5 |
| 31 | The Assassination of Heydrich (Operation Anthropoid) | F3 | person/op | 27 May | film: Wochenschau (funeral) · speech: Heydrich / Hitler at the funeral (check) | 7.5 |
| 32 | The ENTIRE History of Okinawa | F1 | battle | 1 Apr | film: very likely (USN / USMC) · speech: Truman / Buckner newsreel | 7.5 |
| 33 | The ENTIRE History of Guadalcanal | F1 | battle | 7 Aug / 9 Feb | film: likely · speech: FDR / newsreel | 7.5 |
| 34 | The ENTIRE History of Operation Market Garden | F1 | battle | 17 Sep | film: likely · speech: Montgomery / newsreel | 7.5 |
| 35 | The Man Who Was Never Found (Glenn Miller) | F3 | person/mystery | 15 Dec | film: AAF band film · speech: Miller's own AAF broadcasts (US gov) | 7 |
| 36 | What Happened to Joachim Peiper (Malmedy and the trial) | F4 | 3 | 17 Dec | film: Dachau Malmedy trial film (NARA) · avoid the massacre images (bodies) · speech: newsreel | 7 |
| 37 | The Voice of Germany They Hanged (Lord Haw-Haw) | F3/F4 | 3 | 3 Jan 1946 | film: limited · speech: his own broadcasts (check rights) · pair with Tokyo Rose | 7 |
| 38 | The ENTIRE History of the Spitfire | F1 | machine | - | film: likely (MoI) · speech: Churchill | 7 |
| 39 | The ENTIRE History of the Panther | F1 | machine | Kursk Jul | film: Wochenschau · speech: Guderian / Hitler (check) | 7 |
| 40 | The Last 24 Hours of the Tirpitz | F2 | sea | 12 Nov | film: RAF Tallboy film, Wochenschau · speech: newsreel | 7 |
| 41 | Rudolf Hess: The Man Who Flew to Scotland | F3 | person | 10 May | film: Wochenschau (Hess speeches) · speech: Hess' own speeches | 7 |
| 42 | The ENTIRE History of the USS Enterprise ('Big E') | F1 | machine | 7 Dec (her planes flew in that morning) | film: likely (USN) · speech: Halsey / FDR | 7 |
| 43 | The Last Hours of Prince of Wales and Repulse | F2 | sea | 10 Dec (85th) | film: Atlantic Charter meeting on board (NARA) · speech: Churchill broadcast (check) · low search demand | 6.5 |
| 44 | Tokyo's Deadliest Night (Operation Meetinghouse) | F2 | battle | 9-10 Mar | film: B-29 film we have · speech: LeMay (check) · overlaps B-29 | 6.5 |
| 45 | What Happened to Josef Mengele | F4 | 3 | 7 Feb (death 1979) | photos only · speech: none known -> Nuremberg doctors' trial audio (check) · our Nazi-hunt videos are weak | 6.5 |
| 46 | The Christmas Eve Sinking the Army Kept Secret (Leopoldville) | F3 | sea/secret | 24 Dec | photos only · speech: Bulge newsreel · low demand: TEST only | 6 |
| 47 | The ENTIRE History of the Battle of Monte Cassino | F1 | battle | 17 Jan | film: likely · speech: newsreel | 6.5 |
| 48 | Unit 731: The Deal That Buried It | F4 | 3 | Khabarovsk trial 25-30 Dec 1949 | film: Khabarovsk trial (check) · graphic, ads risk | 6 |
| 49 | Wannsee: The 90-Minute Meeting | F4 | 3 | 20 Jan (85th) | photos of the villa / minutes only · sensitive | 5.5 |
| 50 | The Fall of Hong Kong ('Black Christmas') | F6 | battle | 25 Dec (85th) | film: Japanese newsreel (check) · speech: Churchill (check) | 5.5 |

Skip for now: Auschwitz as a topic (no bodies rule, sensitive; high demand), Waffen-SS (ads risk; if done, as
'What Happened to...'), the Kriegsmarine / Afrika Korps / Luftwaffe (The Entire War did them recently), Bismarck
(done twice in the last 30 days), Operation Drumbeat (overlaps U-boats).

## (d) Rotation rule (proposal for the daily bot)

Week = 14 slots (21:00 and 02:00 London). PROVEN ~70 % = 10 slots, TESTS ~30 % = 4 slots:
- 7 x F1 ENTIRE (3 machines, 2 armies/whole wars, 2 battles), 3 x F2 last hours / F6 last stand: proven.
- 4 tests a week, one each of F3 (The Man Who), F4 (What Happened to), F5 (How Every X Died) and one wildcard
  (a sea story as F2, a German-perspective title, or a new pattern from the next research run).
- Slot 21:00 London (16:00 NY) = proven F1; slot 02:00 London (21:00 NY) = F2 / F6 / tests.
- Never the same format twice in a row except F1; never two topics of the same family (two tanks, two Pacific
  battles) within 3 days; genres turn: machine -> battle/army -> person/post-war -> machine.
- Anniversary rule: a topic whose date falls 1-10 days after the release gets +1.5 and is released 1-3 days before
  the date (the Bulge 14-15 Dec, Stalingrad 31 Jan, Iwo Jima 17 Feb).

Picking: expected = topic score (table above) x format factor x genre factor (+ anniversary bonus). The bot takes the
highest expected topic for each proven slot; for a test slot it takes the best topic of the test format with the
FEWEST results (exploration).

Learning from results (every Monday, from tools/yt_stats.py and the Reporting API data already collected):
1. Per long video: views at 48 h and at 7 days; `perf` = views_7d / median views_7d of our last 20 long videos;
   plus CTR and the share still watching at 0:30 (target >= 60 %) as tie-breakers.
2. Format factor = geometric mean of `perf` over its videos, shrunk to 1.0 by a prior worth 2 videos:
   factor = exp(sum(log perf) / (n + 2)). Same for the genre factor. Start: F1 1.5, F2 1.2, the rest 1.0.
3. Promote: a test format with factor >= 1.0 after 3 videos joins the proven pool. Demote: a proven format with
   factor < 0.6 after 5 videos becomes test-only. Topic scores of the same family move by +/-1 after each result
   (a tank that does 2x lifts the other tanks).
4. Early check at 48 h: perf_48h < 0.3 and CTR < 2 % -> mark the thumbnail/title for a Test & compare variant (by
   hand in Studio).
5. Every ~4 weeks rerun this research (the scratchpad scripts: fetch.py, analyze.py, cluster.py, demand.py) and
   merge new outliers into the backlog.
