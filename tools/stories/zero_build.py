"""The Mitsubishi A6M Zero, Dec 6 (genre 1 MACHINES, The Entire History): a hand story in the NEW FORMAT (CLAUDE.md,
Nov 23): voice No. 3; the speech after sentence 1 = President Roosevelt's fireside chat of 9 December 1941 ('...Japanese
forces had loosed their bombs and machine guns against our flag', NARA 2194627); second voices from the Army Air Forces
training film 'Recognition of the Japanese Zero Fighter' (1943, NARA 111-TF-3302): Lt. Ronald Reagan ('how could
anybody mistake a P-40 for a Zero?'), the film's Major ('There's just no use trying to dogfight a Zero...') and its
narrator ('That's a Zero. The real McCoy.'), each over the film's own picture of that moment (lip-synced seconds).
One open question (how does the most feared fighter in the Pacific end the war as a flying bomb? answered in the
kamikaze chapter). Contradictions obeyed (work/zero/research.md, 5): 'more than 10,000 built', '13 Zeros claim 27',
the Akutan Zero did NOT shape the Hellcat (it first flew before the wreck was found), kill ratios are claims.
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/zero/research.md.
Films (seconds from 1-second sheets work/zero/s1_*.jpg): the Reagan film (a real Zero flying, 44-67 + 1148-1189; P-40s;
the hut scenes), NPC-4451 (captured Zeros on Aslito field, Saipan 1944), NPC-2658 (Fighting Lady out-takes, Hellcats),
NPC-1810 (Japanese planes over the Bunker Hill off Rabaul, 1943), and films cached by earlier stories (Pearl Harbor
NPC-1730/1732, the captured Japanese film NPC-4266, Ford's Midway, the kamikaze films NPC-11755/7818).
NOT used: the Arizona explosion (attack 108-123: men killed), the Reagan film's shot-down 'Zero' (1086-1098), its
graphics/titles, NPC-2658's crash (165-204, 291-293) and surgery (243-255), NPC-1810's burning plane (124-140, 314-317).
Run: python tools/stories/zero_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

A5M = "Akagi - A5M fighter.jpg"
TEAM = "The design team for the Zero fighter.png"
HORI = "Jiro Horikoshi.jpg"
GENZAN = "Genzan Zero.jpg"
CHINA = "A6M2Zeros.jpg"
SAKAI39 = "Saburo Sakai in A5M Signed 1939.png"
HITO = "Akagi Zero Hitokappu.jpg"
AKAGI = "Zero Akagi Dec1941.jpg"
SHOCAP = "Shokaku Pearl Harbor CAP Zero.jpg"
SHOKAKU = "Carrier shokaku.jpg"
AKDECK = "A6M2 on carrier Akagi 1941.jpeg"
ZUIKAKU = "Zuikaku air raid.jpg"
SANTA = ("Aircraft prepare to launch from Japanese carrier Shōkaku during Battle of the Santa Cruz Islands, "
         "26 October 1942 (80-G-176150).jpg")
RABAUL = "RabaulJapaneseAircraft1942.jpg"
TAINAN = "RabaulJapaneseEnlistedFighterPilots.jpg"
OIL = "AkutanZero3.jpg"
CRASHED = "Crashed Zero.jpg"
SHIPPED = "Akutan Zero shipped.jpg"
SANDIEGO = "Akutan Zero in San Diego.jpg"
USA = "Mitsubishi A6M2 USA 1942.jpg"
NASA = "Mitsubishi A6M2 NASA GPN-2000-001245.jpg"
KOGA = "Tadayoshi Koga.png"
OHARE = "80-G-67990 (34733775024).jpg"
THACH = "John -Thach F4F3 cockpit.jpg"
HELLCAT = "Grumman F6F-3 Hellcat of VF-1 in flight over California (USA), in 1943 (80-G-K-605).jpg"
LEX = "USS Lexington (CV-16), June 1944, Philippine Sea.jpg"
CONTR = "Fighter plane contrails in the sky.jpg"
POSTER = "“Which One Would You Shoot?” Aircraft Recognition Tests, 1943 (26649804031).jpg"
KOIZUMI = "Assembly of Mitsubishi A6M5 Model 52 Zero fighers at the Koizumi Plant.jpg"
CAPT52 = "Captured Mitsubishi A6M5 in flight 1944.jpeg"
MISSOURI = "Kamikaze zero.jpg"
NICHIEI = "Nichiei 232 First Kamikaze 05 PDVD 011.JPG"
TOKYO = "80-G-347811 (23301569965).jpg"

FDR_SRC = "PRESIDENT FRANKLIN D. ROOSEVELT · FIRESIDE CHAT, DECEMBER 9, 1941"
REAGAN_SRC = "LT. RONALD REAGAN · ARMY AIR FORCES TRAINING FILM, 1943"
AAF_SRC = "U.S. ARMY AIR FORCES TRAINING FILM, 1943"

M_PH = {"places": [{"label": "JAPAN", "lat": 35.68, "lon": 139.69, "side": "red"},
                   {"label": "PEARL HARBOR", "lat": 21.35, "lon": -157.97, "side": "blue"}],
        "routes": [[0, 1, "red", 0.2]], "pad": 4}
M_AK = {"places": [{"label": "DUTCH HARBOR", "lat": 53.89, "lon": -166.54, "side": "blue"},
                   {"label": "AKUTAN", "lat": 54.13, "lon": -165.78, "side": "red"}],
        "routes": [[0, 1, "red", 0.2]], "pad": 1.2}
M_GC = {"places": [{"label": "RABAUL", "lat": -4.20, "lon": 152.18, "side": "red"},
                   {"label": "GUADALCANAL", "lat": -9.43, "lon": 160.03, "side": "blue"}],
        "routes": [[0, 1, "red", 0.15], [1, 0, "red", 0.15]], "pad": 2.5}


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d} if not str(f).lower().endswith((".jpg", ".jpeg", ".png", ".tif"))
                      else {"dur": d, "file": f} for d, f, x in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d, "source": source} for d, f, x in shots]}


def silent(after, *shots):
    return {"after": after, "shots": [{"dur": d, "film": f, "from": x, "to": x + d, **k} for d, f, x, k in shots]}


C = [
 {"title": "", "mode": "action", "sentences": [
  "On 7 December 1941, Japanese Zero fighters sweep over Pearl Harbor, shooting up the American planes on the ground.",
  "In the first months of the war, the Zero claims twelve Allied planes for every one it loses.",
  "Its designer, Jiro Horikoshi, has made it light and agile by leaving out all armour.",
  "So how does the most feared fighter in the Pacific end the war as a flying bomb?",
  "And it all begins in 1937, with a list of demands that a rival company calls impossible."],
  "shots": [
   film(1, "attack", 9, 3.5, stamp=["PEARL HARBOR"]),
   film(1, "attack", 52, 3),
   film(2, "z_rec", 1162, 4, note="12 TO 1"),
   pic(3, HORI, reveal=[0.75, 0.3], name="JIRO HORIKOSHI", role="CHIEF DESIGNER, MITSUBISHI"),
   film(4, "z_rec", 1181, 4),
   pic(5, A5M, zoom=1.05)],
  "beats": [voice(1, "fdr", 6.0, 13.4, FDR_SRC, (3.7, "attack", 46), (3.7, "attack", 63))]},

 {"title": "The Impossible Fighter", "mode": "people", "stamp": ["OCTOBER", "1937"], "sentences": [
  "But in October 1937, the Japanese Navy asks Mitsubishi and Nakajima for a new carrier fighter, to replace its A5M.",
  "It must be fast, climb quickly, stay in the air for hours, and turn as well as the old fighter.",
  "It must carry two cannon and two machine guns, on wings short enough for an aircraft carrier.",
  "Nakajima's team decides the demands cannot be met, and pulls out.",
  "Mitsubishi's chief designer, Jiro Horikoshi, thinks they can be met, but only if the plane is as light as possible.",
  "Most of it is built of a new, top-secret alloy, called extra super duralumin.",
  "There is no armour for the pilot, and there are no self-sealing fuel tanks.",
  "This makes the new fighter agile, and one of the longest-ranged fighters of the war.",
  "But it also means that the plane is prone to catch fire and explode when it is hit.",
  "On 1 April 1939, the first prototype flies.",
  "The Navy accepts it in 1940, the year twenty-six hundred of the Japanese calendar, and names it after the last digit: the Type Zero."],
  "shots": [
   film(1, "z_rec", 1173, 4),
   pic(2, A5M, zoom=1.35, x=0.4, y=0.5),
   film(3, "z_rec", 1150, 3.5),
   pic(4, GENZAN, zoom=1.05),
   pic(5, TEAM, zoom=1.0, name="JIRO HORIKOSHI", role="FRONT ROW, FOURTH FROM RIGHT"),
   pic(6, NASA, zoom=1.05),
   film(7, "z_rec", 1164, 4),
   pic(8, CHINA, zoom=1.05),
   film(9, "z_rec", 1176, 4),
   film(10, "z_rec", 52, 3),
   film(11, "z_rec", 63, 3),
   film(11, "z_rec", 1158, 3.5, note="TYPE 0")]},

 {"title": "Over China", "mode": "action", "stamp": ["CHONGQING"], "sentences": [
  "But over Chongqing, in China, on 13 September 1940, the Zero scores its first victories in the air.",
  "Thirteen Zeros, led by Lieutenant Saburo Shindo, are escorting a raid of Japanese bombers.",
  "They attack thirty-four Soviet-built Chinese fighters.",
  "The Japanese pilots claim twenty-seven of them, without losing a single Zero.",
  "Chinese accounts say that at most four Zeros are damaged.",
  "A year later, the Zeros in China have shot down ninety-nine Chinese aircraft, by one count.",
  "In 1940, Claire Chennault, the future leader of the Flying Tigers, sends home a warning about the new fighter.",
  "In Washington, War Department analysts reject his report as arrant nonsense.",
  "They decide that such a performance is an aerodynamic impossibility.",
  "Most American officers think the Japanese simply cannot build such an aircraft."],
  "shots": [
   film(1, "japan", 440, 4),
   pic(2, CHINA, zoom=1.4, x=0.5, y=0.5),
   film(3, "japan", 508, 4),
   film(4, "z_rec", 1023, 3.5, note="27 CLAIMED"),
   film(5, "z_rec", 47, 3.5),
   pic(6, GENZAN, zoom=1.5, x=0.4, y=0.5),
   film(7, "z_rec", 312, 4),
   film(8, "z_rec", 775, 3.5, note="ARRANT NONSENSE"),
   film(9, "z_rec", 1152, 3.5),
   film(10, "z_rec", 780, 4)],
  "beats": [silent(5, (3, "japan", 481, {"sfx": "plane_vintage"}), (3, "japan", 532, {}))]},

 {"title": "Pearl Harbor", "mode": "action", "stamp": ["HAWAII"], "sentences": [
  "But on 7 December 1941, north of Hawaii, six Japanese carriers turn into the wind.",
  "More than forty Zeros fly in the first wave, to control the air and strafe the airfields.",
  "One of them is photographed as it leaves the deck of the carrier Akagi.",
  "Over Pearl Harbor, the only opposition in the air comes from a handful of American fighters and dive bombers.",
  "More than 180 American aircraft are destroyed.",
  "Nine Zeros are shot down.",
  "From their wrecks, the Americans learn that the Zero has no armour and no self-sealing fuel tanks.",
  "But they learn little else about how it flies.",
  "At this time, 521 Zeros are active in the Pacific.",
  "With a range of over 2,600 kilometres, they appear over battlefronts far from their carriers.",
  "Allied commanders come to believe there are several times as many Zeros as there really are.",
  "In 1943, an Army Air Forces training film, starring a young Ronald Reagan, still teaches pilots how to recognise it.",
  "Its aim is to stop American pilots from shooting at their own planes by mistake."],
  "shots": [
   pic(1, HITO, zoom=1.05),
   pic(2, SHOKAKU, zoom=1.1, x=0.55, y=0.55, sfx="plane_flyby"),
   pic(3, AKAGI, zoom=1.05, y=0.6),
   {"s": 4, "map": M_PH},
   film(4, "attack", 62, 3.5),
   film(5, "after", 24, 4, note="180 AIRCRAFT"),
   film(5, "after", 44, 3),
   film(6, "attack", 41, 3),
   film(7, "after", 31, 3),
   film(8, "z_rec", 1185, 3),
   pic(9, AKDECK, zoom=1.05, note="521 ZEROS"),
   pic(10, SHOCAP, zoom=1.05),
   film(11, "z_rec", 56, 4),
   film(12, "z_rec", 360, 4),
   pic(13, POSTER, zoom=1.0)],
  "beats": [silent(5, (3, "after", 50, {}), (3, "after", 64, {"sfx": "fire_burning"})),
            voice(12, "reagan", 4.85, 9.0, REAGAN_SRC, (4.15, "z_rec", 369.85))]},

 {"title": "The Thach Weave", "mode": "action", "stamp": ["MIDWAY"], "sentences": [
  "But at Midway, on 4 June 1942, the Americans bring a new answer to the Zero.",
  "Until now, the Zero has easily beaten the Allied fighters sent against it.",
  "It can even out-turn the British Spitfire with ease.",
  "A dogfight in tight turns with a Zero is likely to be fatal.",
  "Before the war, a Navy pilot, John Thach, reads a bulletin about the Zero's agility.",
  "At night, with matchsticks on a table, he works out an answer: the Thach weave.",
  "Two fighters fly side by side, and when a Zero gets on the tail of one, both turn toward each other.",
  "A Zero that follows its target flies into the guns of the wingman.",
  "Lieutenant Butch O'Hare tests it against Thach in mock attacks, and fails every time.",
  "At Midway, Thach uses it in combat for the first time, and it works.",
  "The same day, Zeros over the Japanese carriers shoot down the slow American torpedo planes.",
  "But many of the Zeros run low on ammunition and fuel, and four Japanese carriers are sunk."],
  "shots": [
   film(1, "ford", 411, 4),
   film(2, "z_rec", 1024, 3),
   film(3, "z_rec", 1168, 3.5),
   film(4, "z_rec", 1031, 3.5),
   pic(5, THACH, zoom=1.05, name="JOHN S. THACH", role="LIEUTENANT COMMANDER, US NAVY"),
   pic(6, OHARE, zoom=1.35, x=0.65, y=0.4),
   film(7, "z_rec", 786, 4),
   film(8, "z_rec", 1021, 2.5),
   pic(9, OHARE, zoom=1.05, name="EDWARD 'BUTCH' O'HARE", role="LEFT, WITH THACH, APRIL 1942"),
   film(10, "ford", 454, 3),
   film(11, "ford", 417, 4),
   film(12, "ford", 461, 4, note="4 CARRIERS")],
  "beats": [voice(4, "major", 3.0, 8.3, AAF_SRC, (5.3, "z_rec", 615)),
            quote(9, "Skipper, it really worked. I couldn't make any attack without seeing the nose of one of your airplanes pointed at me.",
                  "EDWARD 'BUTCH' O'HARE", "TO THACH, AFTER THE TEST", (4.5, "z_rec", 1062), (4.5, "z_rec", 701))]},

 {"title": "The Akutan Zero", "mode": "people", "stamp": ["DUTCH HARBOR"], "sentences": [
  "But at Dutch Harbor, in Alaska, on that same day, one Zero is hit by fire from the ground.",
  "Its pilot is Tadayoshi Koga, a flight petty officer of nineteen.",
  "With his oil line cut, he heads for Akutan Island, a place chosen for emergency landings.",
  "He lowers his wheels over a grassy flat, but under the grass is water and mud.",
  "The Zero flips onto its back, and Koga dies in the landing.",
  "His wingmen have orders to destroy it, but they do not know if he is alive, and cannot bring themselves to fire.",
  "On 10 July, an American patrol plane spots the wreck, almost intact.",
  "It is shipped to San Diego, repaired, and painted with American stars.",
  "On 20 September 1942, Lieutenant Commander Eddie Sanders takes it up for its first test flight.",
  "Above 200 knots, its ailerons stiffen, and it rolls to the left much more easily than to the right.",
  "And under negative acceleration, its engine cuts out.",
  "Now American pilots know the escape: dive, then roll hard to the right.",
  "A Japanese historian later calls its capture no less serious than the defeat at Midway.",
  "Others point out that the Thach weave and the new Hellcat fighter are both ready before the Zero is found."],
  "shots": [
   pic(1, OIL, zoom=1.05, sfx="plane_flyby"),
   pic(2, KOGA, reveal=[0.75, 0.28], name="TADAYOSHI KOGA", role="FLIGHT PETTY OFFICER, CARRIER RYUJO"),
   {"s": 3, "map": M_AK},
   pic(4, OIL, zoom=1.5, x=0.45, y=0.5),
   pic(5, CRASHED, zoom=1.05),
   pic(6, CRASHED, zoom=1.45, x=0.55, y=0.6),
   pic(7, SHIPPED, zoom=1.05),
   pic(8, SANDIEGO, zoom=1.05),
   pic(9, USA, zoom=1.05, name="EDDIE R. SANDERS", role="NAVY TEST PILOT, SEPTEMBER 1942"),
   film(10, "z_rec", 1170, 4, note="200 KNOTS"),
   film(11, "z_rec", 1155, 3),
   film(12, "z_rec", 53, 2),
   film(12, "z_rec", 1024.5, 2.5),
   pic(13, NASA, zoom=1.4, x=0.5, y=0.55),
   pic(14, HELLCAT, zoom=1.05)],
  "beats": [voice(9, "mccoy", 4.3, 7.1, AAF_SRC, (2.8, "z_rec", 54.3)),
            quote(11, "The very first flight exposed weaknesses of the Zero which our pilots could exploit with proper tactics",
                  "EDDIE R. SANDERS", "TEST PILOT, HIS REPORT", (4.5, "z_rec", 1177), (4, "z_rec", 1148))]},

 {"title": "Guadalcanal", "mode": "action", "stamp": ["GUADALCANAL"], "sentences": [
  "But on 7 August 1942, American Marines land on Guadalcanal, and the Zeros at Rabaul must fly to meet them.",
  "They must fly almost to the limit of their range to get there and back.",
  "The new Model 32 Zero has lost nearly a thousand kilometres of range, and is no use for the trip.",
  "Among the pilots is the ace Saburo Sakai.",
  "Over Guadalcanal, the Marines' Wildcats use the Thach weave, and it confounds the Zero pilots.",
  "That day, the return fire of American bombers hits Sakai in the head.",
  "For a time, he is blind in his right eye, and the left side of his body is paralysed.",
  "He thinks of diving onto an American ship.",
  "Instead, he flies his damaged Zero 560 nautical miles back to Rabaul.",
  "The flight takes four hours and forty-seven minutes.",
  "He lands on his second attempt, makes his report, and collapses.",
  "In the battles of 1942, Japan loses so many veteran pilots that its carrier air force never fully recovers."],
  "shots": [
   film(1, "z_bunker", 298, 4),
   {"s": 2, "map": M_GC},
   pic(3, ZUIKAKU, zoom=1.05),
   pic(4, SAKAI39, zoom=1.15, x=0.45, y=0.5, trim=[0, 0.26, 0, 0], name="SABURO SAKAI", role="ZERO ACE, TAINAN AIR GROUP"),
   film(5, "z_rec", 1036, 3),
   film(5, "z_rec", 1044, 2.5),
   film(6, "z_bunker", 24, 4),
   pic(7, TAINAN, zoom=1.05),
   film(8, "z_bunker", 337, 4),
   pic(9, RABAUL, zoom=1.05, note="560 MILES"),
   film(10, "z_rec", 1004, 3),
   pic(11, RABAUL, zoom=1.5, x=0.65, y=0.6),
   pic(12, SANTA, zoom=1.05)],
  "beats": [quote(5, "A Zero which had taken that many bullets would have been a ball of fire by now.",
                  "SABURO SAKAI", "ZERO ACE, ON A WILDCAT HE COULD NOT BRING DOWN", (3.5, "z_bunker", 305), (3, "z_rec", 1051))]},

 {"title": "The Hellcat", "mode": "action", "stamp": ["MARCUS ISLAND"], "sentences": [
  "But on 31 August 1943, over Marcus Island, a new American fighter goes into battle: the Grumman Hellcat.",
  "It has armour for the pilot, a self-sealing fuel tank, and six heavy machine guns.",
  "Its powerful engine makes up for the extra weight.",
  "It is built to take damage and bring its pilot home.",
  "The Zero's small engine leaves no room for armour without losing its agility.",
  "Japan's new Zero pilots have far less training than the men they replace.",
  "In trials against a captured Zero, the Hellcat is faster at every altitude, and the advice is simple: do not dogfight it.",
  "In just over two years, Grumman builds 12,275 Hellcats.",
  "Their pilots claim thirteen Zeros for every Hellcat they lose.",
  "The Hellcat scores three quarters of all the US Navy's victories in the air in the Pacific."],
  "shots": [
   pic(1, HELLCAT, zoom=1.15, x=0.55, y=0.45),
   film(1, "z_lady", 1, 4),
   film(2, "z_lady", 265, 4),
   film(3, "z_lady", 127, 3.5),
   film(4, "z_lady", 140, 4),
   pic(5, KOIZUMI, zoom=1.05),
   pic(6, TAINAN, zoom=1.4, x=0.5, y=0.45),
   film(7, "z_lady", 371, 4),
   film(8, "z_lady", 152, 3.5, note="12,275 HELLCATS"),
   film(9, "z_lady", 279, 4, note="13 TO 1"),
   film(10, "z_lady", 9, 4)],
  "beats": [quote(5, "I don't think I have ever flown a fighter that could match the rate of turn of the Zero. The Zero had ruled the roost totally and was the finest fighter in the world until mid-1943.",
                  "ERIC BROWN", "CHIEF NAVAL TEST PILOT, ROYAL NAVY", (5, "z_rec", 1173), (5, "z_aslito", 244))]},

 {"title": "Turkey Shoot", "mode": "action", "stamp": ["19 JUNE", "1944"], "sentences": [
  "But on 19 June 1944, in the Philippine Sea, Japan sends its carrier planes against the American fleet once more.",
  "It is the largest carrier battle in history.",
  "Many of the Japanese pilots are replacements, with too few hours of training.",
  "Their Zero is now underpowered, fragile and essentially obsolete.",
  "Over the American fleet, the sky fills with contrails.",
  "In four raids, Japan sends 373 carrier aircraft, and loses 243 of them.",
  "A pilot of the carrier Lexington says it is just like an old-time turkey shoot.",
  "The battle becomes known as the Great Marianas Turkey Shoot.",
  "After two days, Japan has lost three carriers and more than 350 carrier aircraft.",
  "The Americans lose fewer than two dozen Hellcats in combat in the air.",
  "Japan's navy can no longer fight a large carrier battle."],
  "shots": [
   film(1, "flak", 201, 4),
   film(2, "z_lady", 374, 3.5),
   pic(3, SANTA, zoom=1.4, x=0.4, y=0.5),
   film(4, "z_aslito", 230, 4),
   pic(5, CONTR, zoom=1.05),
   film(6, "flak", 210, 4, note="243 OF 373"),
   pic(7, LEX, zoom=1.05),
   pic(8, CONTR, zoom=1.45, x=0.5, y=0.35, note="TURKEY SHOOT"),
   film(9, "flak", 231, 4),
   film(10, "z_lady", 395, 4),
   film(11, "z_lady", 273, 4)],
  "beats": [silent(6, (3, "flak", 196, {}), (3, "z_bunker", 320, {"sfx": "explosion_far"}))]},

 {"title": "Kamikaze", "mode": "action", "stamp": ["25 OCTOBER", "1944"], "sentences": [
  "But on 25 October 1944, in the Philippines, five Zeros take off on a different kind of mission.",
  "Their pilots mean to dive their planes, with bombs, into American ships.",
  "They are the first mission of the Kamikaze Special Attack Force.",
  "Their leader is Lieutenant Yukio Seki.",
  "They are escorted by Japan's leading ace, Hiroyoshi Nishizawa.",
  "Seki's Zero dives into the flight deck of the escort carrier St. Lo.",
  "Its bomb sets off fires and the bomb magazine, and the carrier sinks.",
  "The next day, Nishizawa is killed as a passenger in a transport plane.",
  "Over the next months, more than 2,000 aircraft make such attacks.",
  "Many of them are Zeros.",
  "In May 1945, the last version of the Zero goes into production, built as a dive bomber, and used for kamikaze attacks too."],
  "shots": [
   pic(1, NICHIEI, zoom=1.05, sfx="plane_flyby"),
   film(2, "fall", 33, 4),
   pic(3, NICHIEI, zoom=1.4, x=0.5, y=0.6),
   film(4, "z_aslito", 236, 3),
   film(5, "z_rec", 1158, 3),
   film(6, "flak", 214, 3.5),
   film(7, "z_bunker", 326, 4),
   film(8, "z_aslito", 221, 4),
   film(9, "flak", 226, 4, note="2,000 AIRCRAFT"),
   pic(10, MISSOURI, zoom=1.05),
   pic(11, CAPT52, zoom=1.05)],
  "beats": [quote(4, "I am not going on this mission for the Emperor or for the Empire ... I am going because I was ordered to.",
                  "YUKIO SEKI", "LEADER, FIRST KAMIKAZE MISSION", (3.5, "z_aslito", 240), (3.5, "fall", 35))]},

 {"title": "The Last Zero", "mode": "people", "stamp": ["YOKOHAMA"], "sentences": [
  "But on 29 May 1945, over Yokohama, a hundred and fifty Zeros rise against a huge American raid of B-29 bombers.",
  "Their escorts, P-51 Mustangs, outclass the Zero high in the sky.",
  "In Nagoya, the Zero's designer, Jiro Horikoshi, sees his old factory in ruins.",
  "In his diary, he blames the military and the politicians for the war.",
  "On 15 August 1945, Japan surrenders.",
  "By then, Japan has built more than 10,000 Zeros, more than any other combat aircraft.",
  "After the war, Horikoshi helps to design a Japanese airliner, the YS-11.",
  "He dies in Tokyo in 1982.",
  "Saburo Sakai survives the war, and lives until 2000.",
  "The fighter built to be light rules the Pacific sky for a year, and pays for its lightness for the rest of the war."],
  "shots": [
   film(1, "z_aslito", 226, 4),
   film(2, "z_rec", 1189, 0.9),
   film(2, "z_lady", 279, 2.5),
   pic(3, TEAM, zoom=1.4, x=0.6, y=0.45),
   pic(4, HORI, zoom=1.15, x=0.5, y=0.35, name="JIRO HORIKOSHI", role="DESIGNER OF THE ZERO"),
   pic(5, TOKYO, zoom=1.05),
   pic(6, KOIZUMI, zoom=1.4, x=0.5, y=0.5, note="10,000 ZEROS"),
   film(7, "z_aslito", 244, 4),
   film(8, "z_aslito", 252, 3),
   pic(9, SAKAI39, zoom=1.0, trim=[0, 0.26, 0, 0]),
   film(10, "z_rec", 1173, 6)],
  "beats": [quote(4, "we are being driven to doom. Japan is being destroyed.",
                  "JIRO HORIKOSHI", "HIS DIARY, 1945", (2.5, "z_aslito", 134), (2.5, "z_aslito", 140))]},
]

FILMS = {
 "z_rec": {"url": IA + "111-TF-3302/111-TF-3302.mp4", "mono": True, "crop": "568:424:36:2",
           "credit": "Recognition of the Japanese Zero Fighter (1943): Army Air Forces First Motion Picture Unit, NARA 111-TF-3302 (public domain, via Internet Archive / FedFlix)"},
 "z_aslito": {"url": IA + "NPC-4451/NPC-4451.mov", "mono": True, "crop": "996:560:142:0",
              "credit": "Aslito Airfield, Saipan, and captured Japanese planes (24 June 1944): US Navy / NARA 428-NPC-4451 (public domain, via Internet Archive)"},
 "z_lady": {"url": IA + "NPC-2658/NPC-2658.mov", "mono": True, "crop": "1100:620:90:0",
            "credit": "Trims and out-takes from 'The Fighting Lady' (1944): US Navy / NARA 428-NPC-2658 (public domain, via Internet Archive)"},
 "z_bunker": {"url": IA + "NPC-1810/NPC-1810.mov", "mono": True, "crop": "996:560:142:0",
              "credit": "Japanese planes attacking USS Bunker Hill off Rabaul (11 November 1943): US Navy / NARA 428-NPC-1810 (public domain, via Internet Archive)"},
 "attack": {"url": IA + "NPC-1730/NPC-1730.mov", "mono": True, "crop": "1012:570:134:0",
            "credit": "Japanese Planes Bomb Pearl Harbor, 12/07/1941: US Navy / NARA NPC-1730 (public domain, via Internet Archive)"},
 "after": {"url": IA + "NPC-1732/NPC-1732.mov", "mono": True, "crop": "1012:570:134:0",
           "credit": "Damaged Planes, Hangars & Sunken Ships, Pearl Harbor, 12/08/1941: US Navy / NARA NPC-1732 (public domain, via Internet Archive)"},
 "japan": {"url": IA + "NPC-4266/NPC-4266.mp4", "mono": True, "crop": "496:279:72:0",
           "credit": "'Sea Battles off Hawaii and Malaya', Japanese film, captured: NARA NPC-4266 (public domain, via Internet Archive)"},
 "ford": {"url": IA + "USAF-16985/USAF-16985.mov", "mono": True,
          "credit": "The Battle of Midway (John Ford, 1942): Official US Navy film, US National Archives (public domain, via Internet Archive)"},
 "flak": {"url": IA + "NPC-11755/NPC-11755.mov", "mono": True, "crop": "1200:675:40:20",
          "credit": "Task Group Under Attack Off Okinawa (16 April 1945): US Navy / NARA 428-NPC-11755 (public domain, via Internet Archive)"},
 "fall": {"url": IA + "NPC-7818/NPC-7818.mov", "mono": True, "crop": "996:560:142:0",
          "credit": "Japanese Suicide Plane Is Shot Down (17 April 1945): US Navy / NARA 428-NPC-7818 (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True,
 "topic": "Mitsubishi A6M Zero",
 "sources": ["Mitsubishi A6M Zero", "Akutan Zero", "Jiro Horikoshi", "Saburo Sakai", "Thach Weave", "John Thach",
             "Grumman F6F Hellcat", "Battle of the Philippine Sea", "Hiroyoshi Nishizawa", "Kamikaze",
             "Attack on Pearl Harbor", "Battle of Midway", "Recognition of the Japanese Zero Fighter"],
 "title": "The ENTIRE History of the Mitsubishi A6M Zero in {N} Minutes",
 "question": "Was the Zero's lightness its greatest strength, or the flaw that doomed it?",
 "summary": ("The Mitsubishi A6M Zero was built without armour to be the lightest, longest-ranged fighter in the "
             "world. From Horikoshi's design and its first battle over China to Pearl Harbor, the Thach weave, the "
             "captured Akutan Zero, Sakai's flight home, the Hellcat, the Great Marianas Turkey Shoot and the first "
             "kamikaze mission, this is the whole story of Japan's most famous fighter, told with wartime film, "
             "President Roosevelt's own voice and a young Ronald Reagan."),
 "tags": ["Mitsubishi Zero", "A6M Zero", "Zero fighter", "Japanese Zero", "Akutan Zero", "Thach Weave", "Saburo Sakai",
          "Jiro Horikoshi", "F6F Hellcat", "Marianas Turkey Shoot", "Pearl Harbor", "kamikaze", "WW2 fighters",
          "WW2 history", "WW2 documentary", "world war 2"],
 "pronounce": {"A6M": "A six M", "A5M": "A five M", "Horikoshi": "Hoh-ree-koh-shee", "Jiro": "Jee-roh",
               "Mitsubishi": "Mit-soo-bee-shee", "Nakajima": "Nah-kah-jee-mah", "Akagi": "ah-kah-gee",
               "Koga": "Koh-gah", "Tadayoshi": "Tah-dah-yoh-shee", "Akutan": "Ah-koo-tan", "Sakai": "Sah-kai",
               "Saburo": "Sah-boo-roh", "Shindo": "Sheen-doh", "Nishizawa": "Nee-shee-zah-wah",
               "Hiroyoshi": "Hee-roh-yoh-shee", "Rabaul": "Rah-bowl", "Chongqing": "Chong-ching",
               "Chennault": "Shen-ault", "Thach": "Thatch", "Seki": "Seh-kee", "Yukio": "Yoo-kee-oh",
               "Guadalcanal": "Gwah-dal-ka-nal", "Ryujo": "Ryoo-joh", "Yokohama": "Yoh-koh-hah-mah",
               "Nagoya": "Nah-goh-yah", "Marianas": "Mah-ree-ah-nas", "St. Lo": "Saint Low",
               "YS-11": "Y S eleven", "B-29": "B twenty-nine", "P-51": "P fifty-one", "P-40": "P forty",
               "Model 32": "Model thirty-two", "O'Hare": "Oh-Hair",
               "duralumin": "dur-al-yoo-min"},
 "films": FILMS,
 "period_audio": {
  "fdr": {"file": "Roosevelt Fireside Chat 9 December 1941.mp3",
          "speaker": "President Franklin D. Roosevelt", "date": "9 DECEMBER 1941",
          "credit": "President Franklin D. Roosevelt, fireside chat following the declaration of war on Japan, 9 December 1941: NARA 2194627 (public domain, via Internet Archive)",
          "text": "...Japanese forces had loosed their bombs and machine guns against our flag",
          "excerpt": "105-125 s of the NARA 2194627 mp3"},
  "reagan": {"file": "Reagan Recognition of the Zero Fighter 1943.mp3",
             "speaker": "Ronald Reagan (as Lt. Jimmy Saunders), Army Air Forces training film, 1943", "date": "1943",
             "credit": "Recognition of the Japanese Zero Fighter (1943): Army Air Forces First Motion Picture Unit, NARA 111-TF-3302 (public domain, via Internet Archive)",
             "text": "Excuse me, sir, but how could anybody mistake a P-40 for a Zero?",
             "excerpt": "365-377 s of 111-TF-3302.mp4"},
  "major": {"file": "AAF Training Film Dogfight a Zero 1943.mp3",
            "speaker": "the Major in the Army Air Forces training film 'Recognition of the Japanese Zero Fighter' (1943)", "date": "1943",
            "credit": "Recognition of the Japanese Zero Fighter (1943): Army Air Forces First Motion Picture Unit, NARA 111-TF-3302 (public domain, via Internet Archive)",
            "text": "There's just no use trying to dogfight a Zero. That's out. Your best bet is to hit fast.",
            "excerpt": "612-624 s of 111-TF-3302.mp4"},
  "mccoy": {"file": "AAF Training Film The Real McCoy 1943.mp3",
            "speaker": "the narrator of the Army Air Forces training film 'Recognition of the Japanese Zero Fighter' (1943)", "date": "1943",
            "credit": "Recognition of the Japanese Zero Fighter (1943): Army Air Forces First Motion Picture Unit, NARA 111-TF-3302 (public domain, via Internet Archive)",
            "text": "That's a Zero. The real McCoy.",
            "excerpt": "50-60 s of 111-TF-3302.mp4"}},
 "pre": [{"dur": 2.8, "film": "attack", "from": 44, "to": 46.8, "stamp": ["7 DECEMBER", "1941"], "sfx": "plane_flyby"}],
 "whole": [POSTER],
 "tone": [HORI, KOGA, THACH, OHARE, SAKAI39, TEAM, TAINAN],
 "trims": {SAKAI39: [0, 0.26, 0, 0]},
 "thumb": {"file": AKAGI},
 "cover": {"file": AKAGI, "x": 0.5, "y": 0.75, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "MITSUBISHI ZERO", "IN {N} MINUTES"], "key": ["MITSUBISHI", "ZERO"],
           "sizes": [96, 150, 96], "mono": True,
           "variants": [{"file": RABAUL, "x": 0.8, "y": 0.9, "zoom": 1.0}]},
 "promos": [
  {"id": "zero_akutan", "chapter": 5,
   "sentences": ["In 1942, a crashed Zero lies almost intact on a marsh in Alaska.",
                 "The Americans repair it, paint it with stars, and fly it.",
                 "Their test pilot finds its weakness: it cannot roll quickly to the right."],
   "shots": [pic(1, CRASHED, zoom=1.15), pic(2, USA, zoom=1.15), film(3, "z_rec", 1173, 4)],
   "top": "AMERICA'S|CAPTURED ZERO", "key": ["ZERO"],
   "cta": {"kind": "redacted", "line": "IT CANNOT ROLL TO THE", "hidden": "RIGHT"}, "end": "WHAT IS ITS WEAKNESS?",
   "name": "America Captured a Zero Almost Intact. Its Test Pilot Found the Weakness."},
  {"id": "zero_sakai", "chapter": 6,
   "sentences": ["Over Guadalcanal, a bullet hits the Zero ace Saburo Sakai in the head.",
                 "Half blind and bleeding, he is 560 nautical miles from his base.",
                 "He makes his choice: he flies home."],
   "shots": [film(1, "z_rec", 1023, 4), pic(2, SAKAI39, zoom=1.2, x=0.45, y=0.5, trim=[0, 0.26, 0, 0]), pic(3, RABAUL, zoom=1.15)],
   "top": "ZERO ACE|HALF BLIND", "key": ["ZERO"],
   "cta": {"kind": "number", "big": "4 H 47", "line": "MIN IN THE AIR. HOW?"}, "end": "DOES HE MAKE IT?",
   "name": "A Bullet Hit This Zero Ace in the Head 560 Miles From Home"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "zero.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
