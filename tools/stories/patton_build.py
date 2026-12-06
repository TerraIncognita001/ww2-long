"""The Strange Death of General Patton, Dec 6 (docs/plan/schedule.md: Tue 8.12 02:00 London, F3 one person; the crash
was on 9 Dec 1945): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 =
Patton's OWN voice at the Los Angeles Coliseum, 9 June 1945 ('...the heroic soldiers of the Third Army who are behind
me now and have always been behind me', Signal Corps 111-ADC-9850, NARA 23615); second voices: Patton again ('you
must, must, must continue this war') and the United News burial story of December 1945 ('...survived two wars only to
die of injuries received in an automobile accident'). One open question (was it really an accident? answered in
'Accident?': the claim comes from a 1978 film and later books; the record is a staff car, a truck, a broken neck).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/patton/research.md.
Films (seconds from 1-second sheets work/patton/s_*.jpg): PattonFuneral (Heidelberg 13 and 23 Dec 1945), ARC-39096
(United News, Luxembourg burial), 111-ADC-9850 / 9852 (Los Angeles, June 1945), ADC-3752c (Rhine, March 1945),
ADC-4633b (Linz, May 1945), ADC-2640b (Villers, Nov 1944), ARC-39153 (Bulge, Dec 1944; 424-435 NOT used: shapes in
the snow), 111-ADC-3446 (Bollendorf, Feb 1945; after 238 s NOT used: another subject), ADC-6219 (Hamm, 1946).
Run: python tools/stories/patton_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

NPG = ("General George Patton by Robert F. Cranston, Lee Elkins, and Harry Warnecke, 1945, color carbro print, from the "
       "National Portrait Gallery - NPG-NPG 95 404Patton-000002.jpg")
P43 = "GeorgeSPatton.jpg"
ELG = ("SC 171646 - Lt. Gen. George Patton, commander of II Army Corps, at the front viewing troops south of El Guettar, "
       "Tunisia. 30 March, 1943. (52272132829).jpg")
AUG = "80-G-30392 (31208112801).jpg"
SICILY = "Lt.-General-George-Patton-instructing-troops-in-Sicily.jpg"
BROLO = "Patton speaking with Lt. Col. Lyle Bernard, at Brolo, circa 1943.jpg"
MONTY = "Gen. Bernard Law Montgomery and Lt. Gen. George S. Patton, Jr.,.jpg"
FDRS = "Franklin D. Roosevelt, General Eisenhower, and General Patton in Castelvetrano, Sicily - NARA - 196611.jpg"
EBH = "Eisenhower, Patton, Bradley, Hodges cph.3c35308.jpg"
JENK = ("\"Lt. Gen. George S. Patton, U.S. Third Army commander, pins the Silver Star on Private Ernest A. Jenkins of New "
        "York Cit - NARA - 535724.jpg")
BAST = ("(Photograph of General Dwight D. Eisenhower, Lt. General Omar N. Bradley, and Lt. General George S. Patton "
        "Surveying Bastogne, Belgium) - DPLA - 497453bc458a80fe9f2a1fceb09472bb.jpg")
MCA = "Anthony McAuliffe and George Patton.jpg"
WILLIE = "Three Generals And Willie.jpg"
LA = "Patton during a welcome home parade in Los Angeles, June 9, 1945.jpg"
CAR1 = "General George S. Patton Car Accident 1945.jpg"
CAR2 = "General George S. Patton Car Accident.jpg"
FUN2 = "Funeral of General Patton 02.jpg"
PROC = "Patton funeral procession.jpg"
GRAVE = "Gravesite of Gen. George Patton at the American Army Cemetery in Hamm, Luxembourg.jpg"
P45 = "George S. Patton 1945.jpg"
DUMMY = "Dummy Vehicles and Equipment USED For Deception during the Second World War H42531.jpg"

LA_SRC = "GENERAL PATTON · LOS ANGELES, 9 JUNE 1945"
UN_SRC = "UNITED NEWS · DECEMBER 1945"

M_CH = {"places": [{"label": "DOVER", "lat": 51.13, "lon": 1.31, "side": "blue"},
                   {"label": "PAS DE CALAIS", "lat": 50.6, "lon": 2.2, "side": "red"},
                   {"label": "NORMANDY", "lat": 49.3, "lon": -0.6, "side": "red"}], "routes": [], "pad": 1.5}
M_CH2 = {"places": [{"label": "PORTSMOUTH", "lat": 50.8, "lon": -1.09, "side": "blue"},
                    {"label": "NORMANDY", "lat": 49.33, "lon": -0.6, "side": "red"},
                    {"label": "PAS DE CALAIS", "lat": 50.6, "lon": 2.2, "side": "red"}],
         "routes": [[0, 1, "blue", 0.15]], "pad": 1.5}
M_FR = {"places": [{"label": "AVRANCHES", "lat": 48.68, "lon": -1.36, "side": "blue"},
                   {"label": "BRITTANY", "lat": 48.11, "lon": -2.6, "side": "red"},
                   {"label": "LE MANS", "lat": 48.0, "lon": 0.2, "side": "red"},
                   {"label": "ARGENTAN", "lat": 48.74, "lon": -0.02, "side": "red"}],
        "routes": [[0, 1, "blue", 0.1], [0, 2, "blue", 0.1], [2, 3, "blue", 0.2]], "pad": 1.2}
M_BULGE = {"places": [{"label": "SAARBRUCKEN", "lat": 49.24, "lon": 6.99, "side": "blue"},
                      {"label": "BASTOGNE", "lat": 50.0, "lon": 5.72, "side": "blue"},
                      {"label": "ARDENNES", "lat": 50.35, "lon": 6.2, "side": "red"}],
           "routes": [[0, 1, "blue", 0.25]], "pad": 1.2}


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def fbeat(after, *shots):
    return {"after": after, "shots": [{"dur": d, "film": f, "from": x, "to": x + d, **({"sfx": s} if s else {})}
                                      for d, f, x, s in shots]}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d} if not str(f).endswith((".jpg", ".jpeg", ".tif"))
                      else {"dur": d, "file": f} for d, f, x in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d, "source": source} for d, f, x in shots]}


C = [
 {"title": "", "mode": "action", "sentences": [
  "On 9 December 1945, near Mannheim in occupied Germany, an American staff car hits an Army truck.",
  "In the back seat sits General George S. Patton, the Allied commander the German High Command respected most.",
  "He has survived two world wars, and the others in the car are only slightly hurt.",
  "But Patton cannot move: his neck is broken.",
  "Thirty years later, a film and then books ask one question: was it really an accident?",
  "And the road to that car begins in Sicily, in the summer of 1943."],
  "shots": [
   film(1, "pt_grave", 106.5, 2.8, stamp=["MANNHEIM"]),
   film(1, "pt_fun", 176, 2),
   pic(2, NPG, reveal=[0.72, 0.26], name="GEORGE S. PATTON", role="GENERAL, U.S. ARMY"),
   film(3, "pt_linz", 76, 3),
   pic(3, CAR1, zoom=1.1),
   film(4, "pt_fun", 5, 4),
   pic(5, CAR2, zoom=1.1, note="ACCIDENT?"),
   pic(6, SICILY, zoom=1.1)],
  "beats": [voice(1, "la", 71.0, 77.6, LA_SRC, (3.4, "pt_la", 131), (3.2, "pt_la", 134.4))]},

 {"title": "Messina", "mode": "action", "stamp": ["SICILY"], "sentences": [
  "But Sicily, in the summer of 1943, makes Patton famous, and nearly ends his career.",
  "He commands the U.S. Seventh Army, two hundred thousand men.",
  "Ordered at first to protect the British flank, he gets permission to take Palermo, and then races for Messina.",
  "On 16 August, his troops take Messina, and he is the first Allied commander to reach it.",
  "His army kills or captures 113,000 Axis troops.",
  "But on 3 August, at a hospital in Nicosia, Patton has slapped a soldier suffering from battle fatigue.",
  "A week later, he slaps a second soldier.",
  "He orders both men back to the front, and rails against cowardice.",
  "Eisenhower makes him apologise, and Patton does, to both soldiers, to the doctors, and to his troops.",
  "Eisenhower keeps the story out of the press.",
  "But in November, the journalist Drew Pearson reveals it on his radio program.",
  "Members of Congress attack him, and so does General Pershing.",
  "Patton does not command troops in combat for eleven months.",
  "Omar Bradley, his junior, is given the First Army for the invasion of France."],
  "shots": [
   pic(1, SICILY, zoom=1.4, x=0.45, y=0.4),
   film(2, "pt_linz", 3, 3.5, note="200,000 MEN"),
   pic(3, MONTY, zoom=1.1, label="PALERMO · JULY 1943"),
   pic(4, BROLO, zoom=1.15, x=0.5, y=0.45, trim=[0.0, 0.0, 0.0, 0.06]),
   pic(5, BROLO, zoom=1.6, x=0.55, y=0.4, trim=[0.0, 0.0, 0.0, 0.06]),
   pic(6, P43, zoom=1.1, x=0.5, y=0.35),
   pic(7, ELG, zoom=1.15, x=0.5, y=0.3),
   film(8, "pt_vill", 95, 3.5),
   pic(9, FDRS, zoom=1.2, x=0.55, y=0.45),
   film(10, "pt_rhine", 74, 3.5, name="DWIGHT D. EISENHOWER", role="SUPREME ALLIED COMMANDER"),
   film(11, "pt_linz", 75, 3.5),
   pic(12, P43, zoom=1.5, x=0.5, y=0.3),
   film(13, "pt_rhine", 31, 3.5),
   film(14, "pt_rhine", 79, 3.5, name="OMAR BRADLEY", role="U.S. ARMY")],
  "beats": [quote(12, "Patton is indispensable to the war effort—one of the guarantors of our victory.",
                  "DWIGHT D. EISENHOWER", "PRIVATELY, 1943", (4.5, FDRS, 0), (4, "pt_rhine", 94))]},

 {"title": "The Phantom Army", "mode": "people", "stamp": ["DOVER"], "sentences": [
  "But the Germans fear Patton, so in 1944 the Allies make them believe he is in Dover.",
  "The German High Command respects him more than any other Allied commander.",
  "He is named commander of the First United States Army Group.",
  "But that army is fake, made of decoys, props and false radio traffic.",
  "Double agents feed German intelligence false reports that Patton will land at the Pas de Calais.",
  "On 6 June 1944, the real invasion comes in Normandy.",
  "Even then, the German 15th Army waits at the Pas de Calais for Patton.",
  "Meanwhile, he trains his real army, the Third Army, for battle."],
  "shots": [
   pic(1, DUMMY, zoom=1.1),
   film(2, "pt_linz", 77, 3.5),
   pic(3, AUG, zoom=1.3, x=0.5, y=0.35),
   pic(4, DUMMY, zoom=1.5, x=0.4, y=0.55, sfx="radio_static"),
   {"s": 5, "map": M_CH},
   {"s": 6, "map": M_CH2},
   pic(7, ELG, zoom=1.5, x=0.5, y=0.3),
   film(8, "pt_vill", 104, 4),
   film(8, "pt_vill", 125, 3)]},

 {"title": "Out of Fuel", "mode": "action", "stamp": ["NORMANDY"], "sentences": [
  "But on 1 August 1944, Patton's Third Army goes into battle in Normandy.",
  "It attacks in every direction at once: west into Brittany, south, east and north.",
  "From Avranches to Argentan, it covers sixty miles in two weeks.",
  "It helps to trap several hundred thousand German soldiers in the Falaise Pocket.",
  "Every day, Patton is briefed on secret Ultra intelligence.",
  "But on 31 August, near the Moselle River, the Third Army runs out of fuel.",
  "Supplies go first to Montgomery, for Operation Market Garden.",
  "Once, Patton receives only one-eighteenth of the fuel he has asked for.",
  "In the autumn, he fights his way into Lorraine, towards the city of Metz.",
  "He pins medals on his men in the field, and drives them on."],
  "shots": [
   film(1, "pt_rhine", 14, 4, sfx="tank_engine"),
   {"s": 2, "map": M_FR},
   film(3, "pt_rhine", 20, 3, note="60 MILES"),
   film(4, "pt_bulge", 437, 3.5),
   pic(5, WILLIE, zoom=1.1),
   film(6, "pt_boll", 65, 3.5),
   pic(7, MONTY, zoom=1.5, x=0.4, y=0.4),
   film(8, "pt_vill", 176, 4),
   pic(9, JENK, zoom=1.1, x=0.5, y=0.4, trim=[0.0, 0.0, 0.0, 0.05]),
   film(10, "pt_vill", 132, 4)],
  "beats": [fbeat(6, (2.5, "pt_boll", 186, "tank_engine"), (2.5, "pt_rhine", 109, None), (2.5, "pt_boll", 211, None))]},

 {"title": "Play Ball", "mode": "action", "stamp": ["ARDENNES"], "sentences": [
  "But on 16 December 1944, Germany strikes back in the Ardennes.",
  "Twenty-nine German divisions hit a weak point in the Allied lines.",
  "American paratroopers are trapped at Bastogne.",
  "On 19 December, Eisenhower calls his generals to a meeting near Verdun.",
  "He asks Patton how long it will take him to turn north and attack.",
  "Patton says he can attack with three divisions in 48 hours.",
  "Eisenhower does not believe him, and orders the attack for 22 December.",
  "But Patton has prepared three plans before the meeting.",
  "He phones his headquarters and says two words: Play ball.",
  "Within a few days, more than 133,000 Third Army vehicles are on the move.",
  "In the middle of winter, he turns six divisions north.",
  "In Bastogne, the trapped men pick up supplies dropped from the air.",
  "On 26 December, the 4th Armored Division reaches Bastogne.",
  "Patton calls it his biggest battle.",
  "In 281 days of combat, his army crosses 24 major rivers.",
  "In May 1945, the war in Europe is over."],
  "shots": [
   film(1, "pt_bulge", 408, 4, sfx="tank_engine"),
   film(2, "pt_bulge", 444, 3, sfx="explosion_far"),
   film(3, "pt_bulge", 421, 2.5),
   pic(4, EBH, zoom=1.1),
   film(5, "pt_rhine", 75, 3),
   film(6, "pt_linz", 79, 3, note="48 HOURS"),
   pic(7, EBH, zoom=1.5, x=0.45, y=0.4),
   film(8, "pt_boll", 35, 3.5),
   film(9, "pt_boll", 58, 3.5),
   film(10, "pt_bulge", 396, 3.5, note="133,000 VEHICLES"),
   {"s": 11, "map": M_BULGE},
   film(12, "pt_bulge", 344, 3.5, sfx="plane_flyby"),
   film(12, "pt_bulge", 386, 3),
   film(13, "pt_bulge", 469, 3.5),
   pic(13, MCA, zoom=1.1),
   pic(14, BAST, zoom=1.15, x=0.5, y=0.45, trim=[0.04, 0.04, 0.04, 0.08]),
   film(15, "pt_boll", 203, 3, note="24 RIVERS"),
   film(16, "pt_linz", 93, 3.5)],
  "beats": [quote(5, "As soon as you're through with me.", "GEORGE S. PATTON", "TO EISENHOWER, 19 DECEMBER 1944",
                  (3.5, "pt_rhine", 95)),
            fbeat(13, (2.5, "pt_bulge", 348, "plane_flyby"), (2.5, "pt_bulge", 361, None), (2.5, "pt_bulge", 466, None))]},

 {"title": "Homecoming", "mode": "people", "stamp": ["LOS ANGELES"], "sentences": [
  "But Patton is not finished with war, and in June 1945 he comes home to a hero's welcome in Los Angeles.",
  "In Boston, he speaks to twenty thousand people, among them wounded veterans of the Third Army.",
  "He says a man who dies in battle is frequently a fool, and angers the Gold Star Mothers.",
  "In Los Angeles, he rides through the streets in an open car.",
  "At the Memorial Coliseum, he speaks to a crowd of 100,000, and reminds them that Japan is not yet beaten.",
  "He begs General Marshall to send him to the Pacific.",
  "But on 14 June, the Secretary of War decides that he will not go.",
  "Instead, he is sent back to Europe, to the army of occupation."],
  "shots": [
   film(1, "pt_lap", 104, 4),
   film(2, "pt_lap", 158, 3.5),
   film(3, "pt_lap", 143, 3.5),
   pic(4, LA, zoom=1.1),
   film(4, "pt_lap", 200, 3),
   film(5, "pt_la", 40, 4, note="100,000"),
   film(6, "pt_lap", 112, 3.5),
   film(7, "pt_lap", 145, 3),
   film(8, "pt_linz", 13, 3.5)],
  "beats": [voice(5, "la", 8.7, 16.6, LA_SRC, (4.0, "pt_la", 68.7), (3.9, "pt_la", 72.7))]},

 {"title": "The Governor", "mode": "people", "stamp": ["BAVARIA"], "sentences": [
  "But in Bavaria, Patton is a soldier without a war.",
  "He is its military governor, in charge of removing Nazis from power.",
  "When the war against Japan ends, he writes his saddest words in his diary.",
  "His words and actions become more and more erratic.",
  "He keeps former Nazi Party members in their posts.",
  "He compares the Nazis to Democrats and Republicans.",
  "In the camps he oversees, most of the displaced persons are Jews who survived the Holocaust.",
  "His diary is full of antisemitic remarks about them.",
  "His biographer, Martin Blumenson, writes: Clearly, he had become delusional.",
  "On 28 September 1945, after a heated exchange with Eisenhower, he is relieved as governor.",
  "On 7 October, he loses the Third Army.",
  "One author, Anthony Cave Brown, writes that he is removed for saying that America fought the wrong enemy: Germany instead of Russia."],
  "shots": [
   pic(1, P45, zoom=1.1, x=0.5, y=0.3),
   film(2, "pt_linz", 24, 3.5),
   pic(3, P45, zoom=1.5, x=0.5, y=0.25),
   film(4, "pt_rhine", 87, 3),
   film(5, "pt_linz", 46, 3),
   film(6, "pt_linz", 30, 3),
   film(7, "pt_boll", 98, 3),
   film(8, "pt_boll", 144, 3.5),
   film(9, "pt_boll", 155, 3),
   film(10, "pt_rhine", 76, 3),
   film(11, "pt_vill", 113, 3.5),
   film(12, "pt_linz", 89, 4)],
  "beats": [quote(3, "Yet another war has come to an end, and with it my usefulness to the world.",
                  "GEORGE S. PATTON", "HIS DIARY, AUGUST 1945", (4.5, "pt_rhine", 96), (3.5, "pt_linz", 80)),
            quote(11, "All good things must come to an end. The best thing that has ever happened to me thus far is the honor and privilege of having commanded the Third Army.",
                  "GEORGE S. PATTON", "FAREWELL TO THE THIRD ARMY, OCTOBER 1945",
                  (5, "pt_vill", 182), (5, "pt_boll", 12))]},

 {"title": "The Last Drive", "mode": "action", "stamp": ["BAD NAUHEIM"], "sentences": [
  "But Patton has one last command, at Bad Nauheim.",
  "His Fifteenth Army is only a small staff writing the history of the war, and he soon loses interest.",
  "He travels to Paris, Brussels, Luxembourg and Verdun, and to Stockholm, to meet the athletes of the 1912 Olympics.",
  "He decides to leave the post, and not to come back to Europe.",
  "His Christmas leave starts on 10 December.",
  "The day before, his chief of staff, General Hobart Gay, takes him pheasant hunting near Speyer, to lift his spirits.",
  "His usual driver has left the Army, so a young private, Horace Woodring, drives.",
  "Woodring joined the Army at fifteen, by lying about his age.",
  "Patton and Gay sit in the back of a 1938 Cadillac limousine.",
  "Patton sees wrecked cars along the side of the road.",
  "Moments later, an Army truck turns in front of them.",
  "The truck's driver is Robert L. Thompson.",
  "The Cadillac hits it.",
  "Patton is thrown into the partition between the front and back seats.",
  "Gay and the others are only slightly hurt.",
  "Patton is bleeding from a gash to the head, and says he is paralysed."],
  "shots": [
   film(1, "pt_fun", 71, 3),
   film(2, "pt_fun", 74, 3),
   film(3, "pt_grave", 26, 3.5),
   film(4, "pt_un46", 272, 3),
   film(5, "pt_fun", 176, 2.5),
   film(6, "pt_grave", 102, 3.5),
   film(7, "pt_fun", 30, 3.5),
   film(8, "pt_fun", 41, 3),
   film(9, "pt_fun", 25, 3.5, note="1938 CADILLAC"),
   film(10, "pt_boll", 190, 3),
   film(11, "pt_fun", 128, 3),
   film(12, "pt_fun", 125, 2.5),
   pic(13, CAR1, zoom=1.0, sfx="explosion_close"),
   pic(14, CAR2, zoom=1.3, x=0.5, y=0.55),
   film(15, "pt_fun", 32, 3),
   film(16, "pt_fun", 143, 3)],
  "beats": [quote(10, "How awful war is. Think of the waste.", "GEORGE S. PATTON", "9 DECEMBER 1945",
                  (4, "pt_bulge", 444)),
            fbeat(13, (3, "pt_fun", 173, "low_rumble"), (3, "pt_fun", 145, None))]},

 {"title": "Twelve Days", "mode": "people", "stamp": ["HEIDELBERG"], "sentences": [
  "But in the hospital at Heidelberg, the doctors find a broken neck.",
  "Two vertebrae are fractured and dislocated, and he is paralysed from the neck down.",
  "For most of the next twelve days, he lies in spinal traction.",
  "Only one visitor is allowed in: his wife, Beatrice, flown in from the States.",
  "He is told he will never ride a horse again, or lead a normal life.",
  "Everyone looks for someone to blame, but Patton will not let the crash be blamed on Woodring.",
  "On 21 December 1945, at about six in the evening, he dies in his sleep.",
  "His heart fails, and his lungs fill with fluid: a blood clot, caused by the paralysis.",
  "He is sixty years old."],
  "shots": [
   film(1, "pt_fun", 8, 4, label="HEIDELBERG · 13 DECEMBER 1945"),
   film(2, "pt_fun", 14, 3.5),
   pic(3, NPG, zoom=1.6, x=0.5, y=0.25),
   film(4, "pt_un46", 291, 3.5),
   film(5, "pt_un46", 308, 3.5),
   film(6, "pt_fun", 38, 3.5),
   film(7, "pt_fun", 146, 3.5),
   film(8, "pt_fun", 150, 3),
   pic(9, AUG, zoom=1.4, x=0.5, y=0.3)],
  "beats": [voice(7, "un", 25.3, 31.7, UN_SRC, (3.2, "pt_un46", 268), (3.2, "pt_un46", 272))]},

 {"title": "With His Men", "mode": "people", "stamp": ["LUXEMBOURG"], "sentences": [
  "But Patton does not go home: he has asked to be buried in Luxembourg, with his men.",
  "In Heidelberg, soldiers carry out his flag-covered casket.",
  "Crowds line the streets as it passes.",
  "His widow rides with the casket.",
  "On 24 December, he is buried at the American military cemetery at Hamm, in Luxembourg City.",
  "Behind the casket walks his horse, with his boots reversed in the stirrups.",
  "He lies among the men of the Third Army who died in the war.",
  "So many visitors come that his grave is moved to the front of the plots, where it still is.",
  "His dog, Willie, is sent home to his family, and outlives him."],
  "shots": [
   film(1, "pt_un46", 275, 3.5),
   film(2, "pt_fun", 224, 4),
   film(3, "pt_fun", 56, 3),
   pic(3, PROC, zoom=1.1),
   film(4, "pt_fun", 98, 3.5),
   film(5, "pt_un46", 302, 3),
   pic(5, FUN2, zoom=1.1),
   film(6, "pt_un46", 309, 3.5),
   film(7, "pt_un46", 324, 3),
   pic(8, GRAVE, zoom=1.1, x=0.5, y=0.45, label="HAMM · 1949"),
   film(8, "pt_grave", 110.8, 2.8),
   pic(9, WILLIE, zoom=1.5, x=0.6, y=0.6)],
  "beats": [voice(7, "un", 62.1, 66.2, UN_SRC, (4.2, "pt_un46", 322))]},

 {"title": "Accident?", "mode": "people", "stamp": ["1978"], "sentences": [
  "But in 1978, an American film tells another story.",
  "Brass Target, based on a novel by Frederick Nolan, shows Patton killed in a staged traffic accident.",
  "For more than thirty years, his death has been seen as an unfortunate accident.",
  "Critics accuse the studio, MGM, of hyping a conspiracy theory to sell the film.",
  "More books follow, and in 2008 a best-seller, Target: Patton, claims there was a plot to kill him.",
  "The driver, Horace Woodring, goes home to Kentucky after the war.",
  "He names his son John Patton Woodring.",
  "He sells cars in Michigan until his death, in 2003.",
  "Patton survives the war, and dies after a crash on a German road, the day before his leave.",
  "He lies today in Luxembourg, in front of the men he led."],
  "shots": [
   film(1, "pt_lap", 230, 3),
   film(2, "pt_grave", 108, 2.5),
   film(3, "pt_un46", 330, 3),
   film(4, "pt_fun", 264, 3),
   film(5, "pt_fun", 282, 3.5),
   film(6, "pt_rhine", 109, 3),
   film(7, "pt_un46", 336, 3),
   film(8, "pt_grave", 111.5, 2),
   film(9, "pt_rhine", 98, 2.5),
   film(10, "pt_un46", 342, 2.8),
   film(10, "pt_grave", 117, 2.5)]},
]

FILMS = {
 "pt_fun": {"url": IA + "PattonFuneral/PattonFuneral.mov", "mono": True,
            "credit": "General George S. Patton Jr. Funeral, Heidelberg, December 1945: US Army Signal Corps (public domain, via Internet Archive)"},
 "pt_un46": {"url": IA + "ARC-39096/ARC-39096.mov", "mono": True,
             "credit": "United News, December 1945 / January 1946, 'General Patton Laid to Rest in Luxemburg': OWI / NARA 39096 (public domain, via Internet Archive)"},
 "pt_la": {"url": IA + "111-adc-9850/111-adc-9850.mp4", "mono": True, "crop": "720:405:0:0",
           "credit": "Generals Patton and Doolittle in Los Angeles, 9 June 1945: US Army Signal Corps / NARA 111-ADC-9850 (public domain, via Internet Archive)"},
 "pt_lap": {"url": IA + "111-adc-9852/111-adc-9852.mp4", "mono": True, "crop": "720:405:0:20",
            "credit": "Generals Patton and Doolittle arriving at Los Angeles, 9 June 1945: US Army Signal Corps / NARA 111-ADC-9852 (public domain, via Internet Archive)"},
 "pt_rhine": {"url": IA + "ADC-3752c/ADC-3752c.mov", "mono": True,
              "credit": "Generals Eisenhower, Bradley, Patton tour Rhine bridgehead, March 1945: US Army Signal Corps / NARA ADC-3752c (public domain, via Internet Archive)"},
 "pt_linz": {"url": IA + "ADC-4633b/ADC-4633b.mov", "mono": True,
             "credit": "General Patton and Russians meet, Linz, Austria, May 1945: US Army Signal Corps / NARA ADC-4633b (public domain, via Internet Archive)"},
 "pt_vill": {"url": IA + "ADC-2640b/ADC-2640b.mov", "mono": True,
             "credit": "General Patton addresses officers of the 5th Division, Villers, France, November 1944: US Army Signal Corps / NARA ADC-2640b (public domain, via Internet Archive)"},
 "pt_bulge": {"url": IA + "ARC-39153/ARC-39153.mov", "mono": True,
              "credit": "United News, December 1944, Battle of the Bulge and Bastogne: OWI / NARA 39153 (public domain, via Internet Archive)"},
 "pt_boll": {"url": IA + "111-adc-3446/111-adc-3446.mp4", "mono": True, "crop": "720:405:0:20",
             "credit": "Generals Patton and Eddy, Bollendorf, Germany, February 1945: US Army Signal Corps / NARA 111-ADC-3446 (public domain, via Internet Archive)"},
 "pt_grave": {"url": IA + "ADC-6219/ADC-6219.mov", "mono": True,
              "credit": "Eisenhower visits Patton's grave, Luxembourg, September 1946: US Army Signal Corps / NARA ADC-6219 (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Death of George S. Patton",
 "sources": ["George S. Patton", "George S. Patton slapping incidents", "Operation Fortitude", "Hobart R. Gay",
             "Horace Woodring", "Willie (dog)", "Brass Target", "Siege of Bastogne", "Battle of the Bulge",
             "United States Army Central"],
 "title": "The Strange Death of General Patton",
 "question": "Was Patton's death just a tragic accident, or do you think there is more to the story?",
 "summary": ("General George S. Patton survived two world wars and died after a car crash on a German road, the day "
             "before he was going home. From Sicily and the slapping scandal to the phantom army, the relief of "
             "Bastogne, his own voice in Los Angeles, his fall as governor of Bavaria, the crash near Mannheim, twelve "
             "days in a Heidelberg hospital and his burial with his men in Luxembourg, this is the whole story, told "
             "with Signal Corps film, the newsreel of his funeral and Patton's own recorded words."),
 "tags": ["George Patton", "General Patton", "death of Patton", "Patton car crash", "Patton assassination",
          "Third Army", "Battle of the Bulge", "Bastogne", "Eisenhower", "WW2 generals", "WW2 history",
          "WW2 documentary", "world war 2"],
 "pronounce": {"Mannheim": "Man-hime", "Nicosia": "Nee-ko-see-a", "Messina": "Meh-see-na", "Palermo": "Pa-ler-mo",
               "Avranches": "Av-ronsh", "Argentan": "Ar-zhon-ton", "Falaise": "Fa-lez", "Moselle": "Mo-zel",
               "Metz": "Mess", "Bastogne": "Bas-tone", "Ardennes": "Ar-den", "Verdun": "Ver-dun",
               "Nauheim": "Now-hime", "Speyer": "Shpy-er", "Heidelberg": "Hi-del-berg", "Blumenson": "Bloo-men-son",
               "Hamm": "Hahm", "Pershing": "Per-shing", "Calais": "Ka-lay", "Beatrice": "Bee-a-tris",
               "Woodring": "Wood-ring", "Nolan": "No-lan", "MGM": "M G M"},
 "films": FILMS,
 "period_audio": {
  "la": {"file": "Patton Los Angeles Coliseum 9 June 1945.mp3",
         "url": "https://archive.org/details/111-adc-9850",
         "speaker": "George S. Patton", "date": "9 JUNE 1945",
         "credit": "General George S. Patton speaking at the Los Angeles Memorial Coliseum, 9 June 1945: US Army Signal Corps / NARA 111-ADC-9850 (public domain, via Internet Archive)",
         "text": "...and the heroic soldiers of the Third Army who are behind me now and have always been behind me. / But remember these people and remember that you must, must, must continue this war.",
         "excerpt": "60-140 s of the film's sound"},
  "un": {"file": "United News Patton Laid to Rest December 1945.mp3",
         "url": "https://archive.org/details/ARC-39096",
         "speaker": "United News narrator", "date": "DECEMBER 1945",
         "credit": "United News, 'General Patton Laid to Rest in Luxemburg', December 1945: OWI / NARA 39096 (public domain, via Internet Archive)",
         "text": "...the famous general who survived two wars only to die of injuries received in an automobile accident. / ...where he will be committed to the company of his comrades with whom he fought so well.",
         "excerpt": "260-330 s of the film's sound"}},
 "pre": [{"dur": 2.8, "film": "pt_fun", "from": 19.5, "to": 22.3, "stamp": ["9 DECEMBER", "1945"], "sfx": "explosion_far"}],
 "tone": [NPG, P43, ELG, AUG, SICILY, BROLO, MONTY, FDRS, EBH, JENK, BAST, MCA, WILLIE, LA, P45],
 "whole": [DUMMY],
 "trims": {CAR1: [0.09, 0.09, 0.0, 0.0], BROLO: [0.0, 0.0, 0.0, 0.06], JENK: [0.0, 0.0, 0.0, 0.05], BAST: [0.04, 0.04, 0.04, 0.08]},
 "thumb": {"file": NPG},
 "cover": {"layout": "nickname", "file": NPG, "grade": "color", "x": 0.5, "y": 0.32, "zoom": 1.0,
           "sub": "THE STRANGE DEATH OF", "key": "PATTON", "words": "KILLED BY A CAR CRASH · 1945",
           "text": ["PATTON", "CAR CRASH 1945"], "note": "he survived two world wars and died after a car crash",
           "variants": [
            {"layout": "split", "file": NPG, "file2": CAR1, "grade": "color", "grade2": "mono", "x": 0.5, "y": 0.3,
             "x2": 0.5, "y2": 0.5, "plates": "GENERAL PATTON|9 DECEMBER 1945", "words": "ACCIDENT?", "key": "", "sub": ""},
            {"layout": "arrow", "file": CAR1, "grade": "mono", "x": 0.5, "y": 0.5, "words": "PATTON'S|LAST CAR",
             "key": "PATTON'S", "arrow": [0.82, 0.82, 0.62, 0.62], "sub": ""}]},
 "promos": [
  {"id": "patton_bulge", "chapter": 4,
   "sentences": ["The Germans attack in the snow, and American paratroopers are trapped at Bastogne.",
                 "Eisenhower asks Patton how long he needs to turn his army north.",
                 "Patton gives his answer: as soon as you're through with me."],
   "shots": [film(1, "pt_bulge", 408, 4), film(2, "pt_rhine", 74, 4), film(3, "pt_rhine", 93, 5)],
   "top": "PATTON'S ANSWER|TO EISENHOWER", "key": ["PATTON'S"],
   "cta": {"kind": "number", "big": "48", "line": "HOURS. COULD HE DO IT?"}, "end": "COULD HE DO IT?",
   "name": "Eisenhower Asked Patton How Fast He Could Reach Bastogne"},
  {"id": "patton_crash", "chapter": 7,
   "sentences": ["Patton survives two world wars and is going home for Christmas.",
                 "The day before he leaves, his car hits an Army truck.",
                 "The others are only slightly hurt, but Patton: his neck is broken."],
   "shots": [film(1, "pt_un46", 268, 4), film(2, "pt_fun", 128, 3), pic(3, CAR1, zoom=1.1)],
   "top": "PATTON'S|LAST DRIVE", "key": ["PATTON'S"],
   "cta": {"kind": "redacted", "line": "A CRASH, AND PATTON'S", "hidden": "NECK IS BROKEN"},
   "end": "WHAT HAPPENED TO PATTON?",
   "name": "Patton Survived Two World Wars. Then He Got in This Car."}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "patton.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
