"""The V-2 rocket, Dec 4 (Andrii, Dec 4: 'роби всі відео на власний вибір'; docs/plan/topics.md F1 The Entire History,
genre 1 Machines; Sat 5.12 21:00 London): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech
after sentence 1 = the United News narrator (OWI, September 1944: 'The battle of London is over. The German flying bomb
sites in northern France and Belgium have been captured') - no free recording of a KNOWN person about the V-2 exists
(work/v2/research.md; the Tiger used the Wochenschau narrator the same way); a second period voice in 'Prisoners of
Peace' (Universal Newsreel, November 1946: 'This giant engine of destruction designed by Hitler...'). One open
question (how does the man behind it help send Americans to the Moon? answered in the last two chapters).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt).
Films (seconds from 4-second contact sheets work/v2/s*.jpg): NARA 242-P-43 (seized German A-4 test film, 1080p; its
dial overlay bottom right from 132 to ~500 s is avoided), 'Hitler's Secret Weapons' (Air Materiel Command compilation of
captured German film), NARA ADC-10039 (US Army V-2 tests + Paperclip scientists, 1946), United News Sept 1944 (NARA
39136), Universal Newsreel 21 Nov 1946 (White Sands). No film of a V-2 strike in London or Antwerp exists free:
photos (IWM / US Army, PD) + the 1944 United News London damage shots (no injured people: 224-236, 244-252, 276-296).
Run: python tools/stories/v2_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
BA = "Bundesarchiv "

# pictures (Wikimedia Commons; Bundesarchiv CC BY-SA 3.0 de, the rest PD)
P_LAUNCH = BA + "Bild 141-1880, Peenemünde, Start einer V2.jpg"
P_PATH = BA + "Bild 141-1875A, Peenemünde, V2 auf Abschussbahn.jpg"
P_TRANS = BA + "Bild 141-1875B, Peenemünde, V2 bei Transport.jpg"
P_START = BA + "RH8II Bild-B0790-42 BSM, Peenemünde, Raketenstart.jpg"
P_START2 = BA + "RH8II Bild-B0791-42 BSM, Peenemünde, Raketenstart.jpg"
P_PREP = BA + "RH8II Bild-B1973-44, Peenemünde, V2 Startvorbereitungen.jpg"
P_RAMP = BA + "RH8II Bild-B2054-44, Peenemünde, Raketenrampe mit V2.jpg"
P_CRASH = BA + "RH8II Bild-B1976-44, Peenemünde, Raketenabsturz.jpg"
P_WORK = BA + "RH8II Bild-B0259-43 BSM, Peenemünde, Zwangsarbeiter.jpg"
P_IWM = "Peenemünde aerial reconnaissance photo June 23, 1943 (IWM C 4782).jpg"
P_TS7 = "1943-06-26 Peenemuende Test Stand VII.jpg"
P_TS7B = "Peenemunde test stand VII.jpg"
P_MEILLER = "V-2 Rocket On Meillerwagen.jpg"
P_SURR = "Magnus von Braun.jpg"
P_GROUP = "Dornberger-Axster-von Braun (jha).jpg"
P_BLISS = "Project Paperclip Team at Fort Bliss.jpg"
P_TUNNEL = "Mittelwerk V-2 complex tunnel.jpg"
P_DORA = "Mittelbau Dora.jpg"
P_LAST = "Damage Caused by V2 Rocket Attacks in Britain, 1945 HU88803.jpg"
P_ILFORD = ("The damage caused by a German V-2 rocket which exploded at the junction of Wanstead Park Road and Endsleigh "
            "Gardens in Cranbrook, Ilford, on 8 March 1945. CH15108.jpg")
P_AERIAL = "Bomb Damage in London, England, April 1945 CH15111.jpg"
P_FLAG = ("A British Flag lies among the rubble of homes smashed by the Camberwell Road Rocket explosion. V-bomb damage, "
          "London... - NARA - 540067.tif")
KAMMLER = "Hans Kammler.jpg"
ANTW = ("SC 329956 - Long shot showing damage caused when German V-2 landed at Lombaard Vest and Randstraat, in Antwerp, "
        "Belgium. 29 December, 1944. (52593566006).jpg")
APOLLO = "Apollo 11 Launch - GPN-2000-000630.jpg"
SIC = "S-IC engines and Von Braun.jpg"
EXPL = "Explorer 1 conference 1958.jpg"
WVB60 = "Wernher von Braun 1960.jpg"
RASTEN = BA + "Bild 101III-Reprich-012-08, Wolfschanze, Hitler, Ley, Porsche und Göring.jpg"
CHURCH = "Winston Churchill As Prime Minister 1940-1945 MH26392.jpg"
PEEN41 = BA + "Bild 146-1978-Anh.024-03, Peenemünde, Dornberger, Olbricht, Brandt, v. Braun.jpg"
PEEN41B = BA + "Bild 146-1978-Anh.030-02, Peenemünde, Dornberger, Olbricht, Brandt, v. Braun.jpg"
LEEB = BA + "Bild 146-1978-Anh.024-02, Peenemünde, Leeb, Todt, Lübke, Dornberger.jpg"
REUTTE = "Wernher and Magnus von Braun in Reutte, Tirol.jpeg"
HU_BLISS = "The Career of the German Rocket Scientist, Wernher Von Braun, c 1930 - 1946 HU33894.jpg"

UN_SRC = "UNITED NEWS · SEPTEMBER 1944 · 'THE BATTLE OF LONDON IS OVER.'"
UNI_SRC = "UNIVERSAL NEWSREEL · WHITE SANDS, NOVEMBER 1946"

M_WEST = {"places": [{"label": "THE HAGUE", "lat": 52.08, "lon": 4.31, "side": "red"},
                     {"label": "LONDON", "lat": 51.51, "lon": -0.13, "side": "blue"},
                     {"label": "ANTWERP", "lat": 51.22, "lon": 4.40, "side": "blue"},
                     {"label": "PEENEMÜNDE", "lat": 54.14, "lon": 13.77, "side": "red"}],
          "routes": [[0, 1, "red", 0.2]], "pad": 3}
M_ANTW = {"places": [{"label": "THE HAGUE", "lat": 52.08, "lon": 4.31, "side": "red"},
                     {"label": "ANTWERP", "lat": 51.22, "lon": 4.40, "side": "blue"},
                     {"label": "LIÈGE", "lat": 50.63, "lon": 5.57, "side": "blue"},
                     {"label": "LONDON", "lat": 51.51, "lon": -0.13, "side": "blue"}],
          "routes": [[0, 1, "red", 0.15], [0, 2, "red", 0.2]], "pad": 2}
M_USA = {"places": [{"label": "FORT BLISS", "lat": 31.81, "lon": -106.42, "side": "blue"},
                    {"label": "WHITE SANDS", "lat": 32.38, "lon": -106.48, "side": "blue"},
                    {"label": "LAS CRUCES", "lat": 32.31, "lon": -106.78, "side": "blue"},
                    {"label": "HUNTSVILLE", "lat": 34.73, "lon": -86.59, "side": "blue"}],
         "routes": [[0, 3, "blue", 0.2]], "pad": 4}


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
  "At 6:43 in the evening, a rocket falls out of the sky onto Staveley Road, in Chiswick, west London.",
  "It kills three people, and nobody hears it coming, because it falls faster than the speed of sound.",
  "It is the V-2, the world's first ballistic missile, and behind it is a young German engineer, Wernher von Braun.",
  "Twenty-five years later, the same man will help send Americans to the Moon. How?",
  "And it all begins with a club of young dreamers in Berlin."],
  "shots": [
   film(1, "v2_hsw", 496, 3, stamp=["CHISWICK"]),
   film(1, "v2_un44", 276, 3, sfx="explosion_massive"),
   film(2, "v2_un44", 224, 3),
   film(2, "v2_peen", 296, 3),
   pic(3, P_LAUNCH, zoom=1.0, note="THE V-2"),
   pic(3, P_GROUP, reveal=[0.55, 0.2], name="WERNHER VON BRAUN", role="ROCKET ENGINEER"),
   pic(4, APOLLO, zoom=1.15, x=0.5, y=0.4),
   film(4, "v2_ws46", 54, 3),
   film(5, "v2_peen", 80, 3)],
  "beats": [{"after": 1, "audio": {"src": "un44", "from": 5.75, "to": 11.95}, "source": UN_SRC, "shots": [
   {"dur": 3.2, "film": "v2_un44", "from": 44, "to": 47.2, "source": UN_SRC},
   {"dur": 3.0, "film": "v2_un44", "from": 48.5, "to": 51.5, "source": UN_SRC}]}]},

 {"title": "The Rocket Club", "mode": "people", "stamp": ["BERLIN"], "sentences": [
  "But in Berlin in 1930, the rocket is still a dream of space travel, not a weapon.",
  "A student, Wernher von Braun, joins the Spaceflight Society, a club of amateurs who build and fire small rockets.",
  "Since he was a boy, his dream is to dedicate his life to space travel.",
  "In 1932, the German Army comes looking for rocket men.",
  "An artillery captain, Walter Dornberger, arranges a research grant for von Braun, at the Army's test site at Kummersdorf.",
  "On 1 October 1932, von Braun leaves the club to join the Army's secret programme.",
  "He is told plainly that the project is meant to build military weapons.",
  "The Army even pays for his physics doctorate, as cover for the classified work.",
  "In May 1937, Dornberger and his ninety-man team move to a new base on the Baltic coast, at Peenemünde.",
  "The same year, von Braun is pressured to join the Nazi Party, and he does.",
  "At Peenemünde, his team designs a far bigger rocket, called the A-4.",
  "It will fly faster than sound, steered by gyroscopes and by graphite vanes in its own exhaust."],
  "shots": [
   film(1, "v2_peen", 296.5, 2.5),
   pic(1, P_START2, zoom=1.0),
   pic(2, PEEN41, zoom=1.5, x=0.6, y=0.35),
   film(3, "v2_hsw", 388, 4),
   pic(4, LEEB, zoom=1.1, x=0.6, y=0.4),
   film(5, "v2_hsw", 400, 4),
   film(6, "v2_hsw", 404, 4),
   film(7, "v2_peen", 308, 4),
   film(8, "v2_hsw", 120, 4, stamp=["PEENEMÜNDE"]),
   film(8, "v2_hsw", 140, 3),
   film(9, "v2_hsw", 148, 4),
   pic(10, P_TRANS, zoom=1.15, x=0.45, y=0.5),
   film(10, "v2_hsw", 368, 3),
   film(11, "v2_hsw", 240, 4),
   film(11, "v2_hsw", 252, 3)]},

 {"title": "A New Era", "mode": "action", "stamp": ["3 OCTOBER"], "sentences": [
  "But the first test rockets fail, and only on 3 October 1942 does one fly as planned.",
  "The rocket, V-4, climbs to a height of 84.5 kilometres.",
  "That day, Dornberger tells the men of Peenemünde what they have done.",
  "But in Berlin, Hitler does not believe in the rocket.",
  "Then, on 22 December 1942, he signs the order for mass production.",
  "In July 1943, von Braun and Dornberger fly to Hitler's headquarters, the Wolfsschanze.",
  "There, Hitler watches a colour film of the October launch, with von Braun narrating.",
  "And then he apologises to Dornberger.",
  "Soon after, Hitler personally makes von Braun a professor.",
  "The rocket now gets a new name for propaganda: Vengeance Weapon 2, the V-2."],
  "shots": [
   film(1, "v2_peen", 12, 3),
   pic(1, P_CRASH, zoom=1.2, trim=[0, 0, 0, 0.07], x=0.5, y=0.55),
   film(1, "v2_peen", 40, 3, sfx="explosion_far"),
   film(2, "v2_peen", 48, 4, note="84.5 KILOMETRES"),
   film(2, "v2_peen", 60, 3),
   pic(3, P_PATH, zoom=1.15, x=0.45, y=0.45),
   film(4, "v2_hsw", 408, 4),
   pic(5, RASTEN, zoom=1.2, x=0.3, y=0.4),
   film(6, "v2_peen", 64, 3),
   film(7, "v2_peen", 78, 3),
   film(7, "v2_peen", 87, 3, sfx="explosion_far"),
   film(7, "v2_peen", 92, 3),
   film(8, "v2_hsw", 412, 3),
   pic(9, PEEN41B, zoom=1.3, x=0.5, y=0.35),
   film(10, "v2_peen", 236, 3.5),
   film(10, "v2_peen", 240, 3, note="V-2")],
  "beats": [
   quote(3, "This third day of October, 1942, is the first of a new era in transportation, that of space travel...",
         "WALTER DORNBERGER", "PEENEMÜNDE, 3 OCTOBER 1942", (4.5, "v2_peen", 64), (4.5, "v2_peen", 97)),
   quote(8, "The second man is yourself. I never believed that your work would be successful.",
         "ADOLF HITLER", "TO WALTER DORNBERGER, WOLFSSCHANZE", (4.5, RASTEN, 0), (4, "v2_peen", 272))]},

 {"title": "Hydra", "mode": "action", "stamp": ["17 AUGUST"], "sentences": [
  "But the British have been watching, and on the night of 17 August 1943, they come for Peenemünde.",
  "Since April, RAF reconnaissance planes have photographed the base, and the rockets on it.",
  "The raid is Operation Hydra: 596 aircraft of Bomber Command.",
  "Group Captain John Searby commands it.",
  "For the first time, a master bomber circles over the target and directs the attack.",
  "But the first markers fall short, onto a camp of forced labourers at Trassenheide.",
  "At least five hundred enslaved workers are killed by British bombs.",
  "In Peenemünde, Walter Thiel, the chief engineer of rocket motors, dies in an air-raid trench.",
  "German night fighters arrive, and the British lose forty bombers and 215 aircrew.",
  "Afterwards, the Germans fake the damage, to fool the next spy plane.",
  "Dornberger writes that the real damage is surprisingly small.",
  "Test launches start again on 6 October.",
  "But the factory for the rockets is moved far away, into the Harz mountains, under the ground.",
  "And on 20 June 1944, a V-2 fired straight up becomes the first man-made object to reach space."],
  "shots": [
   film(1, "v2_hsw", 124, 4),
   pic(1, P_IWM, zoom=1.0, trim=[0, 0, 0.06, 0.06]),
   pic(2, P_TS7B, card=True, note="RAF PHOTO"),
   pic(2, P_TS7, zoom=1.2, x=0.4, y=0.45),
   film(3, "v2_hsw", 128, 4, note="596 AIRCRAFT"),
   film(4, "v2_hsw", 136, 4),
   film(5, "v2_hsw", 144, 4),
   film(6, "v2_hsw", 152, 4),
   pic(7, P_WORK, zoom=1.4, x=0.6, y=0.45, trim=[0, 0, 0, 0.07]),
   film(8, "v2_hsw", 300, 3, sfx="explosion_far"),
   pic(8, P_CRASH, zoom=1.0, trim=[0, 0, 0, 0.07]),
   film(9, "v2_hsw", 132, 4),
   pic(10, P_IWM, zoom=1.6, x=0.45, y=0.45, trim=[0, 0, 0.06, 0.06]),
   film(11, "v2_peen", 508, 4),
   film(11, "v2_peen", 519, 3, sfx="explosion_far"),
   film(12, "v2_hsw", 344, 4),
   film(12, "v2_hsw", 120, 3)],
  "beats": [
   quote(9, "We … climbed on to the roofs … and painted black and white lines to simulate charred beams.",
         "SIEGFRIED WINTER", "PEENEMÜNDE SCIENTIST", (4.5, "v2_hsw", 140), (4.5, P_TS7B, 0)),
   fbeat(8, (2.5, "v2_hsw", 436, "explosion_massive"), (2.5, "v2_hsw", 448, None), (2.5, "v2_hsw", 456, None))]},

 {"title": "The Tunnels", "mode": "people", "stamp": ["KOHNSTEIN"], "sentences": [
  "But the new factory, under a mountain called the Kohnstein, is built by prisoners.",
  "It is the Mittelwerk, the Central Works, dug deep underground to avoid Allied bombing.",
  "Its workers come from a concentration camp next to it: Mittelbau-Dora.",
  "The idea of using camp prisoners as slave labour comes from an SS general, Hans Kammler.",
  "As an engineer, Kammler has already built concentration camps, including Auschwitz.",
  "The factory has an order for twelve thousand rockets.",
  "About sixty thousand people pass through Mittelbau-Dora and its subcamps.",
  "An estimated 20,000 of them die, from exhaustion, cold, hunger, or disease.",
  "Three hundred and fifty are hanged, two hundred of them for sabotage.",
  "A British mission that visits the tunnels is told that 250 slave workers died there every day.",
  "After the war, von Braun will deny ever visiting the camp.",
  "But a French prisoner will state that von Braun stood by as prisoners were hanged.",
  "In the end, 5,789 rockets come out of the tunnels.",
  "And more people die building the V-2 than are killed by it as a weapon."],
  "shots": [
   pic(1, P_TUNNEL, zoom=1.3, x=0.45, y=0.45),
   film(1, "v2_hsw", 392, 3),
   pic(2, P_DORA, zoom=1.15, x=0.5, y=0.45, note="THE MITTELWERK"),
   pic(3, P_DORA, zoom=1.5, x=0.5, y=0.6),
   pic(4, KAMMLER, name="HANS KAMMLER", role="SS GENERAL"),
   film(5, "v2_hsw", 396, 4),
   pic(6, P_TRANS, zoom=1.0, note="12,000 ROCKETS"),
   film(7, "v2_hsw", 340, 4),
   pic(8, P_WORK, zoom=1.0, trim=[0, 0, 0, 0.07], note="20,000 DEAD"),
   film(9, "v2_hsw", 344, 4),
   pic(10, P_GROUP, zoom=1.8, x=0.55, y=0.22),
   film(11, "v2_adc", 92, 4),
   pic(12, P_MEILLER, zoom=1.1),
   film(12, "v2_hsw", 338.5, 3.5),
   pic(13, P_LAUNCH, zoom=1.4, x=0.5, y=0.3)]},

 {"title": "Flying Gas Mains", "mode": "action", "stamp": ["LONDON"], "sentences": [
  "But when the first V-2s fall on London in September 1944, the government says nothing.",
  "The rockets are fired from mobile launchers, trailers that hide among the trees around The Hague.",
  "To avoid panic, the British blame the explosions on defective gas mains.",
  "Londoners do not believe it, and start calling the V-2s flying gas mains.",
  "Only on 10 November does Churchill tell Parliament that England has been under rocket attack.",
  "There is no defence: the V-2 cannot be stopped once it is fired.",
  "And unlike the buzzing V-1 flying bomb, it gives no warning before impact.",
  "On 25 November, at 12:26, a V-2 hits a Woolworth's store in New Cross, south-east London.",
  "160 people are killed.",
  "So the Allies hunt the launchers instead.",
  "In March 1945, a raid on the rocket sites in The Hague misses, and kills 511 Dutch civilians.",
  "The last V-2s fall on 27 March 1945.",
  "One kills Ivy Millichamp, in her home in Orpington: the last civilian killed by the enemy on British soil.",
  "In London, V-2s kill an estimated 2,754 people."],
  "shots": [
   film(1, "v2_un44", 165.5, 3.5),
   pic(1, P_AERIAL, zoom=1.15, trim=[0, 0.05, 0.05, 0]),
   film(2, "v2_hsw", 338.5, 3.5),
   {"s": 2, "map": M_WEST},
   film(3, "v2_un44", 232, 4),
   film(4, "v2_un44", 244, 4),
   pic(5, CHURCH, zoom=1.2, x=0.5, y=0.35, name="WINSTON CHURCHILL", role="PRIME MINISTER"),
   film(6, "v2_hsw", 476, 4),
   film(7, "v2_un44", 276, 4, stamp=["12:26 P.M."]),
   film(8, "v2_un44", 284, 4, note="160 KILLED"),
   film(9, "v2_hsw", 342, 3),
   film(10, "v2_hsw", 512, 4),
   pic(11, P_LAST, zoom=1.1, label="LONDON · 27 MARCH 1945"),
   pic(12, P_ILFORD, zoom=1.2, x=0.5, y=0.5),
   pic(13, P_FLAG, zoom=1.0, x=0.5, y=0.6, note="2,754 KILLED")],
  "beats": [fbeat(8, (2.5, "v2_un44", 288, "explosion_far"), (2.5, "v2_un44", 292, None), (2.5, "v2_un44", 228, None))]},

 {"title": "Antwerp", "mode": "action", "stamp": ["ANTWERP"], "sentences": [
  "But from October 1944, the V-2s turn on a second city: Antwerp.",
  "Hitler hopes to hit the dock gates and put the port out of action.",
  "It never happens.",
  "On 16 December 1944, a V-2 strikes the roof of the crowded Cine Rex.",
  "567 people are killed: the worst loss of life from a single rocket in the war.",
  "In greater Antwerp, the V-weapons leave 1,736 dead.",
  "In all, more than 3,000 V-2s are launched, at London, Antwerp and Liège.",
  "Each V-2 costs as much to build as a high-performance fighter plane.",
  "The V-2 consumes a third of Germany's fuel alcohol.",
  "And for lack of explosives, some warheads are simply filled with concrete.",
  "Together, the V-weapons cost Germany almost as much effort as the Manhattan Project cost America.",
  "And yet, they have little material or strategic impact on the war."],
  "shots": [
   film(1, "v2_hsw", 472, 4),
   {"s": 1, "map": M_ANTW},
   film(2, "v2_hsw", 480, 3),
   film(3, "v2_hsw", 484, 3),
   pic(4, ANTW, zoom=1.15, x=0.5, y=0.5, stamp=["16 DECEMBER"]),
   film(5, "v2_un44", 248, 4, note="567 DEAD"),
   pic(6, ANTW, zoom=1.6, x=0.4, y=0.55),
   film(7, "v2_peen", 576, 4),
   film(7, "v2_peen", 587, 3, sfx="explosion_far"),
   film(7, "v2_peen", 600, 3),
   pic(8, P_PREP, zoom=1.15, trim=[0, 0, 0, 0.07]),
   pic(9, P_RAMP, zoom=1.0),
   film(10, "v2_peen", 638, 4)],
  "beats": [fbeat(5, (2.5, "v2_hsw", 508, "low_rumble"), (2.5, "v2_hsw", 516, None), (2.5, "v2_un44", 296, None))]},

 {"title": "Surrender", "mode": "people", "stamp": ["1945"], "sentences": [
  "But by early 1945, the Soviet Army is about 160 kilometres from Peenemünde.",
  "Von Braun asks his planning staff to decide how, and to whom, they should surrender.",
  "In March, his driver falls asleep at the wheel, and von Braun breaks his arm and shoulder.",
  "He insists on a cast, so that he can leave the hospital.",
  "For fear that the SS will destroy them, he has the blueprints hidden in an abandoned iron mine in the Harz mountains.",
  "In April, the SS moves about 450 of his specialists to Oberammergau, in the Bavarian Alps.",
  "The guards have orders to execute them, if they are about to fall into enemy hands.",
  "On 2 May 1945, von Braun's younger brother Magnus rides a bicycle up to an American private.",
  "He calls out in broken English.",
  "Dornberger, von Braun and five other men drive down from the mountains, and meet the Americans.",
  "The soldiers take them to the town of Reutte, in the Tyrol.",
  "The man who built the V-2 is now an American prisoner, his arm still in a cast."],
  "shots": [
   film(1, "v2_un44", 308, 4),
   film(1, "v2_hsw", 152, 3),
   pic(2, PEEN41B, zoom=1.0),
   film(2, "v2_adc", 96, 4),
   pic(3, P_SURR, zoom=1.6, x=0.6, y=0.35),
   pic(4, REUTTE, zoom=1.3, x=0.75, y=0.4),
   film(5, "v2_hsw", 404, 4),
   film(6, "v2_hsw", 400, 4),
   pic(7, REUTTE, zoom=1.5, x=0.15, y=0.35, name="MAGNUS VON BRAUN", role="WERNHER'S YOUNGER BROTHER"),
   film(8, "v2_un44", 312, 4),
   film(9, "v2_un44", 316, 3),
   film(10, "v2_adc", 20, 4),
   film(11, "v2_adc", 24, 4)],
  "beats": [
   quote(2, "We despise the French, we are mortally afraid of the Soviets, we do not believe the British can afford us. So that leaves the Americans.",
         "A PEENEMÜNDE ENGINEER", "ON THE CHOICE, 1945", (5, "v2_hsw", 408), (5, "v2_peen", 312)),
   quote(8, "My name is Magnus von Braun. My brother invented the V-2. We want to surrender.",
         "MAGNUS VON BRAUN", "TO A U.S. PRIVATE, 2 MAY 1945", (4.5, "v2_un44", 316), (4.5, "v2_adc", 28))]},

 {"title": "Prisoners of Peace", "mode": "action", "stamp": ["WHITE SANDS"], "sentences": [
  "But the Americans want the rockets too, and the V-2s go to White Sands, in New Mexico.",
  "More than 300 rail cars of engines, tanks and gyroscopes arrive at Las Cruces.",
  "The factory itself is in the Soviet zone, and the Americans leave it in June 1945.",
  "In Operation Paperclip, about 1,600 German scientists, engineers and technicians are moved to the United States.",
  "On 20 September 1945, the first seven technicians arrive in the United States.",
  "Von Braun's team goes to Fort Bliss, in Texas.",
  "They cannot leave the base without a military escort.",
  "So they half-jokingly call themselves Prisoners of Peace.",
  "Von Braun remarks that at Peenemünde they had been coddled, but here they are counting pennies.",
  "At White Sands, they assemble the captured V-2s and launch them for the U.S. Army.",
  "And now, the rocket climbs with a camera on board."],
  "shots": [
   film(1, "v2_adc", 28, 4),
   film(1, "v2_adc", 4, 3),
   {"s": 2, "map": M_USA},
   film(2, "v2_adc", 12, 4, note="300 RAIL CARS"),
   film(3, "v2_hsw", 344, 3),
   pic(4, P_BLISS, zoom=1.0, note="1,600 GERMANS"),
   film(4, "v2_adc", 248, 4),
   pic(5, HU_BLISS, zoom=1.0),
   film(6, "v2_adc", 272, 4),
   film(7, "v2_adc", 260, 4),
   film(8, "v2_adc", 268, 4),
   film(9, "v2_adc", 36, 3),
   film(9, "v2_adc", 40, 3),
   film(9, "v2_adc", 46, 4, sfx="explosion_far"),
   film(10, "v2_ws46", 8, 3),
   film(10, "v2_ws46", 14, 3)],
  "beats": [
   {"after": 9, "audio": {"src": "uni46", "from": 0.85, "to": 9.1}, "source": UNI_SRC, "shots": [
    {"dur": 4.0, "film": "v2_ws46", "from": 20, "to": 24, "source": UNI_SRC, "sfx": "explosion_far"},
    {"dur": 4.3, "film": "v2_ws46", "from": 24, "to": 28.3, "source": UNI_SRC}]}]},

 {"title": "The Moon", "mode": "people", "stamp": ["HUNTSVILLE"], "sentences": [
  "But the camera is only the beginning: in 1950, von Braun's team moves to Huntsville, Alabama.",
  "On 31 January 1958, his rockets launch the first American satellite, Explorer 1.",
  "In 1960, he becomes director of NASA's new Marshall Space Flight Center.",
  "He is the chief architect of the Saturn V, the rocket that sends Apollo to the Moon.",
  "On 16 July 1969, a Saturn V launches the crew of Apollo 11.",
  "Over the programme, Saturn V rockets carry six teams of astronauts to the surface of the Moon.",
  "After the landing, he argues for human missions to Mars in the 1980s.",
  "Von Braun dies in 1977.",
  "Some see him as a man who escaped justice, because America wanted to beat the Soviets.",
  "A curator at London's Science Museum puts it simply.",
  "The rocket built for London ends on the Moon."],
  "shots": [
   film(1, "v2_ws46", 72, 3),
   pic(1, WVB60, zoom=1.15, x=0.5, y=0.3),
   pic(2, EXPL, zoom=1.1, x=0.5, y=0.35, note="EXPLORER 1"),
   pic(3, WVB60, zoom=1.0, name="WERNHER VON BRAUN", role="DIRECTOR, MARSHALL SPACE FLIGHT CENTER"),
   pic(4, SIC, zoom=1.15, x=0.5, y=0.4),
   pic(5, APOLLO, zoom=1.0, stamp=["16 JULY 1969"]),
   pic(6, SIC, zoom=1.5, x=0.5, y=0.75),
   pic(7, EXPL, zoom=1.6, x=0.8, y=0.4),
   pic(8, P_SURR, zoom=1.3, x=0.55, y=0.35),
   film(9, "v2_ws46", 58, 3),
   film(10, "v2_peen", 288, 4),
   film(10, "v2_peen", 300, 3)],
  "beats": [
   quote(9, "We got to the Moon using V-2 technology but this was technology that was developed with massive resources, including some particularly grim ones.",
         "DOUG MILLARD", "SCIENCE MUSEUM, LONDON", (5, "v2_peen", 590), (5, "v2_peen", 604))]},
]


def insert(k, at, shots, n=1):
    """Sentences added after the first draft (check: words, Dec 4): shift chapter k's shots and beats from sentence
    `at` on by n and add the new sentences' shots."""
    c = C[k]
    for sh in c["shots"]:
        sh["s"] += n if sh["s"] >= at else 0
    for b in c.get("beats") or []:
        b["after"] += n if b["after"] >= at else 0
    c["shots"] = sorted(c["shots"] + shots, key=lambda x: x["s"])


insert(1, 3, [film(3, "v2_peen", 300, 3)])
insert(3, 4, [film(4, "v2_hsw", 128.5, 3)])
C[3]["shots"].append(film(14, "v2_peen", 44, 4, note="SPACE"))
insert(4, 10, [pic(10, P_TUNNEL, zoom=1.7, x=0.5, y=0.45, note="250 A DAY")])
insert(5, 7, [film(7, "v2_hsw", 496.5, 3)])
insert(6, 9, [film(9, "v2_hsw", 368, 3), film(10, "v2_hsw", 456, 3)], n=2)
insert(7, 5, [film(5, "v2_peen", 314, 3)])
insert(8, 5, [film(5, "v2_adc", 312, 4)])
C[8]["shots"] += [film(11, "v2_ws46", 52, 3), film(11, "v2_ws46", 57, 3)]
insert(9, 7, [film(7, "v2_ws46", 74, 3)])

FILMS = {
 "v2_peen": {"url": IA + "242-p-43/242-p-43.mp4", "mono": True,
             "credit": "A-4 Launching, Peenemünde (seized German film): NARA 242-P-43 (public domain, via Internet Archive)"},
 "v2_hsw": {"url": IA + "HitlersSecretWeapons/Hitlers%20Secret%20Weapons%20no%20sound.mp4", "mono": True,
            "crop": "640:360:0:55",
            "credit": "Hitler's Secret Weapons, Air Materiel Command (captured German film): US Air Force (public domain, via Internet Archive)"},
 "v2_adc": {"url": IA + "ADC-10039/ADC-10039.mp4", "mono": True,
            "credit": "U.S. Army Tests V-2 Rockets (1946): NARA ADC-10039 (public domain, via Internet Archive)"},
 "v2_un44": {"url": IA + "ARC-39136/ARC-39136.mp4", "mono": True,
             "credit": "United News, September 1944, 'Flying Bomb Defeated': Office of War Information / NARA 39136 (public domain, via Internet Archive)"},
 "v2_ws46": {"url": IA + "1946-11-21_White_Sands_NM_V-2_rocket/1946-11-21_White_Sands_NM_V-2_rocket.mp4", "mono": True,
             "crop": "640:360:0:60",
             "credit": "Universal Newsreel, 21 November 1946, White Sands V-2 rocket (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "entire", "voice": "andrii", "intro_beats": True,
 "topic": "V-2 rocket",
 "sources": ["V-2 rocket", "Wernher von Braun", "Walter Dornberger", "Peenemünde Army Research Center",
             "Operation Hydra (1943)", "Mittelwerk", "Operation Paperclip", "Operation Backfire (WWII)"],
 "title": "The ENTIRE History of the V-2 Rocket in {N} Minutes",
 "question": "Should Wernher von Braun be remembered for the Moon, or for the tunnels of the Mittelwerk?",
 "summary": ("From a rocket club in Berlin and the first flight at Peenemünde to Operation Hydra, the slave tunnels of "
             "the Mittelwerk, the 'flying gas mains' of London, the Cine Rex in Antwerp, Operation Paperclip and the "
             "Saturn V, this is the whole story of the V-2 rocket, the world's first ballistic missile, told with "
             "archive film and the newsreels of 1944 and 1946."),
 "tags": ["V-2 rocket", "V2", "Wernher von Braun", "Peenemünde", "Walter Dornberger", "Operation Hydra", "Mittelwerk",
          "Mittelbau-Dora", "Operation Paperclip", "vengeance weapon", "Blitz", "Antwerp", "Saturn V", "Apollo 11",
          "WW2 history", "WW2 documentary", "world war 2"],
 "pronounce": {"Peenemünde": "Pay-ne-mun-de", "Dornberger": "Dorn-ber-ger", "Kummersdorf": "Koo-mers-dorf",
               "Wolfsschanze": "Volfs-shan-tse", "Trassenheide": "Trass-en-hy-de", "Thiel": "Teel",
               "Kohnstein": "Kone-shtine", "Mittelwerk": "Mittel-verk", "Mittelbau-Dora": "Mittel-bow Dora",
               "Kammler": "Kam-ler", "Reichsmarks": "Rikes-marks", "Oberammergau": "Oh-ber-ammer-gow",
               "Reutte": "Roy-te", "Millichamp": "Milli-champ", "Liège": "Lee-ezh", "Cine Rex": "See-nay Rex",
               "Chiswick": "Chiz-ick", "Staveley": "Stave-lee", "Orpington": "Or-ping-ton", "Millard": "Mill-ard",
               "Staveley Road": "Stave-lee Road", "V-2": "V two", "V-4": "V four", "A-4": "A four",
               "Saturn V": "Saturn Five", "Saturn Vs": "Saturn Fives", "Woolworth's": "Wool-worths"},
 "films": FILMS,
 "period_audio": {
  "un44": {"file": "United News Flying Bomb Defeated September 1944.mp3",
           "speaker": "United News narrator (Office of War Information)", "date": "SEPTEMBER 1944",
           "credit": "United News, September 1944, 'Flying Bomb Defeated': Office of War Information / NARA 39136 (public domain, via Internet Archive)",
           "text": "The battle of London is over. The German flying bomb sites in northern France and Belgium have been captured.",
           "excerpt": "30-50 s of ARC-39136.mp4"},
  "uni46": {"file": "Universal Newsreel White Sands November 1946.mp3",
            "speaker": "Universal Newsreel narrator", "date": "NOVEMBER 1946",
            "credit": "Universal Newsreel, 21 November 1946, White Sands V-2 rocket (public domain, via Internet Archive)",
            "text": "This giant engine of destruction, designed by Hitler to annihilate Allied nations, now serves the worthy cause of peacetime research.",
            "excerpt": "69-80 s of 1946-11-21_White_Sands_NM_V-2_rocket.mp4"}},
 "pre": [{"dur": 2.8, "film": "v2_peen", "from": 288.5, "to": 291.3, "stamp": ["8 SEPTEMBER", "1944"], "sfx": "explosion_far"}],
 "whole": [KAMMLER, P_TS7B, P_LAUNCH],
 "tone": [P_GROUP, P_SURR, KAMMLER, CHURCH, RASTEN, PEEN41, PEEN41B, LEEB, REUTTE],
 "trims": {P_IWM: [0, 0, 0.06, 0.06]},
 "thumb": {"file": P_LAUNCH},
 "cover": {"file": P_PATH, "x": 0.62, "y": 0.5, "zoom": 1.0, "color": False,
           "text": ["HISTORY OF THE", "V-2 ROCKET", "IN {N} MINUTES"], "key": ["V-2", "ROCKET"], "sizes": [96, 150, 96],
           "mono": True},
 "promos": [
  {"id": "v2_hitler", "chapter": 2,
   "sentences": ["Hitler does not believe in the rocket.",
                 "Then von Braun flies to his headquarters, with a film of the first launch.",
                 "Hitler watches it, and turns to Dornberger: he apologises."],
   "shots": [pic(1, RASTEN, zoom=1.2, x=0.3, y=0.4), film(2, "v2_peen", 79, 4), film(3, "v2_peen", 87, 5)],
   "top": "HITLER DID NOT|BELIEVE IN THE V-2", "key": ["V-2"],
   "cta": {"kind": "redacted", "line": "THEN HITLER", "hidden": "APOLOGISED"}, "end": "WHAT DID HITLER SAY?",
   "name": "Hitler Didn't Believe in the V-2. Then He Saw One Film."},
  {"id": "v2_tunnels", "chapter": 4,
   "sentences": ["The world's first ballistic missile is built inside a mountain.",
                 "The workers are prisoners of a concentration camp.",
                 "And the cost is counted in lives: more die building it than it ever kills."],
   "shots": [pic(1, P_TUNNEL, zoom=1.2), pic(2, P_DORA, zoom=1.2), film(3, "v2_hsw", 340, 5)],
   "top": "THE V-2'S|HIDDEN COST", "key": ["V-2'S"],
   "cta": {"kind": "number", "big": "20,000", "line": "DEAD IN THE TUNNELS. WHO BUILT IT?"}, "end": "WHO BUILT IT?",
   "name": "The V-2 Rocket Killed More People in Its Factory Than in London"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "v2.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
