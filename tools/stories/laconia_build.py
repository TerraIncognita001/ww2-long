"""The Laconia incident, Dec 4 (Andrii, Dec 4: 'роби всі відео на власний вибір'; docs/plan/topics.md: format F3
'The Man Who...' instead of a plain sea-disaster title; Fri 4.12 21:00 London): a hand story in the NEW FORMAT
(CLAUDE.md, Nov 23): voice No. 3, Karl Dönitz's own voice at Nuremberg (9 May 1946, answering Kranzbühler on Laconia:
'Ich kann die Leute jetzt nicht ins Wasser setzen, ich mache weiter.') as the speech after sentence 1; one open question
(why does an American bomber attack a U-boat under the Red Cross? answered in 'Ascension').
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt).
Films: Die Deutsche Wochenschau 628 (16 Sept 1942: a U-boat patrol, released 4 days after the sinking) and 630
(30 Sept 1942: Dönitz greets a Japanese submarine crew); US Navy / NARA films already used in uboat / deadlight /
indianapolis / kelley (seconds checked there). No film of Laconia, U-156 or the rescue exists (work/laconia/research.md).
Run: python tools/stories/laconia_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"


def films_from(story, *keys):
    d = json.loads((ROOT / "stories" / "long" / f"{story}.json").read_text(encoding="utf-8"))
    return {k: d["films"][k] for k in keys}


# pictures (Wikimedia Commons; PD / CC BY-SA 3.0 de Bundesarchiv)
RESCUE = "U-156 37-35 Laconia 1942 09 15.jpg"
LAC = "RMS Laconia.jpg"
GUN = "6 inch gun Laconia March 1942 AWM 028101.jpg"
BOILER = "S. S. Laconia boilers 1922.jpg"
PLIST = 'RMS "Laconia" (1921) Saloon Passenger List 1926.jpg'
GLOIRE = "NH 91770 Gloire.tif"
GLOIRE2 = "NH 60542 Gloire.tif"
U507 = "U507 under attack 1943.jpg"
PBYCREW = "80-G-41877 (26907907076).jpg"
CAPP = "Cappellini.jpg"
D_PORT = "Bundesarchiv Bild 146-1976-127-06A, Karl Dönitz.jpg"
D_WILH = "Bundesarchiv Bild 101II-MW-0447-08, Wilhelmshaven, Dönitz begrüßt U-Boot-Besatzung.jpg"
D_FR = "Bundesarchiv Bild 101II-MW-4012-04, Frankreich, Dönitz bei Offizieren.jpg"
D_U94 = "Bundesarchiv Bild 101II-MW-3491-06, St. Nazaire, Uboot U 94, Karl Dönitz.jpg"
D_HITLER = "Bundesarchiv Bild 183-V00538-3, Karl Dönitz, Adolf Hitler.jpg"
D_MIC = "Admiral Karl Donitz giving a radio speech after the attempt on Adolf Hitler's life. 21 July 1944.jpg"
DOCK1 = "Nuremberg Trials. Looking down on defendants dock, circa 1945-1946. - NARA - 540127.jpg"
DOCK2 = "Nuremberg Trials defendants in the dock 1945.jpeg"
KRANZ = "Otto Kranzbuehler presenting defense during the Krupp Trial.jpg"
RICH = "Robert C. Richardson III - Cadet Photo.jpg"
ROUTE = "WW2 1942 Ferry Cmd Air Rtes.jpg"
B24ASW = "Aafsc-b-24D-42-40483.jpg"
B24F = "Consolidated B-24D Liberators of the 93rd Bomb Group flying in formation, circa in 1943 (6365079).jpg"
B24M = "Maxwell B-24.jpg"
POW1 = "El Alamein Italian prisoners 1942.jpg"
POW2 = "Italian prisoners after capture during an engagement near Agedabia, Libya, January 1942 (37245568285).jpg"
NIMITZ = "Chester Nimitz as CNO (cropped).jpg"

D_SRC = "KARL DÖNITZ · NUREMBERG, 9 MAY 1946 · 'I CANNOT PUT THESE PEOPLE INTO THE WATER NOW. I WILL CARRY ON.'"

M_SEA = {"places": [{"label": "CAPE TOWN", "lat": -33.92, "lon": 18.42, "side": "blue"},
                    {"label": "FREETOWN", "lat": 8.48, "lon": -13.23, "side": "blue"},
                    {"label": "ASCENSION", "lat": -7.95, "lon": -14.36, "side": "blue"},
                    {"label": "LACONIA", "lat": -5.0, "lon": -11.4, "side": "red"}],
         "routes": [[0, 3, "blue", 0.15]], "pad": 4}
M_FRENCH = {"places": [{"label": "DAKAR", "lat": 14.69, "lon": -17.44, "side": "blue"},
                       {"label": "CONAKRY", "lat": 9.64, "lon": -13.58, "side": "blue"},
                       {"label": "COTONOU", "lat": 6.37, "lon": 2.39, "side": "blue"},
                       {"label": "U-156", "lat": -4.9, "lon": -11.4, "side": "red"}],
            "routes": [[0, 3, "blue", 0.15], [1, 3, "blue", -0.1], [2, 3, "blue", 0.2]], "pad": 4}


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


C = [
 {"title": "", "mode": "action", "sentences": [
  "At ten at night, in the South Atlantic, a German U-boat torpedoes a British troopship.",
  "The ship is the Laconia, and she carries more than 2,700 people, most of them Italian prisoners of war.",
  "The man who sank her is Werner Hartenstein, the commander of U-156, and when he surfaces, he sees two thousand people in the sea.",
  "Four days later, an American bomber attacks his U-boat while it flies the Red Cross flag. Why?",
  "And it all begins with a liner built for cruises."],
  "shots": [
   film(1, "lc_628", 12, 3, stamp=["SOUTH ATLANTIC"]),
   film(1, "lc_628", 303, 2.5),
   pic(2, LAC, zoom=1.1, x=0.5, y=0.5, note="2,700 PEOPLE"),
   film(2, "lc_628", 23, 2.5),
   film(3, "lc_628", 225, 3, name="WERNER HARTENSTEIN", role="COMMANDER, U-156"),
   pic(3, RESCUE, zoom=1.15, x=0.35, y=0.55),
   film(4, "dl_air", 36, 3),
   film(4, "subbomb", 16, 3),
   pic(5, LAC, zoom=1.0)],
  "beats": [{"after": 1, "audio": {"src": "doenitz", "from": 29.45, "to": 37.75}, "source": D_SRC, "shots": [
   {"dur": 4.2, "file": D_MIC, "source": D_SRC},
   {"dur": 4.1, "film": "lc_628", "from": 193, "to": 197.1, "source": D_SRC}]}]},

 {"title": "The Liner", "mode": "people", "stamp": ["CAPE TOWN"], "sentences": [
  "But by 1942, the Laconia sailing from Cape Town is no longer a cruise liner.",
  "In 1921, she is built at Wallsend, in the north of England, as a civilian ocean liner.",
  "In 1923, she begins the first cruise around the world: 130 days, 22 ports.",
  "Then the war comes, and she is taken for the war effort, and turned into a troopship.",
  "Now she carries 463 officers and crew, and at least 87 civilian women and children.",
  "She carries 286 British military personnel, including many women and nurses.",
  "Deep in her holds are 1,809 Italian prisoners of war.",
  "And guarding them are more than a hundred Polish soldiers.",
  "Her captain is Rudolph Sharp, and he has lost a ship before.",
  "Two years earlier, he commanded the Lancastria, sunk by German bombs off Saint-Nazaire, two weeks after Dunkirk.",
  "The Laconia is on her way from Cape Town to Freetown.",
  "And she is armed, which in this war makes her a target without warning."],
  "shots": [
   film(1, "convoy42", 74, 4),
   pic(2, LAC, zoom=1.35, x=0.45, y=0.45),
   pic(3, PLIST, card=True),
   pic(4, BOILER, zoom=1.2),
   pic(5, GUN, zoom=1.1),
   film(5, "convoy42", 184, 3),
   film(6, "lb_conv", 68, 4),
   pic(7, POW1, zoom=1.2, x=0.5, y=0.5, note="1,809 PRISONERS"),
   pic(8, POW2, zoom=1.15),
   film(9, "convoy42", 196, 4),
   film(10, "lb_conv", 152, 4),
   {"s": 11, "map": M_SEA},
   film(12, "lb_guard", 96, 4)]},

 {"title": "Two Torpedoes", "mode": "action", "stamp": ["10 P.M."], "sentences": [
  "But at 10 p.m. on 12 September, midway between Liberia and Ascension Island, a U-boat is watching her.",
  "Korvettenkapitän Werner Hartenstein sees a large British ship, and attacks.",
  "At 10:22, the Laconia's radio sends the code S-S-S: under attack by submarine.",
  "She sends more messages, but there is no record that anyone receives them.",
  "The ship lists heavily, and half of her lifeboats cannot be launched.",
  "By one estimate, even full, the boats could hold only two thirds of the people on board.",
  "The Italian prisoners are left locked in the cargo holds.",
  "Most of them escape by breaking down the hatches, or climbing up the ventilation shafts.",
  "At the few boats, there is panic, and many prisoners are killed by the guards' bayonets.",
  "At 11:23 p.m., more than an hour after the attack, the Laconia sinks, bow first.",
  "Hartenstein surfaces to capture her senior officers.",
  "Instead, he finds more than two thousand people struggling in the water.",
  "And he realises that most of them are prisoners and civilians."],
  "shots": [
   film(1, "lc_628", 198, 4),
   film(1, "lc_628", 221, 3),
   film(2, "lc_628", 252, 2),
   film(2, "lc_628", 259, 2.5, sfx="explosion_far"),
   film(3, "lc_628", 269, 3, sfx="ov/morse_code"),
   film(4, "lc_628", 272, 3),
   film(5, "lc_628", 306, 2),
   film(5, "convoy42", 254, 3),
   film(6, "convoy42", 290, 4),
   film(7, "lc_628", 76, 3),
   film(8, "lc_628", 148, 3),
   film(9, "lb_conv", 236, 4),
   film(10, "lc_628", 299, 3, stamp=["11:23 P.M."]),
   film(10, "lc_628", 307, 2),
   film(11, "lc_628", 36, 3),
   film(12, "lc_628", 44, 3),
   film(12, "lc_628", 56, 3),
   film(13, "lc_628", 28, 3)],
  "beats": [fbeat(10, (3, "lc_628", 303.5, "ov/ocean_waves"), (3, "lc_628", 17, None))]},

 {"title": "The Red Cross", "mode": "people", "stamp": ["13 SEPTEMBER"], "sentences": [
  "But on 13 September, at 1:25 in the morning, Hartenstein does not run: he radios for orders.",
  "He has sunk a ship with fifteen hundred Italian prisoners, and pulled ninety out of the water.",
  "His chief, Admiral Karl Dönitz, at once orders seven U-boats to the scene to pick up survivors.",
  "In Berlin, Hitler is furious, and orders the rescue abandoned.",
  "So Admiral Raeder sends only three submarines: U-506, U-507, and the Italian Cappellini.",
  "And he asks Vichy France to send warships from Dakar and the Ivory Coast.",
  "The French send a cruiser, the Gloire, and two sloops.",
  "Meanwhile, U-156 is crammed above and below decks with nearly 200 survivors, five of them women.",
  "Another 200 sit in four lifeboats on tow behind her.",
  "At 6 in the morning, Hartenstein broadcasts an uncoded message in English, to every ship in the area.",
  "The British in Freetown hear it, but they think it is a trick.",
  "And the message the Americans receive two days later says nothing about a German rescue.",
  "For two and a half days, U-156 stays on the surface.",
  "On 15 September, U-506 joins her, and then U-507 and the Cappellini.",
  "Four submarines, with hundreds of survivors on their decks, head for the African coast."],
  "shots": [
   film(1, "lc_628", 269.5, 2.5, stamp=["1:25 A.M."], sfx="ov/morse_code"),
   film(2, "lc_628", 273, 3),
   film(3, "lc_630", 368, 4, name="KARL DÖNITZ", role="COMMANDER OF THE U-BOATS"),
   pic(3, D_FR, zoom=1.1),
   pic(4, D_HITLER, zoom=1.15, x=0.5, y=0.35),
   pic(5, D_WILH, zoom=1.3, x=0.5, y=0.4),
   pic(5, CAPP),
   {"s": 6, "map": M_FRENCH},
   pic(7, GLOIRE, zoom=1.2, x=0.55, y=0.55),
   pic(8, RESCUE, zoom=1.0, note="NEARLY 200 SURVIVORS"),
   film(9, "lc_628", 23, 3),
   film(10, "lc_628", 268.5, 1.5),
   film(10, "lc_628", 270, 2.5),
   film(11, "lb_guard", 192, 4),
   film(12, "convoyair", 28, 4),
   film(13, "lc_628", 36.5, 2.5),
   film(13, "lc_628", 280, 3),
   film(14, "dl_858", 40, 4),
   film(15, "dl_air", 33, 4)],
  "beats": [
   quote(2, "Unfortunately with 1,500 Italian POWs; 90 fished out of the water so far. Request orders.",
         "WERNER HARTENSTEIN", "U-156 TO U-BOAT COMMAND, 13 SEPTEMBER 1942", (4.5, "lc_628", 269.2), (4.5, "lc_628", 272.2)),
   quote(10, "If any ship will assist the shipwrecked Laconia crew I will not attack her, providing I am not being attacked by ship or air force.",
         "WERNER HARTENSTEIN", "UNCODED, IN ENGLISH, 13 SEPTEMBER 1942", (4.5, "lc_628", 12.2), (4.5, "lc_628", 23.3))]},

 {"title": "Ascension", "mode": "action", "stamp": ["16 SEPTEMBER"], "sentences": [
  "But at 11:25 a.m. on 16 September, an American B-24 Liberator finds U-156.",
  "It flies from a secret airbase on Ascension Island.",
  "A Red Cross flag is draped across the U-boat's gun deck.",
  "Hartenstein signals the plane in Morse code and in English, asking for help.",
  "Then a British officer on the submarine sends his own message.",
  "The pilot, Lieutenant James Harden, does not answer, turns away, and calls his base.",
  "The senior officer on duty, Captain Robert Richardson, gives the order: sink the sub.",
  "Richardson will say he did not know it was a Red Cross rescue.",
  "He believes the rules of war do not let a combat ship fly the Red Cross flag.",
  "And he fears the U-boat will find his secret airfield, a vital air route to the British in Egypt and the Soviets in Russia.",
  "At 12:32, Harden comes back and attacks with bombs and depth charges.",
  "One lands among the lifeboats on tow, and kills dozens of survivors.",
  "Hartenstein casts the lifeboats adrift, and orders everyone on his deck into the sea.",
  "He dives slowly, to give them a chance to get clear.",
  "Of about fifty British civilians on his deck, a survivor counts only six others who reach the boats and live.",
  "The bomber crew report that they have sunk U-156."],
  "shots": [
   pic(1, B24M, zoom=1.15, x=0.5, y=0.45),
   film(1, "dl_air", 98, 3),
   pic(2, ROUTE, card=True, note="ASCENSION ISLAND"),
   pic(3, RESCUE, zoom=1.5, x=0.3, y=0.6),
   film(4, "lc_628", 28.5, 2.5),
   film(4, "lc_628", 270.5, 2.5, sfx="ov/morse_code"),
   film(5, "lc_628", 36, 2.5),
   pic(6, B24ASW, zoom=1.1),
   film(6, "dl_air", 121, 3),
   pic(7, RICH, zoom=1.2, x=0.5, y=0.35, name="ROBERT C. RICHARDSON III", role="CAPTAIN, ASCENSION ISLAND"),
   film(8, "pby", 185, 4),
   film(9, "pby", 200, 4),
   film(10, "pby", 250, 4),
   pic(11, B24F, zoom=1.2, x=0.45, y=0.5, stamp=["12:32 P.M."]),
   film(11, "subbomb", 22, 3, sfx="explosion_far"),
   film(12, "subbomb", 32, 3),
   film(12, "depth", 52, 3),
   film(13, "subbomb", 38, 3),
   film(14, "lc_628", 100, 4),
   film(15, "lc_628", 17, 3),
   film(15, "lc_628", 20, 3),
   film(16, "dl_air", 145, 4)],
  "beats": [
   quote(5, "RAF officer speaking from German submarine, Laconia survivors on board, soldiers, civilians, women, children.",
         "A BRITISH OFFICER", "SIGNAL FROM U-156 TO THE B-24, 16 SEPTEMBER 1942", (4.5, "dl_air", 40), (4.5, "lc_628", 37)),
   fbeat(13, (3.5, "subbomb", 16.5, "explosion_far"), (3, "depth", 52.5, None))]},

 {"title": "Lifeboat Nine", "mode": "people", "stamp": ["AFRICA"], "sentences": [
  "But two of the lifeboats do not wait for the French ships: they set out for Africa.",
  "One of them starts with 68 people, among them two women.",
  "One is Doris Hawkins, a missionary nurse, going home to England after five years in Palestine.",
  "In the sinking, she lost the baby in her care, fourteen-month-old Sally, when their boat overturned.",
  "Twenty-seven days later, her lifeboat comes ashore on the coast of Liberia.",
  "Of the 68, only 16 are still alive.",
  "The other boat is found by a British trawler after forty days at sea, with four of its fifty-two still alive.",
  "Meanwhile, the other submarines go on rescuing.",
  "U-507 has 491 survivors on board, women and children among them.",
  "Headquarters orders them to cast the British and Polish survivors adrift.",
  "The commanders choose not to.",
  "On 17 September, Harden's B-24 finds U-506, with 151 survivors on board, and attacks her too.",
  "U-506 crash dives, and the bombs do no damage.",
  "That afternoon, the Gloire and the Annamite meet the U-boats, and take the survivors aboard.",
  "In Casablanca, the British survivors give the captain of the Cappellini a letter.",
  "Of the 2,741 people on the Laconia, 1,658 are dead.",
  "And 1,394 of the dead are Italian prisoners of war."],
  "shots": [
   film(1, "lc_628", 280, 3),
   film(1, "lc_628", 17.5, 2.5),
   film(2, "lc_628", 20, 4, note="68 PEOPLE"),
   film(3, "convoy42", 304, 4, name="DORIS HAWKINS", role="MISSIONARY NURSE"),
   film(4, "lc_628", 108, 4),
   film(5, "convoy42", 314, 4, note="27 DAYS"),
   film(6, "lc_628", 280.5, 3),
   film(7, "convoy42", 160, 4),
   film(8, "dl_858", 268, 4),
   film(9, "dl_cape", 24, 4, note="491 SURVIVORS"),
   film(10, "lc_628", 269.8, 3),
   film(11, "lc_628", 196, 3),
   film(12, "subbomb", 10, 3),
   pic(12, U507, zoom=1.0),
   film(13, "lc_628", 96, 4),
   pic(14, GLOIRE2, zoom=1.25, x=0.5, y=0.5),
   pic(15, CAPP, zoom=1.0),
   film(15, "lc_630", 528, 4),
   pic(16, POW1, zoom=1.4, x=0.4, y=0.5, note="1,658 DEAD"),
   pic(17, POW2, zoom=1.35, x=0.55, y=0.5)],
  "beats": [
   quote(4, "It is impossible to imagine why I should have been chosen to survive when so many did not.",
         "DORIS HAWKINS", "SURVIVOR, LIFEBOAT 9", (4.5, "lc_628", 13), (4.5, "lc_628", 281)),
   quote(15, "wish to express to you our deepest and sincerest gratitude for all you have done.",
         "COLONEL BALDWIN", "FOR THE BRITISH SURVIVORS, CASABLANCA", (5, CAPP, 0), (4, "lc_630", 532))]},

 {"title": "Triton Null", "mode": "people", "stamp": ["17 SEPTEMBER"], "sentences": [
  "But on 17 September, while the rescue is still going on, Dönitz sends a new order to every U-boat.",
  "It is called Triton Null, and it will be known as the Laconia Order.",
  "From now on, U-boats must not rescue survivors: they are to be left in the sea.",
  "And it ends with two words: be harsh.",
  "Until now, U-boats often gave survivors food, water, and a compass bearing to the nearest land.",
  "Now Dönitz forbids it, and unrestricted submarine warfare rules the rest of the war.",
  "The same day, Hartenstein is awarded the Knight's Cross of the Iron Cross.",
  "He gives every man in his crew a bottle of beer.",
  "In America, the B-24's crew are also given medals, for sinking U-156.",
  "In fact, they have sunk two lifeboats.",
  "Neither the pilots nor their commander are investigated or punished.",
  "And the U.S. military quietly forgets the matter."],
  "shots": [
   pic(1, D_PORT, zoom=1.0, x=0.5, y=0.3),
   film(1, "lc_628", 268.5, 2.5),
   pic(2, D_U94, zoom=1.1, note="TRITON NULL"),
   film(3, "lc_628", 12.5, 3),
   film(4, "lc_628", 273.5, 3),
   film(5, "lc_628", 84, 4),
   film(6, "lc_628", 100.5, 3),
   film(6, "depth", 62, 3),
   film(7, "lc_630", 548, 4),
   film(8, "lc_628", 80, 4),
   pic(9, B24F, zoom=1.0, note="MEDALS"),
   film(10, "lc_628", 17, 3),
   pic(11, RICH, zoom=1.0),
   film(12, "convoyair", 110, 4)],
  "beats": [
   quote(3, "Rescue contradicts the most basic demands of the war: the destruction of hostile ships and their crews.",
         "KARL DÖNITZ", "THE LACONIA ORDER, 17 SEPTEMBER 1942", (5, D_FR, 0), (4.5, "lc_630", 389))]},

 {"title": "Nuremberg", "mode": "people", "stamp": ["NUREMBERG"], "sentences": [
  "But in 1946, at Nuremberg, the Laconia Order comes back.",
  "Dönitz is on trial for war crimes, and the order is the centrepiece of the case against him.",
  "His lawyer, the naval judge Otto Kranzbühler, comes to court in his full navy uniform.",
  "And the order lets the defence tell, at length, how often U-boat men acted with humanity.",
  "Dönitz says the order was a direct result of the American attack on a rescue.",
  "Then come written answers from an American admiral, Chester Nimitz.",
  "Nimitz states that the U.S. Navy waged unrestricted submarine warfare against Japan from the very first day.",
  "The judges find the orders undoubtedly ambiguous, deserving the strongest censure.",
  "Dönitz is convicted on that count, but his sentence is not based on it.",
  "He serves ten years in Spandau Prison.",
  "No American is ever tried for the attack on the rescue."],
  "shots": [
   film(1, "kl_plea", 162.5, 4),
   pic(2, DOCK1, zoom=1.2, x=0.5, y=0.45),
   film(2, "kl_plea", 200, 3),
   pic(3, KRANZ, zoom=1.2, x=0.5, y=0.35, name="OTTO KRANZBÜHLER", role="DÖNITZ'S DEFENCE LAWYER"),
   film(4, "kl_plea", 214, 4),
   pic(5, DOCK2, zoom=1.3, x=0.5, y=0.5),
   pic(6, NIMITZ, zoom=1.15, x=0.5, y=0.3, name="CHESTER W. NIMITZ", role="FLEET ADMIRAL, U.S. NAVY"),
   film(7, "wg_silent", 84, 4),
   film(8, "kl_sent", 108.5, 4),
   film(9, "kl_sent", 132, 4),
   pic(10, D_PORT, zoom=1.3, x=0.5, y=0.25, note="10 YEARS"),
   film(11, "kl_sent", 188.5, 4)],
  "beats": [
   quote(8, "The orders were undoubtedly ambiguous and deserve the strongest censure.",
         "THE INTERNATIONAL MILITARY TRIBUNAL", "JUDGMENT ON DÖNITZ, 1946", (4.5, "kl_sent", 372), (4, DOCK1, 0))]},

 {"title": "The Last Patrol", "mode": "action", "stamp": ["BARBADOS"], "sentences": [
  "But Hartenstein never sees any of it: on 8 March 1943, east of Barbados, an American Catalina finds U-156.",
  "Four depth charges break her in two.",
  "At least eleven men are seen swimming, and the Americans drop two rubber rafts and rations.",
  "Five men reach one of the rafts.",
  "A destroyer comes from Trinidad, but the search finds no one.",
  "Hartenstein and his whole crew are lost.",
  "After Laconia, Churchill orders that no transport may carry more than 500 prisoners.",
  "Decades later, a U.S. Navy study of the law calls the attack on the rescue prima facie a war crime.",
  "In four days, one U-boat sinks a ship, saves her people, and is bombed for saving them.",
  "After that, the order is clear: the survivors are left to the sea."],
  "shots": [
   film(1, "pby", 120, 4),
   pic(1, PBYCREW, zoom=1.15, x=0.5, y=0.45),
   film(2, "depth", 74, 3, sfx="explosion_far"),
   film(2, "subbomb", 44, 3),
   film(3, "pby", 285, 4),
   film(4, "lc_628", 22, 3),
   film(5, "lb_guard", 360, 4),
   film(6, "lc_628", 108.5, 3),
   film(7, "convoy42", 232, 4, note="500 PRISONERS"),
   film(8, "convoyair", 52, 4),
   pic(9, RESCUE, zoom=1.0),
   film(10, "lc_628", 12, 3),
   film(10, "lc_628", 281.5, 3)],
  "beats": [
   quote(8, "The conduct of the aircraft commander appears to be entirely inexcusable since he must have observed the rescue operation.",
         "U.S. NAVAL WAR COLLEGE", "INTERNATIONAL LAW STUDIES, VOLUME 65", (5, "lc_628", 281), (4.5, "convoyair", 120))]},
]

FILMS = {
 "lc_628": {"url": IA + "1942-09-16-Die-Deutsche-Wochenschau-628/1942-09-16-DieDeutscheWochenschauNr.62819m08s720x544Auszug.mkv",
            "crop": "690:388:15:75", "mono": True,
            "credit": "Die Deutsche Wochenschau 628 (16 September 1942) (public domain in the US, via Internet Archive)"},
 "lc_630": {"url": IA + "1942-09-30-Die-Deutsche-Wochenschau-630/1942-09-30-DieDeutscheWochenschauNr.63018m38s720x544.mkv",
            "crop": "690:388:15:75", "mono": True,
            "credit": "Die Deutsche Wochenschau 630 (30 September 1942) (public domain in the US, via Internet Archive)"},
}
FILMS.update(films_from("uboat", "convoy42", "convoyair", "depth", "subbomb"))
FILMS.update(films_from("deadlight", "dl_air", "dl_858", "dl_cape"))
FILMS.update(films_from("liberty", "lb_conv", "lb_guard"))
FILMS.update(films_from("indianapolis", "pby"))
FILMS.update(films_from("kelley", "kl_plea", "kl_sent"))
FILMS.update(films_from("gustloff", "wg_silent"))

STORY = {
 "priority": 10,
 "format": "story",
 "voice": "andrii",
 "intro_beats": True,
 "topic": "Laconia incident",
 "sources": ["Laconia incident", "RMS Laconia (1921)", "German submarine U-156 (1941)", "Werner Hartenstein",
             "Laconia Order", "Karl Dönitz", "Otto Kranzbühler", "German submarine U-506", "German submarine U-507",
             "Italian submarine Comandante Cappellini", "Robert C. Richardson III", "Consolidated B-24 Liberator"],
 "title": "The U-Boat Captain Who Rescued the People He Sank: The Laconia Incident",
 "question": "Was the Laconia Order a war crime, or the only answer to the bombing of a rescue?",
 "summary": ("On 12 September 1942 U-156 sank the British troopship Laconia off West Africa. Her commander, Werner "
             "Hartenstein, found two thousand people in the water, most of them Italian prisoners, and began a rescue "
             "under the Red Cross flag. Four days later an American B-24 from Ascension Island bombed the U-boat. "
             "The result was Dönitz's Laconia Order, which forbade U-boats to rescue survivors, and which came back "
             "to haunt the prosecution at Nuremberg."),
 "tags": ["Laconia incident", "RMS Laconia", "U-156", "Werner Hartenstein", "Laconia Order", "Karl Dönitz",
          "U-boat", "Red Cross", "B-24 Liberator", "Ascension Island", "Nuremberg trials", "Chester Nimitz",
          "Battle of the Atlantic", "sea disaster", "WW2 documentary", "World War 2", "history"],
 "pronounce": {"Dönitz": "Durr-nits", "Hartenstein": "Har-ten-shtine", "Laconia": "La-co-nia",
               "Korvettenkapitän": "Kor-vet-ten-kap-ee-tain", "Kranzbühler": "Krants-bue-ler",
               "Cappellini": "Cap-pel-lee-nee", "Gloire": "Glwar", "Annamite": "Anna-meet",
               "Saint-Nazaire": "San Na-zair", "Wallsend": "Walls-end", "Raeder": "Ray-der",
               "Triton Null": "Tree-ton Nool", "Spandau": "Shpan-dow", "Nimitz": "Nim-its",
               "U-156": "U one-fifty-six", "U-506": "U five-oh-six", "U-507": "U five-oh-seven",
               "B-24": "B twenty-four", "S-S-S": "S, S, S", "prima facie": "pry-ma fay-shee"},
 "films": FILMS,
 "period_audio": {
  "doenitz": {"file": "Doenitz Nuremberg Laconia 9 May 1946.mp3",
              "url": "https://catalog.archives.gov/medialz/mopix/238a/GENERALa/238-2311b.mp3",
              "speaker": "Karl Dönitz", "date": "9 MAY 1946",
              "credit": "Karl Dönitz questioned by Otto Kranzbühler at the Nuremberg trial, 9 May 1946: International Military Tribunal / NARA RG 238, 238.2311B (Wikimedia Commons via DPLA, public domain)",
              "text": "...mit der Entscheidung abschloss: Ich kann die Leute jetzt nicht ins Wasser setzen, ich mache weiter.",
              "excerpt": "200-260 s of NARA 238-2311b.mp3"}},
 "pre": [{"dur": 2.8, "film": "lc_628", "from": 299.0, "to": 301.8, "stamp": ["12 SEPTEMBER", "1942"], "sfx": "explosion_far"}],
 "tone": [D_PORT, D_FR, D_WILH, D_U94, D_HITLER, D_MIC, RICH, KRANZ],
 "whole": [ROUTE, PLIST],
 "thumb": {"file": RESCUE},
 "cover": {"layout": "nickname", "file": RESCUE, "file2": LAC, "grade": "tone", "x": 0.3, "y": 0.6, "zoom": 1.0,
           "y2": 0.45, "sub": "RED CROSS FLAG, THEN", "key": "BOMBED", "words": "U-156 · 16 SEPTEMBER 1942",
           "text": ["RED CROSS, THEN", "BOMBED"], "note": "a B-24 bombed U-156 during its Red Cross rescue",
           "variants": [
            {"layout": "split", "file": LAC, "file2": RESCUE, "grade": "ddcolor", "x": 0.42, "y": 0.42, "zoom": 1.25,
             "grade2": "mono", "x2": 0.3, "y2": 0.6, "plates": "RMS LACONIA|U-156 · 3 DAYS LATER",
             "words": "SUNK, THEN SAVED", "key": "", "sub": ""},
            {"layout": "arrow", "file": RESCUE, "grade": "mono", "words": "SAVED BY|THE U-BOAT", "key": "THE U-BOAT",
             "circle": [0.27, 0.62, 0.15, 0.23], "arrow": [0.62, 0.36, 0.43, 0.52], "sub": ""}]},
 "promos": [
  {"id": "laconia_order", "chapter": 4,
   "sentences": ["A German U-boat is rescuing survivors under a Red Cross flag.",
                 "An American bomber finds it, and calls its base.",
                 "The answer: sink the sub."],
   "shots": [film(1, "dl_air", 36, 4), film(2, "dl_air", 121, 4), film(3, "subbomb", 16, 5)],
   "top": "RED CROSS ON|A U-BOAT", "key": ["U-BOAT"],
   "cta": {"kind": "redacted", "line": "THE ORDER:", "hidden": "SINK THE SUB"}, "end": "WHAT WAS THE ORDER?",
   "name": "A U-boat Rescued 400 Survivors. Then America Bombed It. (Laconia, 1942)"},
  {"id": "laconia_lifeboat", "chapter": 5,
   "sentences": ["Sixty-eight people drift in one lifeboat on the Atlantic.",
                 "They set out for Africa on their own.",
                 "Twenty-seven days later, the survivors are counted: sixteen."],
   "shots": [film(1, "lc_628", 17, 4), film(2, "lc_628", 280, 4), film(3, "convoy42", 314, 5)],
   "top": "27 DAYS IN|A LIFEBOAT", "key": ["LIFEBOAT"],
   "cta": {"kind": "number", "big": "27", "line": "DAYS ADRIFT. WHO SURVIVED?"}, "end": "WHO SURVIVED?",
   "name": "68 People, One Lifeboat, 27 Days: The Laconia Survivors"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "laconia.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
