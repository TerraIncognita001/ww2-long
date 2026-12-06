"""The Doolittle Raid, Dec 6 (docs/plan/schedule.md: Mon 7.12 21:00 London, F1 The Entire History, the 85th
anniversary of Pearl Harbor): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech after
sentence 1 = President Roosevelt's fireside chat of 28 April 1942 ('It is even reported from Japan that somebody has
dropped bombs on Tokyo', NARA 2198547); second voices: a raider in 1943 ('I Was There', Army-Navy Screen Magazine 6,
Signal Corps) and General Hap Arnold on the executions (same film; its picture carries a third-party watermark, so the
SOUND only). One open question (why does Doolittle expect a court-martial? answered in 'The Medal').
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/doolittle/research.md.
Films (seconds from 1-second sheets work/doolittle/s*.jpg): NARA NPC-893 / 894 / 895 (the launch, silent), NPC-12472
(colour, Halsey), United News ARC-38955 (April 1943) and ARC-39000 (Feb 1944, the Medal of Honor).
Run: python tools/stories/doolittle_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

L1 = "B-25B taking off USS Hornet 18Apr1942.jpeg"
L2 = "USS Hornet (CV-8) launching B-25 bomber during the Doolittle Raid on 18 April 1942 (80-G-41197).jpg"
HEADON = "Army B-25 (Doolittle Raid).jpg"
DECK = "NH 53296 Doolittle Raid on Japan, 18 April 1942.tif"
DECK2 = "April 18 1942 USS Hornet CV8 Doolittle.jpg"
CREWS = ("Lieutenant Colonel James H. Doolittle and Captain Marc A. Mitscher with USAAF aircrews aboard USS Hornet "
         "(CV-8), in April 1942 (NH 64472).jpg")
MEDAL = "Doolittle LtCol g41191.jpg"
MEDAL2 = "111-SC-92993 (33570733894).jpg"
MOH = "James H. Doolittle receiving Medal of Honor, 1942 (34371208606).jpg"
DFC = ("Members of the Doolittle Raid after receiving the Distinguished Flying Cross at ceremonies in Washington D.C "
       "(1942).jpg")
CHINA = "208-N-9092-P (33602873133).jpg"
HOOVER = "Doolittle Raid crew of Lt Hoover in China 1942.jpg"
CHIANG = "Madame Chiang Kai-shek awarding the Military Order of China to BG James H. Doolittle, 1942 (24125985560).jpg"
HITE = "Doolittle Raider RL Hite blindfolded by Japanese 1942.jpg"
CREW16 = "Crew 16 of the Doolittle Raid in Nanchang following capture by Japanese (1942).jpg"
ZJ = "Soldiers Zhejiang Campaign 1942.jpg"
MAP = "Map showing Doolittle Raid targets and landing fields.jpg"
HE = "USS Hornet (CV-8) and USS Enterprise (CV-6) underway at sea in April 1942 (80-G-324201).jpg"
OILER = "USS Northampton (CA-26) refueling from USS Cimarron (AO-22) in April 1942.jpg"
NASH = "USS Nashville (CL-43) firing at a Japanese picket boat on 18 April 1942 (NH 97500).jpg"
YORK = "B-25 40-2242 Doolittle Raider.jpg"
ENROUTE = "Hornet CV8 en route to Japan.jpg"
FDR = "FDR 1944 Color Portrait.jpg"
FDR_WAR = "FDR addressing Congress on the Declaration of War, December 8, 1941.jpg"
YAMA = "Admiral_Isoroku_Yamamoto.jpg"
BADU = "《浙江五萬分一地形圖》 八都鎮(日製編稿圖).jpg"

FDR_SRC = "PRESIDENT ROOSEVELT · FIRESIDE CHAT, 28 APRIL 1942"
RAID_SRC = "A DOOLITTLE RAIDER · 'I WAS THERE', ARMY-NAVY SCREEN MAGAZINE, 1943"
ARN_SRC = "GENERAL H. H. ARNOLD · ARMY-NAVY SCREEN MAGAZINE, 1943"

M_ROUTE = {"places": [{"label": "HORNET", "lat": 35.0, "lon": 154.0, "side": "blue"},
                      {"label": "TOKYO", "lat": 35.68, "lon": 139.69, "side": "red"},
                      {"label": "ZHUZHOU", "lat": 27.83, "lon": 113.15, "side": "blue"},
                      {"label": "VLADIVOSTOK", "lat": 43.12, "lon": 131.89, "side": "red"}],
           "routes": [[0, 1, "blue", 0.1], [1, 2, "blue", 0.2]], "pad": 4}

M_ZJ = {"places": [{"label": "HANGZHOU", "lat": 30.27, "lon": 120.15, "side": "red"},
                   {"label": "JINHUA", "lat": 29.08, "lon": 119.65, "side": "red"},
                   {"label": "QUZHOU", "lat": 28.97, "lon": 118.87, "side": "blue"},
                   {"label": "NANCHANG", "lat": 28.68, "lon": 115.86, "side": "red"},
                   {"label": "NANCHENG", "lat": 27.55, "lon": 116.64, "side": "blue"}],
        "routes": [[0, 1, "red", 0.1], [1, 2, "red", 0.0], [3, 4, "red", 0.15]], "pad": 2}
M_ZJ2 = {"places": [{"label": "QUZHOU", "lat": 28.97, "lon": 118.87, "side": "blue"},
                    {"label": "YIHUANG", "lat": 27.55, "lon": 116.22, "side": "blue"}], "routes": [], "pad": 1.5}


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
  "At 8:20 in the morning, in a gale far out in the Pacific, an American Army bomber takes off from an aircraft carrier.",
  "None of the B-25 pilots has ever taken off from a carrier before, and none of them can land back on it.",
  "Their leader is Lieutenant Colonel Jimmy Doolittle, and his target is Tokyo.",
  "A few days later, Doolittle expects to be court-martialled. Why?",
  "And it all begins two weeks after Pearl Harbor, at the White House."],
  "shots": [
   film(1, "dr_894", 292, 3.5, stamp=["PACIFIC OCEAN"]),
   film(1, "dr_894", 296, 3),
   film(2, "dr_893", 112, 4),
   film(2, "dr_894", 306, 3),
   film(3, "dr_894", 46, 4, name="JIMMY DOOLITTLE", role="LIEUTENANT COLONEL, U.S. ARMY AIR FORCES"),
   film(3, "dr_895", 157, 3, note="TOKYO"),
   pic(4, MEDAL, zoom=1.15, x=0.6, y=0.35),
   film(4, "dr_894", 362, 3),
   pic(5, FDR_WAR, zoom=1.1)],
  "beats": [voice(1, "fdr", 6.95, 16.05, FDR_SRC, (4.5, "dr_895", 132), (4.6, "dr_un43", 307))]},

 {"title": "Strike Back", "mode": "people", "stamp": ["WHITE HOUSE"], "sentences": [
  "But at the White House, on 21 December 1941, America has nothing to hit Japan with.",
  "President Roosevelt tells his Joint Chiefs that Japan should be bombed as soon as possible, to boost morale after Pearl Harbor.",
  "On 10 January 1942, a Navy captain, Francis Low, has an idea.",
  "He thinks twin-engined Army bombers could be launched from an aircraft carrier.",
  "They will need a range of 2,400 nautical miles, with two thousand pounds of bombs.",
  "The B-25 Mitchell best meets the mission's needs.",
  "On 3 February, two of them are flown off the deck of the carrier Hornet, near Norfolk, without difficulty.",
  "To lead the raid, the Army picks Jimmy Doolittle, a famous racing pilot.",
  "Before the war, he has won the three big air racing trophies of his time.",
  "He wants the raid to make the Japanese doubt their leaders, and to lift America.",
  "The bombers are stripped and changed.",
  "The lower gun turret is removed, and new fuel cells raise the fuel from 646 to 1,141 gallons.",
  "Broomsticks go into the tail cone, as mock gun barrels.",
  "The secret Norden bombsight is replaced by a makeshift sight, the Mark Twain, which costs just 20 cents.",
  "From 1 March, at Eglin Field in Florida, the crews train for three weeks.",
  "They practise short take-offs, low-level and night flying, and navigation over water."],
  "shots": [
   pic(1, FDR, zoom=1.15, x=0.5, y=0.3),
   pic(2, FDR_WAR, zoom=1.4, x=0.5, y=0.35, name="FRANKLIN D. ROOSEVELT", role="PRESIDENT OF THE UNITED STATES"),
   film(3, "dr_un43", 296, 3),
   film(4, "dr_895", 3, 4),
   film(5, "dr_893", 98.5, 3.5),
   film(6, "dr_un43", 303, 3.5),
   film(7, "dr_894", 52, 4),
   pic(8, CREWS, zoom=1.5, x=0.48, y=0.35, trim=[0.03, 0.03, 0.03, 0.03]),
   film(9, "dr_un43", 389, 3),
   film(10, "dr_893", 100, 4),
   film(11, "dr_un43", 392, 3.5, note="20 CENTS"),
   pic(12, "Doolittle B-25 testing at Wagner Field FL - March 1942.jpg", zoom=1.1, stamp=["EGLIN FIELD"]),
   film(13, "dr_895", 157, 4)],
  "beats": [quote(8, "An attack on the Japanese homeland would cause confusion in the minds of the Japanese people and sow doubt about the reliability of their leaders.",
                  "JIMMY DOOLITTLE", "HIS AUTOBIOGRAPHY", (5, "dr_894", 58), (5, CREWS, 0))]},

 {"title": "Shangri-La", "mode": "action", "stamp": ["ALAMEDA"], "sentences": [
  "But the bombers cannot fly themselves to Japan: on 1 April 1942, at Alameda in California, they are loaded onto the Hornet.",
  "Sixteen B-25s, with five-man crews, are tied down on her flight deck in the order of launch.",
  "Her own fighters are stowed below decks, to make room.",
  "On 2 April, the Hornet sails from San Francisco Bay, with the sixteen bombers in clear view.",
  "At noon the next day, a Navy blimp lowers the last missing parts onto her deck.",
  "In the mid-Pacific, north of Hawaii, she meets the carrier Enterprise.",
  "The Enterprise's fighters and scout planes will protect the force, because the Hornet cannot fly hers.",
  "The force commander is Admiral William Halsey.",
  "On deck, Doolittle wires Japanese medals to the bombs.",
  "They are friendship medals, given to Americans by Japan before the war.",
  "The plan is to launch within range of Japan, bomb, and fly on to airfields in China."],
  "shots": [
   film(1, "dr_un43", 307, 4, note="16 BOMBERS"),
   pic(1, DECK, zoom=1.1, x=0.5, y=0.45),
   film(2, "dr_un43", 313, 4),
   film(2, "dr_893", 160, 4),
   film(3, "dr_un43", 386, 3),
   pic(4, HE, zoom=1.15),
   film(5, "dr_col", 457, 4),
   pic(5, OILER, zoom=1.1),
   film(6, "dr_col", 377, 4, name="WILLIAM F. HALSEY", role="VICE ADMIRAL, U.S. NAVY"),
   film(7, "dr_894", 358, 4),
   film(7, "dr_894", 364, 3),
   pic(8, MEDAL2, zoom=1.2, x=0.5, y=0.6),
   film(9, "dr_894", 60, 4),
   {"s": 9, "map": M_ROUTE}],
  "beats": [fbeat(6, (3, "dr_895", 134, "ov/ocean_waves"), (2.5, "dr_895", 9, None), (2.5, "dr_col", 453, None))]},

 {"title": "Ten Hours Early", "mode": "action", "stamp": ["7:38 A.M."], "sentences": [
  "But at 7:38 a.m. on 18 April, a Japanese picket boat sights the task force.",
  "The cruiser Nashville sinks it with gunfire, and picks up five of its eleven crew.",
  "The task force is still about 650 nautical miles from Japan.",
  "Doolittle and the Hornet's captain, Marc Mitscher, decide to launch at once.",
  "It is ten hours early, and 170 nautical miles farther from Japan than planned.",
  "The sea is rough, and the bombers are heavy with fuel and bombs.",
  "A gale of more than forty knots churns the sea, with waves of thirty feet.",
  "Doolittle's plane has just 467 feet of deck to take off.",
  "He goes first, and his bomber almost hits the water before it pulls up.",
  "One by one, the others follow him into the air.",
  "In under an hour, all sixteen bombers launch safely.",
  "Now they will reach Japan in daylight, and China after dark."],
  "shots": [
   film(1, "dr_un43", 365, 4),
   pic(1, NASH, zoom=1.1),
   film(2, "dr_un43", 370, 3.5),
   film(2, "dr_un43", 374, 4),
   film(3, "dr_895", 136, 4, note="650 MILES"),
   film(4, "dr_894", 370, 2.5, name="MARC MITSCHER", role="CAPTAIN, USS HORNET"),
   film(4, "dr_894", 64, 3),
   film(5, "dr_895", 140, 4, note="10 HOURS EARLY"),
   film(6, "dr_893", 108, 4),
   pic(7, L1, zoom=1.0),
   film(8, "dr_un43", 396, 4, sfx="plane_flyby"),
   film(8, "dr_un43", 420, 4),
   film(9, "dr_894", 314, 4),
   pic(9, HEADON, zoom=1.15, x=0.5, y=0.35),
   film(10, "dr_894", 326, 4),
   pic(10, L2, zoom=1.0),
   film(11, "dr_893", 122, 4)],
  "beats": [
   voice(7, "raider", 10.7, 18.85, RAID_SRC, (4, "dr_894", 290), (4.2, "dr_894", 333)),
   fbeat(10, (3, "dr_894", 342, "plane_flyby"), (2.5, "dr_895", 160, None), (2.5, "dr_col", 462, None))]},

 {"title": "Over Japan", "mode": "action", "stamp": ["TOKYO"], "sentences": [
  "But Tokyo is not ready: the bombers begin arriving over Japan about noon, six hours after launch.",
  "They climb to 1,500 feet, and bomb ten military and industrial targets in Tokyo.",
  "Others hit Yokohama, Yokosuka, Nagoya, Kobe and Osaka.",
  "At Yokosuka, a bomb strikes the nearly completed light carrier Ryuho, and delays her launch until November.",
  "Six schools and an army hospital are also hit.",
  "Some bombers meet anti-aircraft fire and a few fighters, but no bomber is shot down.",
  "The raiders claim three Japanese fighters shot down.",
  "The Japanese press claims that nine have been shot down, but there are no pictures of crashed planes.",
  "After the war, the count is 87 dead and 151 seriously injured, and children are among those killed.",
  "For the Japanese Navy, it is a shock.",
  "One officer mocks the Army for claiming nine bombers shot down, rather than not even one."],

  "shots": [
   film(1, "dr_895", 160, 3.5),
   pic(1, MAP, card=True),
   film(2, "dr_un43", 424, 3.5, note="1,500 FEET"),
   film(3, "dr_894", 336, 4),
   film(4, "dr_un43", 405, 4),
   film(5, "dr_895", 162, 3),
   film(6, "dr_894", 300, 4),
   film(7, "dr_893", 124, 3.5),
   film(8, "dr_un43", 410, 4, note="87 DEAD"),
   pic(9, YAMA, zoom=1.2, x=0.5, y=0.3)],
  "beats": [quote(9, "passed like a shiver over Japan",
                  "KAMETO KUROSHIMA", "CAPTAIN, YAMAMOTO'S STAFF", (4, "dr_895", 4), (3.5, "dr_894", 66))]},

 {"title": "Out of Fuel", "mode": "action", "stamp": ["CHINA"], "sentences": [
  "But the hardest part is still ahead: night is falling over China, the fuel is running low, and the weather is getting worse.",
  "Halsey never sends the planned signal to the Chinese airfields.",
  "On the ground, the beacons and the runway lights stay off.",
  "None of the bombers would reach China without a tail wind that pushes them on for seven hours.",
  "All fifteen reach the Chinese coast after thirteen hours in the air.",
  "Then the crews bail out in the dark, or crash-land along the coast.",
  "One crew ditches in the sea, and two of its men drown.",
  "Doolittle comes down in a rice paddy, near Quzhou.",
  "He and his crew are helped by Chinese soldiers and civilians, and by John Birch, an American missionary.",
  "One bomber, Captain Edward York's, flies to the Soviet Union instead.",
  "It lands near Vladivostok, and the crew is interned.",
  "It is the longest combat mission ever flown by the B-25, about 2,250 nautical miles.",
  "Chinese soldiers and civilians hide the Americans and lead them to safety.",
  "Of the eighty men, three are killed, and eight are captured by the Japanese."],
  "shots": [
   film(1, "dr_col", 466, 4),
   film(1, "dr_895", 166, 2),
   pic(2, "VAdm Halsey on USS Enterprise (CV-6) in April 1942.jpg", zoom=1.1, x=0.5, y=0.45),
   film(3, "dr_col", 444, 3),
   {"s": 4, "map": M_ROUTE},
   film(5, "dr_col", 470, 4, note="13 HOURS"),
   film(6, "dr_un43", 505, 4, sfx="explosion_far"),
   pic(7, "Wreckage of Major General James Doolittle’s plane.jpg", zoom=1.1),
   pic(8, YORK, zoom=1.15),
   film(9, "dr_col", 449, 3),
   film(10, "dr_un43", 418, 4, note="2,250 MILES"),
   film(11, "dr_un43", 524, 4),
   pic(11, HOOVER, zoom=1.1),
   pic(12, CHINA, zoom=1.15, x=0.5, y=0.4)],
  "beats": [fbeat(6, (3, "dr_un43", 516, "low_rumble"), (2.5, "dr_un43", 520, None), (2.5, "dr_un43", 526, None))]},

 {"title": "The Captured", "mode": "people", "stamp": ["CAPTURED"], "sentences": [
  "But two crews are captured by Japanese forces in eastern China.",
  "Eight Americans are now prisoners.",
  "One of them is Robert Hite.",
  "Japan writes a new law for them, the Enemy Airmen's Act, so that Allied airmen can be tried and punished.",
  "All eight are tried and sentenced to death.",
  "They are kept on a starvation diet, and their health quickly gets worse.",
  "On the urging of Prime Minister Tojo, the Emperor commutes five sentences to life imprisonment.",
  "The other three, Dean Hallmark, William Farrow and Harold Spatz, are executed by a firing squad.",
  "Robert Meder dies in captivity, in Nanjing, on 1 December 1943.",
  "After the war, Farrow, Hallmark and Meder are buried with full military honors at Arlington.",
  "Four Japanese officers are found guilty of war crimes against the captured raiders.",
  "The four survivors spend 40 months as prisoners, 34 of them in solitary confinement.",
  "One of them, Jacob DeShazer, returns to Japan after the war, as a missionary."],
  "shots": [
   pic(1, CREW16, zoom=1.1),
   film(1, "dr_un43", 374, 3),
   pic(2, CREW16, zoom=1.5, x=0.5, y=0.35, note="8 CAPTURED"),
   pic(3, HITE, zoom=1.15, x=0.45, y=0.35, name="ROBERT HITE", role="CO-PILOT, BOMBER 16"),
   film(4, "dr_un43", 377, 3.5),
   pic(5, HITE, zoom=1.6, x=0.45, y=0.3),
   film(6, "dr_un43", 380, 2.5),
   film(7, "dr_894", 67, 3),
   film(8, "dr_un43", 406, 4),
   film(9, "dr_894", 67, 3),
   film(10, "dr_895", 6, 3)],
  "beats": [voice(7, "raider", 88.6, 97.35, ARN_SRC, (4.5, "dr_894", 48), (4.2, "dr_894", 368))]},

 {"title": "Revenge", "mode": "people", "stamp": ["ZHEJIANG"], "sentences": [
  "But China pays for the raid: Japan launches the Zhejiang-Jiangxi campaign.",
  "It is meant to stop the eastern coastal provinces being used again for an attack on Japan.",
  "And to take revenge on the Chinese who helped the raiders.",
  "Towns and villages suspected of hiding Americans are burned to the ground.",
  "In Yihuang County, Japanese troops kill all the orphans and the elderly sheltered at a missionary station.",
  "One Chinese newspaper reports that the city of Nancheng becomes charred earth.",
  "The Japanese kill an estimated ten thousand Chinese civilians during their search for Doolittle's men.",
  "Chinese records from Quzhou count more than twenty thousand civilians murdered.",
  "A missionary, Father Wendelin Dunker, sees it.",
  "Japan's germ warfare unit, Unit 731, leaves paratyphoid and anthrax in food and wells.",
  "But the germs turn on Japan's own army: about 1,700 Japanese soldiers die.",
  "Every Doolittle Raider is decorated by the Chinese government."],
  "shots": [
   pic(1, ZJ, zoom=1.1),
   {"s": 2, "map": M_ZJ},
   pic(3, HOOVER, zoom=1.5, x=0.5, y=0.5),
   pic(4, ZJ, zoom=1.5, x=0.4, y=0.6),
   pic(5, BADU, card=True, label="ZHEJIANG · 1942"),
   film(6, "dr_un43", 524, 3),
   film(7, "dr_un43", 527, 3, note="10,000 CIVILIANS"),
   {"s": 8, "map": M_ZJ2},
   {"s": 9, "map": {"places": [{"label": "QUZHOU", "lat": 28.97, "lon": 118.87, "side": "blue"}], "routes": [], "pad": 3}},
   pic(10, BADU, zoom=1.6, x=0.45, y=0.5),
   film(11, "dr_un43", 365, 3),
   film(12, "dr_un43", 530, 4),
   pic(12, CHIANG, zoom=1.1)],
  "beats": [quote(7, "Like a swarm of locusts, they left behind nothing but destruction and chaos",
                  "WENDELIN DUNKER", "MISSIONARY, ZHEJIANG", (4.5, "dr_un43", 366), (4, "dr_un43", 526))]},

 {"title": "The Medal", "mode": "people", "stamp": ["WASHINGTON"], "sentences": [
  "But in Washington, Doolittle is not court-martialled.",
  "Right after the raid, he told his crew it was a failure: every plane lost, and little damage done.",
  "He expected a court-martial on his return.",
  "Instead, he is promoted two ranks, to brigadier general.",
  "The promotion comes on 28 April, while he is still in China.",
  "And President Roosevelt presents him with the Medal of Honor.",
  "Asked by a reporter where the bombers came from, Roosevelt says: Shangri-La.",
  "In 1944, the Navy names a new carrier Shangri-La, with Doolittle's wife Josephine as her sponsor.",
  "All 80 raiders are awarded the Distinguished Flying Cross.",
  "In America, morale soars.",
  "In Japan, the raid strengthens Admiral Yamamoto's resolve to destroy the American carriers.",
  "Japan also sends two carriers north to the Aleutian Islands, carriers that could have fought at Midway.",
  "That leads him to Midway, in June 1942, and to a decisive Japanese defeat.",
  "For years, the surviving raiders meet, and drink a toast to those who died.",
  "The last of them, Richard Cole, dies in 2019, at the age of 103.",
  "Sixteen bombers do little damage to Tokyo, and change the war in the Pacific."],
  "shots": [
   film(1, "dr_un43", 530, 3.5),
   film(2, "dr_un43", 534, 4),
   film(3, "dr_un43", 538, 3.5),
   pic(4, CHIANG, zoom=1.5, x=0.45, y=0.35),
   film(5, "dr_un44", 480, 5),
   pic(5, MOH, zoom=1.4, x=0.55, y=0.4),
   film(6, "dr_un44", 486, 3, note="SHANGRI-LA"),
   pic(7, DFC, zoom=1.1),
   pic(8, "Admiral Isoroku Yamamoto.jpg", zoom=1.15, x=0.5, y=0.3, name="ISOROKU YAMAMOTO", role="ADMIRAL, IMPERIAL JAPANESE NAVY"),
   film(9, "dr_col", 458, 3),
   pic(10, DFC, zoom=1.5, x=0.5, y=0.35),
   film(11, "dr_894", 340, 4, note="103"),
   pic(12, L1, zoom=1.3, x=0.35, y=0.55),
   film(12, "dr_894", 344, 3)],
  "beats": [
   quote(5, "With the apparent certainty of being forced to land in enemy territory or to perish at sea, Lt. Col. Doolittle personally led a squadron of Army bombers, manned by volunteer crews, in a highly destructive raid on the Japanese mainland.",
         "MEDAL OF HONOR CITATION", "JIMMY DOOLITTLE, 1942", (5, MOH, 0), (5, "dr_un44", 481), (4, "dr_894", 296)),
   quote(10, "To those not with us.", "THE DOOLITTLE RAIDERS", "THEIR TOAST", (4, "dr_894", 66), (3.5, "dr_col", 463))]},
]


def insert(k, at, shots, n=1):
    """Sentences added after the first draft (check: words, Dec 6): shift chapter k's shots and beats from sentence
    `at` on by n and add the new sentences' shots."""
    c = C[k]
    for sh in c["shots"]:
        sh["s"] += n if sh["s"] >= at else 0
    for b in c.get("beats") or []:
        b["after"] += n if b["after"] >= at else 0
    c["shots"] = sorted(c["shots"] + shots, key=lambda x: x["s"])


insert(3, 7, [film(7, "dr_895", 144, 3)])
insert(4, 7, [film(7, "dr_894", 320, 2.5)])
insert(5, 7, [film(7, "dr_895", 12, 3)])
insert(6, 6, [film(6, "dr_894", 44.5, 2.5)])
insert(8, 5, [film(5, "dr_un43", 536, 3)])
insert(1, 5, [pic(5, MAP, card=True, note="2,400 MILES")])
insert(1, 9, [film(9, "dr_894", 50, 3)])
insert(1, 12, [film(12, "dr_un43", 382, 3)])
insert(2, 4, [pic(4, ENROUTE, zoom=1.0), film(5, "dr_893", 164, 3)], n=2)
C[4]["shots"].append(film(11, "dr_un43", 408, 3))
insert(5, 9, [pic(9, CHINA, zoom=1.5, x=0.5, y=0.35)])
insert(6, 10, [film(10, "dr_un43", 412, 3), film(11, "dr_894", 56, 3)], n=2)
insert(8, 8, [film(8, "dr_un44", 470, 4), film(9, "dr_894", 64, 3)], n=2)
insert(8, 12, [film(12, "dr_col", 457, 3)])

FILMS = {
 "dr_894": {"url": IA + "NPC-894/NPC-894.mov", "mono": True,
            "credit": "B-25s Launched, USS Hornet (1942): US Navy / NARA NPC-894 (public domain, via Internet Archive)"},
 "dr_895": {"url": IA + "NPC-895/NPC-895.mov", "mono": True,
            "credit": "B-25s Launched, Tokyo Raid (1942): US Navy / NARA NPC-895 (public domain, via Internet Archive)"},
 "dr_893": {"url": IA + "NPC-893/NPC-893.mov", "mono": True,
            "credit": "B-25's Launched, Tokyo Raid (1942): US Navy / NARA NPC-893 (public domain, via Internet Archive)"},
 "dr_col": {"url": IA + "NPC-12472/428-npc-12472%20B-25s%20Take%20Off%20USS%20Hornet%20For%201st%20Tokyo%20Raid%201942.mp4",
            "credit": "B-25s Take Off USS Hornet for 1st Tokyo Raid (1942, colour): US Navy / NARA 428-NPC-12472 (public domain, via Internet Archive)"},
 "dr_un43": {"url": IA + "ARC-38955/ARC-38955.mov", "mono": True,
             "credit": "United News, April 1943, 'Carrier Revealed as Base for Air Raid on Tokyo': OWI / NARA 38955 (public domain, via Internet Archive)"},
 "dr_un44": {"url": IA + "ARC-39000/ARC-39000.mov", "mono": True,
             "credit": "United News, February 1944: OWI / NARA 39000 (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True,
 "topic": "Doolittle Raid",
 "sources": ["Doolittle Raid", "Jimmy Doolittle", "USS Hornet (CV-8)", "North American B-25 Mitchell",
             "Zhejiang-Jiangxi campaign", "William F. Halsey Jr.", "Enemy Airmen's Act", "Jacob DeShazer",
             "Marc Mitscher", "Robert J. Meder", "Richard E. Cole", "Battle of Midway"],
 "title": "The ENTIRE History of the Doolittle Raid in {N} Minutes",
 "question": "Was the Doolittle Raid worth sixteen bombers and the revenge Japan took on China?",
 "summary": ("Four months after Pearl Harbor, sixteen Army B-25 bombers took off from the carrier Hornet to bomb Tokyo. "
             "From Roosevelt's order and the 20-cent bombsight to the launch ten hours early, the crash-landings in "
             "China, the captured raiders, Japan's revenge in Zhejiang and the road to Midway, this is the whole story "
             "of the Doolittle Raid, told with US Navy film and Roosevelt's own voice."),
 "tags": ["Doolittle Raid", "Jimmy Doolittle", "USS Hornet", "B-25 Mitchell", "Tokyo raid", "Pearl Harbor",
          "Doolittle Raiders", "Halsey", "Midway", "Pacific War", "WW2 history", "WW2 documentary", "world war 2"],
 "pronounce": {"Doolittle": "Doo-little", "Mitscher": "Mitch-er", "Ryuho": "Ree-oo-ho", "Yokosuka": "Yo-kos-ka",
               "Quzhou": "Choo-joe", "Nanchang": "Nan-chahng", "Nanjing": "Nan-jing", "Zhejiang": "Juh-jyahng",
               "Jiangxi": "Jyahng-shee", "Zhuzhou": "Joo-joe", "Vladivostok": "Vla-di-vos-tok", "Kuroshima": "Koo-ro-shee-ma",
               "Kameto": "Ka-meh-to", "DeShazer": "De-shay-zer", "Meder": "Meh-der", "Eglin": "Egg-lin",
               "Alameda": "Ala-mee-da", "Shangri-La": "Shang-gree-lah", "Wendelin": "Ven-de-lin", "Dunker": "Doon-ker",
               "Tojo": "Toe-joe", "Yamamoto": "Ya-ma-mo-to", "B-25": "B twenty-five", "B-25s": "B twenty-fives",
               "paratyphoid": "para-tie-foid"},
 "films": FILMS,
 "period_audio": {
  "fdr": {"file": "Roosevelt Fireside Chat 28 April 1942.mp3",
          "speaker": "Franklin D. Roosevelt", "date": "28 APRIL 1942",
          "credit": "President Franklin D. Roosevelt, fireside chat of 28 April 1942: NARA 2198547 (public domain, via Internet Archive)",
          "text": "It is even reported from Japan that somebody has dropped bombs on Tokyo.",
          "excerpt": "550-590 s of FDR19420428 mp3"},
  "raider": {"file": "Army-Navy Screen Magazine 6 I Was There 1943.mp3",
             "speaker": "Doolittle raiders Ted Lawson and Dean Davenport; General H. H. Arnold", "date": "1943",
             "credit": "The Army-Navy Screen Magazine No. 6, 'I Was There' (1943): US Army Signal Corps (public domain, via Internet Archive)",
             "text": "It all had been planned out on paper, but this was the first real test. The first time anyone tried to boost a land plane that size off the deck of a carrier. / (Arnold) the Japanese have executed several of your brave comrades who took part in the first Tokyo raid.",
             "excerpt": "140-254 s of '02 I Was There Doolittle Raid.mp4'"}},
 "pre": [{"dur": 2.8, "film": "dr_894", "from": 324.5, "to": 327.3, "stamp": ["18 APRIL", "1942"], "sfx": "plane_flyby"}],
 "whole": [MAP, HITE, CREW16],
 "tone": [FDR_WAR, CREWS, MEDAL, MEDAL2, MOH, DFC, HITE, CREW16, CHINA, HOOVER, CHIANG, YAMA],
 "trims": {CREWS: [0.03, 0.03, 0.03, 0.03]},
 "thumb": {"file": L2},
 "cover": {"file": L2, "x": 0.5, "y": 0.62, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "DOOLITTLE RAID", "IN {N} MINUTES"], "key": ["DOOLITTLE", "RAID"],
           "sizes": [96, 150, 96], "mono": True},
 "promos": [
  {"id": "doolittle_launch", "chapter": 3,
   "sentences": ["Sixteen bombers wait on a carrier for the attack on Tokyo.",
                 "Then a Japanese boat sees the fleet, and they are still far from Japan.",
                 "Doolittle makes his choice: launch ten hours early."],
   "shots": [film(1, "dr_un43", 307, 4), film(2, "dr_un43", 365, 4), film(3, "dr_894", 292, 5)],
   "top": "16 BOMBERS,|ONE CARRIER", "key": ["BOMBERS"],
   "cta": {"kind": "number", "big": "467", "line": "FEET OF DECK. ENOUGH?"}, "end": "DID THEY MAKE IT?",
   "name": "16 Army Bombers Took Off From a Carrier to Hit Tokyo (1942)"},
  {"id": "doolittle_medal", "chapter": 8,
   "sentences": ["Every bomber of the raid on Tokyo is lost.",
                 "Their leader tells his crew the raid is a failure, and expects a court-martial.",
                 "Instead, the President gives him: the Medal of Honor."],
   "shots": [film(1, "dr_un43", 505, 4), pic(2, CHINA, zoom=1.2), film(3, "dr_un44", 480, 5)],
   "top": "HE EXPECTED A|COURT-MARTIAL", "key": ["COURT-MARTIAL"],
   "cta": {"kind": "redacted", "line": "INSTEAD HE GETS THE", "hidden": "MEDAL OF HONOR"}, "end": "WHAT DID HE GET?",
   "name": "He Lost Every Bomber. Then Roosevelt Gave Him the Medal of Honor."}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "doolittle.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
