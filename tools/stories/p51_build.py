"""The P-51 Mustang, Dec 24 (slot Sun 27.12 21:00 London; F1 The Entire History): a hand story in the NEW FORMAT (CLAUDE.md,
Nov 23): voice No. 3; the speech after sentence 1 = General Doolittle himself at his desk in 'The Fight for the Sky' (Army Air
Forces, 1945: NEW): 'It is desirable that we peel off as many fighters as possible...'; second voices: that film's narrator on
February 1944, quotes of Schmued, Hitchcock, the bomber leader of 11 January 1944 and Goering word for word from the articles.
One open question (how does an airplane that the US Army never ordered win the sky over Germany?), answered in the last
chapter: Britain ordered it, a man born in Germany drew it, an English engine and an American polo player made it work.
Curdes's dropped message and his later words carry a slur: NOT used. The losses at Schweinfurt: the articles disagree on the
men, so only the bombers are given. Only pictures of the 1940s-50s (no restored aircraft).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Run: python tools/stories/p51_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

SCH1 = "Edgar Schmued (1).jpg"
SCH2 = "Edgar Schmued (2).jpg"
SCH3 = "Edgar Schmued.jpg"
CONS = "P-51 Mustang fighter plane in construction, North American Aviation, Inc, Los Angeles, Calif.jpg"
PAINT = ("On North American's outdoor assembly line, a painter cleans the tail section of a P-51 fighter prior to spraying the "
         "olive-drab camouflage of the U.S. Army.jpg")
WING = "Two women employees of North American Aviation, Incorporated, assembling a section of a wing for a P-51 fighter plane.jpg"
GEAR = ("A young woman employee of North American Aviation, Incorporated, working over the landing gear mechanism of a P-51 fighter "
        "plane, Inglewood, Calif.jpg")
EMPL = "Employees at North American Aviation 1a35320v.jpg"
A36P = "A-36A production Inglewood Oct 1942.jpg"
XP51 = "North American XP-51 Mustang - GPN-2000-001247.jpg"
XP39 = "XP-51, serial number 41-039.jpg"
TUNNEL = "P-51 Mustang in Full Scale Tunnel - GPN-2000-001248.jpg"
RAFP = "Royal Air Force Army Co-operation Command, 1940-1943. CH9543.jpg"
A36N = "86fg-north-africa-a36-1943.jpg"
ME = "A Merlin Is Made- the Production of Merlin Engines at a Rolls Royce Factory, 1942 D12"
MER1, MER2, MER3, MER4 = ME + "125.jpg", ME + "112.jpg", ME + "113.jpg", ME + "095.jpg"
HIT1 = "Thomas Hitchcock Jr..jpg"
HIT2 = "Lieut. Thomas Hitchcock, Jr., of Westbury, L. I., and the machine in which he was shot down and captured by Germans.jpg"
HIT3 = "Thos. Hitchcock Jr. LCCN2014718749.jpg"
POLO = "1921-American-Team.jpg"
B17S = "B-17F formation over Schweinfurt, Germany, August 17, 1943.jpg"
B17F = "Schweinfurt in flames while a B-17 heads for home, 14 October 1943.jpg"
CONTR = "Boeing B-17F Flying Fortresses in flight with contrails.jpg"
DING = "079 DING HAO.jpg"
DINGC = "356FS - North American P-51B-5 Mustang 43-6315 Ding Hao.jpg"
HOWA = "James Howard April 1944.jpg"
HOWC = "Jim Howard onboard his P-51B.jpg"
HOWM = "Jim Howard with Medal of Honor.jpg"
HOWS = "Medal of Honor - James H. Howard.jpg"
HOWG = "354th Fighter Group squadron commanders.jpg"
B356 = "P-51B 356FS 354FG 1944.jpg"
GOX = "354th Fighter Group - P-51B Mustang at RAF Goxhill.jpg"
BLAK = "Don Gentile and Don Blakeslee Distinguished Service Cross presentation.jpg"
GENS = ("Generals Anton; Eisenhower; Carl Spaatz; Jimmy Doolittle, CO 8th Air Force; Gen. William Kepner, CO, 8th AF Fighter "
        "Command, Col. Don Blakeslee.Debden April 1944.JPG")
DEBD = "RAF Debden - 8th Fighter Command P-51D Mustangs on Line.jpg"
LINE = "Line of 65th Fighter Wing P-51s.jpg"
FG4 = "4fg-p51-vf.jpg"
GOER = "Hermann Göring - Röhr (3x4 cropped).jpg"
BOTT = '"Bottisham Four" - Four P-51 Mustangs fighters in flight.jpg'
ECH = "C-1098 - A stacked-down echelon of P-51 Mustang fighters heading homeward after an uneventful bomber escort mission over Europe, (52289765424).jpg"
BOTG = "RAF Bottisham - 361st Fighter Group - P-51B Mustangs at Bottisham.jpg"
BOMB = "RAF Bottisham - 361st Fighter Group - P-51D Mustang 44-13704 Bombing.jpg"
B24 = "B-24s 458th BG with P-51s.jpg"
C355 = "355fg-p51b-wwii.jpg"
TAKE = "North American P-51B prepare for take-off 061023-F-1234P-015.jpg"
SNOOT = "P-51 Mustang 42-106703 Snoot's Sniper FRE 006033.jpg"
INFL = "P-51B in Flight.jpg"
SWEET = "Little Sweetie 4 (P-51).jpg"
HONEY = "Hurry Home Honey P-51 inflight.jpg"
TWO = "Two P-51 Mustangs of the 357th Fighter Group.jpg"
PRE1 = "Major George Preddy 352nd FG.jpg"
PRE2 = "Major George E Preddy Jr FRE 000343.jpg"
PRE3 = "George Preddy P-51.png"
PRE4 = "Preddy and Whisner.jpg"
CRIPES = "Cripes A'Mighty P-51.jpg"
JDOG = "Messerschmitt Me 262 and a North American P-51 Mustang in a dogfight over Germany, circa in late 1944 (342-FH-3A20403-55042AC).jpg"
JFLD = "Messerschmitt Me 262 jet fighters at Rechlin-Lärz Airfield in 1944.JPG"
JTYR = "Abandoned Messerschmitt Me 262A a Junkers Ju 87D-3 at Innsbruck-Hötting, Austria, in May 1945 (342-FH-3A05040-58455AC).jpg"
DAVIS = "Col. Benjamin O. Davis at Ramitelli, Italy.jpg"
TUSK = "Pilots of the 332nd Fighter Group.jpg"
TUSB = "Tuskegee airmen attending a briefing in Ramitelli, Italy.jpg"
TUST = "P-51C Mustangs of 332nd FG take off in Italy in August 1944.jpg"
TUSO = "P-51s over Ramitelli airfield (Italy) 1945.jpg"
CUR1 = "Screen-Shot-2016-06-28-at-12.37.49-PM-468x360.png"
CUR2 = "Curdes-P-51D-flight-crew.jpg"
C47F = "C-47 in flight ca. 1943.jpg"
C47L = "32d Troop Carrier Squadron Douglas C-47A-15-DK Skytrain 42-92862 1945.jpg"
IWO1 = "506th P-51s.jpg"
IWO2 = "506thfgP-51.jpg"
IWO3 = "P-51Ds at Iwo Jima.jpg"
IWO4 = "P-51s in Iwo Jima.jpg"
IWOB = "P-51s escort B-29.jpg"
IWOE = "P-51 escorting B-29.png"
SHAW = "P-51 Shawnee Princess.jpg"
SEB = "Louis J Sebille.jpg"
RAAF = "76 Sqn RAAF Mustang pilots July 1947.jpg"

FILMS = {
 "ps_sky": {"url": IA + "SFP-157/SFP%20157%20The%20Fight%20For%20The%20Sky.mp4", "mono": True,
            "credit": "'The Fight for the Sky' (Army Air Forces Special Film Project 157, First Motion Picture Unit, 1945): NARA (public "
                      "domain, via Internet Archive)"},
 "ps_iwo": {"url": IA + "CS-3360/CS-3360.mov", "mono": True,
            "credit": "P-51s of the 78th Fighter Squadron fly to Iwo Jima, March 1945: Army Air Forces Combat Subject 3360 / NARA (public "
                      "domain, via Internet Archive)"},
 "ps_iwo2": {"url": IA + "NPC-8864/NPC-8864.mp4", "mono": True,
             "credit": "P-51 Mustangs land on Iwo Jima, March 1945: US Marine Corps / NARA NPC-8864 (public domain, via Internet Archive)"},
 "ps_fire": {"url": IA + "NPC-8866a/NPC-8866a.mp4", "mono": True,
             "credit": "A burning P-51 on Iwo Jima, March 1945: US Marine Corps / NARA NPC-8866 (public domain, via Internet Archive)"},
 "ps_jets": {"url": IA + "CS-2937/CS-2937.mp4", "mono": True,
             "credit": "Combat film of German jets and rocket fighters, November 1944: Army Air Forces Combat Subject 2937 / NARA (public "
                       "domain, via Internet Archive)"},
 "ps_korea": {"url": IA + "111-adc-8638/111-adc-8638.mp4", "mono": True, "crop": "640:360:8:50",
              "credit": "Australian F-51s in Korea, January 1951: US Army Signal Corps / NARA 111-ADC-8638 (public domain, via Internet "
                        "Archive)"},
 "ps_red": {"url": IA + "RedTails19440910/Red%20Tails%20-%20Awards%20To%20332nd%20Fighter%20Group%201944-09-10%20silent.mp4", "mono": True,
            "crop": "690:388:16:18",
            "credit": "Awards to the 332nd Fighter Group, 10 September 1944: Army Air Forces / NARA (public domain, via Internet Archive)"},
 "b_ca4": {"url": IA + "CombatAm1945_4/CombatAm1945_4.mp4", "mono": True,
           "credit": "Combat America, part IV (1943): Army Air Forces First Motion Picture Unit (public domain, via Internet Archive / "
                     "Prelinger)"},
 "b_belle": {"url": IA + "TheMemphisBelleAStoryofaFlyingFortress/Memphis.BelleTheA.Story.Of.A.Flying.Fortress.1944.mp4", "mono": True, "crop": "612:344:14:62",
             "credit": "The Memphis Belle: A Story of a Flying Fortress (1944): US War Department, dir. William Wyler (public domain, via "
                       "Internet Archive)"},
}

DOOL = "GENERAL JAMES DOOLITTLE · THE FIGHT FOR THE SKY, 1945"
NARR = "THE FIGHT FOR THE SKY · ARMY AIR FORCES, 1945"


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": round(x + n, 2), **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def isfile(f):
    return str(f).lower().endswith((".jpg", ".jpeg", ".png"))


def one(d, f, x):
    return {"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": round(x + d, 2)}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role}, "shots": [one(*s) for s in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [one(*s) | {"source": source} for s in shots]}


def silent(after, *shots):
    return {"after": after, "shots": [one(*s) | {"sfx": x} for *s, x in shots]}


CH = []


def ch(title, mode, stamp, text, shots, beats=()):
    c = {"title": title, "mode": mode}
    if stamp:
        c["stamp"] = stamp
    c["sentences"] = [x.strip() for x in text.strip().split("\n") if x.strip()]
    c["shots"] = shots
    if beats:
        c["beats"] = list(beats)
    CH.append(c)


ch("", "action", None, """
On 11 January 1944, over Oschersleben in Germany, one American pilot turns his Mustang towards more than 30 German fighters.
By the end of the war, Mustang pilots claim 4,950 enemy aircraft shot down.
This one is James Howard, and three of his guns are about to stop working.
But the American army never ordered this airplane, so how does it win the sky over Germany?
And it all begins with an engineer who does not want to build somebody else's fighter.
""", [
 film(1, "ps_sky", 1171.3, 1.8, stamp=["OSCHERSLEBEN"], sfx="explosion_far"), film(1, "ps_sky", 1222.1, 1.7), film(1, "ps_sky", 63.0, 3.4),
 film(2, "ps_sky", 1352.2, 3.2, note="4,950 SHOT DOWN"),
 pic(3, HOWM, reveal=[0.72, 0.2], name="JAMES HOWARD", role="354TH FIGHTER GROUP"),
 film(4, "ps_sky", 80.0, 3.8), film(4, "ps_sky", 1317.5, 3),
 pic(5, SCH2, zoom=1.05, x=0.5, y=0.3),
], [voice(1, "dool", 0.5, 9.5, DOOL, (4.5, "ps_sky", 358.2), (2.0, "ps_sky", 73.0), (2.5, "ps_sky", 367.6))])

ch("A Better One", "people", ["1940"], """
But in 1940, nobody is asking for a new airplane.
Britain is at war, it needs fighters fast, and it wants North American Aviation to build an old design, the Curtiss P-40.
The head of the company, Dutch Kindelberger, asks his designer one question: do we want to build P-40s here?
That designer is Edgar Schmued.
He was born in Germany, he saw his first airplane at the age of eight, and he decided that aviation would be his life's work.
Now he gets his chance.
The British order 320 of the new fighters, before a single one exists.
The first airframe is ready in 102 days.
Its wing has a new shape, made to slip through the air with less drag.
Its radiator sits under the belly, and the hot air that comes out even gives a little push.
On 26 October 1940, it flies for the first time.
The American army takes two of them for tests, and shows little interest.
""", [
 pic(1, SCH3, zoom=1.1, x=0.5, y=0.5), pic(1, A36P, zoom=1.05),
 pic(2, EMPL, zoom=1.15, label="INGLEWOOD · CALIFORNIA"), pic(2, GEAR, zoom=1.1, x=0.5, y=0.3),
 pic(3, CONS, zoom=1.1, x=0.5, y=0.5),
 pic(4, SCH1, reveal=[0.6, 0.15], name="EDGAR SCHMUED", role="CHIEF DESIGNER"),
 pic(5, SCH2, zoom=1.3, x=0.75, y=0.2),
 pic(6, WING, zoom=1.1),
 pic(7, PAINT, zoom=1.1, note="320 ORDERED"),
 pic(8, XP51, zoom=1.3, x=0.55, y=0.6, note="102 DAYS"),
 pic(9, TUNNEL, zoom=1.15),
 pic(10, XP39, zoom=1.35, x=0.5, y=0.5),
 film(11, "ps_sky", 1310.2, 1.2), film(11, "ps_sky", 1278.4, 0.9),
 pic(12, XP39, zoom=1.0), pic(12, XP51, zoom=1.6, x=0.6, y=0.6),
], [quote(3, "Well, Dutch, don't let us build an obsolete airplane, let's build a new one. We can design and build a better one.",
          "EDGAR SCHMUED", "NORTH AMERICAN AVIATION", (4.0, SCH3, 0), (4.5, GEAR, 0))])

ch("Low and Fast", "action", ["MAY 1942"], """
But when the Mustang first flies over France, in May 1942, it has a problem that speed cannot hide.
Above 15,000 feet, its American engine runs out of power.
And the air war over Europe is fought higher than that.
So the Royal Air Force keeps it down low.
Its pilots cross the sea at 50 feet, and over land they turn every six minutes, so that nobody can guess where they are going.
They hunt trains, and barges.
In 18 months, they destroy or damage 200 locomotives, and lose only eight Mustangs.
They even reach Germany.
So the Mustang is fast, and it can go far.
But it cannot fight where the bombers fly.
It needs another heart.
""", [
 film(1, "ps_sky", 1901.3, 0.9), pic(1, A36N, zoom=1.1),
 film(2, "ps_sky", 1428.5, 1.2, note="15,000 FEET"), film(2, "ps_sky", 1330.0, 1.0),
 film(3, "b_belle", 899.0, 3), 
 pic(4, RAFP, zoom=1.1, x=0.5, y=0.4),
 film(5, "ps_sky", 1511.0, 1.1), film(5, "ps_sky", 1515.4, 1.8), film(5, "ps_sky", 2110.0, 1.4),
 film(6, "ps_sky", 2102.5, 3.4, sfx="machine_gun"),
 film(7, "ps_sky", 2112.9, 3, note="200 LOCOMOTIVES"), film(7, "ps_sky", 2150.9, 3.2),
 film(8, "ps_sky", 2229.0, 1.9),
 film(9, "ps_sky", 1395.3, 1.5),
 film(10, "b_ca4", 581.0, 3),
 film(11, "ps_iwo", 460.0, 2.2),
], [silent(6, (2.6, "ps_sky", 2137.0, "explosion_far"), (2.4, "ps_sky", 2171.0, "explosion_far"), (1.8, "ps_sky", 2328.4, "low_rumble"))])

ch("The Polo Player", "people", ["LONDON", "1942"], """
But in London, in 1942, the Mustang finds two friends.
One is Ronald Harker, a test pilot for Rolls-Royce.
He has a simple idea: take out the American engine, and put in the Merlin, the engine of the Spitfire.
The other is Thomas Hitchcock, an officer at the American embassy.
He is a champion of polo, and the model for Tom Buchanan in The Great Gatsby.
In the First World War, the Germans shot him down and captured him.
He jumped out of a train, and walked more than 100 miles to Switzerland, in eight nights.
Now he has a new fight, because in his own army, almost nobody wants the Mustang.
He writes down why.
Then Rolls-Royce tries its engine in the British plane.
With the old engine, the Mustang makes 390 miles an hour.
With the Merlin, the engineers promise 440.
In August 1942, before the American version has even flown, the army orders 400.
And behind the pilot goes one more fuel tank, for a very long journey.
""", [
 pic(1, MER1, zoom=1.1, x=0.5, y=0.5),
 pic(2, MER3, zoom=1.15, x=0.6, y=0.4, label="ROLLS-ROYCE · 1942"),
 pic(3, MER2, zoom=1.1, x=0.4, y=0.4), pic(3, MER4, zoom=1.1, x=0.5, y=0.4),
 pic(4, HIT1, reveal=[0.6, 0.1], name="THOMAS HITCHCOCK", role="U.S. EMBASSY, LONDON"),
 pic(5, POLO, zoom=1.05, x=0.5, y=0.4),
 pic(6, HIT2, zoom=1.15, x=0.5, y=0.25),
 film(7, "ps_sky", 2196.2, 2.4), film(7, "ps_sky", 1420.6, 3.4, note="8 NIGHTS ON FOOT"),
 pic(8, HIT3, zoom=1.3, x=0.4, y=0.3),
 pic(9, HIT1, zoom=1.6, x=0.5, y=0.12),
 pic(10, MER1, zoom=1.4, x=0.5, y=0.7),
 pic(11, A36N, zoom=1.3, x=0.5, y=0.5),
 pic(12, INFL, zoom=1.05, note="440 MILES AN HOUR"),
 pic(13, PAINT, zoom=1.35, x=0.35, y=0.4), pic(13, CONS, zoom=1.35, x=0.4, y=0.55),
 film(14, "ps_iwo", 409.0, 4),
], [quote(9, "Sired by the English out of an American mother, the Mustang has no parent in the Army Air Corps to appreciate and push "
             "its good points.", "THOMAS HITCHCOCK", "ASSISTANT AIR ATTACHÉ", (4.5, HIT3, 0), (4.5, "ps_iwo", 443.4))])

ch("Black Thursday", "action", ["14 OCTOBER", "1943"], """
But on 14 October 1943, the new Mustangs are not ready, and 291 American bombers go to Schweinfurt without them.
Their fighters are P-47 Thunderbolts, and they cannot fly all the way.
One of the pilots is George Preddy.
With almost empty tanks, he and 196 others have to turn around and leave the bombers without protection.
The German fighters come next.
In one afternoon, 60 bombers are shot down.
The day becomes known as Black Thursday.
After it, the deep raids into Germany stop.
The bombers need a small fighter that can fly as far as they do.
Such a machine is thought to be impossible.
But the first of them are already on their way to England.
""", [
 film(1, "b_belle", 1403.0, 2.4), pic(1, B17S, zoom=1.1, note="291 BOMBERS"),
 film(2, "ps_sky", 40.6, 3.8), film(2, "ps_sky", 860.0, 2.6),
 pic(3, PRE1, reveal=[0.6, 0.15], name="GEORGE PREDDY", role="352ND FIGHTER GROUP"),
 {"s": 4, "map": {"places": [{"label": "ENGLAND", "lat": 52.3, "lon": 0.6, "side": "blue", "text": "left"},
                             {"label": "SCHWEINFURT", "lat": 50.05, "lon": 10.23, "side": "red"},
                             {"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red"}],
                  "routes": [[0, 1, "blue", 0.15]], "pad": 0.4}},
 film(5, "ps_sky", 1067.6, 2.2), film(5, "ps_sky", 1092.7, 1.4),
 film(6, "ps_sky", 1200.4, 3.6, sfx="machine_gun", note="60 BOMBERS LOST"),
 film(7, "ps_sky", 1262.5, 1.5), 
 pic(8, B17F, zoom=1.1),
 film(9, "b_belle", 1320.2, 3.2), pic(9, CONTR, zoom=1.1),
 pic(10, TUNNEL, zoom=1.4, x=0.6, y=0.5),
 pic(11, GOX, zoom=1.15, x=0.5, y=0.5),
], [silent(6, (2.4, "ps_sky", 1245.0, "machine_gun"), (2.6, "ps_sky", 1210.0, "explosion_far"), (2.0, "ps_sky", 1259.6, "low_rumble"))])

ch("One Against Thirty", "action", ["11 JANUARY", "1944"], """
But on 11 January 1944, the new Mustang is at last over Germany, with the first group that flies it in combat: the 354th.
That day, they escort bombers to Oschersleben, deep inside Germany.
Major James Howard shoots down one German fighter, and loses his own group.
Then he sees a formation of bombers with nobody to protect it.
He could wait for help.
He attacks more than 30 German planes instead.
For half an hour, he dives, climbs and turns around the bombers.
Toward the end, three of his guns stop working.
His fuel is low, and he stays.
The bomber crews watch all of it.
Later, their leader talks about the pilot that he saw.
Howard receives the Medal of Honor.
No other fighter pilot in Europe gets one in this war.
""", [
 pic(1, B356, zoom=1.1), pic(1, HOWG, zoom=1.1, x=0.5, y=0.3),
 film(2, "ps_sky", 888.0, 3), film(2, "ps_sky", 1116.0, 2.4),
 pic(3, HOWC, zoom=1.25, x=0.45, y=0.2, name="JAMES HOWARD", role="MAJOR, 356TH FIGHTER SQUADRON"), film(3, "ps_sky", 1229.0, 3.4),
 film(4, "b_ca4", 536.0, 3), 
 film(5, "ps_sky", 1430.0, 1),
 film(6, "ps_sky", 1198.2, 1.1, note="30 AGAINST 1"), film(6, "ps_sky", 1356.0, 1.0, sfx="machine_gun"),
 film(7, "ps_sky", 1319.0, 2.4), film(7, "ps_sky", 1321.6, 2.2),
 film(8, "ps_sky", 1311.6, 0.9), film(8, "ps_sky", 1305.0, 1.2),
 pic(9, DING, zoom=1.1, x=0.4, y=0.3),
 film(10, "b_belle", 1173.0, 3.6),
 pic(11, HOWA, zoom=1.1, x=0.6, y=0.2),
 pic(12, HOWS, zoom=1.1, x=0.5, y=0.3), 
 pic(13, DINGC, zoom=1.05, x=0.4, y=0.3),
], [silent(8, (2.8, "ps_sky", 1362.5, "machine_gun"), (1.7, "ps_sky", 1327.7, "explosion_far"), (2.0, "ps_sky", 1546.2, "prop_plane")),
    quote(11, "It was a case of one lone American against what seemed to be the entire Luftwaffe. He was all over the wing, across and "
              "around it. They can't give that boy a big enough award.", "BOMBER LEADER", "11 JANUARY 1944",
          (3.2, "b_ca4", 543.0), (3.2, "b_ca4", 574.0), (3.2, "b_belle", 1390.6))])

ch("On the Way to the Target", "action", ["6 MARCH", "1944"], """
But until 6 March 1944, no Mustang has flown over Berlin.
The man who wants to go there is Donald Blakeslee, commander of the 4th Fighter Group.
Again and again, he asks for the new planes.
At last, his generals say yes, on one condition.
His pilots must be ready for battle 24 hours after the Mustangs arrive.
Blakeslee agrees, and gives his men a very short lesson: learn how to fly them on the way to the target.
On 6 March, he flies the first Mustang over Hitler's capital, next to the bombers.
Hermann Göring, the head of the German air force, will not forget that sight.
In June, Blakeslee goes even further, and leads his men to Russia.
They fly 1,470 miles, and spend more than seven hours in the cockpit.
""", [
 film(1, "ps_sky", 2375.0, 3), pic(1, FG4, zoom=1.1),
 pic(2, BLAK, zoom=2.0, x=0.74, y=0.08, name="DONALD BLAKESLEE", role="4TH FIGHTER GROUP"),
 film(3, "ps_sky", 184.0, 3),
 film(4, "ps_sky", 383.6, 3.4),
 pic(5, DEBD, zoom=1.1, note="24 HOURS"), pic(5, LINE, zoom=1.05),
 film(6, "ps_sky", 542.0, 3), film(6, "ps_iwo", 424.0, 3.4), film(6, "ps_sky", 790.6, 3),
 {"s": 7, "map": {"places": [{"label": "ENGLAND", "lat": 52.0, "lon": 0.25, "side": "blue", "text": "left"},
                             {"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red"},
                             {"label": "HAMBURG", "lat": 53.55, "lon": 10.0, "side": "red"}],
                  "routes": [[0, 1, "blue", 0.12]], "pad": 0.4}}, film(7, "b_ca4", 620.0, 2.6),
 pic(8, GOER, reveal=[0.6, 0.12], name="HERMANN GÖRING", role="HEAD OF THE LUFTWAFFE"),
 pic(9, GENS, zoom=1.7, x=0.98, y=0.15), film(9, "ps_sky", 836.0, 3),
 film(10, "ps_iwo", 436.0, 3.6, note="1,470 MILES"), film(10, "ps_sky", 1131.2, 3),
], [quote(8, "When I saw Mustangs over Berlin, I knew the jig was up.", "HERMANN GÖRING", "HEAD OF THE LUFTWAFFE",
          (2.4, "ps_sky", 88.0), (3.0, GOER, 0))])

ch("Off the Leash", "action", ["EARLY 1944"], """
But in early 1944, the best escort fighter in the world is on a leash.
Its pilots must stay close to the bombers, and wait for the enemy.
Then James Doolittle takes command of the Eighth Air Force, and cuts the leash.
Now the Mustangs fly far ahead, and hunt.
The bomber crews complain, because their protection is gone.
But the Germans need time to form up for an attack, and often they do not get it.
And if nobody comes up to fight, the Mustangs go down.
They attack airfields, trains, and anything that moves on rails.
By June 1944, the sky belongs to the Allies.
By the end of the year, 14 of the 15 fighter groups in Doolittle's air force fly the Mustang.
""", [
 pic(1, B24, zoom=1.1, x=0.4, y=0.3), pic(1, C355, zoom=1.05),
 film(2, "ps_sky", 2056.4, 3), film(2, "b_belle", 1153.0, 3),
 pic(3, GENS, zoom=1.9, x=0.71, y=0.12, name="JAMES DOOLITTLE", role="EIGHTH AIR FORCE"), film(3, "ps_sky", 372.0, 3),
 film(4, "ps_sky", 1481.9, 3.6), 
 film(5, "b_belle", 1300.0, 2.3), film(5, "b_belle", 1303.0, 3),
 film(6, "ps_sky", 1086.0, 1.8), film(6, "ps_sky", 1542.0, 3.6, sfx="machine_gun"),
 film(7, "ps_sky", 1783.4, 3.8), 
 film(8, "ps_sky", 1910.7, 3.6), film(8, "ps_sky", 2017.2, 3, sfx="explosion_far"),
 pic(9, ECH, zoom=1.05), 
 pic(10, BOTG, zoom=1.1, x=0.6, y=0.5, note="14 OF 15 GROUPS"), pic(10, TAKE, zoom=1.1, x=0.5, y=0.7),
], [voice(3, "feb", 0.0, 9.95, NARR, (3.2, "ps_sky", 1469.0), (3.4, "ps_sky", 824.0), (3.35, "ps_sky", 1106.0)),
    silent(8, (2.4, "ps_sky", 1885.0, "explosion_far"), (2.6, "ps_sky", 2034.2, "machine_gun"), (1.9, "ps_sky", 2156.2, "low_rumble"))])

ch("Christmas Day", "action", ["OCTOBER", "1944"], """
But in October 1944, the Germans have a plane that no Mustang can catch.
The Messerschmitt 262 is a jet, 93 miles an hour faster than any Allied fighter.
So the Mustangs wait where a jet is slow: over its own airfields.
On 7 October, Lieutenant Urban Drew shoots down two of them as they take off.
But on Christmas Day, the Mustang loses its best pilot, and no jet is to blame.
George Preddy, who had to turn back before Schweinfurt, is now the top Mustang ace of the war.
In August, with a hangover from a party, he shot down six German fighters in one mission.
Now he chases a German plane over Belgium, down at the height of the trees.
An American anti-aircraft gun fires at the German, and hits Preddy.
He is killed by his own side.
Three months later, the Tuskegee Airmen, the first black pilots in the American military, fly to Berlin, 1,600 miles there and back.
They shoot down three jets in a single day.
""", [
 film(1, "ps_jets", 295.4, 3.0), pic(1, JFLD, zoom=1.1),
 pic(2, JTYR, zoom=1.25, x=0.6, y=0.6, note="93 MPH FASTER"), 
 pic(3, JDOG, zoom=1.05), film(3, "ps_sky", 1850.0, 2.8),
 film(4, "ps_sky", 1602.6, 2.6, sfx="machine_gun"),
 pic(5, CRIPES, zoom=1.1, x=0.5, y=0.4), film(5, "ps_sky", 1358.3, 1.0),
 pic(6, PRE1, zoom=1.25, x=0.5, y=0.2, name="GEORGE PREDDY", role="TOP MUSTANG ACE"),
 pic(7, PRE2, zoom=1.1, x=0.5, y=0.2, note="SIX IN ONE MISSION"),
 film(8, "ps_sky", 1645.5, 2.8), film(8, "ps_sky", 1598.0, 2.4),
 pic(9, PRE3, zoom=1.15, x=0.6, y=0.4, sfx="machine_gun"),
 pic(10, PRE4, zoom=1.05, x=0.5, y=0.2),
 pic(11, DAVIS, zoom=1.15, x=0.6, y=0.35, label="ITALY · 1945"), pic(11, TUST, zoom=1.1), film(11, "ps_red", 224.0, 3.4),
 pic(12, TUSK, zoom=1.1, x=0.5, y=0.4, note="THREE JETS"),
], [silent(9, (2.6, "ps_sky", 1994.0, "low_rumble"), (3.0, "ps_iwo", 447.0, "prop_plane"))])

ch("Bad Angel", "action", ["10 FEBRUARY", "1945"], """
But on 10 February 1945, near the Philippines, a Mustang pilot shoots down an American plane, on purpose.
His name is Louis Curdes, and his Mustang is called Bad Angel.
He has already shot down German, Italian and Japanese aircraft.
Now, over the island of Batan, he sees a transport plane with its wheels down.
It is an American C-47.
It has been lost for almost five hours, its radio is broken, and its pilot takes the first runway that he can see.
He does not know that it belongs to the Japanese.
Curdes flies in front of him, again and again.
He fires across the nose of the plane, and it still goes down to land.
So he comes within 20 yards, and shoots out one engine.
Then he shoots out the other.
The C-47 comes down on the water, about 300 yards from the shore, and everybody gets out.
The next morning, a flying boat picks up the pilot and 11 others.
Two are nurses, and one of them is the woman whose date he cancelled the night before.
Curdes gets a medal, and paints one more flag on his Mustang: the American one.
""", [
 film(1, "ps_iwo", 93.0, 3.0), film(1, "ps_iwo", 143.7, 3),
 pic(2, CUR1, zoom=1.4, x=0.62, y=0.15, name="LOUIS CURDES", role="PILOT OF 'BAD ANGEL'"),
 pic(3, CUR2, zoom=1.1, x=0.5, y=0.3),
 {"s": 4, "map": {"places": [{"label": "BATAN", "lat": 20.42, "lon": 121.97, "side": "red"},
                             {"label": "LUZON", "lat": 16.1, "lon": 120.4, "side": "blue", "text": "left"},
                             {"label": "TAIWAN", "lat": 23.6, "lon": 121.0, "side": "red", "text": "left"}],
                  "routes": [[1, 0, "blue", 0.12]], "pad": 0.4}},
 pic(5, C47F, zoom=1.05, note="AN AMERICAN C-47"),
 film(6, "ps_iwo", 167.0, 3.0), pic(6, C47L, zoom=1.1, x=0.5, y=0.4),
 film(7, "ps_iwo", 322.0, 3),
 film(8, "ps_iwo", 100.0, 3.2),
 film(9, "ps_iwo", 125.0, 2.6, sfx="machine_gun"), pic(9, C47F, zoom=1.5, x=0.35, y=0.55),
 film(10, "ps_sky", 1312.6, 0.8, sfx="machine_gun"), film(10, "ps_iwo", 36.0, 3.4),
 film(11, "ps_sky", 1326.6, 1.0, sfx="machine_gun"),
 film(12, "ps_iwo", 281.0, 3.4, note="EVERYBODY GETS OUT"),
 film(13, "ps_iwo", 274.0, 3.4),
 pic(14, CUR2, zoom=1.5, x=0.35, y=0.3), film(14, "ps_iwo", 110.0, 3.4),
 pic(15, CUR1, zoom=1.9, x=0.4, y=0.7),
], [silent(11, (2.4, "ps_iwo", 153.0, "prop_plane"), (3.4, "ps_iwo", 328.0, "ocean_waves"))])

ch("Black Friday", "action", ["IWO JIMA", "1945"], """
But on Iwo Jima, in 1945, the worst enemy of the Mustang is not the enemy.
From here, a mission to Japan is a round trip of 1,500 miles.
It takes seven or eight hours, almost all of it over water, with very simple instruments.
On 1 June 1945, 148 Mustangs set out for Osaka with the bombers, and fly into thick cloud.
Inside it, the pilots cannot see each other.
In the collisions, 27 Mustangs are lost.
They call it Black Friday.
And the escort is hardly needed any more, because few Japanese fighters are left to come up.
So the pilots attack airfields instead, through heavy fire from the ground.
In a few months, the fighters of Iwo Jima lose 157 Mustangs and 91 pilots.
""", [
 film(1, "ps_iwo2", 81.5, 3), pic(1, IWO3, zoom=1.1),
 {"s": 2, "map": {"places": [{"label": "IWO JIMA", "lat": 24.78, "lon": 141.32, "side": "blue"},
                             {"label": "OSAKA", "lat": 34.69, "lon": 135.5, "side": "red", "text": "left"},
                             {"label": "TOKYO", "lat": 35.68, "lon": 139.69, "side": "red"}],
                  "routes": [[0, 1, "blue", 0.12]], "pad": 0.4}},
 film(3, "ps_iwo", 433.0, 2.8), film(3, "ps_iwo", 207.0, 3.4),
 pic(4, IWOB, zoom=1.1, note="1 JUNE 1945"), film(4, "ps_iwo", 160.0, 3.0),
 film(5, "ps_sky", 1333.8, 2.0), film(5, "ps_jets", 187.0, 3.0),
 film(6, "ps_fire", 18.0, 3.2, note="27 MUSTANGS LOST"),
 pic(7, IWO1, zoom=1.1, x=0.5, y=0.6),
 pic(8, IWOE, zoom=1.1), film(8, "ps_iwo", 234.0, 3.4),
 pic(9, IWO2, zoom=1.05), film(9, "ps_iwo", 475.0, 3.8),
 pic(10, IWO4, zoom=1.15, x=0.6, y=0.7), film(10, "ps_fire", 57.0, 3.4),
], [silent(6, (2.8, "ps_fire", 28.0, "low_rumble"), (2.8, "ps_fire", 34.0, "low_rumble"))])

ch("One Dollar", "people", ["KOREA", "1950"], """
But in Korea, in 1950, the Mustang goes to war again, and now it is old.
It can fly from Japan and reach targets that the first jets cannot.
But its engine is cooled by liquid, and one small hole in the radiator can bring it down.
On 5 August, Major Louis Sebille is hit during an attack, turns around, and flies into the enemy column.
In the Second World War, a Mustang cost about 51,000 dollars.
Now hundreds of them are sold to friendly countries for one dollar each.
Israel smuggles some in as farm equipment, and its pilots cut telephone wires with their wings.
In July 1969, in a war between El Salvador and Honduras, Mustangs and Corsairs fight the last war between fighters with propellers.
The last air force to give it up keeps it until 1984.
Thomas Hitchcock sees none of this.
On 18 April 1944, he tests a Mustang in England, and cannot pull it out of a dive.
So how does an airplane that the American army never ordered win the sky?
Britain asked for it, a man born in Germany drew it, and it found its heart in an English engine.
Hitchcock wrote that the Mustang had no parent.
It had one: him.
""", [
 film(1, "ps_korea", 141.0, 4), film(1, "ps_korea", 21.0, 3.6),
 film(2, "ps_korea", 61.0, 4), 
 film(3, "ps_korea", 291.0, 4), 
 pic(4, SEB, reveal=[0.6, 0.15], name="LOUIS SEBILLE", role="MEDAL OF HONOR"), film(4, "ps_korea", 120.0, 3.4),
 pic(5, SWEET, zoom=1.1), 
 pic(6, SHAW, zoom=1.1, note="ONE DOLLAR"),
 pic(7, RAAF, zoom=1.1), film(7, "ps_korea", 45.0, 3),
 pic(8, HONEY, zoom=1.1), 
 pic(9, SNOOT, zoom=1.05, note="1984"),
 pic(10, HIT2, zoom=1.5, x=0.5, y=0.2),
 pic(11, TWO, zoom=1.15), film(11, "ps_sky", 84.9, 3),
 film(12, "ps_sky", 74.0, 3.4), 
 pic(13, BOTT, zoom=1.05), pic(13, SCH1, zoom=1.4, x=0.5, y=0.15), pic(13, MER4, zoom=1.4, x=0.5, y=0.3),
 pic(14, BOMB, zoom=1.15, x=0.5, y=0.5),
 pic(15, POLO, zoom=1.6, x=0.4, y=0.4),
])

PROMOS = [
 {"id": "p51_angel", "chapter": 9, "sentences": [
     "An American pilot shoots down an American plane, on purpose.",
     "On board is the woman whose date he cancelled the night before.",
     "He has one reason: the runway ahead is Japanese."],
  "shots": [film(1, "ps_iwo", 93.0, 3.0), pic(1, C47F, zoom=1.15), pic(2, CUR1, zoom=1.4, x=0.62, y=0.15, name="LOUIS CURDES",
            role="P-51 PILOT"), film(3, "ps_iwo", 322.0, 3)],
  "top": "A MUSTANG|SHOOTS AN AMERICAN", "key": ["MUSTANG"],
  "cta": {"kind": "redacted", "line": "THE RUNWAY AHEAD IS", "hidden": "JAPANESE"}, "end": "WHY DID HE SHOOT?",
  "name": "The P-51 Pilot Who Shot Down an American Plane"},
 {"id": "p51_24h", "chapter": 6, "sentences": [
     "American pilots get a new fighter, and just 24 hours to be ready for battle.",
     "Their commander, Donald Blakeslee, says yes.",
     "He tells them where to learn: on the way to the target."],
  "shots": [film(1, "ps_iwo", 424.0, 3.4), pic(1, DEBD, zoom=1.1), pic(2, BLAK, zoom=2.0, x=0.74, y=0.08, name="DONALD BLAKESLEE",
            role="4TH FIGHTER GROUP"), film(3, "ps_sky", 790.6, 3)],
  "top": "ONE DAY TO|LEARN THE P-51", "key": ["P-51"],
  "cta": {"kind": "number", "big": "24", "line": "HOURS TO LEARN IT. HOW?"}, "end": "HOW DO THEY LEARN IT?",
  "name": "24 Hours to Learn the P-51 Mustang"},
]

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True,
 "topic": "North American P-51 Mustang",
 "sources": ["North American P-51 Mustang", "Edgar Schmued", "Tommy Hitchcock Jr.", "James H. Howard", "354th Fighter Group",
             "Donald Blakeslee", "Second Schweinfurt raid", "George Preddy", "Urban L. Drew", "Messerschmitt Me 262", "Tuskegee Airmen",
             "Louis Edward Curdes", "VII Fighter Command", "Louis J. Sebille", "Football War"],
 "title": "The ENTIRE History of the P-51 Mustang in {N} Minutes",
 "question": "What made the Mustang great: the airframe, the Merlin engine, or the order to go hunting?",
 "summary": "The P-51 Mustang from start to end: a designer who refuses to build somebody else's fighter, an American engine that dies "
            "in thin air, a polo player who gives it an English one, James Howard alone against 30 fighters, Berlin after 24 hours of "
            "training, the pilot who shot down an American plane on purpose, Black Friday, and the last war of 1969.",
 "tags": ["P-51 Mustang", "P-51", "WW2", "World War II", "fighter plane", "WW2 aircraft", "Eighth Air Force", "Merlin engine",
          "Tuskegee Airmen", "James Howard", "aviation history", "military history"],
 "pronounce": {"Schmued": "Shmood", "Oschersleben": "Oh-shers-lay-ben", "Kindelberger": "Kin-del-ber-ger", "Göring": "Gur-ing",
               "Blakeslee": "Blakes-lee", "Preddy": "Preddy", "Curdes": "Kur-dess", "Batan": "Bah-tahn", "Schweinfurt": "Shvine-foort",
               "Luftwaffe": "Looft-vah-fuh", "Messerschmitt": "Messer-shmit", "Tuskegee": "Tuss-kee-gee", "Sebille": "Seh-bill",
               "Honduras": "Hon-dure-us", "Salvador": "Sal-va-dor", "Iwo": "Ee-woh", "Osaka": "Oh-sah-kah"},
 "films": FILMS,
 "period_audio": {
  "dool": {"file": "The Fight for the Sky Doolittle 1945.mp3", "url": FILMS["ps_sky"]["url"],
           "speaker": "General James Doolittle, commander of the Eighth Air Force", "date": "1945",
           "credit": "General James Doolittle in 'The Fight for the Sky' (Army Air Forces, 1945): NARA (public domain, via Internet Archive)",
           "text": "It is desirable that we peel off as many fighters as possible to come down east of the Ruhr and strafe ground targets.",
           "excerpt": "It is desirable that we peel off as many fighters as possible to come down east of the Ruhr and strafe ground targets."},
  "feb": {"file": "The Fight for the Sky February 1944.mp3", "url": FILMS["ps_sky"]["url"],
          "speaker": "The Fight for the Sky narrator", "date": "1945",
          "credit": "'The Fight for the Sky' (Army Air Forces, 1945), narrator: NARA (public domain, via Internet Archive)",
          "text": "In February 1944, there was a sudden change. Our fighters were ordered to range wider, even at some risk to the bombers. "
                  "To seek the enemy instead of waiting for him.",
          "excerpt": "Our fighters were ordered to range wider, even at some risk to the bombers. To seek the enemy instead of waiting for him."}},
 "pre": [{"dur": 2.8, "film": "ps_sky", "from": 1206.6, "to": 1209.4, "stamp": ["11 JANUARY", "1944"], "sfx": "explosion_far"}],
 "tone": [SCH1, HIT1, HIT2, HIT3, HOWM, PRE1, GOER, SEB],
 "whole": [],
 "trims": {IWOE: [0, 0, 0, 0.06], B17S: [0, 0, 0, 0.05], CONTR: [0, 0, 0, 0.05], PRE4: [0, 0, 0, 0.05], HIT3: [0.05, 0.08, 0.05, 0.06],
           EMPL: [0.06, 0.06, 0.06, 0.06], SCH2: [0, 0, 0, 0.06]},
 "thumb": {"file": ECH},
 "cover": {"file": ECH, "x": 0.5, "y": 0.0, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "P-51 MUSTANG", "IN {N} MINUTES"], "key": ["P-51", "MUSTANG"], "sizes": [96, 150, 96], "mono": True,
           "variants": [{"file": BOMB, "x": 0.3, "y": 0.25, "zoom": 1.5}, {"file": C355, "x": 0.4, "y": 0.1, "zoom": 1.0}]},
 "promos": PROMOS,
 "chapters": CH,
}

if __name__ == "__main__":
    out = ROOT / "stories/long/p51.json"
    out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(out.name, len(CH), "chapters", sum(len(s.split()) for c in CH for s in c["sentences"]), "words")
