"""The Stuka, Dec 24 (slot Mon 28.12 02:00 London; F1 The Entire History): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23):
voice No. 3; the speech after sentence 1 = the UfA newsreel of 15 May 1940 on the Stukas over the Meuse ('... carry death and
ruin into the ranks of the enemy'); second voices: the Tobis newsreel of 22 May 1940 (the claim that Stukas hit the smallest
target exactly: the chapter answers it with the fact that not one bunker at Sedan was destroyed by a direct hit), Capra's
Divide and Conquer (1943) on the bombed villages and refugees, quotes of Eric Brown, Sigel's report, Mantle's citation, Avis
Hearn and Udet's note word for word from the articles.
One open question (its direct hits destroy not one bunker: what breaks the army at Sedan?), answered in the last chapter: the
sound, the cut telephone lines, a rumour. No admiration: Wielun, Guernica (bombed by the Condor Legion, NOT by Stukas: said so by
naming the Legion), Warsaw, refugees, Rudel after the war (Mengele, the German Reich Party).
The articles disagree on Foylebank's attackers (26 / 33) and on the time at Wielun (4:40 / 5:40): neither is given.
Only pictures of the time (no museum aircraft, no drawings of the dive).
Facts: the Wikipedia articles of STORY['sources'] (whole, work/stuka/sources/*.txt). Run: python tools/stories/stuka_build.py"""
import hashlib, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
WC = "https://upload.wikimedia.org/wikipedia/commons/"
B = "Bundesarchiv Bild "

UDET = B + "146-1984-112-13, Ernst Udet.jpg"
UDGO = B + "183-H08192, Hermann Göring und Ernst Udet.jpg"
UDMI = B + "183-H13535, Potsdam, Udet, Milch, Heinkel.jpg"
UDCR = "Udet crop B001b.jpg"
CURT = "Curtiss F11c2 a.jpg"
HAWK = "Hawk II F11C.jpg"
FACT1 = B + "101I-642-4711-08, Produktion von Junkers Ju 87.jpg"
FACT2 = B + "101I-642-4711-17A, Produktion von Junkers Ju 87.jpg"
A165 = "Sturzkampfflugzeug Ju 87 A, StG 165.jpg"
A3 = "Ju87A 050406-F-1234P-041.jpg"
A52 = "Ju 87 A (52 + B37), 7. Staffel, Sturzkampfgeschwader 165, Wertheim ab Sept. 1937 (1).jpg"
AIGEN = "Junkers Ju 87 A-1 (A-2) in Aigen im Ennstal, 1938-39 (1b).jpg"
SPAIN = "Junkers Ju 87A with Spanish rebel markings.jpg"
RICH = "Porträt Generalmajor Wolfram Freiherr von Richthofen, sitzend Bild 183-J1005-0502-001 (cropped).jpg"
ENGINE = B + "183-2004-0819-500, Flugzeug Junkers Ju 87.jpg"
POL5 = B + "183-1987-1210-502, Polen, Stukas.jpg"
POLT = B + "101I-012-0016-09, Polen, Flugzeuge über einer Ortschaft.jpg"
POLS = B + "101I-318-0053-35, Polen, Flugzeuge Junkers Ju 87 nach Start.jpg"
BRIEF = B + "101I-383-0338-03, Frankreich, Piloten bei Lagebesprechung vor Ju 87.jpg"
SCHIP = "Een met bommen beladen Junkers Ju 87 Stuka op een gecamoufleerde opstelplaats op Fliegerhorst Schiphol (2189-01-25-002).jpg"
DUTCH = 'Duitse Junkers Ju 87 "Stuka" 2157 008308.jpg'
DROP = "Junkers Ju 87B dropping bombs.jpg"
C1941 = "Junkers Ju 87Bs in flight c1941.jpg"
NURK = "Ju 87 nurkowanie.jpg"
DIR1 = "Die Weichselbrücke bei Dirschau.JPG"
DIR2 = "A bridge broken by sappers September 1939.jpg"
WIE1 = "Zniszczenia1939 0.jpg"
WIE2 = "Wielun zbombardowaneCentrum.jpg"
GUER = B + "183-H25224, Guernica, Ruinen.jpg"
WARR = "Warsaw 1939 refugees and soldier.jpg"
WARK = "Polish kid in the ruins of Warsaw September 1939.jpg"
WARC = "The Royal Castle in Warsaw - burning 17.09.1939.jpg"
FLOI = B + "146-1978-062-24, Floing, Pontonbrücke über die Maas.jpg"
POLI = "Chain Home radar installation at Poling, Sussex, 1945. CH15173.jpg"
AVIS = "Avis Hearn 1943 seated.jpg"
FALL = "JU87B18081940.jpg"
WRECK = "The Battle of Britain 1940 CH2064.jpg"
RUN = "Pilot seen running to fighter.jpg"
RAFA = "RAF station under attack during Battle of Britain 1940.jpg"
HURR = ("Hawker Hurricane Mk I of No. 601 Squadron RAF being serviced at dispersal at Exeter, November 1940. CH1638.jpg")
P601 = ("Pilots of No. 601 Squadron RAF use a tractor to negotiate muddy conditions on their airfield at Exeter, "
        "November 1940. CH17324.jpg")
HUR5 = "Hurricane IIBs 601 Sqn RAF in flight 1941.jpg"
MALO = "German Junkers Ju 87R Stuka of I. StG 2 at Saint Malo, France, in 1940 (P06207.005).JPG"
R2A = "Junkers Ju 87 R-2 (B-2R), 'A5+HH', 1. StG 1 (a).jpg"
ILL = "HMS Illustrious (AWM 302415).jpg"
ILLD = "IllustriousFlightDeck10Jan41.jpg"
ILLA = "HMS Illustrious under attack '41.JPG"
ILLM = "HMS-Illustrious-Malta-harbour-595x330.jpg"
GLO1 = "HMS Gloucester.jpg"
GLO2 = "HMS Gloucester sinking.jpg"
SUDA = "Smoke hanging over the habour in Suda Bay.jpg"
DESS = "The German Air Force in the Western Desert MH5591.jpg"
MAR1 = "Marat1934Gdynia.jpg"
MAR2 = "Damaged Marat.jpg"
MAR3 = "Marat1June1942.jpg"
NOVG = "Three German Junkers Ju 87B of StG 2 in flight north of Novgorod, Russia, circa in August 1941 (242-GAV-II-122).jpg"
VOLK = "German Junkers Ju 87B attacks a pontoon bridge across the Volkhov River, Russia, circa in August 1941 (242-GAV-II-122).jpg"
STA1 = B + "183-B22081, Russland, Kampf um Stalingrad, Luftangriff.jpg"
STA2 = B + "183-J20510, Russland, Kampf um Stalingrad, Luftangriff.jpg"
STA3 = B + "183-J20286, Russland, Kampf um Stalingrad, Luftangriff.jpg"
GUN1 = B + "101I-655-5976-04, Russland, Sturzkampfbomber Junkers Ju 87 G.jpg"
GUN2 = B + "101I-646-5184-26, Russland, Flugzeug Junkers Ju 87 edit 1.jpg"
FLY6 = B + "101I-646-5188-17, Flugzeuge Junkers Ju 87.jpg"
FLYD = B + "101I-630-3561-27A, Flugzeuge Junkers Ju 87.jpg"
SNOW = B + "101I-393-1402-06A, Russland, Junkers Ju 87.jpg"
RUDE = "Special Film Project 186 - Hans-Ulrich Rudel.jpg"
ABA3 = "Three abandoned German Junkers Ju 87D, circa in 1945 (342-FH-3A20030-116045AC).jpg"
ABAN = "Abandoned German Junkers Ju 87D of StG 3 in North Africa, in late 1942 or early 1943 (342-FH-3A28607-C23444AC).jpg"
COMI = "Destroyed German Junkers Ju 87 at Comiso airfield, Sicily (Italy), 25 July 1943 (342-FH-3A27160-80326AC).jpg"
TOBR = "Ju 87 burning near Tobruk 1941.jpg"


def ws(date, nr, name=None, ext="avi"):
    n = name or f"{date}-Die-Deutsche-Wochenschau-Nr.{nr}"
    return f"{IA}{n}/{n}.{ext}"


SEIZED = "(public domain in the US as seized enemy property, via Internet Archive)"
FILMS = {
    "ju_573": {"url": ws("1941-08-27", 573), "mono": True, "crop": "700:394:10:70",
               "credit": "Die Deutsche Wochenschau 573 (August 1941) " + SEIZED},
    "ju_506": {"url": IA + "dws-15.5.40/DWS-15.5.40.ia.mp4", "mono": True, "crop": "504:284:4:60",
               "credit": "UfA-Tonwoche 506 (15 May 1940) " + SEIZED},
    "ju_471": {"url": IA + "dws-14.9.39/DWS-14.9.39.mp4", "mono": True, "crop": "504:284:4:60",
               "credit": "UfA-Tonwoche 471 (14 September 1939) " + SEIZED},
    "ju_tobis": {"url": IA + "19400522TobisWochenschauNr.2213m02s720x544/1940-05-22%20-%20Tobis%20Wochenschau%20Nr.%2022%20%2813m%2002s%2C%20720x544%29.avi",
                 "mono": True, "crop": "690:388:15:75", "credit": "Tobis Wochenschau 22 (22 May 1940) " + SEIZED},
    "ju_717": {"url": ws("1944-05-31", 717), "mono": True, "crop": "690:388:15:60",
               "credit": "Die Deutsche Wochenschau 717 (May 1944) " + SEIZED},
    "ju_561": {"url": ws("1941-06-04", 561), "mono": True, "crop": "690:388:15:75",
               "credit": "Die Deutsche Wochenschau 561 (June 1941) " + SEIZED},
    "ju_actual": {"url": IA + "ActualBattleScenes/Actual%20Battle%20Scenes.mp4", "mono": True, "crop": "1216:684:16:10",
                  "credit": "Actual Battle Scenes, captured German film, US National Archives (public domain, via Internet Archive)"},
    "ju_strike2": {"url": WC, "mono": True, "crop": "620:348:10:60",
                   "credit": "Why We Fight: The Nazis Strike (1943), US War Department / Frank Capra (public domain, via Wikimedia Commons)"},
    "ju_bob": {"url": WC, "mono": True, "crop": "1440:810:240:135,eq=brightness=0.04:contrast=1.35:gamma=1.45",   # a dark print: lifted
               "credit": "Why We Fight: The Battle of Britain (1943), US War Department / Frank Capra (public domain, via Wikimedia Commons)"},
    "ju_rudel": {"url": WC + "e/e6/SFP_186_-_Hans-Ulrich_Rudel.webm", "crop": "600:338:20:0",
                 "credit": "Special Film Project 186 (May 1945), US Army Air Forces (public domain, via Wikimedia Commons)"},
    "blitz": {"url": IA + "19400530UfATonwocheNr.50842m33s640x480/1940-05-30%20-%20UfA-Tonwoche%20Nr.%20508%20%2842m%2033s%2C%20640x480%29.mp4",
              "mono": True, "crop": "640:360:0:60", "credit": "UfA-Tonwoche Nr. 508, 30 May 1940, German newsreel (via Internet Archive)"},
    "dynamo": {"url": WC + "5/5d/Why_We_Fight-_Divide_and_Conquer.webm", "mono": True, "crop": "1440:810:240:135",
               "credit": "Why We Fight: Divide and Conquer (1943), US War Department / Frank Capra (public domain, via Wikimedia Commons)"},
    "tg_672": {"url": IA + "1943-07-21-Die-Deutsche-Wochenschau-672/1943-07-21-DieDeutscheWochenschauNr.67223m24s720x544.mkv",
               "mono": True, "crop": "690:388:15:75", "credit": "Die Deutsche Wochenschau 672 (July 1943) " + SEIZED},
}
for _k, _n in (("ju_strike2", "Why_We_Fight.2.The_Nazis_Strike.webm"), ("ju_bob", "Why_We_Fight-_The_Battle_of_Britain.webm")):
    _h = hashlib.md5(_n.encode()).hexdigest()
    FILMS[_k]["url"] = f"{WC}{_h[0]}/{_h[:2]}/{_n}"

S506 = "GERMAN NEWSREEL, 15 MAY 1940 · 'OUR STUKAS CARRY DEATH AND RUIN INTO THE RANKS OF THE ENEMY'"
S22 = "GERMAN NEWSREEL, 22 MAY 1940 · 'OUR STUKAS HIT EVEN THE SMALLEST TARGETS EXACTLY'"
SDC = "'DIVIDE AND CONQUER' · U.S. WAR DEPARTMENT FILM, 1943"


# ---- helpers -------------------------------------------------------------------------------------------------
def film(s, key, x, n=4, **k): return {"s": s, "film": key, "from": x, "to": round(x + n, 2), **k}
def pic(s, f, **k): return {"s": s, "file": f, **k}
def isfile(f): return str(f).lower().endswith((".jpg", ".jpeg", ".png"))
def one(d, f, x): return {"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": round(x + d, 2)}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role}, "shots": [one(*s) for s in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [one(*s) | {"source": source} for s in shots]}


def silent(after, *shots): return {"after": after, "shots": [one(*s) | {"sfx": x} for *s, x in shots]}


CH = []


def ch(title, mode, stamp, text, shots, beats=()):
    c = {"title": title, "mode": mode}
    if stamp: c["stamp"] = stamp
    c["sentences"] = [x.strip() for x in text.strip().split("\n") if x.strip()]
    c["shots"] = shots
    if beats: c["beats"] = list(beats)
    CH.append(c)


# ---- the story -----------------------------------------------------------------------------------------------
ch("", "action", None, """
On 13 May 1940, German dive bombers scream down on the French army at Sedan.
The bombing lasts eight hours, and by evening a whole French division is running.
The airplane is the Junkers 87, the Stuka, and the man who pushed it through is a stunt pilot: Ernst Udet.
But its direct hits destroy not one bunker, so what is it that breaks an army?
The story begins with a dive that almost kills the man who makes it.
""", [
 film(1, "ju_573", 1616.0, 2.2, sfx="plane_flyby"), film(1, "ju_573", 1618.8, 3.2, stamp=["SEDAN"], sfx="explosion_far"),
 film(2, "ju_506", 819.2, 1.9, sfx="explosion_close"), film(2, "ju_506", 863.4, 3.2, note="EIGHT HOURS"),
 film(3, "ju_actual", 347.2, 2.4), pic(3, UDET, reveal=[0.72, 0.26], name="ERNST UDET", role="STUNT PILOT, LATER GENERAL"),
 film(4, "ju_573", 1650.8, 3.2, sfx="explosion_far"), film(4, "ju_tobis", 27.0, 1.6), 
 film(5, "ju_573", 1595.8, 2.4), pic(5, HAWK, zoom=1.05),
], [voice(1, "ufa", 0.0, 7.35, S506, (3.4, "ju_506", 838.7), (1.3, "ju_506", 843.95), (2.65, "ju_506", 849.95))])

ch("The Daredevil", "people", ["1933"], """
But in 1933, the man behind the Stuka is not a general: he is a showman.
Ernst Udet shot down 62 aircraft in the First World War, and now he flies stunts for crowds and for the cinema.
He joins the Nazi Party when Hermann Göring promises to buy him two American Curtiss Hawk biplanes.
In May 1934, over the artillery range at Jüterbog, he puts an airplane into a dive from a thousand metres.
He drops his bombs at a hundred metres, and he barely pulls out.
Two of the most powerful men in the new air force are worried: they fear that no average pilot can do this.
But at Junkers, the designer Hermann Pohlmann already has a machine for this one job, simple and robust, with bent wings and wheels that never fold away.
The first one is built in Sweden and brought to Germany in secret, and it flies with a British Rolls-Royce engine.
On 24 January 1936 its tail collapses in a dive test, and both men on board are killed.
On 9 June the Air Ministry orders the work to stop.
The next day, Ernst Udet cancels the order.
""", [
 pic(1, UDMI, zoom=1.35, x=0.15, y=0.4, label="ERNST UDET, LEFT · POTSDAM"),
 pic(2, UDCR, zoom=1.1), pic(2, UDMI, zoom=1.05),
 pic(3, UDGO, zoom=1.15, x=0.5, y=0.2, label="GÖRING AND UDET"), pic(3, CURT, zoom=1.05),
 pic(4, HAWK, zoom=1.1, note="A DIVE FROM 1,000 METRES"), film(4, "ju_actual", 303.2, 2.8),
 pic(5, CURT, zoom=1.4, x=0.3, y=0.4), 
 film(6, "ju_573", 1632.0, 1.5), film(6, "ju_573", 1590.0, 3.6),
 pic(7, FACT1, zoom=1.05, label="JUNKERS WORKS"), pic(7, A165, zoom=1.1), pic(7, A52, zoom=1.1),
 pic(8, FACT2, zoom=1.1), pic(8, A3, zoom=1.1, note="SECRET"),
 film(9, "ju_actual", 336.6, 3.0), film(9, "ju_573", 1628.8, 2.4),
 pic(10, FACT1, zoom=1.45, x=0.6, y=0.35),
 pic(11, AIGEN, zoom=1.3, x=0.4, y=0.55),
])

ch("The Machine That Screams", "action", ["15 AUGUST", "1939"], """
But on 15 August 1939, two weeks before the war, the Stuka kills its own crews.
Captain Walter Sigel leads his group in a show for the generals of the Luftwaffe, at Neuhammer.
The dive is almost vertical, and when the bomb is gone, the airplane pulls itself up.
It has to, because the pilot turns grey and sees stars, and after five seconds he blacks out.
On the legs of the airplane sits a siren, driven by the wind, and said to be Udet's own idea.
It makes the Stuka slower, and it is there for the people below.
But at Neuhammer nobody has to be frightened, and the danger is the weather.
The pilots believe that the clouds end at nine hundred metres, and they end at one hundred.
Sigel just barely pulls out in time.
Behind him, thirteen Stukas fly into the ground, and twenty-six men are dead.
Two weeks later, Walter Sigel is given a real target.
""", [
 film(1, "ju_573", 1604.2, 3.6, sfx="ov/prop_plane"), pic(1, A3, zoom=1.35, x=0.6, y=0.6),
 pic(2, SPAIN, zoom=1.1), film(2, "ju_573", 1582.6, 3.6),
 film(3, "ju_573", 1648.1, 2.0, sfx="plane_flyby"), pic(3, DROP, zoom=1.2, x=0.5, y=0.3), film(3, "ju_bob", 799.35, 1.2, sfx="bomb_drop"),
 film(4, "ju_573", 1632.0, 1.5), film(4, "ju_506", 853.4, 2.8, note="FIVE SECONDS"), film(4, "ju_717", 531.4, 1.8),
 film(5, "ju_actual", 347.2, 2.4, sfx="air_raid_siren"), pic(5, ENGINE, zoom=1.2, x=0.45, y=0.5, note="THE SIREN"),
 film(6, "ju_506", 341.2, 2.2), film(6, "ju_506", 811.8, 2.7),
 pic(7, AIGEN, zoom=1.05), 
 film(8, "ju_strike2", 1715.0, 1.4), film(8, "ju_strike2", 1712.6, 1.6), film(8, "ju_506", 361.2, 2.6),
 film(9, "ju_573", 1599.6, 2.6, sfx="plane_flyby"),
 film(10, "ju_573", 1628.8, 2.4, note="26 MEN"), film(10, "ju_506", 834.8, 3.0),
 pic(11, POLS, zoom=1.1),
], [quote(4, "I had flown a lot of dive-bombers and it's the only one that you can dive truly vertically.", "ERIC BROWN",
          "BRITISH TEST PILOT", (2.4, "ju_573", 1616.0), (2.8, "ju_561", 556.4), (1.4, "ju_strike2", 1822.0))])

ch("Eleven Minutes Early", "action", ["DIRSCHAU"], """
But the first bombs of the war fall before the war is declared, at a bridge in Dirschau.
The German army needs that bridge over the Vistula, and the Poles are ready to blow it up.
So Lieutenant Bruno Dilley must not hit the bridge: he must hit the cables that lead to the explosives.
On 1 September 1939, at exactly 4:26 in the morning, his three Stukas attack.
It is eleven minutes before Germany's official declaration.
The bombs hit, the wires are cut, and for Dilley it is a complete success.
But the German army is late.
The Poles repair the cables, and they destroy all but one of the bridges before the first German can cross.
That same morning, another Stuka pilot, Frank Neubert, shoots down a Polish fighter as it takes off, and kills Captain Mieczysław Medwecki.
It is the first air victory of the Second World War.
""", [
 {"s": 1, "map": {"places": [{"label": "DIRSCHAU (TCZEW)", "lat": 54.09, "lon": 18.80, "side": "red", "text": "left"},
                              {"label": "WARSAW", "lat": 52.23, "lon": 21.01, "side": "blue"},
                              {"label": "BERLIN", "lat": 52.52, "lon": 13.40, "side": "red"}],
                   "routes": [[2, 0, "red", 0.15]], "pad": 0.35}}, 
 pic(2, DIR1, zoom=1.1, label="THE VISTULA BRIDGE, DIRSCHAU"), 
 pic(3, POLS, zoom=1.35, x=0.3, y=0.4), pic(3, DIR1, zoom=1.5, x=0.3, y=0.45, note="CUT THE CABLES"),
 film(4, "ju_573", 1595.8, 2.4, stamp=["4:26 A.M."]), film(4, "ju_573", 1599.6, 3.0), 
 film(5, "ju_strike2", 1712.6, 1.6, note="11 MINUTES EARLY"), film(5, "ju_strike2", 1715.0, 1.4),
 film(6, "ju_573", 1650.8, 3.0, sfx="explosion_close"), film(6, "ju_573", 1654.0, 2.8, sfx="explosion_far"),
 film(7, "ju_471", 405.2, 3.0), 
 film(8, "ju_471", 387.4, 3.6), pic(8, DIR2, zoom=1.05, label="DIRSCHAU · SEPTEMBER 1939"),
 pic(9, POL5, zoom=1.05, label="STUKAS OVER POLAND · 1939"), film(9, "ju_717", 543.0, 2.0, sfx="machine_gun"), film(9, "ju_strike2", 1822.0, 1.4),
 pic(10, POL5, zoom=1.4, x=0.35, y=0.7),
], [silent(4, (2.4, "ju_573", 1616.0, "plane_flyby"), (3.4, "ju_573", 1618.8, "explosion_close"))])

ch("Nothing to Report", "people", ["WIELUŃ"], """
But in the Polish town of Wieluń, that same morning, there is nothing to fight.
The town has no anti-aircraft guns, no garrison and no military targets.
Captain Sigel arrives with twenty-nine Stukas.
One of the first places hit is the hospital, and 32 people in it are killed.
When patients try to escape from the burning building, the pilots shoot at them.
Seventy percent of the town is destroyed.
How many people die is unknown to this day: 127 are reported, and there may be several hundred.
Then Walter Sigel lands, and writes his report.
The man responsible for the attack is Wolfram von Richthofen.
Two years earlier, in Spain, his Condor Legion bombed Guernica, and he wrote two words in his war diary: "Guernica burning."
In September, Warsaw is bombed too, its hospitals, its markets, its schools.
When the city surrenders, around eighteen thousand of its civilians are dead.
""", [
 pic(1, POLT, zoom=1.1, label="POLAND · SEPTEMBER 1939"), 
 film(2, "ju_strike2", 1807.0, 3.2), 
 film(3, "ju_strike2", 1715.0, 1.4), film(3, "ju_strike2", 1823.8, 2.0),
 pic(4, WIE2, zoom=1.1, label="WIELUŃ · SEPTEMBER 1939"), 
 pic(5, WIE2, zoom=1.6, x=0.25, y=0.7),
 pic(6, WIE1, zoom=1.05, note="70 PERCENT"),
 pic(7, WIE1, zoom=1.55, x=0.6, y=0.55), film(7, "ju_strike2", 1994.8, 2.0),
 film(8, "ju_strike2", 1712.6, 1.5), film(8, "ju_573", 1657.7, 1.2),
 pic(9, RICH, reveal=[0.72, 0.26], name="WOLFRAM VON RICHTHOFEN", role="LUFTWAFFE COMMANDER"),
 pic(10, GUER, zoom=1.05, label="GUERNICA · 1937"), pic(10, RICH, zoom=1.5, x=0.5, y=0.2), pic(10, GUER, zoom=1.45, x=0.45, y=0.5),
 pic(11, WARC, zoom=1.1, label="THE ROYAL CASTLE, WARSAW"), film(11, "ju_strike2", 2057.0, 3.4), 
 pic(12, WARK, zoom=1.05, label="WARSAW · SEPTEMBER 1939"), pic(12, WARR, zoom=1.1),
], [quote(8, "no noteworthy observation of the enemy.", "WALTER SIGEL", "REPORT AFTER THE BOMBING OF WIELUŃ",
          (3.2, WIE2, 0)),
    silent(11, (2.8, "ju_strike2", 2075.0, "distant_war"), (1.9, "ju_471", 799.4, "distant_war"), (2.8, "ju_strike2", 2060.6, "distant_war"))])

ch("The Panic of Bulson", "action", ["THE MEUSE"], """
But on the Meuse, in May 1940, the Stukas meet a real army, behind concrete.
Its artillery is led by Colonel Poncelet, and if his guns stay, the Germans may not get across the river.
The infantry in front of him are mostly reservists over the age of thirty, with little training.
From eight in the morning until four in the afternoon, the bombers keep coming.
The newsreel lies: after the war, not one bunker is found to be destroyed by a direct hit, and there are just 56 French casualties.
But the telephone cables are cut, and what the men still hear is the sirens.
At about seven in the evening, a false report arrives: German tanks at Bulson.
There are none, and the first one will not cross the river for another twelve hours.
Poncelet tries to keep his guns in place, and then, reluctantly, he orders the retreat.
The 55th Division collapses, and a few days later the colonel kills himself.
Behind the front, the roads are full of families.
The army that could protect them is being pushed into the sea, and off Dunkirk the Stukas sink ship after ship.
""", [
 pic(1, DUTCH, zoom=1.1, label="WESTERN FRONT · MAY 1940"), film(1, "blitz", 231.8, 3.2, sfx="ov/prop_plane"),
 film(2, "ju_tobis", 29.2, 3.2), film(2, "ju_506", 815.2, 3.2),
 film(3, "ju_506", 811.8, 2.7), film(3, "ju_506", 821.4, 1.5),
 film(4, "ju_573", 1608.3, 1.2), film(4, "ju_506", 844.0, 1.1, sfx="plane_flyby"), film(4, "ju_506", 849.6, 2.8, sfx="explosion_close"),
 film(5, "blitz", 236.4, 3.4), film(5, "blitz", 246.0, 3.4), film(5, "ju_506", 864.8, 3.4, note="NOT ONE BUNKER"),
 film(6, "ju_506", 856.2, 2.8, sfx="air_raid_siren"), film(6, "ju_573", 1626.0, 2.0),
 film(7, "ju_506", 834.8, 3.0), film(7, "ju_tobis", 485.6, 3.0, note="A RUMOUR"),
 pic(8, FLOI, zoom=1.05, label="THE MEUSE NEAR SEDAN · MAY 1940"), 
 film(9, "blitz", 482.4, 3.4), film(9, "ju_tobis", 489.6, 3.0),
 film(10, "blitz", 445.0, 3.2), film(10, "blitz", 449.4, 3.2),
 film(11, "dynamo", 2041.0, 1.4), film(11, "dynamo", 2050.4, 1.2),
 film(12, "dynamo", 2833.0, 2.8), film(12, "ju_bob", 785.4, 2.7, sfx="plane_flyby"), film(12, "ju_bob", 813.7, 3.0, sfx="explosion_far"),
], [voice(4, "tobis", 0.0, 6.25, S22, (1.6, "ju_tobis", 27.0), (2.0, "ju_tobis", 33.7), (2.65, "ju_573", 1650.8)),
    voice(11, "capra", 0.0, 6.75, SDC, (2.0, "dynamo", 2100.1), (2.2, "dynamo", 2102.8), (2.55, "dynamo", 2055.0))])

ch("Jack Mantle's Gun", "people", ["PORTLAND"], """
But on 4 July 1940, in Portland Harbour, one British sailor does not run.
Jack Mantle is 23, and he is in charge of a gun on the anti-aircraft ship Foylebank.
Most of the crew are at breakfast when the Stukas arrive.
Early in the attack, a bomb shatters his left leg, and the ship loses its electric power.
He stays, he works the gun by hand, and he is wounded again in many places.
The attack takes eight minutes.
Of the 298 men on the ship, 176 are killed.
Mantle is given the Victoria Cross, the only one ever awarded for a fight in British waters.
For the Stukas it is one more easy target, close to the coast, with no fighters above it.
Six weeks later they come back to England, and this time somebody sees them coming.
""", [
 film(1, "ju_bob", 778.2, 3.4), film(1, "ju_bob", 772.7, 1.4),
 film(2, "ju_bob", 442.7, 1.5, note="AGE 23"), film(2, "ju_bob", 789.0, 1.3),
 film(3, "ju_bob", 782.7, 1.1, sfx="ov/prop_plane"), film(3, "ju_bob", 784.0, 1.1), 
 film(4, "ju_bob", 785.4, 2.7, sfx="plane_flyby"), film(4, "ju_bob", 799.35, 1.4, sfx="bomb_drop"), film(4, "ju_bob", 806.4, 2.4, sfx="explosion_far"),
 pic(5, NURK, zoom=1.2, x=0.5, y=0.45), film(5, "ju_561", 541.0, 1.8, sfx="ov/machine_gun"),
 film(6, "ju_bob", 813.7, 3.0, note="8 MINUTES"),
 film(7, "ju_bob", 446.7, 3.6), 
 film(8, "ju_bob", 448.0, 2.6), 
 pic(9, MALO, zoom=1.05, label="STUKA IN FRANCE · 1940"), film(9, "ju_bob", 766.9, 1.5),
 film(10, "ju_bob", 790.8, 3.4),
], [quote(5, "his great courage bore him up till the end of the fight, when he fell by the gun he had so valiantly served.",
          "THE LONDON GAZETTE", "JACK MANTLE'S VICTORIA CROSS", (2.4, "ju_bob", 806.4), (3.4, "ju_bob", 446.7), (2.6, "ju_bob", 814.0))])

ch("The Hardest Day", "action", ["18 AUGUST", "1940"], """
But on 18 August 1940, the radar station at Poling sees them.
Corporal Avis Hearn works the telephone line there, with nobody beside her.
The sirens sound, she is told to take cover, and she stays.
Every window is blown in, and she goes on passing the numbers to Fighter Command.
Out over the coast are 109 Stukas, the most that Britain has ever seen.
One group of twenty-eight has not begun its dive when eighteen Hurricanes find it.
In a dive the Stuka is frightening.
In level flight it is slow, with one gunner to defend it, and ten of the group are shot down.
Sixteen Stukas are destroyed that day, and fifty-nine in six weeks.
They are taken out of the battle, and the myth is shattered.
""", [
 pic(1, POLI, zoom=1.05, label="RADAR STATION POLING · SUSSEX"), film(1, "ju_bob", 760.35, 1.0),
 pic(2, AVIS, reveal=[0.6, 0.22], name="AVIS HEARN", role="WOMEN'S AUXILIARY AIR FORCE"),
 pic(3, POLI, zoom=1.5, x=0.25, y=0.35),
 pic(4, RAFA, zoom=1.1, label="AN RAF STATION UNDER ATTACK · 1940", sfx="explosion_close"), pic(4, RAFA, zoom=1.5, x=0.6, y=0.35),
 {"s": 5, "map": {"places": [{"label": "CAEN", "lat": 49.18, "lon": -0.37, "side": "red"},
                              {"label": "POLING", "lat": 50.83, "lon": -0.51, "side": "blue"},
                              {"label": "THORNEY ISLAND", "lat": 50.82, "lon": -0.92, "side": "blue", "text": "left"},
                              {"label": "LONDON", "lat": 51.51, "lon": -0.13, "side": "blue"}],
                   "routes": [[0, 1, "red", 0.12], [0, 2, "red", -0.12]], "pad": 0.4}, "note": "109 STUKAS"},
 film(6, "ju_bob", 826.4, 2.4), film(6, "ju_bob", 831.7, 1.6, sfx="plane_vintage"), pic(6, HUR5, zoom=1.1, label="HURRICANES OF 601 SQUADRON"),
 pic(7, NURK, zoom=1.05),
 film(8, "ju_bob", 860.7, 2.4, sfx="machine_gun"), pic(8, FALL, zoom=1.15, x=0.6, y=0.3, label="18 AUGUST 1940"), pic(8, HURR, zoom=1.1),
 pic(9, WRECK, zoom=1.1, label="PILOTS OF 92 SQUADRON WITH A STUKA"), pic(9, FALL, zoom=1.9, x=0.85, y=0.2, note="59 IN SIX WEEKS"),
 pic(10, WRECK, zoom=1.5, x=0.25, y=0.35),
], [quote(3, "The course of the enemy bombers is only too apparent to me because the bombs are almost dropping on my head.",
          "AVIS HEARN", "RADAR STATION POLING", (3.2, AVIS, 0), (2.8, "ju_573", 1654.0)),
    silent(6, (2.2, "ju_bob", 850.0, "plane_flyby"), (1.2, "ju_bob", 782.7, "ov/prop_plane"), (2.4, "ju_561", 539.7, "machine_gun"))])

ch("Four Hits", "action", ["10 JANUARY", "1941"], """
But on 10 January 1941, in the Mediterranean, the Stukas find a prize without fighters above it.
She is the aircraft carrier Illustrious, and Captain Denis Boyd can lose his ship and more than a thousand men.
The German crews have been told that four direct hits will sink her.
The attack begins, and the last four British fighters to take off cannot climb fast enough.
The Stukas hit the ship six times.
The deck burns, the steering is knocked out, and 126 men are killed.
But the deck is made of armour, and under it the engines are still turning.
At four minutes past nine in the evening she reaches Malta, still on fire.
In May, off Crete, the cruiser Gloucester has no such deck and no fighters.
The Stukas sink her, and almost seven hundred of her men are lost.
Where nobody can stop it, the slow airplane is still deadly.
""", [
 film(1, "ju_561", 536.7, 2.4, sfx="ov/prop_plane"), pic(1, ILL, zoom=1.05, label="HMS ILLUSTRIOUS"),
 pic(2, ILL, zoom=1.45, x=0.4, y=0.35), film(2, "ju_bob", 772.7, 1.4),
 pic(3, SCHIP, zoom=1.1, note="FOUR HITS"), film(3, "ju_506", 335.6, 3.0),
 film(4, "ju_561", 556.4, 2.8, sfx="plane_flyby"), pic(4, ILLA, zoom=1.35, x=0.4, y=0.5, label="ILLUSTRIOUS UNDER ATTACK · 1941"),
 pic(5, DROP, zoom=1.4, x=0.5, y=0.45, sfx="bomb_drop"), pic(5, ILLA, zoom=1.8, x=0.4, y=0.5, sfx="explosion_close", note="SIX HITS"),
 pic(6, ILLD, zoom=1.1, label="THE FLIGHT DECK · 10 JANUARY 1941"), 
 pic(7, ILLD, zoom=1.5, x=0.5, y=0.25), 
 pic(8, ILLM, zoom=1.05, label="ILLUSTRIOUS AT MALTA · JANUARY 1941"), 
 pic(9, GLO1, zoom=1.1, label="HMS GLOUCESTER"), pic(9, SUDA, zoom=1.1, label="SUDA BAY, CRETE · 1941"),
 pic(10, GLO2, zoom=1.05, label="THE END OF THE GLOUCESTER · 22 MAY 1941"),
 pic(11, DESS, zoom=1.2, x=0.45, y=0.25, label="THE WESTERN DESERT"), 
], [quote(7, "no other carrier took anything like this level of punishment and survived.", "J. D. BROWN", "NAVAL HISTORIAN",
          (5.0, ILLM, 0)),
    silent(4, (1.1, "ju_bob", 799.4, "bomb_drop"), (2.4, "ju_bob", 806.4, "explosion_close"))])

ch("The Gunner", "people", ["RUSSIA"], """
But in Russia, the Stuka gets a hero, and propaganda makes him bigger than he is: Hans-Ulrich Rudel.
On 23 September 1941, the battleship Marat sinks at Kronstadt, and 326 men are killed.
Rudel is usually given all the credit, but he dropped only one of the bombs.
His gunner is Erwin Hentschel, who sits with his back to him, and flies 1,400 missions with him.
At Stalingrad the Stukas fly 320 missions in a single day, and still the city does not fall.
Against tanks, Rudel wants cannons: one under each wing.
On 12 July 1943, at the Battle of Kursk, he claims twelve tanks in one day.
But a Stuka now lasts just a hundred hours in the air.
On 20 March 1944, Rudel lands behind Soviet lines, and he and Hentschel run for the River Dniester.
They swim, and Erwin Hentschel drowns.
By the end, Rudel claims 519 tanks, and no primary source confirms it.
""", [
 film(1, "ju_rudel", 0.4, 3.4, name="HANS-ULRICH RUDEL", role="STUKA PILOT"), pic(1, NOVG, zoom=1.05, label="RUSSIA · AUGUST 1941"),
 pic(2, MAR1, zoom=1.05, label="THE BATTLESHIP MARAT"), pic(2, MAR2, zoom=1.1, label="KRONSTADT · 23 SEPTEMBER 1941"),
 pic(3, MAR3, zoom=1.2, note="ONE OF THE BOMBS"), film(3, "ju_rudel", 5.4, 3.4),
 film(4, "ju_717", 498.6, 3.4), pic(4, FLYD, zoom=1.1), 
 pic(5, STA1, zoom=1.05, label="STALINGRAD · 1942"), pic(5, STA2, zoom=1.1), pic(5, STA3, zoom=1.15, x=0.5, y=0.3),
 pic(6, GUN1, zoom=1.05, note="TWO CANNONS"), 
 film(7, "tg_672", 1111.2, 3.2, label="KURSK · JULY 1943"), film(7, "tg_672", 1125.0, 3.0), 
 pic(8, GUN2, zoom=1.1, note="100 HOURS"), film(8, "ju_717", 525.0, 1.1),
 film(9, "ju_717", 543.0, 2.0), pic(9, SNOW, zoom=1.1), film(9, "ju_717", 526.8, 1.5),
 pic(10, VOLK, zoom=1.1), film(10, "ju_717", 529.0, 1.8),
 film(11, "ju_717", 496.4, 1.4), film(11, "tg_672", 1102.0, 3.0, note="519 CLAIMED"), 
], [silent(7, (1.7, "ju_717", 531.4, "ov/prop_plane"), (2.0, "ju_717", 529.0, "ov/prop_plane"), (2.0, "ju_717", 543.0, "tank_gun"), (2.0, "tg_672", 1108.0, "explosion_far"))])

ch("What Broke the Army", "people", ["18 OCTOBER", "1943"], """
But on 18 October 1943, the dive bomber wings lose their name: the Luftwaffe turns them into ground attack units.
Ernst Udet does not live to see it.
In November 1941 he shot himself, and the public was told that he died testing a new weapon.
"Iron One" is his name for Hermann Göring.
About six thousand Stukas are built, and by the last winter of the war, only 104 are ready to fly.
On 8 May 1945 Rudel surrenders to the Americans, and he never stops being a Nazi.
In Argentina he shelters Josef Mengele, the doctor of Auschwitz.
In 1953, he stands for election in West Germany for the extreme right, and he loses.
So what broke the army at Sedan?
Not the bombs: the noise, the silent telephones, and a rumour about tanks that were not there.
Over England, eighteen Hurricanes showed what was left when nobody ran: a slow airplane with a siren.
And in Wieluń, where the hospital stood, nobody has ever been able to count all the dead.
""", [
 film(1, "ju_717", 503.8, 3.4), pic(1, FLY6, zoom=1.1), 
 pic(2, UDGO, zoom=1.5, x=0.8, y=0.2), 
 film(3, "ju_573", 1657.7, 1.3), film(3, "ju_573", 1642.3, 1.0), film(3, "ju_actual", 344.7, 2.0),
 film(4, "ju_actual", 334.5, 1.4), film(4, "ju_actual", 343.1, 1.3),
 pic(5, ABA3, zoom=1.1, label="GERMANY · 1945"), pic(5, COMI, zoom=1.1, label="SICILY · 1943"), 
 film(6, "ju_rudel", 32.8, 3.4, label="IN AMERICAN HANDS · MAY 1945"), film(6, "ju_rudel", 20.7, 3.4),
 pic(7, RUDE, zoom=1.05, name="HANS-ULRICH RUDEL", role="SHELTERED JOSEF MENGELE"), 
 pic(8, ABA3, zoom=1.4, x=0.7, y=0.8),
 film(9, "ju_506", 838.8, 3.0),
 film(10, "ju_506", 855.0, 3.2), film(10, "ju_573", 1628.8, 2.6), pic(10, ABAN, zoom=1.1),
 pic(11, P601, zoom=1.05, y=0.0, label="PILOTS OF 601 SQUADRON · 1940"), film(11, "ju_bob", 861.0, 2.4), pic(11, TOBR, zoom=1.1),
 film(12, "ju_strike2", 2061.0, 2.6), pic(12, WARK, zoom=1.35, x=0.5, y=0.6),
], [quote(3, "Iron One, you are responsible for my death", "ERNST UDET", "HIS LAST NOTE, 17 NOVEMBER 1941", (3.0, UDET, 0))])

PROMOS = [
 {"id": "stuka_siren", "chapter": 5, "sentences": [
    "A whole French division runs away from an airplane.",
    "Its direct hits have not destroyed a single bunker.",
    "What breaks these men sits on the legs of the Stuka: a siren, driven by the wind."],
  "shots": [film(1, "ju_573", 1616.0, 2.2, sfx="plane_flyby"), film(1, "ju_506", 847.4, 2.6, sfx="explosion_close"),
            film(2, "blitz", 236.4, 3.0), film(2, "ju_506", 811.8, 2.4),
            film(3, "ju_actual", 347.2, 2.3), film(3, "ju_tobis", 27.0, 1.6), pic(3, ENGINE, zoom=1.2, x=0.45, y=0.5)],
  "top": "THEY RAN FROM|THE STUKA", "key": ["STUKA"], "cta": {"kind": "redacted", "line": "THEY RAN FROM A", "hidden": "SIREN"},
  "end": "WHAT BROKE THEM?", "name": "Why did a French division run from the Stuka?"},
 {"id": "stuka_hurricanes", "chapter": 7, "sentences": [
    "Twenty-eight Stukas reach the coast of England, ready to dive.",
    "Eighteen Hurricanes find them first.",
    "When it is over, the Germans count the losses of this one group: ten Stukas shot down."],
  "shots": [film(1, "ju_bob", 782.7, 1.1, sfx="ov/prop_plane"), pic(1, C1941, zoom=1.1), film(1, "ju_573", 1608.3, 1.2),
            pic(2, HUR5, zoom=1.1), film(2, "ju_bob", 850.0, 2.2, sfx="plane_flyby"),
            film(3, "ju_bob", 860.7, 2.6, sfx="machine_gun"), film(3, "ju_561", 541.0, 1.6), pic(3, FALL, zoom=1.15, x=0.6, y=0.3)],
  "top": "28 STUKAS|18 HURRICANES", "key": ["STUKAS"], "cta": {"kind": "number", "big": "28", "line": "FLY IN. HOW MANY LEFT?"},
  "end": "HOW MANY LEFT?", "name": "28 Stukas meet 18 Hurricanes, 18 August 1940"},
]

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True, "topic": "Junkers Ju 87",
 "sources": ["Junkers Ju 87", "Ernst Udet", "Battle of Sedan (1940)", "Bombing of Wieluń", "Walter Sigel",
             "Wolfram von Richthofen", "Bombing of Guernica", "Siege of Warsaw (1939)", "HMS Foylebank", "Jack Mantle",
             "The Hardest Day", "Avis Hearn", "HMS Illustrious (87)", "Operation Excess", "Hans-Ulrich Rudel"],
 "title": "The ENTIRE History of the Stuka in {N} Minutes",
 "question": "At Sedan, was it the bombs, the siren or the rumour that broke the French line?",
 "summary": ("The Junkers Ju 87 Stuka from Ernst Udet's first dive to the last wrecks of 1945: Neuhammer, Dirschau, Wieluń, "
             "Sedan, HMS Foylebank, the Hardest Day, HMS Illustrious, Hans-Ulrich Rudel, and what really broke the army on the Meuse."),
 "tags": ["Stuka", "Junkers Ju 87", "Ju 87", "dive bomber", "Luftwaffe", "Ernst Udet", "Hans-Ulrich Rudel", "Battle of Sedan",
          "Wieluń", "Battle of Britain", "The Hardest Day", "HMS Illustrious", "Jericho trumpet", "WW2 aircraft", "WW2 documentary",
          "World War 2", "military history"],
 "pronounce": {"Stuka": "Shtooka", "Stukas": "Shtookas", "Udet": "Oo-det", "Wieluń": "Vyeh-loon", "Jüterbog": "Yooterbog",
               "Dirschau": "Deershow", "Sigel": "Zeegel", "Neuhammer": "Noy-hammer", "Junkers": "Yoonkers", "Meuse": "Murz",
               "Bulson": "Bool-son", "Poncelet": "Ponss-lay", "Mieczysław Medwecki": "Myeh-chis-waff Med-vets-kee",
               "Richthofen": "Rikht-hofen", "Marat": "Marah", "Dniester": "Neester", "Hentschel": "Hentshel", "Rudel": "Roodel",
               "Mengele": "Mengeleh", "Dilley": "Dillay", "Neubert": "Noybert", "Göring": "Gur-ing", "Foylebank": "Foil-bank",
               "Sedan": "Seh-dahn", "Guernica": "Gair-neeka", "Pohlmann": "Pole-mann"},
 "films": FILMS,
 "period_audio": {
  "ufa": {"file": "UfA Tonwoche 506 Stukas May 1940.mp3", "url": FILMS["ju_506"]["url"],
          "speaker": "Narrator of the UfA newsreel", "date": "15 May 1940",
          "credit": "UfA-Tonwoche 506, 15 May 1940 " + SEIZED,
          "text": "Immer wieder stoßen unsere Stukas vom Himmel herab und tragen Tod und Verderben in die Reihen der Gegner. "
                  "(Again and again our Stukas dive from the sky, and carry death and ruin into the ranks of the enemy.)",
          "excerpt": "Again and again our Stukas dive from the sky, and carry death and ruin into the ranks of the enemy."},
  "tobis": {"file": "Tobis Wochenschau 22 Stukas May 1940.mp3", "url": FILMS["ju_tobis"]["url"],
            "speaker": "Narrator of the Tobis newsreel", "date": "22 May 1940",
            "credit": "Tobis Wochenschau 22, 22 May 1940 " + SEIZED,
            "text": "Hier zeigten auch unsere Stukas, dass sie selbst kleinste Punktziele haargenau zu treffen wissen. "
                    "(Here too our Stukas showed that they can hit even the smallest targets exactly.)",
            "excerpt": "Here too our Stukas showed that they can hit even the smallest targets exactly."},
  "capra": {"file": "Divide and Conquer Little Towns 1943.mp3", "url": FILMS["dynamo"]["url"],
            "speaker": "Narrator of 'Divide and Conquer', US War Department", "date": "1943",
            "credit": FILMS["dynamo"]["credit"],
            "text": "The Nazis methodically bombed little towns and villages, otherwise devoid of any military value.",
            "excerpt": "The Nazis methodically bombed little towns and villages, otherwise devoid of any military value."}},
 "pre": [{"dur": 2.8, "film": "ju_506", "from": 847.3, "to": 850.1, "stamp": ["13 MAY", "1940"], "sfx": "explosion_far"}],
 "tone": [UDET, RICH, AVIS],
 "whole": [],
 "trims": {UDET: [0, 0, 0, 0.05], UDGO: [0, 0, 0, 0.03], UDMI: [0, 0, 0, 0.03], BRIEF: [0, 0, 0, 0.06], AVIS: [0.03, 0.02, 0.03, 0.08],
           ENGINE: [0, 0, 0.05, 0.03], GLO1: [0, 0, 0, 0.08], CURT: [0.02, 0.02, 0.02, 0.06]},
 "thumb": {"file": NOVG},
 "cover": {"file": NOVG, "x": 0.4, "y": 0.6, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "STUKA", "IN {N} MINUTES"], "key": ["STUKA"], "sizes": [96, 150, 96], "mono": True,
           "variants": [{"file": POL5, "x": 0.5, "y": 0.1, "zoom": 1.0}, {"file": ABA3, "x": 0.5, "y": 0.55, "zoom": 1.0}]},
 "promos": PROMOS, "chapters": CH}

if __name__ == "__main__":
    out = ROOT / "stories/long/stuka.json"
    out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(out.name, len(CH), "chapters,", sum(len(s.split()) for c in CH for s in c["sentences"]), "words")
