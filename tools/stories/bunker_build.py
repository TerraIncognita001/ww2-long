"""What Happened to the People in Hitler's Bunker (Dec 24, written by Claude): F4, the audience of 'How Every Major Nazi
Leader Died' (8,386 views). Not the leaders this time: the cook, the secretaries, the chauffeur, the pilot, the valet, the
telephone operator. Facts: the full Wikipedia articles in STORY['sources'] (sources/*.txt). No deaths described, no bodies.
Writes stories/long/bunker.json"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
BA = "Bundesarchiv Bild "
B145 = "Bundesarchiv B 145 Bild-"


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


def paper(after, *pages):
    return {"after": after, "shots": [{"dur": 4.5, "file": f, "focus": fo, "sfx": "typewriter"} for f, fo in pages]}


def silent(after, *shots):
    return {"after": after, "shots": [one(d, f, x) | ({"sfx": s} if s else {}) for d, f, x, s in shots]}


MISCH = "MISCH-Rochus.jpg"
FEG = BA + "101III-Bueschel-056-21A, Russland, Hermann Fegelein.jpg"
FEG37 = "Hermann Fegelein in the uniform of SS-Obersturmbannführer - 1937.jpg"
EVA = "Eva Braun portrait - 1 of 3 (242-EB-26-01).jpg"
REITSCH = BA + "183-B02092, Hanna Reitsch.jpg"
REITSCH_H = B145 + "F051625-0295, Verleihung des EK an Hanna Reitsch durch Hitler.jpg"
GREIM = BA + "183-2004-1220-500, Robert Ritter v. Greim.jpg"
ARADO = "Arado Ar 96 B-x, FFS A-B 72, Schwerin-Görries, 1944.jpg"
ARADO2 = "Arado Ar-96 (1).jpg"
DOEN = BA + "183-V00538-3, Karl Dönitz, Adolf Hitler.jpg"
KEMPKA = "Hitler Polen Sep. 39 Josef Gierse.JPG"
BAUR = "Hans Baur.jpg"
LINGE = BA + "146-1982-044-11, Heinz Linge.jpg"
HITLER = "Hitler portrait crop.jpg"
STALIN = "Joseph Stalin 1945.jpg"
LUBY = "На Лубянке.jpg"
ROPER = "Hugh Trevor-Roper (1975).jpg"
AX = "Artur Axmann.jpg"
AX_N = "Arthur Axmann in Nürnberg.jpg"
HUEBNER = BA + "183-G0627-500-001, Auszeichnung des Hitlerjungen Willi Hübner.jpg"
BORMANN = BA + "183-R14128A, Martin Bormann (3x4 cropped) (2).jpg"
GARDEN = BA + "183-V04744, Berlin, Garten der zerstörte Reichskanzlei.jpg"
BOMBED = BA + "183-J31334, Berlin, Reichskanzlei, Bombenschäden.jpg"
COURT = BA + "146-1979-105-02, Berlin, Ehrenhof der Neuen Reichskanzlei.jpg"
HIMMLER = BA + "183-S72707, Heinrich Himmler.jpg"
TRAMS = BA + "183-R98828, Berlin, Panzersperre.jpg"
AIRRAID = BA + "146-1983-028-04, Berlin, Neue Reichskanzlei nach Luftangriff.jpg"
CHURCH = "Winston Churchill As Prime Minister 1940-1945 BU8961.jpg"
BLOWN = BA + "183-08106-0004, Berlin, Reichskanzlei, Trümmer, Ruine.jpg"
CARS = BA + "183-J31347, Berlin, Ruinen und zerstörte Autos.jpg"
BARR = BA + "183-R71639, Berlin, Panzersperre am Potsdamer Platz.jpg"
UBAHN = "Fotothek df pk 0000128 032.jpg"
UBAHN2 = "Fotothek df pk 0000128 050.jpg"
CART = "Fotothek df pk 0000126 029 Flüchtlinge mit Handwagen.jpg"
F_WALK = B145 + "F003028-0001, Lager Friedland, Ankunft von Kriegsheimkehrern.jpg"
F_CROWD = B145 + "F003023-0009, Lager Friedland, suchende Angehörige.jpg"
F_SIGNS = B145 + "F003028-0007, Lager Friedland, suchende Angehörige.jpg"
F_HUG = BA + "146-1987-053-38, Lager Friedland, Ankunft von Kriegsheimkehrern.jpg"
F_DESK = B145 + "F005099-0018, Lager Friedland, Kriegsheimkehrer in Büro.jpg"
F_TABLE = B145 + "F005107-0002, Lager Friedland, Kriegsheimkehrer.jpg"
F_WAIT = B145 + "F005102-0007, Lager Friedland, wartende Kriegsheimkehrer.jpg"
SITE = "Berlin - Fuehrerbunker place.jpg"
SITE2 = "Site of Fuhrerbunker in 2005.jpg"
STRIPES = "Stars & Stripes & Hitler Dead2.jpg"

BUTLER = "UNIVERSAL NEWSREEL · JUNE 1945"
UNITED = "UNITED NEWS · JUNE 1945"

MAP_K = {"places": [{"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red"},
                    {"label": "WITTENBERG", "lat": 51.87, "lon": 12.65, "side": "blue", "text": "left"},
                    {"label": "MUNICH", "lat": 48.14, "lon": 11.58, "side": "blue", "text": "left"},
                    {"label": "BERCHTESGADEN", "lat": 47.63, "lon": 13.0, "side": "blue"}],
         "routes": [[0, 1, "red", 0.1], [1, 2, "red", 0.12], [2, 3, "red", 0.15]], "pad": 0.5}
MAP_B = {"places": [{"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red", "text": "left"},
                    {"label": "POZNAN", "lat": 52.41, "lon": 16.93, "side": "blue"},
                    {"label": "MOSCOW", "lat": 55.75, "lon": 37.62, "side": "blue"}],
         "routes": [[0, 1, "red", 0.1], [1, 2, "red", 0.15]], "pad": 0.3}

C = [
 {"title": "", "mode": "action", "sentences": [
    "On 1 May 1945, in a bunker under Berlin, the people closest to Hitler get ready to run.",
    "Hitler has been dead for a day, the Soviets are less than 500 metres away, and ten groups will try to break out.",
    "Rochus Misch, the man who answers Hitler's telephone, will be one of the last to leave.",
    "But Hitler's own cook will vanish in the middle of the city, so what happens to her?",
    "And the first man to run does not even wait for Hitler to die."],
  "shots": [
    film(1, "wo755", 295.3, 3.2, stamp=["BERLIN"], sfx="explosion_far"),
    film(1, "kl_ruins", 450, 3.4),
    film(2, "wo755", 123.4, 1.9, sfx="explosion_far", punch=True),
    pic(2, BOMBED, zoom=1.1, note="10 GROUPS"),
    film(2, "wo755", 266, 3),
    pic(3, MISCH, reveal=[0.62, 0.2], name="ROCHUS MISCH", role="BUNKER TELEPHONE OPERATOR"),
    film(4, "wo755", 330, 2.4),
    film(4, "bk_4987", 180, 3.5),
    film(5, "kl_ruins", 392, 3.5)],
  "beats": [voice(1, "butler", 1.75, 9.65, BUTLER, (2.5, "al_berlin", 51), (3.0, "al_berlin", 55), (2.4, "al_berlin", 59.3))]},

 {"title": "The Deserter", "mode": "people", "stamp": ["27 APRIL", "1945"], "sentences": [
    "But on 27 April 1945, with Hitler still alive, one officer is missing from the bunker.",
    "Hermann Fegelein is the liaison officer of Heinrich Himmler, and he is almost family.",
    "He is married to Gretl, the sister of Eva Braun.",
    "A search party finds him in his Berlin apartment, in civilian clothes.",
    "He is ready to flee to Sweden or Switzerland, with cash and jewellery, and some of the jewels belong to Eva Braun.",
    "By most accounts, he is also drunk.",
    "The next night, Hitler learns from a radio report that Himmler has tried to negotiate with the Western Allies.",
    "Suspicion falls on Himmler's man in the bunker, and that same day Fegelein is shot.",
    "One week later, his widow gives birth to a daughter, and names her Eva.",
    "For everyone else in the bunker, the message is clear: nobody leaves without Hitler's permission."],
  "shots": [
    film(1, "kl_ruins", 470, 4),
    pic(2, FEG, reveal=[0.7, 0.22], name="HERMANN FEGELEIN", role="HIMMLER'S LIAISON OFFICER"),
    pic(3, EVA, zoom=1.1, y=0.3, label="EVA BRAUN"),
    film(4, "chanc", 148.5, 3.5, label="BERLIN"),
    pic(5, FEG37, zoom=1.1, y=0.3),
    film(5, "eva", 626, 3.5, note="HER JEWELS"),
    pic(6, CARS, zoom=1.1),
    film(7, "wo755", 260.5, 3.2),
    pic(7, HIMMLER, zoom=1.1, y=0.25, label="HEINRICH HIMMLER"),
    film(8, "kl_ruins", 484, 4),
    film(9, "eva", 572, 3.5),
    film(10, "kl_ruins", 498, 4)]},

 {"title": "The Last Plane", "mode": "action", "stamp": ["BRANDENBURG", "GATE"], "sentences": [
    "But near the Brandenburg Gate, one small plane is about to leave with Hitler's permission.",
    "The test pilot Hanna Reitsch has flown into Berlin with General Robert Ritter von Greim, while the Red Army is already in the city.",
    "On the way in, a bullet hits his foot, so she reaches over him and lands the plane herself.",
    "In the bunker, Hitler gives her two capsules of poison, one for each of them.",
    "Then he orders them out, to send the Luftwaffe into one last attack.",
    "Their Arado takes off from a makeshift strip in the Tiergarten, and it gets away.",
    "The Americans arrest her and question her about the bunker.",
    "\"It was the blackest day when we could not die at our Führer's side,\" she tells them.",
    "But she lives, she sets new gliding records, and from 1962 she runs a gliding school in Ghana.",
    "In August 1979 she writes to the British pilot Eric Brown: it began in the bunker, there it shall end.",
    "Within weeks she is dead, apparently of a heart attack, at the age of 67."],
  "shots": [
    film(1, "bk_4987", 109, 4),
    pic(2, REITSCH, reveal=[0.6, 0.3], name="HANNA REITSCH", role="TEST PILOT"),
    pic(2, GREIM, y=0.25, zoom=1.1, label="ROBERT RITTER VON GREIM"),
    film(3, "wo755", 552, 2.5, sfx="ov/prop_plane"),
    film(3, "wo755", 558, 3),
    pic(4, REITSCH_H, zoom=1.1, note="2 CAPSULES"),
    pic(5, ARADO, zoom=1.05),
    pic(6, ARADO2, zoom=1.1, label="ARADO AR 96"),
    film(6, "bk_9861", 45, 3),
    film(7, "bk_9861", 262, 1.8),
    film(7, "bk_9861", 382, 3),
    pic(8, REITSCH, y=0.25, zoom=1.5, x=0.6),
    film(9, "bk_9861", 144.5, 3.5),
    pic(10, REITSCH_H, zoom=1.7, x=0.75, y=0.4),
    film(11, "eva", 77, 3.5)],
  "beats": [silent(6, (3.0, "wo755", 540, "explosion_far"), (3.0, "wo755", 588.5, "artillery"))]},

 {"title": "Ten Groups", "mode": "action", "stamp": ["11 P.M."], "sentences": [
    "But at 11 p.m. on 1 May, everyone else has to walk.",
    "SS General Wilhelm Mohnke, who commands the last defence of the government district, leads the first group.",
    "With him go three secretaries, the cook and a doctor.",
    "They start in the subway, but the way is blocked, and they have to climb back up into the street.",
    "By morning they are hiding in a brewery, together with hundreds of other Germans.",
    "Then the order comes that all German forces in Berlin must surrender.",
    "Mohnke gives up, and that evening the Soviet officers treat him to a banquet.",
    "At half past ten the guests are led into another room, and put under guard.",
    "Mohnke spends the next ten years as a Soviet prisoner, six of them in solitary confinement.",
    "Back in West Germany, he sells small trucks and trailers.",
    "He is investigated for the killing of prisoners of war, but he is never charged, and he dies in 2001, aged 90."],
  "shots": [
    film(1, "wo755", 270, 3, sfx="low_rumble"),
    film(2, "wo755", 276, 3.5, sfx="artillery"),
    film(2, "kl_ruins", 512, 3),
    film(3, "wo755", 87, 3, sfx="explosion_far"),
    pic(4, UBAHN, zoom=1.15, y=0.6),
    pic(4, BARR, zoom=1.1, label="POTSDAMER PLATZ"),
    film(5, "wo755", 304.5, 3),
    film(6, "bk_9861", 63, 4),
    film(7, "bk_9880", 200, 3.5),
    film(8, "al_berlin", 119.2, 3.2),
    pic(9, LUBY, zoom=1.1, label="LUBYANKA, MOSCOW", note="10 YEARS"),
    pic(10, F_DESK, zoom=1.1),
    film(11, "kl_ruins", 372, 3.5)],
  "beats": [silent(4, (3.0, "wo755", 281, "explosion_far"), (3.0, "wo755", 313, "ov/machine_gun"))]},

 {"title": "The Cook", "mode": "people", "stamp": ["PRINZENALLEE"], "sentences": [
    "But in the brewery on Prinzenallee, Mohnke gives four women one last mission.",
    "They are to slip through the Soviet lines with a report for Admiral Karl Dönitz, Hitler's successor.",
    "One of them is Constanze Manziarly, an Austrian of 25, and Hitler's last cook.",
    "She had planned to be a teacher, and she compared this job to having one foot in the grave.",
    "After Hitler's death she even cooked a meal for him, so that nobody would suspect he was gone.",
    "Now she wears a German army jacket, and that is dangerous, so she goes to look for civilian clothes.",
    "The secretary Traudl Junge waits for her, and by one of her accounts, she sees two Soviet soldiers leading her towards the subway.",
    "Junge tries to stop them, but they push her back.",
    "\"They want to see my papers,\" says the cook, and she is gone.",
    "Her father asks one survivor after another, but none of them can tell him where she is.",
    "In 1963, officials in Innsbruck declare her dead, with a note that she was taken away by the Russians.",
    "What happened to Constanze Manziarly after that day, nobody knows."],
  "shots": [
    film(1, "wo755", 343, 3),
    pic(2, DOEN, zoom=1.35, x=0.25, y=0.35, label="KARL DÖNITZ AND HITLER"),
    film(3, "wo755", 330.2, 2.2, note="HITLER'S LAST COOK"),
    film(3, "bk_4987", 190, 2.5),
    film(4, "eva", 440, 4, label="BERGHOF"),
    film(5, "eva", 264, 4),
    pic(6, CART, zoom=1.1),
    film(6, "chanc", 154, 3.5),
    film(7, "bk_4987", 82, 4),
    film(8, "bk_4987", 96, 4),
    pic(9, UBAHN2, zoom=1.1),
    film(10, "bk_9861", 342, 4),
    film(11, "bk_9861", 421, 4, note="DECLARED DEAD"),
    film(12, "bk_4987", 187, 2.8),
    film(12, "bk_9861", 100, 3)],
  "beats": [silent(9, (3.0, "bk_4987", 205, "low_rumble"), (3.0, "bk_4987", 198, None))]},

 {"title": "The Secretaries", "mode": "people", "stamp": ["RIVER ELBE"], "sentences": [
    "But the other three women reach the River Elbe, and there the war ends for each of them in a different way.",
    "Else Krüger, the secretary of Martin Bormann, gets through to the British.",
    "They question her, and in December 1947 she marries her interrogator.",
    "The woman from the bunker spends her married life in Wallasey, in England, as Else James.",
    "Gerda Christian is caught by the Americans in March 1946.",
    "That same year she divorces her husband, an air force general, because he had not stayed in the bunker with her.",
    "Traudl Junge cannot get through to the west, and goes back to Berlin under a false name.",
    "She is arrested in June, but by the end of the year she is out of prison.",
    "Junge had typed Hitler's will, and for years she says that she knew nothing of his crimes.",
    "Then, in Munich, she walks past a plaque for Sophie Scholl, a young woman of her generation who was executed.",
    "Her memoir comes out in 2002, and she dies that February, at the age of 81."],
  "shots": [
    film(1, "wo755", 326, 2.6),
    film(1, "wg_752", 330, 3),
    film(2, "ng_vru", 332.6, 3),
    film(3, "bk_9861", 436, 4, note="SHE MARRIED HIM"),
    film(4, "bk_9861", 330, 3.5),
    film(5, "bk_9880", 119, 3.5),
    film(6, "bk_9880", 268, 3.5),
    film(7, "wg_752", 363, 3),
    pic(7, TRAMS, zoom=1.1, label="BERLIN · 1945"),
    film(8, "bk_9880", 241.5, 3.5),
    film(9, "kl_ruins", 345, 4, note="HITLER'S WILL"),
    film(10, "ng_vru", 143, 4, label="MUNICH"),
    film(11, "eva", 480, 3.5)],
  "beats": [quote(10, "It was no excuse that I had been so young. I could perhaps have tried to find out about things.",
                  "TRAUDL JUNGE", "HITLER'S SECRETARY", (2.8, "ng_vru", 147.8), (2.3, "ng_vru", 150.9), (2.6, "kl_ruins", 351))]},

 {"title": "The Chauffeur", "mode": "people", "stamp": ["BERCHTESGADEN"], "sentences": [
    "But Hitler's driver is heading for Berchtesgaden, the old mountain home of his boss.",
    "Erich Kempka is the man who brought the petrol to burn Hitler's body.",
    "On the night of the breakout he finds some foreign workers in a shed, and swaps his uniform for civilian clothes.",
    "Then Soviet soldiers walk in.",
    "A Yugoslav girl tells them that Kempka is her husband.",
    "The soldiers bring out the vodka, and Hitler's driver has to drink to the Soviet victory.",
    "The same girl leads him through the checkpoints, and by 30 May he is in Wittenberg.",
    "In Munich he gets new papers, and then he goes up into the mountains.",
    "On 20 June, American soldiers catch him there.",
    "He is the first witness in their hands who can confirm that Hitler is dead.",
    "Almost thirty years later, he admits that he told his interrogators whatever they wanted to hear.",
    "And his memoir has a title like a confession: I cremated Adolf Hitler."],
  "shots": [
    film(1, "eva", 13, 3.5),
    pic(2, KEMPKA, zoom=1.1, label="HITLER AND KEMPKA · POLAND 1939"),
    film(2, "eva", 803, 3),
    film(3, "bk_9861", 110.5, 4),
    film(4, "bk_9880", 204.6, 3),
    film(5, "bk_4987", 87, 3),
    film(6, "bk_9880", 152, 3.5, note="VODKA"),
    {"s": 7, "map": MAP_K},
    film(8, "al_berlin", 73, 3),
    film(9, "al_berlin", 141.8, 1.8, label="BERCHTESGADEN · 1945"),
    film(9, "ng_vru", 325, 3),
    pic(10, STRIPES, zoom=1.1, y=0.1),
    film(11, "eva", 811, 3.5),
    pic(12, GARDEN, zoom=1.1, label="CHANCELLERY GARDEN")],
  "beats": [voice(9, "butler", 49.95, 54.95, BUTLER, (2.6, "al_berlin", 97), (2.4, "al_berlin", 102))]},

 {"title": "The Pilot", "mode": "people", "stamp": ["10 JUNE", "1945"], "sentences": [
    "But on 10 June 1945, Hitler's pilot loses part of his right leg, as a prisoner of the Soviets.",
    "Hans Baur first flew Hitler in 1932, and in the last days he kept a small plane ready for him.",
    "On 29 April he pleaded with Hitler to fly out, and got a portrait of Frederick the Great instead.",
    "In the breakout he is shot in the legs, and the Soviets take him to Moscow.",
    "They believe that he helped Hitler to escape.",
    "His interrogators accuse him of flying Hitler to safety in Spain.",
    "Baur answers that he never even saw the body.",
    "They also ask about the Amber Room, the treasure plundered near Leningrad.",
    "And in prison, he tells two other men from the bunker: never say what really happened.",
    "He comes home in October 1955, after ten years.",
    "Two years later he writes his memoirs, and calls them: I flew the mighty of the Earth."],
  "shots": [
    pic(1, BAUR, reveal=[0.6, 0.2], name="HANS BAUR", role="HITLER'S PILOT"),
    pic(2, AIRRAID, zoom=1.1, label="REICH CHANCELLERY · 1945"),
    film(3, "eva", 822, 3.5),
    pic(3, COURT, zoom=1.1),
    {"s": 4, "map": MAP_B},
    film(5, "bk_9880", 292, 3),
    pic(6, BAUR, zoom=1.5, y=0.25, note="FLOWN TO SPAIN?"),
    film(7, "chanc", 435, 3.5),
    film(8, "al_berlin", 138, 3.3),
    film(9, "bk_9880", 276.5, 3),
    pic(10, F_CROWD, zoom=1.05, label="FRIEDLAND CAMP · OCTOBER 1955"),
    pic(10, F_WALK, zoom=1.1),
    pic(11, F_TABLE, zoom=1.2)]},

 {"title": "Stalin's Question", "mode": "people", "stamp": ["MOSCOW"], "sentences": [
    "But in Moscow, one question matters more than any other: is Hitler really dead?",
    "In July 1945, Stalin says that Hitler is living in Spain or Argentina.",
    "Two men in his prisons know better.",
    "Heinz Linge, a former bricklayer, was Hitler's valet.",
    "Otto Günsche, his adjutant, stood guard at the door on the last afternoon.",
    "The Soviets torture them, keep them in solitary confinement, and then put them in one cell.",
    "Together they have to supply the details for a secret book about Hitler.",
    "It is written for one reader, Joseph Stalin, who gets it at the end of December 1949.",
    "The British have the answer long before that.",
    "A young historian, Hugh Trevor-Roper, questions people from the bunker under the name of Major Oughton, and publishes his book in 1947.",
    "Linge is released in 1955 and Günsche in 1956, and at last the West can question them both.",
    "That year, West Germany issues a death certificate for Adolf Hitler."],
  "shots": [
    film(1, "al_big", 83, 3.5),
    pic(2, STALIN, zoom=1.15, y=0.25, label="JOSEPH STALIN · 1945"),
    pic(3, LUBY, zoom=1.4, x=0.6),
    pic(4, LINGE, reveal=[0.6, 0.2], name="HEINZ LINGE", role="HITLER'S VALET"),
    film(5, "kl_ruins", 505, 3.4),
    film(6, "bk_9880", 243.3, 3.2),
    film(6, "bk_9880", 272, 3),
    film(7, "chanc", 293.8, 3.4, note="SECRET BOOK"),
    pic(8, STALIN, zoom=1.5, y=0.2),
    film(9, "bk_9861", 72, 3.5),
    pic(10, ROPER, y=0.25, zoom=1.1, name="HUGH TREVOR-ROPER", role="'MAJOR OUGHTON'"),
    film(10, "chanc", 438, 3),
    pic(11, F_SIGNS, zoom=1.05),
    pic(11, F_HUG, zoom=1.1, y=0.3),
    film(12, "kl_ruins", 409, 4, note="1956")]},

 {"title": "The Man in Lübeck", "mode": "people", "stamp": ["LÜBECK", "1945"], "sentences": [
    "But in December 1945, the Americans arrest a man in Lübeck who calls himself Erich Siewert.",
    "His real name is Artur Axmann, and he led the Hitler Youth.",
    "In the breakout he walked along the railway tracks with Martin Bormann and an SS doctor.",
    "They went separate ways, but Axmann ran into a Soviet patrol and turned back.",
    "On a bridge near Lehrter station, in the moonlight, he saw both of them dead.",
    "Without a body there is no proof, so Bormann is tried and sentenced at Nuremberg in his absence.",
    "For years people report him everywhere, from Denmark to Australia, and West Germany offers a reward of 100,000 marks.",
    "Then, in December 1972, workers near the old station dig up two skeletons.",
    "A retired postal worker had named a spot only 12 metres away.",
    "Axmann had told the truth.",
    "He himself was sentenced to three years and three months, and later fined for indoctrinating German youth."],
  "shots": [
    pic(1, AX_N, zoom=1.05, label="ARTUR AXMANN UNDER QUESTIONING"),
    pic(2, AX, y=0.25, zoom=1.1, name="ARTUR AXMANN", role="HITLER YOUTH LEADER"),
    film(2, "wo755", 152, 3),
    film(3, "chanc", 160, 3.5),
    pic(3, BORMANN, y=0.25, zoom=1.1, label="MARTIN BORMANN"),
    film(4, "bk_9861", 125.5, 2.5),
    film(5, "bk_9880", 286, 3.5),
    film(6, "nz_guilty", 26, 2.6),
    film(6, "nz_guilty", 69, 3.5, note="IN HIS ABSENCE"),
    pic(7, BORMANN, y=0.2, zoom=1.5, note="100,000 MARKS"),
    film(7, "bk_9880", 134, 3),
    film(8, "chanc", 92, 3.5),
    film(9, "bk_9861", 80, 3.5),
    pic(10, AX_N, zoom=1.7, x=0.3, y=0.25),
    pic(11, HUEBNER, zoom=1.15, y=0.25)]},

 {"title": "The Last Man Out", "mode": "people", "stamp": ["2 MAY", "1945"], "sentences": [
    "But on the morning of 2 May 1945, two men are still at work in the bunker.",
    "Rochus Misch, the telephone operator, is finally allowed to go.",
    "The mechanic, Johannes Hentschel, stays, because the wounded in the hospital above need his power and water.",
    "They exchange letters to their wives, in case one of them does not make it.",
    "Misch takes the subway tunnels, and is soon caught.",
    "Hentschel waits with his machines, until Red Army soldiers walk in and he surrenders.",
    "He is a free man in 1949.",
    "Misch is tortured in Moscow, spends eight years in labour camps, and comes home on the last day of 1953.",
    "He takes over a small painting and decorating shop in Berlin.",
    "His daughter Brigitta supports Jewish causes, and she is disappointed that he shows no remorse.",
    "To the end of his life, he defends his old boss.",
    "In June 2006, a board goes up in a quiet street, to mark where the bunker was, and Misch is there to see it.",
    "He dies in 2013, aged 96, the last of Hitler's staff from the bunker.",
    "Where the emergency exit once opened into the garden, there is now a car park."],
  "shots": [
    film(1, "kl_ruins", 450.5, 4),
    film(2, "wo755", 263, 3),
    film(3, "wo755", 334, 4, note="POWER AND WATER"),
    film(4, "bk_9861", 426, 3.5),
    pic(5, UBAHN, zoom=1.4, y=0.35),
    film(6, "bk_9880", 201, 3),
    pic(6, CHURCH, zoom=1.1, y=0.6, label="CHURCHILL AT THE BUNKER · JULY 1945"),
    pic(7, F_WAIT, zoom=1.15, y=0.5),
    pic(8, F_WALK, zoom=1.5, x=0.45, y=0.4),
    film(8, "bk_4987", 107, 3),
    film(9, "chanc", 20, 4),
    film(10, "bk_9861", 90, 3.5),
    film(11, "kl_ruins", 425, 3),
    pic(12, SITE, zoom=1.05, label="BERLIN"),
    pic(13, BLOWN, zoom=1.15, y=0.4),
    pic(14, SITE2, zoom=1.1)],
  "beats": [voice(6, "control", 60.65, 63.95, UNITED, (3.4, "bk_un67", 178)),
            quote(11, "He was no brute. He was no monster. He was no superman.", "ROCHUS MISCH", "HITLER'S BODYGUARD",
                  (5, MISCH, 0))]},
]

NZ_GUILTY = {"url": "https://archive.org/download/1946-10-08_21_Nazi_Chiefs_Guilty/1946-10-08_21_Nazi_Chiefs_Guilty.mp4", "mono": True, "crop": "640:360:0:60", "credit": "Universal Newsreel, 8 October 1946, 'Twenty-one Nazi Chiefs Guilty' (public domain, via Internet Archive)"}
FILMS = {
 "wo755": {"url": IA + "1945-03-22-Die-Deutsche-Wochenschau-755/1945-03-22-DieDeutscheWochenschauNr.75510m26s720x544.mkv",
              "mono": True, "crop": "700:394:10:74",
              "credit": "Die Deutsche Wochenschau Nr. 755, 22 March 1945 (via Internet Archive)"},
 "wg_752": {"url": IA + "1945-02-17-Die-Deutsche-Wochenschau-752/1945-02-17-DieDeutscheWochenschauNr.75210m16s720x544.mkv",
            "mono": True, "crop": "690:388:15:75", "credit": "Die Deutsche Wochenschau 752 (February 1945) (via Internet Archive)"},
 "kl_ruins": {"url": IA + "ADC-9996/ADC-9996.mp4", "mono": True,
              "credit": "Reich Ruins, September 1945: US Army / NARA 111-ADC-9996 (public domain, via Internet Archive)"},
 "chanc": {"url": IA + "111-adc-4990/111-adc-4990.mp4", "mono": True,
           "credit": "Reich Chancellery, Berlin, July 1945: US Army Signal Corps film 111-ADC-4990, US National Archives (public domain, via Internet Archive)"},
 "bk_9861": {"url": IA + "111-adc-9861/111-adc-9861.mp4", "mono": True,
             "credit": "Berlin, July 1945: US Army Signal Corps film 111-ADC-9861, US National Archives (public domain, via Internet Archive)"},
 "bk_9880": {"url": IA + "111-adc-9880/111-adc-9880.mp4", "mono": True,
             "credit": "United States Occupation of Berlin, July 1945: US Army Signal Corps film 111-ADC-9880, US National Archives (public domain, via Internet Archive)"},
 "bk_4987": {"url": IA + "111-adc-4987/111-adc-4987.mp4", "mono": True,
             "credit": "Brandenburg Gate and the University of Berlin, 7 July 1945: US Army Signal Corps film 111-ADC-4987, US National Archives (public domain, via Internet Archive)"},
 "bk_un67": {"url": IA + "ARC-39067/ARC-39067.mp4", "mono": True,
             "credit": "United News, June 1945: Office of War Information / NARA ARC 39067 (public domain, via Internet Archive)"},
 "al_berlin": {"url": IA + "1945-06-14_Allies_Sign_Control_Law_For_Germany/1945-06-14_Allies_Sign_Control_Law_For_Germany.mp4",
               "mono": True, "crop": "640:360:0:60",
               "credit": "Universal Newsreel, 14 June 1945, 'Allies Sign Control Law for Germany' (public domain, via Internet Archive)"},
 "al_big": {"url": IA + "NPC-2656/NPC-2656.mp4", "mono": True, "crop": "496:279:72:0",
            "credit": "Roosevelt, Churchill, De Gaulle, Chiang Kai-shek and Stalin, 1943: Naval Photographic Center / NARA 428-NPC-2656 (public domain, via Internet Archive)"},
 "nz_guilty": NZ_GUILTY,
 "ng_vru": {"url": IA + "gov.archives.arc.39171/gov.archives.arc.39171.mpeg", "mono": True,
            "credit": "United News, 'Victory Round-Up', May 1945: Office of War Information / NARA 208-UN-1053 (public domain, via Internet Archive)"},
 "eva": {"url": "https://upload.wikimedia.org/wikipedia/commons/b/b1/Eva_Braun-Reel_2_of_8-5HZEr9qCBVc.webm",
         "crop": "1440:810:240:135",
         "credit": "Eva Braun's home movies, reel 2, US National Archives 242-EB (public domain, via Wikimedia Commons)"},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Führerbunker",
 "sources": ["Führerbunker", "Death of Adolf Hitler", "Rochus Misch", "Hermann Fegelein", "Hanna Reitsch", "Wilhelm Mohnke",
             "Constanze Manziarly", "Traudl Junge", "Gerda Christian", "Else Krüger", "Erich Kempka", "Hans Baur", "Heinz Linge",
             "Otto Günsche", "Hugh Trevor-Roper", "Artur Axmann", "Martin Bormann", "Johannes Hentschel"],
 "title": "What Happened to the People in Hitler's Bunker",
 "question": "The secretary, the cook, the pilot, the telephone operator: who from Hitler's bunker got off too lightly?",
 "summary": "On 1 May 1945 the last people in Hitler's bunker try to escape through Berlin. One vanishes, one marries her "
            "interrogator, one is accused of flying Hitler to Spain, and one defends his old boss until 2013.",
 "tags": ["Hitler's bunker", "Führerbunker", "Traudl Junge", "Rochus Misch", "Constanze Manziarly", "Hans Baur", "Erich Kempka",
          "Heinz Linge", "Otto Günsche", "Hanna Reitsch", "Wilhelm Mohnke", "Artur Axmann", "Battle of Berlin", "World War II",
          "1945", "WW2 history", "documentary"],
 "pronounce": {"Rochus Misch": "Rokhus Mish", "Misch": "Mish", "Fegelein": "Faygeline", "Reitsch": "Rytch", "Greim": "Grime",
               "Mohnke": "Moan-keh", "Manziarly": "Mantsiarly", "Constanze": "Konstantseh", "Prinzenallee": "Printsen-allay",
               "Junge": "Yoong-eh", "Traudl": "Trowdel", "Krüger": "Krooger", "Kempka": "Kempkah", "Berchtesgaden": "Berkhtes-gahden",
               "Baur": "Bower", "Linge": "Ling-eh", "Günsche": "Goon-sheh", "Axmann": "Ax-mun", "Siewert": "Zeevert",
               "Lübeck": "Loobeck", "Lehrter": "Lairter", "Hentschel": "Hent-shel", "Tiergarten": "Teer-garten", "Gretl": "Gretel",
               "Luftwaffe": "Looftvaffeh", "Dönitz": "Durnits", "Führer's": "Fewrers", "Scholl": "Shole", "Oughton": "Awton",
               "Wallasey": "Wolla-see", "Innsbruck": "Innsbrook"},
 "films": FILMS,
 "period_audio": {
  "butler": {"file": "Universal Newsreel Hitlers Butler June 1945.mp3",
             "url": IA.replace("download", "details") + "1945-06-14_Allies_Sign_Control_Law_For_Germany",
             "speaker": "Ed Herlihy, Universal Newsreel", "date": "14 JUNE 1945",
             "credit": "Ed Herlihy, Universal Newsreel, 14 June 1945 (public domain, via Internet Archive)",
             "text": "Hitler is gone, but his butler is still on hand, Arthur Kannenberg, who with his wife took care of all der Führer's personal needs.",
             "excerpt": "49-109 s of the newsreel's sound"},
  "control": {"file": "United News Allied Control Commission June 1945.mp3",
              "url": IA.replace("download", "details") + "ARC-39067",
              "speaker": "Narrator of United News (Office of War Information)", "date": "JUNE 1945",
              "credit": "United News, June 1945: Office of War Information / NARA ARC 39067 (public domain, via Internet Archive)",
              "text": "Hitler and the monster state he created have been wiped out.",
              "excerpt": "125-197 s of the newsreel's sound"}},
 "pre": [{"dur": 2.8, "film": "wo755", "from": 114.9, "to": 117.2, "stamp": ["1 MAY", "1945"], "sfx": "explosion_far"}],
 "tone": [MISCH, BAUR, LINGE, HITLER, FEG, GREIM, AX],
 "whole": [], "trims": {},
 "thumb": {"file": LINGE},
 "cover": {"layout": "split", "file": HITLER, "file2": LINGE, "grade": "tone", "grade2": "mono", "zoom": 1.55, "x": 0.5, "y": 0.3, "x2": 0.5,
           "y2": 0.6, "plates": "HE STAYED|HIS VALET RAN", "words": "WHO ESCAPED?", "words_pos": "bottom",
           "text": ["HITLER'S BUNKER", "WHO ESCAPED?"], "key": ["ESCAPED"],
           "note": "Hitler died in the bunker; his valet Linge left in the breakout (true)",
           "variants": [
             {"layout": "nickname", "file": MISCH, "grade": "tone", "x": 0.5, "y": 0.2, "sub": "HITLER'S BUNKER",
              "key": "ONE OF THE LAST OUT", "words": ""},
             {"layout": "split", "file": LINGE, "file2": BAUR, "grade": "tone", "grade2": "mono", "x": 0.5, "y": 0.6, "x2": 0.5,
              "y2": 0.5, "plates": "HIS VALET|HIS PILOT", "words": "AFTER THE BUNKER", "words_pos": "bottom", "key": "", "sub": ""}]},
 "promos": [
  {"id": "bunker_secretary", "chapter": 5, "sentences": [
     "Martin Bormann's secretary gets out of Hitler's bunker alive.",
     "The British question her about the bunker.",
     "And in December 1947 the questions end in an unusual way: she marries her interrogator."],
   "shots": [film(1, "kl_ruins", 450, 3.5), film(2, "ng_vru", 332.6, 3), film(3, "bk_9861", 436, 3.5)],
   "top": "SHE LEFT|HITLER'S BUNKER", "key": ["BUNKER"],
   "cta": {"kind": "redacted", "line": "SHE MARRIED", "hidden": "HER INTERROGATOR"}, "end": "WHAT DID SHE DO?",
   "name": "The Secretary Who Left Hitler's Bunker Alive"},
  {"id": "bunker_pilot", "chapter": 7, "sentences": [
     "Hitler's pilot sits in a Soviet prison.",
     "His interrogators believe that Hitler got away.",
     "And they accuse the pilot of one last secret flight: taking Hitler to Spain."],
   "shots": [pic(1, BAUR, reveal=[0.45, 0.2]), film(2, "al_big", 83, 3.5), pic(3, ARADO, zoom=1.1)],
   "top": "HITLER'S PILOT|IN A SOVIET PRISON", "key": ["PILOT"],
   "cta": {"kind": "question"}, "end": "WHERE DID HE FLY HITLER?", "name": "The Soviets Accused Hitler's Pilot of One Last Flight"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "bunker.json"
if __name__ == "__main__":
    out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    n = [len(" ".join(c["sentences"]).split()) for c in C]
    print("words", sum(n), n, "shots", sum(len(c["shots"]) for c in C))
