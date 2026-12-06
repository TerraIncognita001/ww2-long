"""The B-17 Flying Fortress, Dec 6 (docs/plan/schedule.md: Tue 8.12 21:00 London, F1 The Entire History; the B-29 is
our best video so far): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 =
Winston Churchill to the US Congress, 19 May 1943 ('...the United States Air Force in the United Kingdom, whose action
is chiefly by day, and ours is chiefly by night', NARA 200-129); second voices: the narrator of 'Mission Accomplished'
(OWI 1942, the open question of daylight bombing), the narrator of 'The Memphis Belle' (1944, flak) and General Hap
Arnold (AAF film SFP-111, October 1943; its picture carries a 'CP' mark, so the SOUND only). One open question (how does
a bomber that crashed on its first big test drop more bombs than any other? answered in the last chapter).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/b17/research.md.
Films (seconds from 1-second sheets work/b17/s_*.jpg): Mission Accomplished (OWI 1942), The Memphis Belle (1944,
colour), Combat America part IV (AAF 1943, colour), United News ARC-38956 (Vegesack) / ARC-39002 (Berlin) / ARC-39012
(the 5,000th B-17), AAF combat subjects CS-610 (Bremen) and CS-29, The Air Force Story ch. VI (the YB-17s, 1937-38).
Run: python tools/stories/b17_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

P299 = "Boeing Model 299 b299.jpg"
P299G = "Boeing XB-17 (Model 299).jpg"
COCKPIT = "Boeing Model 299 cockpit b299-6.jpg"
CRASH = "Boeing Model 299 crash fire (050406-F-1234P-029).jpg"
WRECK = "Boeing Model 299 crash (050406-F-1234P-030).jpg"
B18 = "Douglas B-18 test aircraft for the 3rd Attack Group, Barksdale Field 061128-F-1234S-013.jpg"
YB = "YB-17 20th Bomb Squadron, 2nd Bomb Group.jpg"
REX = "B-17s flyby Rex.jpg"
HICKAM = "NARA 80-G-32915 Burned B-17 Flying Fortress on Hickam Field after Pearl Harbor attack.jpg"
WAIST = "Side machine gunner of a YB-17 bomber.jpg"
LINE = "B-17Es at Boeing Plant, Seattle, Washington, 1943.jpg"
RIVET = "We Can Do It- Women riveters (1942).jpg"
NOSES = "B-17 production LOC fsa 8d34316.jpg"
EAKER = "Ira C. Eaker.jpg"
CASA = "80-G-38559 (25601980716).jpg"
AATAIL = "Damaged tail of B-17.jpg"
AA = "19430201AllAmericanB17inFlight.jpg"
FW190 = "German Focke-Wulf Fw 190A attacks Boeing B-17F Flying Fortress on 28 July 1943 (204899759).jpg"
BELLECREW = "Memphis Belle crew.jpg"
BELLE = "Memphis Belle.jpg"
SCHW = "B-17F formation over Schweinfurt, Germany, August 17, 1943.jpg"
ALPS = "B-17s flying over the Alps after the Schweinfurt–Regensburg mission.jpg"
REGB = ("Aerial view of the Messerschmitt works at Regensburg-Prüfening, Germany, 17 August 1943 "
        "(342-FH-3A22309-25148AC).jpg")
FLAMES = "Schweinfurt in flames while a B-17 heads for home, 14 October 1943.jpg"
ARNOLD = "Eddie and Adelaide Rickenbacker and Henry Arnold cph.3a45145.jpg"
DOOL = "Doolittle LtCol g41191.jpg"
G427 = "Boeing B-17G Flying Fortress of the 427th BS in flight over Germany, circa in early 1944 (204843302).jpg"
LOHNE = "1945-03-14 401st Bomb Group of US Air Force drop bombs on Lohne, Germany.jpg"
CONTR = "Boeing B-17F Flying Fortresses in flight with contrails.jpg"

CH_SRC = "PRIME MINISTER CHURCHILL · ADDRESS TO CONGRESS, 19 MAY 1943"
MA_SRC = "NARRATOR · 'MISSION ACCOMPLISHED', OFFICE OF WAR INFORMATION, 1942"
MB_SRC = "NARRATOR · 'THE MEMPHIS BELLE', WAR DEPARTMENT, 1944"
ARN_SRC = "GENERAL H. H. ARNOLD · ARMY AIR FORCES FILM, 1943"

M_US = {"places": [{"label": "SEATTLE", "lat": 47.61, "lon": -122.33, "side": "blue"},
                   {"label": "WRIGHT FIELD", "lat": 39.78, "lon": -84.05, "side": "blue"}],
        "routes": [[0, 1, "blue", 0.15]], "pad": 4}
M_ROUEN = {"places": [{"label": "ENGLAND", "lat": 52.42, "lon": -0.63, "side": "blue"},
                      {"label": "ROUEN", "lat": 49.44, "lon": 1.10, "side": "red"}],
           "routes": [[0, 1, "blue", 0.1]], "pad": 2.5}
M_AA = {"places": [{"label": "BISKRA", "lat": 34.85, "lon": 5.73, "side": "blue"},
                   {"label": "TUNIS", "lat": 36.80, "lon": 10.18, "side": "red"}],
        "routes": [[0, 1, "blue", 0.15], [1, 0, "blue", 0.15]], "pad": 2.5}
M_SR = {"places": [{"label": "ENGLAND", "lat": 52.10, "lon": 0.0, "side": "blue"},
                   {"label": "SCHWEINFURT", "lat": 50.05, "lon": 10.23, "side": "red"},
                   {"label": "REGENSBURG", "lat": 49.01, "lon": 12.10, "side": "red"},
                   {"label": "NORTH AFRICA", "lat": 36.5, "lon": 6.0, "side": "blue"}],
        "routes": [[0, 2, "blue", 0.1], [2, 3, "blue", 0.15], [0, 1, "blue", -0.1]], "pad": 2}


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d} if not str(f).endswith((".jpg", ".jpeg", ".tif"))
                      else {"dur": d, "file": f} for d, f, x in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d, "source": source} for d, f, x in shots]}


C = [
 {"title": "", "mode": "action", "sentences": [
  "On 14 October 1943, 291 American Flying Fortresses fly deep into Germany, in broad daylight, to bomb Schweinfurt.",
  "Sixty of them never come back.",
  "Their commander in England is General Ira Eaker, who has persuaded Churchill that American bombing by day can work.",
  "So how does a bomber that crashed on its first big Army test become the plane that drops more bombs than any other in the war?",
  "And it all begins in 1935, with a newspaper caption in Seattle."],
  "shots": [
   film(1, "b_belle", 895, 3, stamp=["SCHWEINFURT"]),
   film(1, "b_ca4", 581, 3.5),
   pic(2, FLAMES, zoom=1.1, note="60 BOMBERS"),
   film(2, "b_belle", 1291, 2.5),
   pic(3, EAKER, reveal=[0.75, 0.3], name="IRA C. EAKER", role="COMMANDER, EIGHTH AIR FORCE"),
   pic(4, WRECK, zoom=1.1, trim=[0, 0.06, 0.12, 0]),
   film(4, "b_belle", 1405, 3),
   pic(5, P299, zoom=1.05)],
  "beats": [voice(1, "churchill", 21.4, 30.2, CH_SRC, (4.4, "b_vege", 484), (4.4, "b_belle", 903))]},

 {"title": "Flying Fortress", "mode": "people", "stamp": ["SEATTLE", "1935"], "sentences": [
  "But in Seattle, in 1935, Boeing builds a new bomber for the Army, at its own expense.",
  "The Army wants a bomber that can carry its bombs for ten hours, at 200 miles an hour.",
  "Boeing's answer has four engines, and it is called the Model 299.",
  "On 27 July, a reporter of The Seattle Times, Richard Williams, sees the machine guns sticking out of it.",
  "In a picture caption, he calls it a 15-ton flying fortress.",
  "Boeing is quick to see the value of the name, and has it trademarked.",
  "On 28 July 1935, Boeing's chief test pilot, Leslie Tower, takes it up for the first time.",
  "On 20 August, it flies from Seattle to Wright Field, in Ohio, in nine hours and three minutes.",
  "Its average speed is 252 miles an hour, much faster than the competition.",
  "In the Army's contest, it outperforms both of the other entries."],
  "shots": [
   pic(1, P299G, zoom=1.05),
   film(2, "b_yb", 83, 3),
   pic(3, P299, zoom=1.4, x=0.45, y=0.45),
   pic(4, P299G, zoom=1.5, x=0.35, y=0.5),
   film(5, "b_yb", 121, 4, note="FLYING FORTRESS"),
   film(6, "b_yb", 77, 3),
   film(7, "b_yb", 87, 3),
   {"s": 8, "map": M_US},
   film(9, "b_yb", 98, 4, note="252 MPH"),
   film(10, "b_yb", 105, 3.5)]},

 {"title": "The Crash", "mode": "action", "stamp": ["WRIGHT FIELD"], "sentences": [
  "But at Wright Field, on 30 October 1935, the Model 299 takes off for one more test flight.",
  "The command pilot is Major Ployer Peter Hill, on his first flight in the new bomber.",
  "Boeing's own test pilot, Leslie Tower, is on board too.",
  "Soon after take-off, the plane stalls, spins into the ground and bursts into flames.",
  "Hill dies within a few hours, and Tower on 19 November.",
  "The cause is the gust lock, a device that holds the controls still while the plane is on the ground.",
  "Nobody has released it.",
  "The crashed Model 299 cannot finish the contest, and is disqualified.",
  "The Army orders 133 twin-engined Douglas B-18 bombers instead.",
  "The Douglas is also much cheaper.",
  "But from the crash comes something new: the written checklist.",
  "And in January 1936, through a legal loophole, the Air Corps orders 13 of the bombers anyway."],
  "shots": [
   film(1, "b_yb", 90, 3),
   pic(2, COCKPIT, zoom=1.15),
   film(3, "b_yb", 118, 3),
   pic(4, CRASH, zoom=1.05, x=0.6, sfx="explosion_far"),
   pic(5, WRECK, zoom=1.15, trim=[0, 0.06, 0.12, 0]),
   film(6, "b_miss", 326, 2),
   film(7, "b_miss", 76, 2, note="GUST LOCK"),
   pic(8, COCKPIT, zoom=1.5, x=0.5, y=0.4),
   pic(9, B18, zoom=1.05),
   film(10, "b_yb", 145, 3),
   film(11, "b_belle", 704, 3),
   film(12, "b_yb", 66, 3.5, note="13 BOMBERS")],
  "beats": [quote(11, "The loss of Hill and Tower, and the Model 299, was directly responsible for the creation of the modern written checklist used by pilots to this day.",
                  "DOYLE", "AVIATION HISTORIAN", (4.5, "b_belle", 700), (4.5, "b_miss", 66))]},

 {"title": "Langley Field", "mode": "people", "stamp": ["LANGLEY FIELD"], "sentences": [
  "But at Langley Field, in Virginia, in 1937, the Army has just 12 of the new bombers.",
  "Their crews use a preflight checklist, and develop the methods of heavy bombing.",
  "In February 1938, six of them fly to Buenos Aires, in Argentina, on a goodwill flight.",
  "In May, three of them find and photograph the Italian liner Rex, 610 miles out in the Atlantic.",
  "Their lead navigator is a young lieutenant, Curtis LeMay.",
  "In 1941, the Royal Air Force takes 20 of them, as the Fortress I.",
  "Their first operation, against Wilhelmshaven on 8 July 1941, is a failure.",
  "By September, the British have lost eight in combat, and give up daylight raids with the Fortress.",
  "By the attack on Pearl Harbor, fewer than 200 B-17s are in service with the Army.",
  "On 7 December 1941, 12 B-17s fly into Pearl Harbor in the middle of the Japanese attack.",
  "One pilot thinks the Navy is giving them a 21-gun salute.",
  "Then he realises that Pearl Harbor is under attack."],
  "shots": [
   pic(1, YB, zoom=1.05),
   film(2, "b_yb", 140, 3),
   film(3, "b_yb", 116, 2.5),
   pic(4, REX, zoom=1.05),
   film(5, "b_yb", 109, 3.5),
   film(6, "b_cs29", 117, 3),
   film(7, "b_cs29", 110, 3),
   film(8, "b_cs29", 127, 3),
   pic(9, LINE, zoom=1.05, note="FEWER THAN 200"),
   pic(10, HICKAM, zoom=1.05),
   film(11, "b_cs29", 37, 2),
   pic(12, HICKAM, zoom=1.5, x=0.5, y=0.45)]},

 {"title": "Daylight", "mode": "action", "stamp": ["ENGLAND", "1942"], "sentences": [
  "But in England, in 1942, the Americans still mean to bomb by day.",
  "The British think daylight bombing is too risky, and want them to join the raids at night.",
  "The American bomber chief in England is General Ira Eaker.",
  "His first speech to the British is a short one.",
  "His secret weapon is the Norden bombsight.",
  "On the bomb run, its autopilot flies the airplane to the target.",
  "On 17 August 1942, 12 B-17s fly the first heavy bomber raid of the Eighth Air Force.",
  "Their target is the railway yards at Rouen, in France.",
  "The lead bomber is flown by Major Paul Tibbets.",
  "Eaker himself flies with them, as an observer.",
  "Spitfires of the Royal Air Force escort them."],
  "shots": [
   film(1, "b_miss", 34, 3),
   film(2, "b_miss", 56, 2.5),
   pic(3, EAKER, zoom=1.3, x=0.5, y=0.3, name="IRA C. EAKER", role="BRIGADIER GENERAL, VIII BOMBER COMMAND"),
   film(4, "b_miss", 511, 4),
   film(5, "b_miss", 480, 3),
   film(6, "b_belle", 1371, 3.5),
   film(7, "b_miss", 390, 4, note="12 B-17s"),
   {"s": 8, "map": M_ROUEN},
   film(8, "b_miss", 497, 3),
   film(9, "b_miss", 403, 4),
   film(10, "b_miss", 328, 4),
   film(11, "b_miss", 503, 4)],
  "beats": [voice(2, "mission", 2.45, 10.9, MA_SRC, (4.2, "b_miss", 16), (4.3, "b_miss", 22)),
            quote(4, "We won't do much talking until we've done more fighting. After we've gone, we hope you'll be glad we came.",
                  "IRA C. EAKER", "HIS FIRST SPEECH IN BRITAIN", (4.5, "b_miss", 70), (4, "b_miss", 342))]},

 {"title": "Round the Clock", "mode": "action", "stamp": ["CASABLANCA"], "sentences": [
  "But in January 1943, at Casablanca, the Allied leaders must decide how to bomb Germany.",
  "Eaker persuades a skeptical Churchill with a memo of one page.",
  "The Americans will bomb by day, and the Royal Air Force by night.",
  "To protect themselves, the bombers fly in tight formations called combat boxes.",
  "German fighter pilots call a box a flying porcupine.",
  "One place in the box is so exposed that the crews call it coffin corner.",
  "On 1 February 1943, over Tunisia, a German fighter attacks a B-17 called All American.",
  "Its wing slices into the bomber, and almost cuts off its tail.",
  "The crew put on their parachutes, expecting to bail out.",
  "Instead, the pilot brings it back to its base in Algeria, about 300 miles away.",
  "None of the crew is injured."],
  "shots": [
   pic(1, CASA, zoom=1.05),
   pic(2, CASA, zoom=1.5, x=0.5, y=0.45),
   film(3, "b_berlin", 34, 3.5),
   film(4, "b_vege", 484, 4),
   film(5, "b_ca4", 280, 2.5, note="FLYING PORCUPINE"),
   film(6, "b_vege", 526, 3.5),
   {"s": 7, "map": M_AA},
   pic(8, AATAIL, zoom=1.05),
   film(9, "b_ca4", 2, 3),
   pic(10, AA, zoom=1.05, note="300 MILES"),
   pic(11, AA, zoom=1.4, x=0.5, y=0.45)],
  "beats": [quote(2, "If the RAF continues night bombing and we bomb by day, we shall bomb them round the clock and the devil shall get no rest.",
                  "IRA C. EAKER", "HIS MEMO TO CHURCHILL, JANUARY 1943", (4, "b_ca4", 150), (4.5, "b_vege", 510)),
            quote(10, "The plane can be cut and slashed almost to pieces by enemy fire and bring its crew home.",
                  "WALLY HOFFMAN", "B-17 PILOT, EIGHTH AIR FORCE", (3.5, "b_ca4", 245), (4, "b_vege", 497))]},

 {"title": "Memphis Belle", "mode": "people", "stamp": ["BASSINGBOURN"], "sentences": [
  "But at Bassingbourn, in England, a film director is going to war with one B-17 crew.",
  "He is Major William Wyler, and the bomber is the Memphis Belle.",
  "Its pilot, Captain Robert Morgan, has named it after his sweetheart in Memphis, Margaret Polk.",
  "Wyler's men film in colour, with cameras in the nose, the tail and the waist.",
  "One of his cameramen, Lieutenant Harold Tannenbaum, is killed when his bomber is shot down over France.",
  "On 17 May 1943, Morgan's crew flies its 25th mission, to Lorient, in France.",
  "Their tour of combat is over.",
  "On 8 June, the Memphis Belle flies back to the United States.",
  "There it goes on a war bond tour of 31 cities.",
  "In 1944, Wyler's documentary shows Americans the air war in colour."],
  "shots": [
   film(1, "b_belle", 2156, 3),
   film(2, "b_belle", 428, 6),
   pic(3, BELLECREW, zoom=1.05, name="ROBERT K. MORGAN", role="PILOT, MEMPHIS BELLE"),
   film(4, "b_belle", 881, 3.5),
   film(5, "b_belle", 885, 4),
   film(6, "b_belle", 2127, 4),
   film(7, "b_belle", 2133, 4.5),
   pic(8, BELLE, zoom=1.05),
   film(9, "b_belle", 2390, 4),
   film(10, "b_belle", 899, 3.5)],
  "beats": [voice(4, "belle", 11.95, 16.8, MB_SRC, (5, "b_belle", 1278))]},

 {"title": "Schweinfurt", "mode": "action", "stamp": ["17 AUGUST", "1943"], "sentences": [
  "But on 17 August 1943, the Eighth Air Force strikes at German industry, far beyond the range of its fighters.",
  "376 bombers fly to two targets: the ball-bearing plants of Schweinfurt, and the Messerschmitt works at Regensburg.",
  "Colonel Curtis LeMay leads 146 Flying Fortresses to Regensburg.",
  "After the target, LeMay's bombers do not turn back.",
  "They fly on over the Alps, to North Africa.",
  "The Schweinfurt force faces the full fury of the Luftwaffe.",
  "That day, sixty B-17s are lost.",
  "The gunners claim 288 German fighters.",
  "German records show only twenty-five to twenty-seven.",
  "In Germany, Albert Speer reports a 34 percent loss of production.",
  "But Germany has bearings in stock all over the country, and makes up the loss.",
  "So the Americans must go back."],
  "shots": [
   film(1, "b_cs610", 61, 4),
   {"s": 2, "map": M_SR},
   film(3, "b_cs610", 24, 4),
   pic(4, REGB, zoom=1.0),
   pic(5, ALPS, zoom=1.05),
   pic(6, SCHW, zoom=1.05),
   film(6, "b_berlin", 63, 3),
   film(7, "b_belle", 1298, 3.5, note="60 B-17s"),
   film(8, "b_ca4", 256, 3),
   film(9, "b_berlin", 49, 3, note="25 TO 27"),
   film(10, "b_belle", 1430, 4),
   film(11, "b_belle", 1385, 3.5),
   film(12, "b_cs610", 35, 3.5)],
  "beats": [quote(3, "The plan was brutally simple: LeMay would fight his way in and Williams would fight his way out.",
                  "DONALD MILLER", "HISTORIAN", (4.5, "b_cs610", 84), (4, "b_belle", 1306))]},

 {"title": "Black Thursday", "mode": "action", "stamp": ["SCHWEINFURT"], "sentences": [
  "But on 14 October 1943, when the bombers go back to Schweinfurt, most of their escorts turn back or miss them.",
  "The German fighters attack, some of them with rockets.",
  "The 305th Bomb Group loses thirteen of its sixteen B-17s in minutes.",
  "Sixty bombers are shot down over Germany.",
  "Of 2,900 men in the crews, about 650 do not return.",
  "Some of them survive as prisoners of war.",
  "The day comes to be known as Black Thursday.",
  "General Hap Arnold, the head of the Army Air Forces, calls the loss of 60 bombers incidental.",
  "But deep raids into Germany without escorts are suspended, until February 1944.",
  "In October 1943, the Eighth Air Force loses 176 bombers.",
  "The bombers need fighters that can fly with them all the way."],
  "shots": [
   film(1, "b_berlin", 72, 4),
   film(2, "b_ca4", 584, 3),
   pic(3, FW190, zoom=1.1, note="13 OF 16"),
   pic(4, FLAMES, zoom=1.4, x=0.5, y=0.45, note="60 BOMBERS"),
   film(5, "b_vege", 545, 4),
   film(6, "b_vege", 547, 3),
   film(7, "b_berlin", 81, 4, note="BLACK THURSDAY"),
   pic(8, ARNOLD, zoom=1.8, x=0.72, y=0.25, name="HENRY H. ARNOLD", role="COMMANDING GENERAL, ARMY AIR FORCES"),
   film(9, "b_berlin", 86, 3),
   film(10, "b_belle", 1362, 3.5, note="176 BOMBERS"),
   film(11, "b_cs610", 84, 3)],
  "beats": [voice(8, "arnold", 10.5, 18.95, ARN_SRC, (4.3, "b_berlin", 44), (4.2, "b_ca4", 599))]},

 {"title": "Escorts", "mode": "action", "stamp": ["JANUARY", "1944"], "sentences": [
  "But in January 1944, a new commander takes over the Eighth Air Force: Jimmy Doolittle.",
  "He lets his fighter pilots fly far ahead of the bombers, to clear the skies of German fighters.",
  "In February, during Big Week, the bombers strike the German aircraft industry.",
  "With escorts, the loss rate falls below 7 percent.",
  "On 6 March 1944, more than 700 heavy bombers and 800 fighters attack Berlin, by day.",
  "They drop the first American bombs on the German capital.",
  "The bomber has changed too.",
  "The new B-17G has a chin turret under its nose, against attacks from the front, and thirteen machine guns.",
  "8,680 of them are built.",
  "In Seattle, Boeing workers cover the five thousandth B-17 with their signatures.",
  "It goes to war with the 96th Bomb Group.",
  "In August 1944, the Air Forces have 4,574 B-17s around the world."],
  "shots": [
   pic(1, DOOL, zoom=1.15, x=0.6, y=0.35, name="JIMMY DOOLITTLE", role="COMMANDER, EIGHTH AIR FORCE"),
   film(2, "b_ca4", 245, 3),
   pic(3, G427, zoom=1.05),
   film(4, "b_ca4", 602, 3, note="BELOW 7%"),
   film(5, "b_berlin", 76, 4, note="BERLIN"),
   film(6, "b_ca4", 614, 4),
   film(7, "b_cs29", 688, 3),
   pic(8, LOHNE, zoom=1.35, x=0.2, y=0.4, note="13 GUNS"),
   pic(9, NOSES, zoom=1.05),
   film(10, "b_5000", 121, 3),
   film(10, "b_5000", 136, 2.5),
   film(11, "b_5000", 147, 3.5),
   pic(12, RIVET, zoom=1.1, x=0.5, y=0.4)]},

 {"title": "Ten Years", "mode": "people", "stamp": ["28 JULY", "1945"], "sentences": [
  "But on 28 July 1945, ten years to the day after the first flight, the last B-17 is built.",
  "By then, Boeing, Douglas and Vega have built 12,731 Flying Fortresses.",
  "The B-17 has served in every combat zone of the Second World War.",
  "Of the bombs that Allied aircraft drop on Germany and occupied Europe, more than 640,000 tons fall from B-17s.",
  "No other aircraft of the war drops more bombs.",
  "The price is paid by the crews.",
  "The Eighth Air Force suffers more than 47,000 casualties, with more than 26,000 dead.",
  "Seventeen of its men receive the Medal of Honor.",
  "And pilots still read the written checklist that came out of the crash of the Model 299.",
  "The bomber the Army almost turned down becomes the backbone of America's daylight war."],
  "shots": [
   film(1, "b_5000", 124, 3.5),
   pic(2, LINE, zoom=1.4, x=0.5, y=0.5, note="12,731"),
   pic(3, WAIST, zoom=1.1, x=0.5, y=0.4),
   film(4, "b_belle", 1412, 3.5, note="640,000 TONS"),
   film(5, "b_vege", 502, 3),
   pic(5, LOHNE, zoom=1.0),
   film(6, "b_belle", 2305, 3.5),
   film(7, "b_miss", 70, 3),
   film(7, "b_belle", 2345, 3),
   pic(8, CONTR, zoom=1.05),
   film(9, "b_belle", 2133, 3),
   film(10, "b_belle", 2150, 5)]},
]

FILMS = {
 "b_miss": {"url": IA + "MissionA1942/MissionA1942.mp4", "mono": True,
            "credit": "Mission Accomplished: The Story of the Flying Fortress (1942): Office of War Information, Bureau of Motion Pictures (public domain, via Internet Archive / Prelinger)"},
 "b_belle": {"url": IA + "TheMemphisBelleAStoryofaFlyingFortress/Memphis.BelleTheA.Story.Of.A.Flying.Fortress.1944.mp4",
             "credit": "The Memphis Belle: A Story of a Flying Fortress (1944, colour): US War Department, dir. William Wyler (public domain, via Internet Archive)"},
 "b_ca4": {"url": IA + "CombatAm1945_4/CombatAm1945_4.mp4",
           "credit": "Combat America, part IV (1943, colour): Army Air Forces First Motion Picture Unit (public domain, via Internet Archive / Prelinger)"},
 "b_vege": {"url": IA + "ARC-38956/ARC-38956.mov", "mono": True,
            "credit": "United News, April 1943, 'Allied Bombers Blast Germany in Daylight Raid': OWI / NARA 38956 (public domain, via Internet Archive)"},
 "b_berlin": {"url": IA + "ARC-39002/ARC-39002.mov", "mono": True,
              "credit": "United News, 1944, 'U.S. Bombers in First Daylight Raid on Berlin': OWI / NARA 39002 (public domain, via Internet Archive)"},
 "b_5000": {"url": IA + "ARC-39012/ARC-39012.mov", "mono": True,
            "credit": "United News, May 1944, 'Workers Build 5,000th Boeing Fort Since War': OWI / NARA 39012 (public domain, via Internet Archive)"},
 "b_cs610": {"url": IA + "CS-610/CS-610%20B-17%20Mission%20To%20Bremen%20Germany%201943-10-08.mp4", "mono": True,
             "credit": "B-17 Mission to Bremen, 8 October 1943: Army Air Forces Combat Subject 610 / NARA (public domain, via Internet Archive)"},
 "b_cs29": {"url": IA + "CS-29/CS-29%20Return%20From%20Mission%20To%20Wilhelmshaven%20305th%20Bomb%20Group%208th%20Air%20Force%20In%20Germany%201943-01-25.mp4",
            "mono": True,
            "credit": "Return from Mission to Wilhelmshaven, 305th Bomb Group (1943): Army Air Forces Combat Subject 29 / NARA (public domain, via Internet Archive)"},
 "b_yb": {"url": IA + "gov.dod.dimoc.26144/gov.dod.dimoc.26144.mpeg", "mono": True,
          "credit": "The Air Force Story, ch. VI, 'Prelude to War 1937-1939': US Department of Defense (public domain, via Internet Archive / FedFlix)"},
}

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True,
 "topic": "Boeing B-17 Flying Fortress",
 "sources": ["Boeing B-17 Flying Fortress", "Ployer Peter Hill", "Ira C. Eaker", "Combined Bomber Offensive",
             "Combat box", "All American (aircraft)", "Memphis Belle (aircraft)",
             "The Memphis Belle: A Story of a Flying Fortress", "Schweinfurt–Regensburg mission",
             "Second Schweinfurt raid", "Eighth Air Force", "Norden bombsight", "Henry H. Arnold", "Curtis LeMay",
             "Big Week"],
 "title": "The ENTIRE History of the B-17 Flying Fortress in {N} Minutes",
 "question": "Was daylight bombing worth what it cost the B-17 crews?",
 "summary": ("The B-17 crashed on its first big Army test in 1935, and went on to drop more bombs than any other "
             "aircraft of the Second World War. From the Model 299 and the first checklist to Pearl Harbor, the "
             "first raid on Rouen, the Memphis Belle, Schweinfurt, Black Thursday and the escorts of 1944, this is "
             "the whole story of the Flying Fortress, told with wartime film and Churchill's own voice."),
 "tags": ["B-17", "B-17 Flying Fortress", "Flying Fortress", "Memphis Belle", "Eighth Air Force", "Schweinfurt",
          "Black Thursday", "daylight bombing", "Ira Eaker", "Boeing", "WW2 bombers", "WW2 history",
          "WW2 documentary", "world war 2"],
 "pronounce": {"B-17": "B seventeen", "B-17s": "B seventeens", "B-17G": "B seventeen G", "B-18": "B eighteen",
               "YB-17": "Y B seventeen", "Schweinfurt": "Shvine-foort", "Regensburg": "Ray-gens-boorg",
               "Wilhelmshaven": "Vil-helms-hah-fen", "Lorient": "Lor-ee-on", "Rouen": "Roo-on",
               "Bassingbourn": "Bassing-born", "Ployer": "Ploy-er", "Eaker": "Ay-ker", "Tannenbaum": "Tannen-bowm",
               "Wyler": "Wy-ler", "Norden": "Nor-den", "Luftwaffe": "Looft-vaffe", "Messerschmitt": "Messer-shmit",
               "Speer": "Shpeer", "Biskra": "Bis-kra", "Casablanca": "Casa-blanka", "LeMay": "Le-May",
               "Tibbets": "Tibbits", "Doolittle": "Doo-little", "Model 299": "Model two ninety-nine"},
 "films": FILMS,
 "period_audio": {
  "churchill": {"file": "Churchill Address to Congress 19 May 1943.mp3",
                "speaker": "Winston Churchill", "date": "19 MAY 1943",
                "credit": "Prime Minister Winston Churchill, address to the US Congress, 19 May 1943: NARA 200-129 (public domain, via Internet Archive)",
                "text": "...the United States Air Force in the United Kingdom, whose action is chiefly by day, and ours is chiefly by night.",
                "excerpt": "1040-1100 s of the NARA 200-129 mp3"},
  "mission": {"file": "Mission Accomplished OWI 1942.mp3",
              "speaker": "the narrator of 'Mission Accomplished' (OWI, 1942)", "date": "1942",
              "credit": "Mission Accomplished: The Story of the Flying Fortress (1942): Office of War Information (public domain, via Internet Archive)",
              "text": "Could they fly and deliver and get back in broad daylight against the full fury of the enemy? Some of the experts said no.",
              "excerpt": "70-92 s of MissionA1942.mp4"},
  "belle": {"file": "The Memphis Belle 1944.mp3",
            "speaker": "Eugene Kern, narrator of 'The Memphis Belle' (1944)", "date": "1944",
            "credit": "The Memphis Belle: A Story of a Flying Fortress (1944): US War Department (public domain, via Internet Archive)",
            "text": "But you fly right through it. Flak so thick you can get out and walk on it.",
            "excerpt": "1268-1290 s of the Internet Archive mp4"},
  "arnold": {"file": "Arnold Army Air Forces film October 1943.mp3",
             "speaker": "General Henry H. Arnold", "date": "OCTOBER 1943",
             "credit": "General H. H. Arnold, Army Air Forces Special Film Project 111 (1943): NARA (public domain, via Internet Archive)",
             "text": "...to fight, to combat the enemy planes, to destroy viciously and ruthlessly with guns and bombs.",
             "excerpt": "80-110 s of 'SFP-111 General Arnold Addresses WACs 1943.mp4' (sound only: the picture carries a 'CP' mark)"}},
 "pre": [{"dur": 2.8, "film": "b_ca4", "from": 148, "to": 150.8, "stamp": ["14 OCTOBER", "1943"], "sfx": "plane_flyby"}],
 "whole": [REGB],
 "tone": [EAKER, CASA, BELLECREW, ARNOLD, DOOL],
 "trims": {WRECK: [0, 0.06, 0.12, 0], CONTR: [0, 0, 0, 0.07]},
 "thumb": {"file": CONTR},
 "cover": {"file": CONTR, "x": 0.5, "y": 0.55, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "B-17 FLYING FORTRESS", "IN {N} MINUTES"], "key": ["B-17", "FLYING", "FORTRESS"],
           "sizes": [96, 150, 96], "mono": True},
 "promos": [
  {"id": "b17_crash", "chapter": 2,
   "sentences": ["In 1935, a giant new bomber crashes on its big Army test flight.",
                 "Two of its pilots die, and the bomber is disqualified.",
                 "But from the crash comes something new: the written checklist."],
   "shots": [pic(1, CRASH, zoom=1.15, x=0.6), film(2, "b_yb", 62, 4), film(3, "b_belle", 704, 4)],
   "top": "THE B-17|CRASHED FIRST", "key": ["B-17"],
   "cta": {"kind": "redacted", "line": "PILOTS STILL USE THE", "hidden": "CHECKLIST"}, "end": "WHAT CAME OF IT?",
   "name": "The B-17 Crashed on Its First Big Test. Pilots Still Use What Came Out of It."},
  {"id": "b17_allamerican", "chapter": 5,
   "sentences": ["A German fighter slices into a B-17 over Tunisia.",
                 "Its tail is almost cut off, and the crew put on their parachutes.",
                 "The pilot makes his choice: he flies it back."],
   "shots": [pic(1, FW190, zoom=1.3), film(2, "b_ca4", 2, 4), pic(3, AA, zoom=1.15)],
   "top": "ALL AMERICAN'S|BROKEN TAIL", "key": ["ALL", "AMERICAN'S"],
   "cta": {"kind": "number", "big": "300", "line": "MILES ON A BROKEN TAIL"}, "end": "DID IT MAKE IT?",
   "name": "A German Fighter Nearly Cut Off This B-17's Tail. The Crew Flew It Back."}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "b17.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
