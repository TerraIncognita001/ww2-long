"""The Battle of the Bulge, Dec 15 (docs/plan/schedule.md: Thu 17.12 02:00 London = 16 Dec New York evening, the
anniversary of 16 December 1944; F1 The Entire History): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3;
the speech after sentence 1 = Brig. Gen. Anthony McAuliffe in his own voice (NARA 2326663, 29 Dec 1944: 'Through it all,
no one doubted for an instant that we would hold the town...': NEW); second voices: McAuliffe's 'Nuts!' and '5 p.m.'
lines, the Universal Newsreel narrator (11 Jan 1945, Operation Greif), Lt. Clair Hess in Army-Navy Screen Magazine 55
('the most terrific sunrise of the war' = 23 Dec), quotes of Rundstedt, Eisenhower, Galland and Churchill.
One open question (how can an attack that achieves total surprise fail? answered by the fuel, the weather and Bastogne).
NO bodies: BPR-1155 140-175 / 340-372 / 600-612, DW 747 324-336, ARC-39153 404 / 424-440, Universal 135 / 249-258,
ANSM 55 455 and its 462-492 audio NOT used; Malmedy = one sentence, no pictures of it. Stars and Stripes pages
trimmed below the slur subheads.
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/bulge/research.md.
Run: python tools/stories/bulge_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

TIGER = "German Tiger II tank passes American prisoners, 16 December 1944 (111-SC-198241).jpg"
HANSEN = "GERMAN TROOPS ADVANCING PAST ABANDONED AMERICAN EQUIPMENT.jpg"
SOLDIER = "German soldier Ardennes 1944.jpeg"
TDFOG = "American tank destroyers.jpg"
M36 = "M-36 tank destroyer crosses a field.jpg"
OUT101 = "101st Airborne troops move out of Bastogne.jpg"
MPS = "84TH DIVISION MPs CHECKING VEHICLES AT TRAFFIC CIRCLE near Marche.jpg"
SUPPLY = "SUPPLY BY AIR 1.jpg"
MCA = "Anthony McAuliffe.jpg"
PEIPER = "Bundesarchiv Bild 183-R65485, Joachim Peiper.jpg"
POWS = "Bundesarchiv Bild 183-J28619, Ardennenoffensive, gefangene Amerikaner.jpg"
MANT = "Bundesarchiv Bild 146-1976-143-21, Hasso von Manteuffel.jpg"
METZ = "Y-34 Metz Airfield - Destroyed P-47s Operation Bodenplatte.jpg"
SIGN = "Anthony C. McAuliffe, left, and then-Col. Harry W.O. Kinnard II at Bastogne.jpg"
NUTS = "Nuts-christmas-message.png"
KTIGER = "King tiger wessell stavelot.jpg"
HONS = "1st SS Panzer Division Honsfield.jpg"
FUEL = "Fuel dump near Stavelot.jpg"
PATMC = "Anthony McAuliffe and George Patton.jpg"
MAPMEN = "Narada dowódców wojsk niemieckich na froncie zachodnim (2-367).jpg"
MODEL = "Walther Model on the front.jpg"
SKORZ = "Otto Skorzeny portait.jpg"
PATTON = "GeorgeSPatton.jpg"
PTRIAL = "Joachim Peiper, while standing before American judges.jpg"
XMAS = "Brig. Gen. Anthony McAuliffe and his staff gathered inside Bastogne's Heintz Barracks for Christmas dinner Dec. 25th, 1944.jpg"
PATROL = ("SC 335401 - Two patrols, one from the 84th Infantry Division, First U.S. Army, and the other from the 11th "
          "Armored Division, Third U.S. Army, meet at a prearranged rendezvous on the Liourthe river closing the Bulge "
          "(52124103646).jpg")
ROAD101 = ("SC 329953 - 101st Airborne Division on the road between Bastogne and Houffalize, Belgium, as they move up to "
           "stem German drive. 19 December, 1944. (52593814444).jpg")
ABTIGER = ("Abanoned German Tiger II tank on the road between Bastogne and Houffalize, Belgium, in January 1945 "
           "(342-FH-3A05292-55984AC).jpg")
FW190 = "Captured German Focke-Wulf Fw 190 at Sint-Truiden Airfield, Belgium, in January 1945 (342-FH-3A16581-56795AC).jpg"
GENS = ("(Photograph of General Dwight D. Eisenhower, Lt. General Omar N. Bradley, and Lt. General George S. Patton "
        "Surveying Bastogne, Belgium) - DPLA - 497453bc458a80fe9f2a1fceb09472bb.jpg")
COG = "Co G 38IR 2ID 16 Dec 1944.jpg"
DIETRICH = "Bundesarchiv Bild 183-J27366, Sepp Dietrich.jpg"
SS20 = "pics/stars_and_stripes_1944-12-20.jpg"
SS29 = "pics/stars_and_stripes_1944-12-29.jpg"

MC_SRC = "BRIG. GEN. ANTHONY McAULIFFE · BASTOGNE, DECEMBER 1944"
UN_SRC = "UNIVERSAL NEWSREEL · JANUARY 1945"
HS_SRC = "LT. CLAIR HESS, 101ST AIRBORNE · ARMY-NAVY SCREEN MAGAZINE, 1945"

M_PLAN = {"places": [{"label": "ARDENNES", "lat": 50.25, "lon": 5.9, "side": "red"},
                     {"label": "MEUSE", "lat": 50.26, "lon": 4.91, "side": "blue"},
                     {"label": "ANTWERP", "lat": 51.22, "lon": 4.4, "side": "blue"}],
          "routes": [[0, 1, "red", 0.15], [1, 2, "red", 0.15]], "pad": 1.0}
M_FRONT = {"places": [{"label": "ST. VITH", "lat": 50.28, "lon": 6.13, "side": "blue"},
                      {"label": "MALMEDY", "lat": 50.43, "lon": 6.03, "side": "blue"},
                      {"label": "BASTOGNE", "lat": 50.0, "lon": 5.72, "side": "blue"},
                      {"label": "DINANT", "lat": 50.26, "lon": 4.91, "side": "blue"},
                      {"label": "GERMANY", "lat": 50.35, "lon": 6.55, "side": "red"}],
           "routes": [[4, 0, "red", 0.1], [0, 3, "red", 0.2], [4, 2, "red", 0.15]], "pad": 0.6}
M_PATTON = {"places": [{"label": "VERDUN", "lat": 49.16, "lon": 5.38, "side": "blue"},
                       {"label": "BASTOGNE", "lat": 50.0, "lon": 5.72, "side": "blue"},
                       {"label": "ARLON", "lat": 49.68, "lon": 5.81, "side": "blue"}],
            "routes": [[0, 2, "blue", 0.15], [2, 1, "blue", 0.1]], "pad": 0.6}


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def isfile(f):
    return str(f).lower().endswith((".jpg", ".jpeg", ".png"))


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": x + d}
                      for d, f, x in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [({"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": x + d})
                      | {"source": source} for d, f, x in shots]}


def paper(after, *pages):
    return {"after": after, "shots": [{"dur": 4.5, "file": f, "focus": fo, "trim": tr, "sfx": "typewriter"}
                                      for f, fo, tr in pages]}


C = [
 {"title": "", "mode": "action", "sentences": [
  "At 5:30 in the morning on 16 December 1944, sixteen hundred German guns open fire on the American lines in the Ardennes.",
  "More than four hundred thousand German soldiers attack, with over fourteen hundred tanks and armoured vehicles.",
  "In the small Belgian town of Bastogne, General Anthony McAuliffe will soon answer them with one word.",
  "The Germans achieve total surprise. So how can their attack fail?",
  "And it all begins three months earlier, when Hitler outlines a secret plan to his generals."],
  "shots": [
   film(1, "bg_enemy", 215, 3, stamp=["ARDENNES"]),
   film(1, "tg_747", 246, 3),
   film(2, "tg_747", 296, 3.5, note="410,000 MEN"),
   film(2, "bg_enemy", 250, 3),
   pic(3, MCA, reveal=[0.72, 0.26], name="ANTHONY McAULIFFE", role="BRIGADIER GENERAL, 101ST AIRBORNE"),
   film(4, "bg_enemy", 290, 3.5),
   film(5, "bg_enemy", 176, 3.5)],
  "beats": [voice(1, "mca", 79.6, 86.7, MC_SRC, (3.6, "bg_ansm", 175), (3.5, "pt_bulge", 464))]},

 {"title": "Watch on the Rhine", "mode": "people", "stamp": ["SEPTEMBER", "1944"], "sentences": [
  "But in September 1944, the Allies are closing in on Germany, and on 16 September Hitler outlines a counter-offensive.",
  "His tanks are to break through the forests of the Ardennes and reach the Meuse River by the third day.",
  "By the fourth day, they are to seize Antwerp, the port the Allies urgently need.",
  "The goal is to split the Allied lines and force the western Allies to negotiate a peace treaty.",
  "Field Marshals Walter Model and Gerd von Rundstedt are concerned that the goals cannot be realised.",
  "The plan needs fog and low clouds, to keep the Allied air forces out of the fight.",
  "And it needs fuel.",
  "The General Staff estimates that they only have enough fuel to cover one third to one half of the ground to Antwerp.",
  "So the panzer divisions will depend heavily on captured fuel.",
  "To build the force, the Army uses some of its last reserves."],
  "shots": [
   film(1, "bg_enemy", 175, 4),
   {"s": 2, "map": M_PLAN},
   film(3, "bg_enemy", 195, 3.5),
   film(4, "tg_747", 464, 4),
   pic(5, MODEL, zoom=1.1, x=0.5, y=0.25, name="WALTER MODEL", role="FIELD MARSHAL, ARMY GROUP B"),
   pic(5, MAPMEN, zoom=1.5, x=0.5, y=0.4),
   film(6, "bg_enemy", 200, 4),
   pic(7, FUEL, zoom=1.1),
   film(8, "tg_747", 576, 4),
   film(9, "bg_enemy", 235, 3.5),
   film(10, "tg_747", 664, 4)],
  "beats": [quote(5, "If old von Moltke thought that I had planned that offensive, he would have turned over in his grave.",
                  "GERD VON RUNDSTEDT", "FIELD MARSHAL, AFTER THE WAR", (4.0, MAPMEN, 0), (3.5, "bg_enemy", 180))]},

 {"title": "Total Surprise", "mode": "action", "stamp": ["5:30 A.M."], "sentences": [
  "But at 5:30 a.m. on 16 December, the ninety-minute barrage is only the beginning.",
  "The Germans achieve total surprise.",
  "Fog and low-lying clouds keep the Allied planes on the ground.",
  "German tanks and infantry push through the forests and villages.",
  "In the Schnee Eifel, two regiments of the American 106th Division are surrounded.",
  "Approximately 7,000 men become prisoners.",
  "At St. Vith, the 7th Armored Division holds a vital road junction for days.",
  "On 21 December, under orders from Field Marshal Bernard Montgomery, General Bruce Clarke gives up the town.",
  "On the news maps, the Allied front line bulges inward.",
  "The press calls it the Battle of the Bulge."],
  "shots": [
   film(1, "tg_747", 250, 3),
   film(1, "bg_enemy", 205, 3),
   pic(2, COG, zoom=1.1, label="ARDENNES · 16 DECEMBER 1944"),
   pic(3, TDFOG, zoom=1.1),
   film(4, "tg_747", 344, 4),
   film(4, "bg_enemy", 265, 3),
   pic(5, TIGER, zoom=1.15, x=0.5, y=0.45),
   pic(6, POWS, zoom=1.1, x=0.5, y=0.4, note="7,000 PRISONERS"),
   film(7, "tg_747", 368, 4),
   film(8, "bg_tanks", 30, 4),
   {"s": 9, "map": M_FRONT},
   film(10, "bg_enemy", 305, 3.5)],
  "beats": [paper(9, (SS20, [0.41, 0.165, 0.91, 0.225], [0.0, 0.0, 0.0, 0.45]))]},

 {"title": "Peiper", "mode": "action", "stamp": ["BÜLLINGEN"], "sentences": [
  "But in the north, on 17 December, an SS column under Joachim Peiper seizes an American fuel depot at Büllingen.",
  "It holds about 50,000 gallons of gasoline, a major war prize.",
  "The same day, near Malmedy, at least 84 American prisoners of war are murdered.",
  "Peiper is to seize the bridges on the Meuse river between Liège and Huy.",
  "But the terrain and the poor roads slow his tanks down.",
  "American fighter-bombers block the narrow road in front of him.",
  "In the end, Peiper breaks through to the German lines on foot.",
  "According to Peiper, 717 men return out of 3,000.",
  "After the war, a US military tribunal sentences him to death for the Malmedy massacre."],
  "shots": [
   pic(1, PEIPER, zoom=1.1, x=0.5, y=0.3, name="JOACHIM PEIPER", role="SS-OBERSTURMBANNFÜHRER"),
   pic(1, HONS, zoom=1.1),
   pic(2, FUEL, zoom=1.4, x=0.5, y=0.5),
   film(3, "pt_bulge", 320, 4),
   {"s": 4, "map": {"places": [{"label": "BÜLLINGEN", "lat": 50.41, "lon": 6.25, "side": "red"},
                               {"label": "MALMEDY", "lat": 50.43, "lon": 6.03, "side": "blue"},
                               {"label": "LIÈGE", "lat": 50.63, "lon": 5.57, "side": "blue"},
                               {"label": "HUY", "lat": 50.52, "lon": 5.24, "side": "blue"}],
                    "routes": [[0, 1, "red", 0.1], [1, 3, "red", 0.15]], "pad": 0.4}},
   film(5, "bg_enemy", 320, 4),
   film(6, "bg_univ", 102, 4),
   pic(7, KTIGER, zoom=1.1),
   film(8, "bg_enemy", 375, 3.5, note="717 OF 3,000"),
   pic(9, PTRIAL, zoom=1.1)]},

 {"title": "Operation Greif", "mode": "action", "sentences": [
  "But behind the American lines, some of the men in American uniforms are German commandos.",
  "Operation Greif is commanded by the Waffen-SS commando Otto Skorzeny.",
  "His men were chosen for their knowledge of the English language and also the American dialect.",
  "American sentries start testing everyone they stop.",
  "General Bruce Clarke is held at gunpoint after he says that the Chicago Cubs are in the American League.",
  "A captain spends a week in detention for wearing German boots.",
  "The American soldiers see spies and saboteurs everywhere.",
  "A rumour spreads that Skorzeny intends to capture General Eisenhower and his staff.",
  "Eisenhower has to spend Christmas 1944 isolated for security reasons."],
  "shots": [
   film(1, "bg_univ", 72, 3),
   pic(2, SKORZ, zoom=1.15, x=0.5, y=0.3, name="OTTO SKORZENY", role="WAFFEN-SS COMMANDO"),
   film(3, "bg_enemy", 290, 3),
   pic(4, MPS, zoom=1.1),
   film(5, "bg_univ", 78, 4),
   film(6, "bg_univ", 84, 3),
   film(7, "bg_univ", 87, 3.5),
   film(8, "pt_bulge", 272, 3.5),
   film(9, "bg_enemy", 540, 4)],
  "beats": [voice(3, "univ", 69.1, 76.5, UN_SRC, (3.7, "bg_univ", 75), (3.7, "bg_univ", 81))]},

 {"title": "Verdun", "mode": "people", "stamp": ["VERDUN"], "sentences": [
  "But on 19 December, at Verdun, General Eisenhower meets his commanders.",
  "He tells them that the situation is to be regarded as one of opportunity for us and not of disaster.",
  "He needs an army to strike the German flank from the south.",
  "To the disbelief of the other generals present, George Patton says he can attack with two divisions within 48 hours.",
  "Patton's Third Army turns north, toward Bastogne.",
  "On 20 December, Montgomery is given command of all troops north of the German advance."],
  "shots": [
   film(1, "pt_bulge", 240, 4),
   film(2, "pt_bulge", 284, 4),
   {"s": 3, "map": M_PATTON},
   pic(4, PATTON, zoom=1.15, x=0.5, y=0.3, name="GEORGE S. PATTON", role="GENERAL, THIRD ARMY"),
   film(5, "bg_white", 145, 4),
   film(5, "bg_white", 155, 3),
   film(6, "bg_tanks", 180, 4)],
  "beats": [quote(2, "There will be only cheerful faces at this table.", "DWIGHT D. EISENHOWER",
                  "SUPREME COMMANDER, VERDUN, 19 DECEMBER 1944", (3.5, "pt_bulge", 272), (3.0, "bg_enemy", 545))]},

 {"title": "Nuts", "mode": "people", "stamp": ["BASTOGNE"], "sentences": [
  "But the most important road junction of all is the town of Bastogne.",
  "The 101st Airborne Division is surrounded there, with parts of two armored divisions.",
  "They are outnumbered about five to one.",
  "Food is scarce, and by 22 December, their artillery is restricted to ten rounds per gun per day.",
  "That day, a German major, a lieutenant and two enlisted men walk up under a flag of truce.",
  "They bring a note: surrender the town, or the encircled troops face total annihilation.",
  "They give the Americans two hours to think it over.",
  "McAuliffe reads it, crumples it into a ball, and mutters: Aw, nuts.",
  "Lieutenant Colonel Harry Kinnard suggests that the first response sums up the situation well.",
  "The typed reply reads: To the German Commander. NUTS! The American Commander.",
  "The Germans ask what it means.",
  "Colonel Joseph Harper tells them: In plain English? Go to hell."],
  "shots": [
   film(1, "bg_ansm", 145, 3),
   pic(1, ROAD101, zoom=1.1, x=0.5, y=0.45),
   pic(2, OUT101, zoom=1.1),
   film(3, "bg_ansm", 180, 4),
   film(4, "bg_ansm", 195, 4),
   film(5, "bg_ansm", 135, 4),
   film(6, "bg_ansm", 295, 4),
   film(7, "bg_ansm", 300, 3),
   pic(8, MCA, zoom=1.5, x=0.5, y=0.25),
   pic(9, SIGN, zoom=1.1, name="HARRY KINNARD", role="LIEUTENANT COLONEL, 101ST AIRBORNE"),
   pic(10, NUTS, card=True),
   film(11, "pt_bulge", 470, 3),
   film(12, "bg_ansm", 60, 3.5)],
  "beats": [voice(10, "mca", 24.2, 31.4, MC_SRC, (3.6, SIGN, 0), (3.6, "pt_bulge", 466))]},

 {"title": "The Sky Opens", "mode": "action", "stamp": ["23 DECEMBER"], "sentences": [
  "But on 23 December, the weather clears.",
  "Supplies, mostly ammunition, are dropped over four of the next five days.",
  "Allied bombers strike the German supply points in the rear.",
  "The farthest west the Germans ever get is the village of Foy-Notre-Dame, south east of Dinant.",
  "There, short of the Meuse, the German tanks are stopped.",
  "On the evening of 24 December, General Hasso von Manteuffel recommends a halt to all offensive operations.",
  "He wants to withdraw to the Westwall.",
  "But Hitler wants the attack to go on.",
  "In Bastogne, McAuliffe and his staff eat their Christmas dinner around a tiny tree."],
  "shots": [
   film(1, "bg_ansm", 360, 3),
   film(2, "bg_ansm", 410, 4),
   film(2, "bg_univ", 198, 3),
   pic(2, SUPPLY, zoom=1.1),
   film(3, "bg_univ", 138, 3.5),
   {"s": 4, "map": {"places": [{"label": "FOY-NOTRE-DAME", "lat": 50.23, "lon": 5.02, "side": "red"},
                               {"label": "DINANT", "lat": 50.26, "lon": 4.91, "side": "blue"},
                               {"label": "BASTOGNE", "lat": 50.0, "lon": 5.72, "side": "blue"}],
                    "routes": [], "pad": 0.4}},
   film(5, "tg_747", 704, 4),
   pic(6, MANT, zoom=1.1, x=0.5, y=0.3, name="HASSO VON MANTEUFFEL", role="GENERAL, 5TH PANZER ARMY"),
   film(7, "tg_747", 480, 4),
   pic(8, ABTIGER, zoom=1.1),
   pic(9, XMAS, zoom=1.1, label="BASTOGNE · 25 DECEMBER 1944")],
  "beats": [voice(1, "hess", 38.1, 45.9, HS_SRC, (3.9, "bg_ansm", 365), (3.9, "bg_ansm", 380))]},

 {"title": "The Last Blow", "mode": "action", "stamp": ["26 DECEMBER"], "sentences": [
  "But on the afternoon of 26 December, American tanks break through to Bastogne.",
  "The lead tanks belong to Patton's 4th Armored Division, and the siege is over.",
  "Patton later awards McAuliffe the Distinguished Service Cross.",
  "On New Year's morning, the Luftwaffe launches Operation Bodenplatte against Allied airfields in the Low Countries.",
  "Hundreds of Allied planes are destroyed or damaged on the ground.",
  "But the Luftwaffe loses 143 pilots killed and missing.",
  "It is the largest single-day loss in its history.",
  "Its fighter chief, Adolf Galland, says: We sacrificed our last substance."],
  "shots": [
   film(1, "bg_white", 50, 4),
   film(1, "bg_univ", 174, 3),
   film(2, "bg_white", 80, 4),
   pic(3, PATMC, zoom=1.1),
   film(4, "tg_747", 576, 3),
   pic(5, METZ, zoom=1.1, label="METZ · 1 JANUARY 1945"),
   pic(6, FW190, zoom=1.1, note="143 PILOTS"),
   film(7, "bg_univ", 231, 3),
   film(8, "bg_univ", 234, 3)],
  "beats": [voice(1, "mca", 73.4, 78.9, MC_SRC, (2.8, "bg_white", 84), (2.7, "bg_white", 158)),
            paper(2, (SS29, [0.73, 0.25, 0.91, 0.30], [0.0, 0.0, 0.0, 0.36]))]},

 {"title": "The Cost", "mode": "people", "stamp": ["25 JANUARY", "1945"], "sentences": [
  "But by 25 January 1945, the German offensive draws to a close.",
  "Patton's army from the south and Montgomery's from the north meet at Houffalize to reduce the bulge.",
  "More than 700,000 Allied soldiers have fought in the battle.",
  "American casualties are estimated at up to eighty-three thousand, including at least 8,600 killed.",
  "The Bulge is the largest and bloodiest single battle fought by the United States in World War II.",
  "Germany has used up some of the last reserves of its army.",
  "In London, Winston Churchill tells the House of Commons what he thinks of it.",
  "Hitler's last great offensive in the West is over."],
  "shots": [
   film(1, "bg_white", 480, 4),
   pic(2, PATROL, zoom=1.1),
   film(3, "bg_white", 500, 4),
   film(4, "bg_tanks", 220, 4, note="AT LEAST 8,600 KILLED"),
   pic(5, M36, zoom=1.1),
   film(6, "bg_enemy", 520, 4),
   pic(7, GENS, zoom=1.1, x=0.5, y=0.4),
   film(8, "bg_enemy", 495, 4)],
  "beats": [quote(7, "This is undoubtedly the greatest American battle of the war and will, I believe, be regarded as an "
                     "ever-famous American victory.", "WINSTON CHURCHILL", "HOUSE OF COMMONS, JANUARY 1945",
                  (4.0, "bg_tanks", 55), (4.0, OUT101, 0))]},
]

def insert(k, at, text, shots, n=1):
    """Sentences added after the first draft (check: words, Dec 15): shift chapter k's shots and beats from `at`."""
    c = C[k]
    text = text if isinstance(text, list) else [text]
    n = len(text)
    for sh in c["shots"]:
        sh["s"] += n if sh["s"] >= at else 0
    for b in c.get("beats") or []:
        b["after"] += n if b["after"] >= at else 0
    c["sentences"][at - 1:at - 1] = text
    c["shots"] = sorted(c["shots"] + shots, key=lambda x: x["s"])


# chapter 1 (plan): Hitler at the front, the generals' alternatives, Manteuffel, fuel per mile
insert(1, 6, ["They offer a less ambitious plan that does not aim to cross the Meuse, but Hitler will not listen.",
              "General Hasso von Manteuffel later says the plan was sent to them as a cut-and-dried Führer order."],
       [film(6, "tg_747", 312, 3.5), film(7, "tg_747", 416, 4)])
insert(1, 11, ["The newest German tank, the Tiger II, consumes two US gallons of fuel per mile.",
               "On 10 December, Hitler arrives on the western front to supervise the offensive, now set for 16 December."],
       [film(11, "tg_747", 704, 3), film(12, "bg_enemy", 185, 3.5)])
# chapter 3 (Peiper): his detour
insert(3, 2, "After capturing Honsfeld, Peiper detoured from his assigned route to get there.", [film(2, "bg_enemy", 280, 3)])
# chapter 4 (Greif): the Aywaille team
insert(4, 9, ["Near Aywaille, on 17 December, one commando team is captured when it fails to give the correct password.",
              "The three men are tried, sentenced to death, and executed by a firing squad on 23 December."],
       [film(9, "bg_univ", 90, 3.5), film(10, "bg_univ", 93, 3)])
# chapter 5 (Verdun): Hitler at the front vs Montgomery
insert(5, 7, ["Montgomery's forces in the north are to strike south.",
              "The two forces plan to meet at Houffalize, to cut off the bulge."],
       [film(7, "bg_tanks", 15, 4), film(8, "bg_tanks", 200, 4)])
# chapter 6 (Nuts): the note's opening, the aide
insert(6, 6, "It begins: The fortune of war is changing.", [film(6, "bg_ansm", 285, 3)])
insert(6, 11, "His aide later recalls that General Mac was the only general he ever knew who did not use profane language.",
       [film(11, "bg_ansm", 62, 3)])
insert(6, 15, ["The Americans are outnumbered approximately five to one, and short of cold-weather gear.",
               "But they hold."], [film(15, "bg_ansm", 190, 4), film(16, "bg_ansm", 300, 3)])
# chapter 7 (sky): Christmas Eve bombing, Hitler's withdrawal
insert(7, 9, "That night, at about 7 p.m., German bombers attack Bastogne and hit an aid station.",
       [film(9, "bg_enemy", 410, 3)])
# chapter 8 (last blow): Bodenplatte planned for 16 Dec
insert(8, 5, "It was planned for 16 December, but bad weather delayed it again and again.", [film(5, "tg_747", 584, 3)])
# chapter 9 (cost): withdrawal, Montgomery's press conference
insert(9, 2, ["On 7 January, Hitler agrees to gradually withdraw his forces from the tip of the bulge.",
              "The same day, Montgomery holds a press conference that mentions no American general except Eisenhower."],
       [film(2, "tg_747", 488, 4), film(3, "pt_bulge", 288, 3.5)])
insert(1, 2, "Hitler feels that his mobile reserves allow him to mount one offensive.", [film(2, "bg_enemy", 190, 3)])
insert(3, 11, "The sentence is later commuted.", [film(11, "pt_bulge", 326, 3)])
insert(6, 3, ["Their commander, Major General Maxwell Taylor, is elsewhere.",
              "So the acting commander of the 101st is his artillery chief, Anthony McAuliffe."],
       [film(3, "pt_bulge", 476, 3), film(4, "bg_ansm", 59, 3.5)])
insert(9, 7, ["Between sixty-three thousand and one hundred and four thousand German soldiers are killed, missing, wounded or captured.",
              "Those men and tanks can never be replaced."],
       [film(7, "bg_white", 240, 4), film(8, "bg_tanks", 260, 3)])

FILMS = {
 "bg_enemy": {"url": IA + "BPR-1155/BPR-1155%20MISC-1155%20The%20Enemy%20Strikes%201944.mp4", "mono": True,
              "credit": "'The Enemy Strikes' (1944/45, captured German film inside): War Department / Army Pictorial Service, NARA BPR-1155 (public domain, via Internet Archive)"},
 "bg_univ": {"url": IA + "1945-01-11_German_Drive_Rolled_Back_By_Allies/1945-01-11_German_Drive_Rolled_Back_By_Allies.mp4",
             "mono": True,
             "credit": "Universal Newsreel, 11 January 1945, 'German Drive Rolled Back by Allies' (public domain, via Internet Archive)"},
 "bg_ansm": {"url": IA + "TheArmy-NavyScreenMagazine55/01%20Bastogne.mp4", "mono": True, "crop": "600:450:0:0",
             "credit": "Army-Navy Screen Magazine 55, 'Bastogne' (1945): US Army / NARA (public domain, via Internet Archive)"},
 "tg_747": {"url": IA + "1945-01-04-Die-Deutsche-Wochenschau-747/1945-01-04-DieDeutscheWochenschauNr.74711m54s720x544.mkv",
            "mono": True, "crop": "690:388:15:75",
            "credit": "Die Deutsche Wochenschau 747 (January 1945) (public domain in the US as seized enemy property, via Internet Archive)"},
 "pt_bulge": {"url": IA + "ARC-39153/ARC-39153.mov", "mono": True,
              "credit": "United News, December 1944, Battle of the Bulge and Bastogne: OWI / NARA 39153 (public domain, via Internet Archive)"},
 "bg_white": {"url": IA + "111-adc-3087/111-adc-3087.mp4", "mono": True,
              "credit": "White tanks and German prisoners in the Ardennes, January 1945: US Army Signal Corps / NARA 111-ADC-3087 (public domain, via Internet Archive)"},
 "bg_tanks": {"url": IA + "111-adc-3097/111-adc-3097.mp4", "mono": True,
              "credit": "Tanks in battle in the Ardennes, January 1945: US Army Signal Corps / NARA 111-ADC-3097 (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True,
 "topic": "Battle of the Bulge",
 "sources": ["Battle of the Bulge", "Siege of Bastogne", "Anthony McAuliffe", "Operation Greif", "Operation Bodenplatte",
             "Malmedy massacre", "Joachim Peiper", "Battle of St. Vith", "Gerd von Rundstedt", "George S. Patton",
             "Otto Skorzeny", "Hasso von Manteuffel", "Walter Model", "101st Airborne Division"],
 "title": "The ENTIRE History of the Battle of the Bulge in {N} Minutes",
 "question": "If the skies had stayed cloudy for another week, could the Germans have reached the Meuse?",
 "summary": ("Hitler's last gamble in the West, from the secret plan of September 1944 to the barrage of 16 December, "
             "Peiper's column, Skorzeny's commandos in American uniforms, Patton's turn north, McAuliffe's 'NUTS!' at "
             "Bastogne, the clearing skies of 23 December, Operation Bodenplatte and the cost of the largest battle the "
             "United States fought in World War II, told with US Army and captured German film, newsreels, the Stars "
             "and Stripes and General McAuliffe's own voice."),
 "tags": ["Battle of the Bulge", "Bastogne", "Nuts", "McAuliffe", "Ardennes offensive", "Patton", "Peiper",
          "Operation Greif", "Skorzeny", "Bodenplatte", "101st Airborne", "WW2 history", "WW2 documentary",
          "world war 2", "entire history"],
 "pronounce": {"Ardennes": "Ar-den", "Bastogne": "Bas-tone", "McAuliffe": "Mac-Aw-liff", "Meuse": "Merz",
               "Antwerp": "Ant-werp", "Rundstedt": "Roont-shtet", "Model": "Mo-del", "Schnee Eifel": "Shnay Eye-fel",
               "St. Vith": "Saint Vit", "Büllingen": "Bul-ing-en", "Malmedy": "Mal-meh-dee", "Peiper": "Pie-per",
               "Liège": "Lee-ezh", "Huy": "Wee", "Greif": "Gryfe", "Skorzeny": "Skor-tsay-nee",
               "Waffen-SS": "Vaf-fen S S", "Verdun": "Ver-dun", "Kinnard": "Kin-ard", "Foy-Notre-Dame": "Fwah Notr Dam",
               "Dinant": "Dee-nan", "Manteuffel": "Man-toy-fel", "Hasso": "Has-so", "Westwall": "Vest-val",
               "Bodenplatte": "Bo-den-plat-te", "Luftwaffe": "Looft-vaf-fe", "Galland": "Gal-and",
               "Houffalize": "Oo-fa-leez", "Moltke": "Molt-ke", "Wacht": "Vakht"},
 "films": FILMS,
 "period_audio": {
  "mca": {"file": "McAuliffe Bastogne 29 December 1944.mp3",
          "url": "https://archive.org/details/GeneralAnthonyCMcAuliffe",
          "speaker": "Brig. Gen. Anthony C. McAuliffe", "date": "DECEMBER 1944",
          "credit": "General Anthony C. McAuliffe recounting the German demand to surrender Bastogne, 29 December 1944: NARA 2326663 (public domain, via Internet Archive)",
          "text": "Through it all, no one doubted for an instant that we would hold the town under any sort of attack the Germans could put on.",
          "excerpt": "the whole recording, loudness normalised"},
  "univ": {"file": "Universal Newsreel German Drive Rolled Back January 1945.mp3",
           "url": "https://archive.org/details/1945-01-11_German_Drive_Rolled_Back_By_Allies",
           "speaker": "Universal Newsreel narrator", "date": "JANUARY 1945",
           "credit": "Universal Newsreel, 11 January 1945, 'German Drive Rolled Back by Allies' (public domain, via Internet Archive)",
           "text": "The Nazis tried every trick, even dressing their troops in captured American uniforms and sending them in jeeps to penetrate our lines.",
           "excerpt": "the newsreel's whole sound, loudness normalised"},
  "hess": {"file": "Army-Navy Screen Magazine 55 Bastogne 1945.mp3",
           "url": "https://archive.org/details/TheArmy-NavyScreenMagazine55",
           "speaker": "Lt. Clair Hess, 101st Airborne", "date": "1945",
           "credit": "Army-Navy Screen Magazine 55, 'Bastogne' (1945), Lt. Clair Hess: US Army / NARA (public domain, via Internet Archive)",
           "text": "And on Saturday morning, the day before Christmas Eve, the sun came up. The most terrific sunrise of the war.",
           "excerpt": "300-380 s of the film's sound, loudness normalised"}},
 "pre": [{"dur": 2.8, "film": "bg_enemy", "from": 200, "to": 202.8, "stamp": ["16 DECEMBER", "1944"],
          "sfx": "explosion_far"}],
 "tone": [MCA, PEIPER, MANT, MODEL, SKORZ, PATTON],
 "whole": [NUTS],
 "trims": {GENS: [0.04, 0.04, 0.04, 0.04], ROAD101: [0.0, 0.0, 0.0, 0.08]},
 "thumb": {"file": TIGER},
 "cover": {"file": TIGER, "x": 0.5, "y": 0.62, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "BATTLE OF THE BULGE", "IN {N} MINUTES"], "key": ["BATTLE", "BULGE"],
           "sizes": [96, 150, 96], "mono": True,
           "variants": [{"file": HANSEN, "x": 0.5, "y": 0.6}, {"file": SOLDIER, "x": 0.5, "y": 0.35}]},
 "promos": [
  {"id": "bulge_nuts", "chapter": 7,
   "sentences": ["Four Germans walk up to Bastogne under a flag of truce.",
                 "The trapped Americans get two hours to surrender.",
                 "The American general writes his answer: one word."],
   "shots": [film(1, "bg_ansm", 135, 4), film(2, "bg_ansm", 180, 4), pic(3, MCA, zoom=1.3, x=0.5, y=0.28)],
   "top": "SURRENDER|OR DIE", "key": ["SURRENDER"],
   "cta": {"kind": "redacted", "line": "HIS ANSWER:", "hidden": "NUTS"}, "end": "WHAT DID HE WRITE?",
   "name": "The Germans Gave Bastogne Two Hours to Surrender. The Answer Was One Word."},
  {"id": "bulge_greif", "chapter": 5,
   "sentences": ["German commandos in American uniforms are loose behind the lines.",
                 "Sentries start testing every officer they stop.",
                 "One American general fails the test and is held at gunpoint: over baseball."],
   "shots": [film(1, "bg_univ", 72, 4), pic(2, MPS, zoom=1.2), film(3, "bg_univ", 78, 3)],
   "top": "FAKE|AMERICANS", "key": ["FAKE"],
   "cta": {"kind": "question"}, "end": "WHAT DID HE GET WRONG?",
   "name": "Germans in American Uniforms. One Baseball Question Could Get You Arrested."}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "bulge.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
