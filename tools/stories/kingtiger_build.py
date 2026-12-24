"""The King Tiger, Dec 24 (slot Fri 25.12 21:00 London; F1 The Entire History, after tiger.json's success): a hand story in
the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 = the narrator of Die Deutsche Wochenschau 736
(11 Oct 1944) over the King Tiger parade: 'Das ist der Koenigstiger...' (NEW); second voices: the narrator of 'The Enemy
Strikes' (War Department 1945: NEW cut), quotes of Aders, Horthy and Lt. Col. Shields word for word from the articles.
One open question (what stops the King Tiger, if guns cannot break its front?), answered in the last chapter: 10 of 25 lost
in Hungary were knocked out, 13 were blown up by their own crews.
Does NOT repeat tiger.json (its pictures, its two teasers, its cover). The Oct 1944 parade is the same film as in tiger.json
(there is no other film of new King Tigers), other seconds where possible.
NO bodies: BPR-1155 140-175 / 340-372 / 600-612, DW 747 324-336, DW 741 after 690, DW 754 600-625 NOT used.
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Run: python tools/stories/kingtiger_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
BA = "Bundesarchiv Bild 101I-680-"
FR = "Bundesarchiv Bild 101I-721-"
KT = "Panzer VI (Tiger II, Königstiger).jpg"

ROAD = "Bundesarchiv Bild 146-1975-102-12A, " + KT
B03 = BA + "8282A-03A, Budapest, " + KT
B06 = BA + "8282A-06, Budapest, " + KT
CREW = BA + "8282A-09, Budapest, Panzersoldaten in Panzer VI (Tiger II).jpg"
B20 = BA + '8282A-20A, Ungarn, Budapest, Panzer VI "Königstiger".jpg'
B32 = BA + "8282A-32A, Budapest, " + KT
B38 = BA + "8282A-38A, Budapest, " + KT
F223 = 'German tank Pz.Kpfw. VI Ausf. B "Tiger II" (223) of the 503rd heavy tank battalion on the streets of Budapest October 1944. (50023567543).jpg'
FORT = "Operation Panzerfaust.jpg"
MARCH = BA + "8283A-12A, Budapest, marschierende Pfeilkreuzler und Panzer VI.jpg"
GUARD = BA + "8282A-19A, Budapest, Posten sichern deutsche Kolonne.jpg"
SKOR = BA + "8283A-30A, Budapest, Otto Skorzeny, Adrian v. Fölkersam.jpg"
YARD = BA + "8282A-12A, Budapest, SS-Männer auf der Burg.jpg"
HORTHY = "Horthy Miklós 1930.jpg"
GER = "Captured Panzerkampfwagen VI Tiger II tank at Gereonsweiler, Germany, 15 December 1944 (148727184).jpg"
RECOV = "Recovery of German Tiger II Tank, December 1944.jpg"
REPAIR = "Tiger II Tank Under Repair by US Army in Gersonsweiler, Germany, 1944.jpg"
FREI = "Damaged German Panzer VI Tiger II at Freialdenhoven, Germany, 28 November 1944 (111-SC-197514).jpg"
MOIN = "Destroyed German Tiger II tank at Moinet, Belgium, on 23 January 1945 (66-699-128).jpg"
STAV = "German Tiger II tank in Stavelot, Belgium, 21 December 1944 (111-SC-198115).jpg"
WESS = "King tiger wessell stavelot.jpg"
KAIS = "German Tiger II with paratroopers at the Kaiserbaracke crossroads in Belgium, in December 1944 (63-680).jpg"
COR = ('SC 198889 - This German "Tiger Royal" tank was knocked out by tank destroyers of the 82nd Airborne Division in '
       'Corenne, Belgium. The entire crew was killed. 8 January, 1945. (52515269999).jpg')
T204 = "Tiger II 204 s ss Pz Abt 501.jpg"
ABAN = "Abanoned German Tiger II tank on the road between Bastogne and Houffalize, Belgium, in January 1945 (342-FH-3A05292-55984AC).jpg"
VIM = "German tank Tiger II near Vimoutiers.jpg"
PORT = "Tiger II mit Porscheturm.jpg"
CHAM = "Chambois1.jpg"
VTP = "VTP1944-10-1.jpg"
HAU4 = "Four German heavy tanks at the Henschel tank testing ground at Haustenbeck near Paderborn, Germany, June 1945. BU8016.jpg"
ARN = "Tiger II and Kurt Arnoldt at Henschel Panzerversuchsstation 96 at Haustenbeck, Sennelager near Paderborn, Germany, June 1945 BU8017.jpg"
BURST = "Tiger II at Henschel Panzerversuchsstation 96 at Haustenbeck, Sennelager near Paderborn, Germany, June 1945 BU8018.jpg"
USA = "Panzerkampfwagen VI Ausf B tank on display c1945.jpg"
F29 = FR + "0397-29, Frankreich, " + KT
F34 = FR + "0397-34, Frankreich, " + KT
F17 = FR + "0398-17A, Frankreich, " + KT
F21 = FR + "0398-21A, Frankreich, " + KT
F22 = FR + "0398-22A, Frankreich, " + KT
C35 = FR + "0359-35, Canteloup, " + KT
C37 = FR + "0359-37, Canteloup, " + KT
C06 = FR + "0364-06, Canteloup, " + KT
KRUIN = "342-FH 001508.jpg"
KBOMB = "Bombing of Kassel, Germany, 19 April 1944 (342-FH-3A21716-94131AC).jpg"
KFAC = "Heavily damaged industial buildings at Kassel, Germany, in October 1944 (342-FH-3A21697-55104AC).jpg"
KLOC = "Two almost completed steam engines in the bombed Henschel works at Kassel, Germany, in 1945 (342-FH-3A21699-58032AC).jpg"
KAIR = "Kassel, Royal Air Force Bomber Command, 1942-1945 CL3390.jpg"
HALL1 = "Bundesarchiv Bild 101I-635-3966-04, Panzerfabrik in Deutschland.jpg"
HALL2 = "Bundesarchiv Bild 101I-635-3965-35, Panzerfabrik in Deutschland.jpg"
IS1 = "RIAN archive 611869 Armored breakthrough at the Visla beachhead.jpg"
IS2 = "Колонна советских танков ИС-2 на дороге в Восточной Пруссии.jpg"
ISOD = "Советский танк ИС-2 и грузовики с солдатами переправляются через Одер.jpg"
ISBER = "Танк ИС-2 гвардии капитана Ф.А. Липаткина поддерживает пехоту в бою на берлинской улице.jpg"
BERC = "Колонна советских танков в Берлине.jpg"
GTK = "7 GTK a Berlino.JPG"
LV1 = "Советская пехота при поддержке танков Т-34 ведет бой на Львовском направлении 1.jpg"
FORD = "RIAN archive 633180 Stream crossing.jpg"
DUMP = "Fuel dump near Stavelot.jpg"
BRIDGE = "AMBLÈVE RIVER BRIDGE AT STAVELOT.jpg"
PEI = "Bundesarchiv Bild 183-R65485, Joachim Peiper.jpg"


def ws(no, item, name, date):
    return {"url": f"{IA}{item}-Die-Deutsche-Wochenschau-{no}/{item}-DieDeutscheWochenschauNr.{no}{name}s720x544.mkv", "mono": True,
            "crop": "690:388:15:75", "credit": f"Die Deutsche Wochenschau {no} ({date}) (public domain in the US as seized enemy property, "
            "via Internet Archive)"}


FILMS = {
 "tg_736": ws(736, "1944-10-11", "12m53", "October 1944"),
 "tg_747": ws(747, "1945-01-04", "11m54", "January 1945"),
 "kt_741": ws(741, "1944-11-16", "12m14", "November 1944"),
 "kt_745": ws(745, "1944-12-14", "08m00", "December 1944"),
 "kt_751": ws(751, "1945-02-10", "10m16", "February 1945"),
 "tg_729": ws(729, "1944-08-23", "12m58", "August 1944"),
 "bg_enemy": {"url": IA + "BPR-1155/BPR-1155%20MISC-1155%20The%20Enemy%20Strikes%201944.mp4", "mono": True,
              "credit": "'The Enemy Strikes' (1944/45, captured German film inside): War Department / Army Pictorial Service, NARA BPR-1155 "
                        "(public domain, via Internet Archive)"},
 "bg_univ": {"url": IA + "1945-01-11_German_Drive_Rolled_Back_By_Allies/1945-01-11_German_Drive_Rolled_Back_By_Allies.mp4", "mono": True, "crop": "590:332:16:90",
             "credit": "Universal Newsreel, 11 January 1945, 'German Drive Rolled Back by Allies' (public domain, via Internet Archive)"},
 "bg_white": {"url": IA + "111-adc-3087/111-adc-3087.mp4", "mono": True,
              "credit": "White tanks and German prisoners in the Ardennes, January 1945: US Army Signal Corps / NARA 111-ADC-3087 (public "
                        "domain, via Internet Archive)"},
 "b_vege": {"url": IA + "ARC-38956/ARC-38956.mov", "mono": True,
            "credit": "United News, April 1943, 'Allied Bombers Blast Germany in Daylight Raid': OWI / NARA 38956 (public domain, via "
                      "Internet Archive)"},
}

W736 = "DIE DEUTSCHE WOCHENSCHAU · OCTOBER 1944 · 'THIS IS THE KING TIGER'"
ENEMY = "THE ENEMY STRIKES · U.S. WAR DEPARTMENT, 1945"


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def isfile(f):
    return str(f).lower().endswith((".jpg", ".jpeg", ".png"))


def one(d, f, x):
    return {"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": x + d}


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
On 24 December 1944, in the Belgian village of La Gleize, German crews climb out of tanks that weigh almost 70 tonnes, and walk away.
Germany has ordered 1,500 of these giants, and it will finish only 492.
Their commander here, Joachim Peiper, has a weapon that his enemies fear, and he has to leave it at the side of the road.
So if most enemy guns cannot break its front armour, what does stop the King Tiger?
And it all begins with two rivals, and a turret with the wrong name.
""", [
 film(1, "bg_enemy", 235.2, 3.2), pic(1, T204, zoom=1.1, x=0.45, y=0.5, stamp=["LA GLEIZE"], sfx="explosion_far"),
 film(2, "kt_745", 390.9, 1.4), film(2, "tg_736", 750.2, 2.0, note="1,500 ORDERED"),
 pic(3, PEI, reveal=[0.72, 0.26], name="JOACHIM PEIPER", role="WAFFEN-SS COMMANDER"), pic(3, COR, zoom=1.1, x=0.5, y=0.5),
 film(4, "tg_747", 702.0, 1.8),
 film(5, "tg_736", 732.2, 1.5), pic(5, PORT, zoom=1.1),
], [voice(1, "w736", 0.0, 9.1, W736, (4.2, "tg_736", 735.0), (1.8, "tg_736", 728.1), (3.1, "tg_736", 752.6))])

ch("Two Rivals", "people", ["1937"], """
But the story of the King Tiger begins in 1937, before the war, with a contract for a new heavy tank.
The contract goes to Henschel, a company in Kassel that is famous for its locomotives.
In 1939, a second contract goes to a rival: Porsche.
Porsche moves the turret to the back, and the engine to the middle.
In one version, a petrol engine makes electricity, and electric motors drive the tracks.
The design is unorthodox, and it finds little favour.
Henschel stays with a conventional hull, with sloped armour like the Panther's, and the engine at the rear.
Henschel wins, and every King Tiger is built by the firm.
But the first 50 tanks carry a turret that people still call the Porsche turret.
The name is a mistake: the turret was designed by Krupp.
And its rounded front is a shot trap, a curve that can guide a shell into the tank instead of away from it.
In December 1943, a new turret takes its place, simpler, with a flat and much thicker face.
The Germans call the machine Königstiger, their word for the Bengal tiger, and the Allies translate it literally: King Tiger.
""", [
 pic(1, HAU4, zoom=1.1, note="1937"),
 pic(2, KAIR, zoom=1.15, label="KASSEL · GERMANY"), pic(2, KLOC, zoom=1.05),
 pic(3, HALL2, zoom=1.1),
 pic(4, HALL1, zoom=1.0),
 film(5, "tg_736", 739.0, 2.4), pic(5, ARN, zoom=1.15),
 film(6, "kt_741", 279.9, 1.4),
 pic(7, C35, zoom=1.1, label="FRANCE · 1944"),
 pic(8, F29, zoom=1.1),
 pic(9, PORT, zoom=1.35, x=0.5, y=0.35, note="THE PORSCHE TURRET?"),
 pic(10, F34, zoom=1.15),
 pic(11, VIM, zoom=1.2, x=0.45, y=0.4, note="SHOT TRAP"),
 pic(12, B03, zoom=1.15),
 film(13, "tg_736", 743.0, 3.2, note="KÖNIGSTIGER"), pic(13, ROAD, zoom=1.05),
])

ch("The Giant", "people", ["KASSEL", "1944"], """
But the giant that leaves Kassel in 1944 has an ordinary heart.
Its front armour is up to 185 millimetres thick.
The barrel of its gun is more than 6 metres long.
In practice, it is expected to hit a target at 1,000 metres with the first round, every time.
It can knock out any Allied tank from the front at more than two and a half kilometres.
But the engine is the same one that powers the Panther, a much lighter tank.
So the King Tiger is under-powered, and always thirsty.
On a road, it can drive about 190 kilometres before it needs more fuel.
The engine also turns the turret.
Without its power, the crew must turn a handwheel, 720 times for one full circle.
Even the tracks come in two sets: a wide one for battle, and a narrow one to fit on a train.
Each tank costs 321,500 Reichsmarks, the most expensive that Germany has built.
""", [
 pic(1, F17, zoom=1.1), 
 pic(2, F21, zoom=1.15, note="185 MM OF ARMOUR"),
 film(3, "tg_736", 750.3, 1.9), pic(3, USA, zoom=1.3, x=0.75, y=0.3),
 pic(4, CREW, zoom=1.1, x=0.5, y=0.4),
 film(5, "kt_741", 589.2, 3.4), film(5, "kt_745", 424.0, 3),
 pic(6, F22, zoom=1.1),
 pic(7, C06, zoom=1.1),
 film(8, "tg_747", 709.4, 2.6), pic(8, C37, zoom=1.15),
 pic(9, F34, zoom=1.5, x=0.5, y=0.3),
 pic(10, CREW, zoom=1.5, x=0.5, y=0.35, note="720 TURNS"),
 pic(11, HAU4, zoom=1.5, x=0.3, y=0.55), film(11, "kt_745", 419.4, 2.2),
 pic(12, C35, zoom=1.35, x=0.5, y=0.5, note="321,500 REICHSMARKS"),
])

ch("The Crater", "action", ["18 JULY", "1944"], """
But on 18 July 1944, when the King Tiger first goes into battle, in Normandy, the danger comes from the sky.
That morning, Allied bombers open the way for Operation Goodwood.
Near Cagny, the bombs are powerful enough to turn a 56-ton Tiger upside down.
Not far away, between Troarn and Demouville, the new King Tigers meet the Canadians.
Two of them are lost in combat.
The company commander's tank falls into a bomb crater, and nobody can pull it out.
Another five go to the Panzer Lehr Division.
They break down before they see any combat, and they are destroyed, so that the Allies cannot capture them.
On 23 August, west of Paris, one more crew gives up on a broken engine, and leaves its King Tiger behind.
Remember that tank, because its story is not over.
""", [
 film(1, "b_vege", 512.0, 3.5), pic(1, C37, zoom=1.35, x=0.5, y=0.5, label="NORMANDY · SUMMER 1944"),
 film(2, "b_vege", 503.8, 2.3, sfx="explosion_far"),
 pic(3, CHAM, zoom=1.1, note="UPSIDE DOWN", label="CHAMBOIS · FRANCE, 1944"),
 film(4, "tg_729", 344.0, 2.2), pic(4, F29, zoom=1.35, x=0.5, y=0.5),
 film(5, "tg_729", 348.0, 2.6),
 pic(6, F21, zoom=1.4, x=0.5, y=0.4),
 pic(7, F17, zoom=1.35, x=0.5, y=0.45),
 film(8, "tg_729", 300.0, 2.6), pic(8, VIM, zoom=1.0), 
 pic(9, F22, zoom=1.35, x=0.5, y=0.5), pic(9, C06, zoom=1.4, x=0.5, y=0.5),
 film(10, "tg_736", 747.4, 2.6),
], [silent(3, (2.4, "tg_729", 368.0, "explosion_far"), (3.0, "tg_729", 350.8, "low_rumble"))])

ch("The Ambush", "action", ["AUGUST 1944", "POLAND"], """
But in August 1944, in Poland, the Red Army finds the weak place.
The 501st Heavy Panzer Battalion has 45 new King Tigers.
They drive 50 kilometres from the railway, and the final drives of most of them break.
Only eight are ready to fight.
They roll across sandy ground towards the Soviet bridgehead over the Vistula River.
At the side of the road, a few T-34 tanks are waiting.
They do not fire at the front: they fire at the sides.
Three King Tigers are destroyed.
The ammunition inside them explodes, and many of the crewmen are killed.
From now on, no crew may store shells in the turret.
In four days, up to 14 King Tigers are destroyed or captured.
Three are captured in working order, and two of them are sent to the testing ground at Kubinka.
On the way, the engines overheat, and the gearboxes fail.
Then the Soviet testers fire the King Tiger's own gun at a King Tiger, from 400 metres.
The shell passes completely through the turret.
""", [
 pic(1, FORD, zoom=1.05, label="1ST UKRAINIAN FRONT · JULY 1944"),
 film(2, "tg_736", 753.2, 2.4),
 pic(3, ROAD, zoom=1.35, x=0.4, y=0.5),
 pic(4, B32, zoom=1.1, note="8 OF 45"),
 {"s": 5, "map": {"places": [{"label": "VISTULA BRIDGEHEAD", "lat": 50.5, "lon": 21.54, "side": "red"},
                             {"label": "WARSAW", "lat": 52.23, "lon": 21.01}, {"label": "KRAKOW", "lat": 50.06, "lon": 19.94, "text": "left"}],
                  "routes": [], "pad": 1.6}},
 pic(6, LV1, zoom=1.05), 
 film(7, "kt_741", 582.0, 3.2),
 film(8, "kt_741", 616.0, 2.6, sfx="explosion_far"),
 film(9, "kt_741", 638.0, 3.4),
 pic(10, BURST, zoom=1.1),
 pic(11, IS1, zoom=1.1), film(11, "kt_741", 606.5, 2),
 pic(12, VTP, card=True), 
 {"s": 13, "map": {"places": [{"label": "VISTULA", "lat": 50.5, "lon": 21.54, "text": "left"}, {"label": "KUBINKA", "lat": 55.57, "lon": 36.7, "side": "red"}],
                   "routes": [[0, 1, "red", 0.15]], "pad": 0.5}},
 pic(14, B20, zoom=1.15, note="400 METRES"),
 film(15, "kt_745", 419.0, 2.4), pic(15, MOIN, zoom=1.1),
], [silent(9, (3.4, "kt_741", 641.6, "low_rumble"), (2.6, "kt_741", 616.0, "explosion_far"))])

ch("In a Hurry", "people", ["NOVEMBER", "1944"], """
But by November 1944, even Hitler knows that something is wrong with the King Tiger.
General Wolfgang Thomale writes that he has been informed of the complaints, and that they all stem from the new tracks.
The tracks have been simplified to save time, and they ruin the wheels that drive them.
The seals leak, and the drive train was intended for a lighter vehicle.
Many drivers have had only limited training, on other tanks.
And Henschel's chief designer, Erwin Aders, knows how it happened.
Bit by bit, the faults are repaired, and by March 1945, 59 percent of the King Tigers are ready to fight.
That is better than the Panther.
But the Allies have found the weak place at home.
Between 22 September and 7 October 1944, five bombing raids destroy 95 percent of the Henschel plant.
By one estimate, 657 King Tigers are never built.
""", [
 pic(1, REPAIR, zoom=1.1, label="GEREONSWEILER · 1944"),
 pic(2, RECOV, zoom=1.1), pic(2, B38, zoom=1.15),
 pic(3, B06, zoom=1.2, x=0.5, y=0.7), 
 pic(4, HALL1, zoom=1.35, x=0.5, y=0.6),
 film(5, "tg_736", 728.2, 2.4), pic(5, HALL2, zoom=1.4, x=0.6, y=0.6),
 pic(6, ARN, zoom=1.45, x=0.5, y=0.45),
 pic(7, REPAIR, zoom=1.4, x=0.5, y=0.5, note="59 PERCENT READY"),
 film(8, "kt_741", 602.9, 1.6),
 film(9, "b_vege", 488.0, 3.2),
 pic(10, KBOMB, zoom=1.1, label="KASSEL · 1944"), pic(10, KFAC, zoom=1.1), 
 pic(11, KLOC, zoom=1.35, x=0.5, y=0.6, note="657 NEVER BUILT"),
], [quote(6, "The failures occurred because the Tiger II went into production without considering the test results.",
          "ERWIN ADERS", "CHIEF DESIGNER, HENSCHEL", (4.0, BURST, 0), (4.0, RECOV, 0)),
    silent(10, (2.4, "b_vege", 504.0, "explosion_far"), (4.4, KRUIN, 0, "low_rumble"))])

ch("The Carpet", "people", ["BUDAPEST", "15 OCTOBER"], """
But in Budapest, on 15 October 1944, the King Tiger is sent against a government.
Hungary's regent, Miklós Horthy, wants to leave the war.
That morning, the Germans kidnap his son, wrap him in a carpet and fly him to Vienna.
At two in the afternoon, Horthy announces an armistice on the radio.
Hitler has already sent Otto Skorzeny, his commando leader.
Skorzeny leads a convoy to the gates of Castle Hill, with four King Tigers.
Horthy knows that he has no means to fight them, and he orders that no resistance should be made.
One unit does not get the order, and it fights for about 30 minutes.
Then a paper is put in front of Horthy, and he is told that his son's life is at stake.
He signs.
Hungary stays in the war until the end.
Then the same battalion goes out into the open country, and here the King Tiger is what Hitler wanted.
In five days, the battalion reports 120 anti-tank guns destroyed, and 250 kilometres almost without mechanical failure.
Some of the tanks take up to twenty hits, and drive on.
""", [
 pic(1, F223, zoom=1.1), film(1, "tg_736", 760.6, 2.4),
 pic(2, HORTHY, reveal=[0.6, 0.22], name="MIKLÓS HORTHY", role="REGENT OF HUNGARY"),
 pic(3, GUARD, zoom=1.1, note="WRAPPED IN A CARPET"), 
 pic(4, B38, zoom=1.45, x=0.5, y=0.5),
 pic(5, SKOR, zoom=1.35, x=0.4, y=0.25, name="OTTO SKORZENY", role="SS COMMANDO LEADER"),
 pic(6, B32, zoom=1.35, x=0.5, y=0.55, label="CASTLE HILL · BUDAPEST"), pic(6, B06, zoom=1.05),
 pic(7, FORT, zoom=1.1),
 pic(8, YARD, zoom=1.1, label="BUDAPEST CASTLE · OCTOBER 1944"),
 pic(9, HORTHY, zoom=1.6, x=0.5, y=0.12),
 pic(10, SKOR, zoom=1.05),
 pic(11, MARCH, zoom=1.1),
 film(12, "kt_741", 578.0, 2.6), pic(12, B03, zoom=1.4, x=0.5, y=0.5),
 film(13, "kt_741", 586.0, 2.6), film(13, "kt_741", 596.0, 2.6, note="250 KILOMETRES"),
 pic(14, F223, zoom=1.4, x=0.5, y=0.45),
], [quote(10, "I merely exchanged my signature for my son’s life.", "MIKLÓS HORTHY", "REGENT OF HUNGARY",
          (2.6, GUARD, 0), (2.6, YARD, 0))])

ch("The Mud", "action", ["17 NOVEMBER", "PUFFENDORF"], """
But on 17 November 1944, near the German town of Puffendorf, the Americans meet the King Tiger in the mud.
Their Shermans have narrow tracks, and they struggle in the soft fields.
The heavier German tanks have wide tracks, and they stay on top.
In two days, one American combat command loses 52 medium tanks and 19 light ones.
The King Tigers lose three, set on fire by artillery.
So the Americans look for the thinner armour, at the side.
On 19 November, an American M36 hits a King Tiger in the side of the turret from 1,000 metres, and destroys it.
Less than a month later, at Gereonsweiler, American mechanics capture one that can still be saved.
They repair it, they paint white stars on it, and on 15 December they take it for a drive.
The next morning, the German army attacks, and more King Tigers are coming.
""", [
 film(1, "kt_745", 390.9, 1.4), film(1, "kt_745", 434.0, 3),
 film(2, "bg_white", 52.0, 3.4), 
 film(3, "kt_745", 419.2, 2.3), film(3, "kt_745", 431.6, 2),
 film(4, "bg_univ", 104.0, 3.2, note="71 TANKS IN TWO DAYS"), film(4, "kt_745", 438.0, 2.6),
 film(5, "bg_univ", 96.0, 3.2), 
 film(6, "bg_white", 88.0, 3),
 pic(7, FREI, zoom=1.1, label="FREIALDENHOVEN · NOVEMBER 1944"), pic(7, FREI, zoom=1.5, x=0.5, y=0.35),
 pic(8, GER, zoom=1.05, label="GEREONSWEILER · 15 DECEMBER 1944"),
 pic(9, GER, zoom=1.45, x=0.5, y=0.4, note="UNDER NEW OWNERS"),
 film(10, "bg_enemy", 235.2, 3), film(10, "tg_747", 707.0, 2.2),
], [quote(3, "These Royal Tigers were able to negotiate very soft ground and their tracks did not sink in soft ground as did our own.",
          "LT. COL. H. A. SHIELDS", "66TH ARMORED REGIMENT, U.S. ARMY", (2.6, "bg_white", 93.0), (3.0, "kt_745", 436.0), (3.0, "bg_enemy", 243.0))])

ch("The Thirst", "action", ["16 DECEMBER", "THE ARDENNES"], """
But on 16 December 1944, in the Ardennes, the King Tiger goes on the attack without enough fuel.
At least 150 of them are here, nearly a third of all that are ever built.
Each one burns two gallons of fuel for every mile.
The army has enough for 90 to 100 miles, and that is not nearly enough to reach its goal, the port of Antwerp.
So the rest has to be captured from the Americans.
At Büllingen, Peiper's men find a depot with 50,000 gallons.
But only a small part of his King Tigers ever reaches the fighting.
At the River Amblève, the Americans blow up several bridges in front of him.
At La Gleize, the attack runs dry.
On 24 December, Peiper and his men leave everything behind, and slip away on foot.
The same day, an American sergeant, Glenn George, captures King Tiger number 332.
It is shipped to America, and cut open along one side, so that students can look inside.
""", [
 film(1, "tg_747", 698.0, 2.7), pic(1, KAIS, zoom=1.05, label="THE ARDENNES · DECEMBER 1944"),
 pic(2, KAIS, zoom=1.4, x=0.5, y=0.55, note="150 KING TIGERS"),
 film(3, "bg_enemy", 236.0, 2.4),
 film(4, "tg_747", 704.0, 1.6), film(4, "bg_enemy", 250.0, 3),
 film(5, "bg_enemy", 306.0, 3),
 pic(6, DUMP, zoom=1.1, note="50,000 GALLONS"),
 pic(7, WESS, zoom=1.1, label="STAVELOT · BELGIUM"), 
 pic(8, BRIDGE, zoom=1.1, label="STAVELOT · DECEMBER 1944"), film(8, "bg_univ", 100.0, 2),
 pic(9, STAV, zoom=1.1), 
 pic(10, T204, zoom=1.35, x=0.4, y=0.5, note="LEFT BEHIND"), pic(10, COR, zoom=1.35, x=0.5, y=0.45),
 pic(11, ABAN, zoom=1.05),
 pic(12, USA, zoom=1.0), 
], [voice(2, "enemy", 0.0, 7.7, ENEMY, (2.6, "bg_enemy", 256.0), (2.6, "bg_enemy", 268.8), (2.5, "bg_enemy", 277.0))])

ch("The Bridge at Lisow", "action", ["13 JANUARY", "1945"], """
But on 13 January 1945, back in Poland, the King Tigers are ordered to a place called Lisow, and nobody knows what is waiting there.
On the way, one of them falls through a bridge.
Many more sink into the poor ground.
Lieutenant Oberbracht loses both of his tracks, and his tank cannot move at all.
He goes on firing, and destroys 20 enemy tanks.
But in Lisow, heavy Soviet tanks and anti-tank guns are waiting in ambush.
The battalion is almost destroyed, and its commander is killed.
The next day, more of its tanks run out of fuel, and are blown up.
In Hungary, five days later, another battalion attacks to save the German garrison of Budapest.
It has 45 King Tigers, and 40 of them are put out of action.
In March, Hitler sends more of them to Lake Balaton, to save the last oil he has.
In ten days, that attack is over too.
""", [
 film(1, "kt_751", 492.0, 3.2), pic(1, IS2, zoom=1.05, label="EASTERN FRONT · 1945"),
 pic(2, ISOD, zoom=1.05),
 film(3, "kt_751", 512.4, 3), 
 film(4, "kt_751", 603.0, 2), pic(4, ABAN, zoom=1.35, x=0.5, y=0.45),
 film(5, "kt_741", 590.0, 3, note="20 TANKS"),
 pic(6, IS1, zoom=1.35, x=0.3, y=0.5), 
 film(7, "kt_741", 634.0, 2.6),
 film(8, "kt_751", 578.0, 1.9, sfx="explosion_far"),
 {"s": 9, "map": {"places": [{"label": "LISOW", "lat": 50.75, "lon": 20.7, "side": "red"}, {"label": "BUDAPEST", "lat": 47.5, "lon": 19.05},
                             {"label": "LAKE BALATON", "lat": 46.85, "lon": 17.7, "text": "left"}, {"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red"}],
                  "routes": [], "pad": 0.4}},
 film(10, "kt_751", 534.8, 2.1, note="40 OF 45"),
 film(11, "kt_751", 496.0, 3), film(11, "kt_751", 541.6, 2.2),
 film(12, "kt_751", 586.4, 2.2),
], [silent(5, (3.2, "kt_741", 608.0, "explosion_far"), (2.2, "kt_741", 630.0, "low_rumble"))])

ch("The Last King Tigers", "people", ["BERLIN", "APRIL 1945"], """
But by April 1945, the King Tigers have come home to defend Berlin.
In January, one SS battalion went to the front with 39.
Now it has 12, and it ends the war in the streets of the capital.
So what does stop the King Tiger?
One battalion fights in Hungary for 166 days, and keeps count.
It loses 25 King Tigers.
The Red Army knocks out ten of them.
Thirteen are blown up by their own crews.
Again and again, it is an empty fuel tank, a broken gear or a weak bridge.
On 9 May 1945, near Linz, another battalion surrenders to the U.S. Army.
And the tank that was left behind in August 1944, west of Paris, with a broken engine?
The French army saves it, and today it stands in a museum in Saumur, the only King Tiger in the world that still runs.
The King Tiger is built to win every duel.
It cannot win a war that is already running out of fuel.
""", [
 pic(1, ISBER, zoom=1.05, label="BERLIN · APRIL 1945"),
 film(2, "kt_751", 504.0, 2.6), film(2, "tg_736", 764.6, 2.6),
 pic(3, BERC, zoom=1.1), pic(3, GTK, zoom=1.05),
 pic(4, MOIN, zoom=1.3, x=0.5, y=0.5),
 pic(5, B20, zoom=1.35, x=0.5, y=0.5, label="HUNGARY · 1944"),
 pic(6, FORT, zoom=1.4, x=0.35, y=0.5, note="25 LOST"),
 film(7, "kt_741", 642.0, 2.6, note="10 KNOCKED OUT"),
 pic(8, STAV, zoom=1.35, x=0.5, y=0.5, note="13 BLOWN UP BY THEIR CREWS"),
 pic(9, WESS, zoom=1.35, x=0.5, y=0.5), pic(9, DUMP, zoom=1.35, x=0.5, y=0.5),
 film(10, "tg_747", 702.0, 1.8), pic(10, KRUIN, zoom=1.2, x=0.5, y=0.5),
 pic(11, CHAM, zoom=1.3, x=0.6, y=0.4),
 film(12, "tg_736", 736.6, 3.4), film(12, "tg_736", 750.2, 2.0),
 film(13, "bg_enemy", 235.2, 3.2),
 pic(14, MARCH, zoom=1.35, x=0.75, y=0.5),
])

PROMOS = [
 {"id": "king_carpet", "chapter": 6, "sentences": [
     "Hungary wants to leave the war, so the Germans wrap the ruler's son in a carpet.",
     "Then four King Tigers climb to his castle.",
     "He gives one order: no resistance should be made."],
  "shots": [pic(1, GUARD, zoom=1.1), pic(1, HORTHY, zoom=1.5, x=0.5, y=0.12, name="MIKLÓS HORTHY", role="REGENT OF HUNGARY"),
            pic(2, B32, zoom=1.2, x=0.5, y=0.55), pic(3, F223, zoom=1.15)],
  "top": "KING TIGERS|AT THE CASTLE", "key": ["KING", "TIGERS"],
  "cta": {"kind": "redacted", "line": "HIS ORDER:", "hidden": "NO RESISTANCE"}, "end": "WHAT DID HE ORDER?",
  "name": "Four King Tigers and a Man in a Carpet"},
 {"id": "king_who", "chapter": 10, "sentences": [
     "One German battalion loses 25 King Tigers in Hungary.",
     "The Red Army knocks out only ten of them.",
     "Thirteen more are destroyed by somebody else: their own crews."],
  "shots": [film(1, "kt_741", 582.6, 2.6), pic(1, B20, zoom=1.2), film(2, "kt_741", 642.0, 2.6), pic(3, MOIN, zoom=1.15)],
  "top": "WHO DESTROYED|THE KING TIGER?", "key": ["KING", "TIGER"],
  "cta": {"kind": "number", "big": "13", "line": "BLOWN UP. BY WHOM?"}, "end": "WHO DID IT?",
  "name": "Who Destroyed the King Tigers?"},
]

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True,
 "topic": "Tiger II",
 "sources": ["Tiger II", "501st Heavy Panzer Battalion", "503rd Heavy Panzer Battalion", "506th Heavy Panzer Battalion",
             "509th Heavy Panzer Battalion", "103rd SS Heavy Panzer Battalion", "Operation Panzerfaust", "Battle of the Bulge",
             "Kampfgruppe Peiper", "Joachim Peiper", "Operation Spring Awakening", "Henschel & Son"],
 "title": "The ENTIRE History of the King Tiger in {N} Minutes",
 "question": "492 King Tigers, or thousands of simpler tanks: what should Germany have built?",
 "summary": "The King Tiger from start to end: two rivals and a turret with the wrong name, 185 millimetres of armour with an engine "
            "from a lighter tank, a bomb crater in Normandy, an ambush in Poland, four tanks at a castle in Budapest, the mud of the "
            "Roer, the empty fuel tanks of the Ardennes, and what really destroyed most of them.",
 "tags": ["King Tiger", "Tiger II", "Königstiger", "WW2", "World War II", "German tanks", "Battle of the Bulge", "Tiger tank",
          "Panzer", "Kampfgruppe Peiper", "tank history", "military history"],
 "pronounce": {"Gleize": "Glayz", "Peiper": "Pie-per", "Königstiger": "Kur-nigs-tee-ger", "Henschel": "Hen-shel", "Kassel": "Kass-el",
               "Krupp": "Kroop", "Cagny": "Kah-nyee", "Troarn": "Tro-arn", "Demouville": "Deh-moo-veel", "Kubinka": "Koo-bin-kah",
               "Thomale": "Toe-mah-luh", "Aders": "Ah-ders", "Miklós": "Mik-losh", "Horthy": "Hor-tee", "Skorzeny": "Skor-tsay-nee",
               "Puffendorf": "Poof-en-dorf", "Gereonsweiler": "Gay-ray-ons-vy-ler", "Ardennes": "Ar-den", "Büllingen": "Bew-ling-en",
               "Amblève": "Om-blev", "Lisow": "Lee-soff", "Oberbracht": "Oh-ber-brakht", "Balaton": "Bah-lah-ton", "Linz": "Lints",
               "Saumur": "So-mure", "Reichsmarks": "Rikes-marks"},
 "films": FILMS,
 "period_audio": {
  "w736": {"file": "Wochenschau 736 King Tiger 1944.mp3", "url": FILMS["tg_736"]["url"],
           "speaker": "Die Deutsche Wochenschau narrator", "date": "OCTOBER 1944",
           "credit": "Die Deutsche Wochenschau 736 (11 October 1944), narrator (public domain in the US as seized enemy property, via "
                     "Internet Archive)",
           "text": "Das ist der Königstiger. Diese Waffen schmiedet pausenlos das schaffende Deutschland für den letzten entscheidenden "
                   "Kampf. (This is the King Tiger. Working Germany forges these weapons without pause for the last, decisive battle.)",
           "excerpt": "This is the King Tiger. Working Germany forges these weapons without pause for the last, decisive battle."},
  "enemy": {"file": "The Enemy Strikes First Army 1945.mp3", "url": FILMS["bg_enemy"]["url"],
            "speaker": "The Enemy Strikes narrator", "date": "1945",
            "credit": "'The Enemy Strikes' (War Department, 1945), narrator: NARA BPR-1155 (public domain, via Internet Archive)",
            "text": "In one day the enemy smashed through the defenses of the American First Army on a 45-mile front and was biting deep "
                    "into Luxembourg and Belgium.",
            "excerpt": "In one day the enemy smashed through the defenses of the American First Army."}},
 "pre": [{"dur": 2.8, "film": "tg_747", "from": 707.2, "to": 710.0, "stamp": ["24 DECEMBER", "1944"], "sfx": "explosion_far"}],
 "tone": [PEI, HORTHY, SKOR],
 "whole": [VTP],
 "trims": {RECOV: [0.05, 0.05, 0.05, 0.08], REPAIR: [0.05, 0.05, 0.05, 0.08], KRUIN: [0.07, 0.1, 0.07, 0.08],
           F29: [0, 0, 0, 0.06], F22: [0, 0, 0, 0.06], C35: [0, 0, 0, 0.06], C06: [0, 0, 0, 0.06], HALL2: [0, 0, 0, 0.06]},
 "thumb": {"file": ABAN},
 "cover": {"file": ABAN, "x": 0.5, "y": 0.0, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "KING TIGER", "IN {N} MINUTES"], "key": ["KING", "TIGER"], "sizes": [96, 150, 96], "mono": True,
           "variants": [{"file": T204, "x": 0.5, "y": 0.0, "zoom": 1.0}]},
 "promos": PROMOS,
 "chapters": CH,
}

if __name__ == "__main__":
    out = ROOT / "stories/long/kingtiger.json"
    out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(out.name, len(CH), "chapters", sum(len(s.split()) for c in CH for s in c["sentences"]), "words")
