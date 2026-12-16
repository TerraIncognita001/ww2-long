"""What Happened to Joachim Peiper, Dec 16 (docs/plan/schedule.md: Fri 18.12 02:00 London = 17 Dec New York evening,
the anniversary of the Malmedy massacre of 17 December 1944; F4 'What happened to'): a hand story in the NEW FORMAT
(CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 = the narrator of the War Department film 'The Enemy
Strikes' (BPR-1155, 1945): 'Unarmed and defenseless American prisoners, comrades of these men, fell to the machine guns
of our enemies.' (its 335-372 s pictures of the dead are NOT used: only the words, over our own shots).
Second voices: Himmler's radio congratulation and Fritz Krämer's order (quotes of the article), the Malmedy trial's
own sound (Dachau 1946, ADC film). The front page: Stars and Stripes 20 Dec 1944 'Nazi Column Drives 20 Miles In
Belgium' (Peiper's column; its map shows Malmedy). NO bodies: no pictures of Baugnez, Honsfeld or Boves victims;
Kharkov reel 1044 / 1128 skipped. The story is told as what it is: a war criminal's life, no glory.
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt).
Run: python tools/stories/peiper_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
BA = "Bundesarchiv Bild "

PEIPER = BA + "183-R65485, Joachim Peiper.jpg"
MUG = "Joachim Peiper's mugshot.jpg"
M1 = "Malmedy 1 court.jpg"
M2 = "Malmedy 2 Joachim Peiper.jpg"
M3 = "Malmedy 3 Joachim Peiper.jpg"
M4 = "Malmedy 4 Joachim Peiper und Ellis.jpg"
M5 = "Malmedy 5 Joachim Peiper.jpg"
PTRIAL = "Joachim Peiper, while standing before American judges.jpg"
PROC = "Malmedyprocessen.jpg"
TRIB = "Tribunal militaire de Dachau.jpg"
HIM8 = BA + "101III-Mayr-035-08, Griechenland, Heinrich Himmler, Jochen Peiper.jpg"
HIM9 = BA + "101III-Mayr-035-09, Griechenland, Heinrich Himmler, Jochen Peiper.jpg"
FRANCO = BA + "183-L15327, Spanien, Heinrich Himmler bei Franco.jpg"
HPANZ = BA + "101III-Weill-059-18, Metz, Heinrich Himmler auf Panzer.jpg"
HIMM = BA + "183-S72707, Heinrich Himmler.jpg"
KH_SPW = BA + "183-J22454, Charkow, Schützenpanzerwagen der SS.jpg"
KH_P4 = BA + "101III-Zschaeckel-189-13, Russland, Charkow, Waffen-SS mit Panzer IV.jpg"
KH_SS = BA + "101III-Ludwig-008-35A, Russland, bei Charkow, Soldaten der Waffen-SS.jpg"
KH_HIM = BA + "101III-Zschaeckel-198-19, Russland, bei Charkow, Heinrich Himmler.jpg"
MILAN = BA + '183-J15480, Mailand, Besetzung durch SS- Leibstandarte "Adolf Hitler".jpg'
DIETRICH = BA + "183-J27366, Sepp Dietrich.jpg"
KTIGER = "King tiger wessell stavelot.jpg"
HONS = "1st SS Panzer Division Honsfield.jpg"
FUEL = "Fuel dump near Stavelot.jpg"
M7LG = "M7 105-MM. SP HOWITZER OF THE 30TH DIVISION IN ACTION near la Gleize.jpg"
GUDERIAN = "Heinz Guderian portrait.jpg"
CLAY = "General Herbert, General Clay, and General Ganeval - USACE-p15141coll5-419.jpeg"
LANDS = "Landsberg Prison (west side).jpg"
VW57 = "Wolfsburg VW-Werk 1957.jpg"
SS20 = "pics/stars_and_stripes_1944-12-20.jpg"
OFF5 = BA + "101III-Mayr-035-05, Griechenland, Offiziere der Waffen-SS.jpg"
METZ24 = BA + "101III-Weill-058-24, Metz, Heinrich Himmler mit Offizieren.jpg"
LUX = BA + "101III-Weill-062-18, Luxemburg, Himmler mit Offizieren der Waffen-SS.jpg"
DCOURT = "German War Crimes Trials. Nuernberg & Dachau - NARA - 292604.jpg"

EN_SRC = "'THE ENEMY STRIKES' · WAR DEPARTMENT FILM, 1945"
PR_SRC = "PROSECUTION · MALMEDY TRIAL, DACHAU, 16 MAY 1946"
EV_SRC = "LT. COL. WILLIS M. EVERETT, DEFENCE · DACHAU, 11 JULY 1946"

M_EAST = {"places": [{"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red"},
                     {"label": "POZNAŃ", "lat": 52.41, "lon": 16.93, "side": "red"},
                     {"label": "KHARKOV", "lat": 49.99, "lon": 36.23, "side": "blue"}],
          "routes": [[0, 1, "red", 0.1], [1, 2, "red", 0.2]], "pad": 2.5}
M_BOVES = {"places": [{"label": "CUNEO", "lat": 44.39, "lon": 7.55, "side": "red"},
                      {"label": "BOVES", "lat": 44.33, "lon": 7.55, "side": "blue", "text": "left"},
                      {"label": "TURIN", "lat": 45.07, "lon": 7.69, "side": "blue"}], "routes": [], "pad": 0.5}
M_ROUTE = {"places": [{"label": "HONSFELD", "lat": 50.39, "lon": 6.28, "side": "red"},
                      {"label": "BAUGNEZ", "lat": 50.41, "lon": 6.07, "side": "red"},
                      {"label": "STAVELOT", "lat": 50.39, "lon": 5.93, "side": "red"},
                      {"label": "LA GLEIZE", "lat": 50.41, "lon": 5.84, "side": "red", "text": "left"},
                      {"label": "LIÈGE", "lat": 50.63, "lon": 5.57, "side": "blue"},
                      {"label": "HUY", "lat": 50.52, "lon": 5.24, "side": "blue"}],
           "routes": [[0, 1, "red", 0.1], [1, 2, "red", 0.1], [2, 3, "red", 0.1]], "pad": 0.25}
M_SOUTH = {"places": [{"label": "ROTTACH-EGERN", "lat": 47.69, "lon": 11.77, "side": "red"},
                      {"label": "DACHAU", "lat": 48.26, "lon": 11.43, "side": "blue"},
                      {"label": "LANDSBERG", "lat": 48.05, "lon": 10.87, "side": "blue", "text": "left"}],
           "routes": [], "pad": 0.5}
M_TRAVES = {"places": [{"label": "TRAVES", "lat": 47.61, "lon": 5.96, "side": "red"},
                       {"label": "STUTTGART", "lat": 48.78, "lon": 9.18, "side": "blue"},
                       {"label": "PARIS", "lat": 48.86, "lon": 2.35, "side": "blue"}], "routes": [], "pad": 1.0}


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
  "On 17 December 1944, near the Belgian town of Malmedy, an SS battle group captures a convoy of American soldiers.",
  "In the days that follow, the battle group will be blamed for the deaths of 362 prisoners of war and 111 civilians.",
  "Its commander is Joachim Peiper, a twenty-nine-year-old SS officer, once Heinrich Himmler's favourite adjutant.",
  "An American tribunal sentences him to hang, yet in 1976 he dies in a burning house in France. How?",
  "And it all begins at a Nazi party rally, where Himmler first notices him."],
  "shots": [
   film(1, "bg_enemy", 215, 3, stamp=["MALMEDY"]),
   film(1, "bg_enemy", 250, 3),
   film(2, "bg_enemy", 290, 3.5, note="362 PRISONERS"),
   film(2, "tg_747", 296, 3),
   pic(3, PEIPER, reveal=[0.72, 0.26], name="JOACHIM PEIPER", role="SS-OBERSTURMBANNFÜHRER"),
   pic(4, PTRIAL, zoom=1.1),
   film(4, "pp_dock", 30, 3),
   pic(5, HIM8, zoom=1.2, x=0.5, y=0.4)],
  "beats": [voice(1, "enemy", 8.8, 16.1, EN_SRC, (3.6, "bg_enemy", 305), (3.7, "tg_747", 344))]},

 {"title": "Himmler's Favourite", "mode": "people", "stamp": ["NUREMBERG", "1934"], "sentences": [
  "But in 1934, at the Nuremberg Rally, a young SS man is promoted, and catches the eye of Heinrich Himmler.",
  "Joachim Peiper was born in Berlin in 1915, the son of a former army officer.",
  "He volunteered for the SS in October 1933.",
  "To Himmler, the handsome and self-confident young man personifies the master race.",
  "The military psychologists are less impressed.",
  "They warn that he may become a difficult subordinate, or an arrogant superior.",
  "In June 1938, Peiper becomes one of Himmler's adjutants.",
  "A year later, he marries Sigurd Hinrichsen in an SS ceremony, with Himmler as the guest of honour.",
  "When Germany invades Poland, Peiper travels in Himmler's personal train.",
  "In December 1939, near Poznań, he watches the patients of a psychiatric hospital being killed with poison gas.",
  "After the war, he describes it to his interrogators without emotion."],
  "shots": [
   pic(1, HIMM, zoom=1.1, x=0.5, y=0.3, name="HEINRICH HIMMLER", role="REICHSFÜHRER-SS"),
   pic(2, OFF5, zoom=1.2, x=0.5, y=0.4),
   pic(3, HPANZ, zoom=1.1),
   pic(4, HIM9, zoom=1.1),
   pic(5, FRANCO, zoom=1.3, x=0.5, y=0.4),
   film(6, "bg_enemy", 180, 3.5),
   pic(7, HIM8, zoom=1.0, label="GREECE · 1941"),
   pic(8, FRANCO, zoom=1.0, label="SPAIN · OCTOBER 1940"),
   film(9, "tg_747", 664, 4),
   {"s": 10, "map": M_EAST},
   pic(11, METZ24, zoom=1.1)]},

 {"title": "The Blowtorch Battalion", "mode": "action", "stamp": ["KHARKOV", "1943"], "sentences": [
  "But in the summer of 1941, his job is darker still.",
  "Peiper delivers to Himmler the daily reports of the killing squads in the occupied Soviet Union.",
  "In October 1941, he joins the Leibstandarte, Hitler's own SS division, on the Eastern Front.",
  "His attacks win ground, but they cost many tanks and many men.",
  "In February 1943, near Kharkov, his battalion rescues an encircled German infantry division.",
  "It also earns a nickname: the Blowtorch Battalion.",
  "Reportedly, the name comes from the burning of two Soviet villages, and the killing of their people.",
  "Ukrainian sources say that 872 men, women and children are killed there by troops of his division.",
  "On 9 March 1943, Peiper receives the Knight's Cross.",
  "That month, he writes in a letter: Our reputation precedes us as a wave of terror."],
  "shots": [
   film(1, "pp_kharkov", 964, 3.5),
   pic(2, KH_HIM, zoom=1.1),
   film(3, "pp_kharkov", 972, 4),
   film(4, "pp_kharkov", 1024, 4),
   film(4, "pp_kharkov", 1032, 3),
   pic(5, KH_SPW, zoom=1.1, label="KHARKOV · MARCH 1943"),
   film(6, "pp_kharkov", 1088, 4),
   film(7, "pp_kharkov", 1180, 3.5),
   film(8, "pp_kharkov", 1072, 3.5, note="872 PEOPLE"),
   pic(9, KH_SS, zoom=1.1),
   pic(10, KH_P4, zoom=1.1)],
  "beats": [quote(9, "Heartfelt congratulations for the Knight's Cross, my dear Jochen! I am proud of you!",
                  "HEINRICH HIMMLER", "LIVE RADIO BROADCAST, MARCH 1943", (3.5, "pp_kharkov", 1052), (3.5, "pp_kharkov", 1060))]},

 {"title": "Boves", "mode": "action", "stamp": ["BOVES", "1943"], "sentences": [
  "But in September 1943, Italy signs an armistice with the Allies, and German forces occupy the north of the country.",
  "Peiper's battle group is stationed at Cuneo, near the village of Boves.",
  "On 19 September, Italian partisans capture two of his soldiers.",
  "Peiper threatens to destroy the village unless they are released.",
  "The parish priest negotiates, and the prisoners come back.",
  "Even so, his battle group kills 24 men of Boves, and the village burns.",
  "Their report calls it a fight against bandits and partisans.",
  "In November, in Ukraine, Peiper takes command of the 1st SS Panzer Regiment.",
  "After a month of his attacks, it has only twelve working tanks.",
  "He is relieved of combat duty, yet in January 1944, Hitler presents him with the Oak Leaves."],
  "shots": [
   film(1, "pp_italy", 800, 4),
   film(1, "pp_italy", 808, 3),
   {"s": 2, "map": M_BOVES},
   film(3, "pp_italy", 836, 3.5),
   film(4, "pp_italy", 888, 3.5),
   film(5, "pp_italy", 860, 4),
   pic(6, MILAN, zoom=1.0, label="ITALY · SEPTEMBER 1943"),
   film(7, "pp_italy", 896, 3.5),
   film(8, "pp_kharkov", 1028, 3.5),
   film(9, "pp_kharkov", 1084, 3.5, note="12 TANKS"),
   film(10, "pp_kharkov", 1068, 3.5)],
  "beats": [{"after": 6, "shots": [{"dur": 3.5, "film": "pp_italy", "from": 812, "to": 815.5},
                                   {"dur": 3.5, "film": "pp_italy", "from": 816, "to": 819.5, "sfx": "low_rumble"}]}]},

 {"title": "The Road to the Meuse", "mode": "action", "stamp": ["ARDENNES"], "sentences": [
  "But in June 1944, the Allies invade France, and Peiper's war in the West goes badly.",
  "After the fighting around Caen, he suffers a nervous breakdown and is relieved of command.",
  "In October, he is back, and in December Hitler gambles on one last offensive in the Ardennes.",
  "Peiper commands the best-equipped battle group, with seventy-ton Tiger II tanks.",
  "His goal is the bridges on the Meuse river, between Liège and Huy.",
  "His column is about twenty-five kilometres long, on narrow roads.",
  "Peiper complains that the roads are suitable for bicycles, not for tanks.",
  "His chief of staff tells him: Just make it to the Meuse, even if you have only one tank left.",
  "On 17 December, he captures Honsfeld, and its American fuel.",
  "At the Baugnez crossroads near Malmedy, his men overrun a convoy of about thirty American vehicles.",
  "The prisoners are ordered to stand in a meadow, and the Germans open fire with machine guns.",
  "Eighty-four soldiers are killed.",
  "Survivors reach the American lines that day, and their story spreads rapidly along the front."],
  "shots": [
   film(1, "bg_enemy", 520, 3.5),
   film(2, "tg_747", 576, 3.5),
   film(3, "bg_enemy", 200, 3.5),
   pic(4, KTIGER, zoom=1.1),
   {"s": 5, "map": M_ROUTE},
   film(6, "bg_enemy", 235, 3.5),
   film(7, "bg_enemy", 265, 3.5),
   film(8, "tg_747", 312, 3.5),
   pic(9, FUEL, zoom=1.1),
   pic(9, HONS, zoom=1.1),
   film(10, "bg_enemy", 280, 3.5),
   film(11, "pt_bulge", 320, 4),
   film(12, "tg_747", 368, 3.5),
   film(13, "pt_bulge", 326, 2.5)],
  "beats": [{"after": 12, "shots": [{"dur": 3.5, "film": "pt_bulge", "from": 312, "to": 315.5},
                                    {"dur": 3.5, "film": "pt_bulge", "from": 316, "to": 319.5, "sfx": "low_rumble"}]}]},

 {"title": "Trapped at La Gleize", "mode": "action", "stamp": ["LA GLEIZE"], "sentences": [
  "But at Stavelot, Peiper pauses for the night, and the Americans use the time.",
  "They blow up the bridges ahead of him.",
  "His battle group is trapped in the deep valley of the Amblève river.",
  "The weather improves, and Allied aircraft destroy or damage many of his vehicles.",
  "On 19 December, he takes Stoumont after heavy fighting.",
  "But the Americans cut his only supply road, at Stavelot.",
  "Without fuel or ammunition, he falls back to La Gleize.",
  "On 21 December, his men capture an American battalion commander, Lieutenant Colonel Hal McCown.",
  "On 24 December, Peiper abandons his vehicles and escapes on foot, with McCown as a hostage.",
  "According to Peiper, 717 men return out of 3,000.",
  "Yet in the recommendation for his next award, the killings at Baugnez are described in glowing terms.",
  "In January 1945, the Swords are added to his Knight's Cross."],
  "shots": [
   film(1, "bg_enemy", 305, 3.5),
   film(2, "bg_univ", 102, 3.5),
   film(3, "bg_enemy", 320, 3.5),
   film(4, "bg_ansm", 360, 3.5),
   film(4, "bg_univ", 140.5, 3),
   pic(5, M7LG, zoom=1.1),
   film(6, "bg_white", 80, 3.5),
   film(7, "bg_enemy", 375, 3.5),
   film(8, "bg_univ", 174, 3.5),
   film(9, "bg_white", 50, 3.5),
   film(10, "bg_enemy", 410, 3.5, note="717 OF 3,000"),
   film(11, "tg_747", 480, 3.5),
   film(12, "tg_747", 704, 3.5)],
  "beats": [paper(4, (SS20, [0.41, 0.165, 0.91, 0.225], [0.0, 0.0, 0.0, 0.45]))]},

 {"title": "The Checkpoint", "mode": "people", "stamp": ["22 MAY", "1945"], "sentences": [
  "But in May 1945, the war is lost, and Peiper refuses the order to surrender with his men.",
  "He leaves his unit, crosses the Austrian border in secret, and walks for days toward the Bavarian Alps.",
  "On 22 May, he walks into an American checkpoint at Rottach-Egern.",
  "He wears no rank and no SS badges, and he shows false papers.",
  "He claims to be a low-ranking soldier of the army.",
  "But the Americans find out who he is.",
  "Among four million prisoners of war, he heads the list of men the US Army is looking for.",
  "On 21 August 1945, he is identified as the suspected author of the Malmedy massacre.",
  "Under interrogation, he says the Americans should have taken the Waffen-SS into their army, to fight the Russians.",
  "In December 1945, he is moved to the prison at Schwäbisch Hall."],
  "shots": [
   film(1, "ng_gen", 284, 3.5),
   {"s": 2, "map": M_SOUTH},
   film(3, "ng_gen", 298, 3.5),
   pic(4, MUG, zoom=1.2, x=0.5, y=0.25),
   film(5, "ng_gen", 306, 3.5),
   film(6, "ng_gen", 317, 3.5),
   film(7, "ng_gen", 331, 4, note="4,000,000 PRISONERS"),
   pic(8, M2, zoom=1.1),
   film(9, "ng_gen", 336, 3.5),
   pic(10, M1, zoom=1.1)]},

 {"title": "Dachau", "mode": "people", "stamp": ["DACHAU", "1946"], "sentences": [
  "But on 16 May 1946, at the former Dachau concentration camp, 74 defendants go on trial for Malmedy.",
  "Among them are Peiper and his old commander, Sepp Dietrich.",
  "The defence lawyer, Lieutenant Colonel Willis Everett, tries to show that their sworn statements were forced out of them.",
  "Hal McCown, Peiper's former hostage, testifies that he saw no mistreatment of American prisoners.",
  "But two witnesses say they heard Peiper order the killing of prisoners.",
  "Peiper says their testimony was coerced.",
  "On 16 July 1946, the tribunal sentences him to be hanged.",
  "In 1948, General Lucius Clay confirms only twelve of the death sentences, and Peiper's is one of them.",
  "Then a campaign for his release begins.",
  "Heinz Guderian even plans to cable President Truman.",
  "In 1951, the death sentence is commuted to life in prison, and in 1954 to thirty-five years.",
  "On 22 December 1956, he is released on parole.",
  "When two American soldiers tell him that he is free, he stares at them in silence."],
  "shots": [
   film(1, "pp_dock", 12, 4),
   pic(1, TRIB, zoom=1.1),
   pic(2, DIETRICH, zoom=1.1, x=0.5, y=0.3, name="SEPP DIETRICH", role="COMMANDER, 6TH SS PANZER ARMY"),
   pic(3, PROC, zoom=1.2, x=0.45, y=0.45),
   film(4, "pp_court", 258, 4),
   pic(5, M4, zoom=1.1),
   pic(6, M5, zoom=1.1),
   film(7, "pp_dock", 216, 4),
   pic(8, CLAY, zoom=1.2, x=0.5, y=0.35),
   film(9, "pp_court", 270, 3.5),
   pic(10, GUDERIAN, zoom=1.1, x=0.5, y=0.3, name="HEINZ GUDERIAN", role="FORMER GENERAL"),
   pic(11, M3, zoom=1.1),
   pic(12, LANDS, zoom=1.1, label="LANDSBERG PRISON"),
   pic(13, M2, zoom=1.5, x=0.5, y=0.35)],
  "beats": [voice(1, "pros", 16.0, 23.1, PR_SRC, (3.5, "pp_open", 46.0), (3.6, "pp_open", 49.5)),
            voice(3, "everett", 9.8, 19.4, EV_SRC, (4.8, "pp_dock", 169.8), (4.8, "pp_dock", 174.6))]},

 {"title": "Porsche", "mode": "people", "stamp": ["STUTTGART", "1957"], "sentences": [
  "But in January 1957, a former officer of the SS security service helps him get a job at Porsche, in Stuttgart.",
  "Italian trade union workers complain: they remember Boves.",
  "Ferry Porsche himself steps in to promote him into management.",
  "But the unions refuse to work with him, and the company dismisses him.",
  "Peiper sues, and the court orders Porsche to compensate him.",
  "His friends of the old Waffen-SS find him a new job, training car salesmen for Volkswagen.",
  "In private, he works to rehabilitate the Waffen-SS.",
  "In 1964, the village of Boves raises a monument to the victims of the massacre.",
  "West German prosecutors accuse Peiper of the killings.",
  "In 1968, a court in Stuttgart finds no evidence that he ordered them himself."],
  "shots": [
   {"s": 1, "map": M_TRAVES},
   pic(1, LUX, zoom=1.1),
   film(2, "pp_italy", 860, 3.5),
   pic(3, DCOURT, zoom=1.1),
   pic(4, VW57, zoom=1.0),
   film(5, "pp_court", 135, 3.5),
   pic(6, VW57, zoom=1.4, x=0.6, y=0.5),
   pic(7, HIM9, zoom=1.4, x=0.6, y=0.4),
   film(8, "pp_italy", 864, 3.5),
   film(9, "pp_court", 150, 3.5),
   pic(10, PROC, zoom=1.0)]},

 {"title": "Traves", "mode": "people", "stamp": ["TRAVES", "1972"], "sentences": [
  "But in 1972, Peiper and his wife move to Traves, a village in eastern France, where he owns a house.",
  "He translates military history books, under a false name: Rainer Buschmann.",
  "Yet he and his wife live there under their real name.",
  "In 1974, a former member of the French Resistance recognises him.",
  "On 21 June 1976, flyers in the village tell his neighbours that he is a Nazi war criminal.",
  "The next day, the communist newspaper L'Humanité confirms that he lives there.",
  "Peiper readily gives interviews to journalists.",
  "He says he has paid for Malmedy with twelve years in prison.",
  "He also says: In 1940, French people weren't brave, that's why I'm here.",
  "His words anger the press, and the people of the village."],
  "shots": [
   pic(1, M5, zoom=1.3, x=0.6, y=0.4),
   pic(2, M3, zoom=1.4, x=0.5, y=0.35),
   pic(3, LUX, zoom=1.5, x=0.6, y=0.4),
   film(4, "pp_court", 12, 3.5),
   pic(5, M4, zoom=1.4, x=0.4, y=0.4),
   film(6, "pp_dock", 222, 3.5),
   film(7, "pp_court", 168, 3.5),
   film(8, "pp_dock", 90, 3.5, note="12 YEARS"),
   pic(9, OFF5, zoom=1.5, x=0.4, y=0.4),
   film(10, "pp_court", 276, 3.5)]},

 {"title": "Bastille Day", "mode": "people", "stamp": ["14 JULY", "1976"], "sentences": [
  "But on Bastille Day, 14 July 1976, his house in Traves is attacked and set on fire.",
  "When the fire is out, firefighters find the remains of a man holding a pistol and a rifle.",
  "He has died from smoke inhalation.",
  "A group calling itself The Avengers claims the attack.",
  "Because of the destruction, some French police officials doubt that the man is Peiper.",
  "Today, some admirers of the Waffen-SS still idolise him as a war hero.",
  "In 2019, the US Department of Defense posts his photograph in a tribute to the Battle of the Bulge.",
  "After a backlash on social media, it apologises and deletes it.",
  "At Dachau, the tribunal found Joachim Peiper responsible for Malmedy."],
  "shots": [
   {"s": 1, "map": M_TRAVES},
   pic(1, MUG, zoom=1.6, x=0.5, y=0.3),
   film(2, "pp_dock", 150, 3.5),
   pic(3, PTRIAL, zoom=1.0),
   film(4, "pp_court", 264, 3.5),
   pic(5, M1, zoom=1.4, x=0.5, y=0.4),
   film(6, "bg_enemy", 290, 3.5),
   pic(7, KTIGER, zoom=1.4, x=0.5, y=0.5),
   film(8, "bg_enemy", 545, 3.5),
   pic(9, PEIPER, zoom=1.2, x=0.5, y=0.3)]},
]

FILMS = {
 "bg_enemy": {"url": IA + "BPR-1155/BPR-1155%20MISC-1155%20The%20Enemy%20Strikes%201944.mp4", "mono": True,
              "credit": "'The Enemy Strikes' (1944/45, captured German film inside): War Department / Army Pictorial Service, NARA BPR-1155 (public domain, via Internet Archive)"},
 "bg_univ": {"url": IA + "1945-01-11_German_Drive_Rolled_Back_By_Allies/1945-01-11_German_Drive_Rolled_Back_By_Allies.mp4",
             "mono": True,
             "credit": "Universal Newsreel, 11 January 1945, 'German Drive Rolled Back by Allies' (public domain, via Internet Archive)"},
 "bg_ansm": {"url": IA + "TheArmy-NavyScreenMagazine55/01%20Bastogne.mp4", "mono": True, "crop": "600:450:0:0",
             "credit": "Army-Navy Screen Magazine 55, 'Bastogne' (1945): US Army / NARA (public domain, via Internet Archive)"},
 "bg_white": {"url": IA + "111-adc-3087/111-adc-3087.mp4", "mono": True,
              "credit": "White tanks and German prisoners in the Ardennes, January 1945: US Army Signal Corps / NARA 111-ADC-3087 (public domain, via Internet Archive)"},
 "tg_747": {"url": IA + "1945-01-04-Die-Deutsche-Wochenschau-747/1945-01-04-DieDeutscheWochenschauNr.74711m54s720x544.mkv",
            "mono": True, "crop": "690:388:15:75",
            "credit": "Die Deutsche Wochenschau 747 (January 1945) (public domain in the US as seized enemy property, via Internet Archive)"},
 "pt_bulge": {"url": IA + "ARC-39153/ARC-39153.mov", "mono": True,
              "credit": "United News, December 1944, Battle of the Bulge and Bastogne: OWI / NARA 39153 (public domain, via Internet Archive)"},
 "pp_kharkov": {"url": IA + "1943-03-24-Die-Deutsche-Wochenschau-655/1943-03-24-DieDeutscheWochenschauNr.65522m03s720x544.mkv",
                "mono": True, "crop": "690:388:15:75",
                "credit": "Die Deutsche Wochenschau 655 (24 March 1943, Waffen-SS at Kharkov) (public domain in the US as seized enemy property, via Internet Archive)"},
 "pp_italy": {"url": IA + "1943-09-22-Die-Deutsche-Wochenschau-681/1943-09-22-DieDeutscheWochenschauNr.68124m53s720x544.mkv",
              "mono": True, "crop": "690:388:15:75",
              "credit": "Die Deutsche Wochenschau 681 (22 September 1943, German forces in northern Italy) (public domain in the US as seized enemy property, via Internet Archive)"},
 "pp_dock": {"url": IA + "ADC-6087/ADC-6087.mov", "mono": True,
             "credit": "Malmedy War Crimes Trial, Dachau, 11 July 1946: US Army Signal Corps / NARA 19885, ADC-6087 (public domain, via Internet Archive)"},
 "pp_court": {"url": IA + "ADC-5973/ADC-5973.mov", "mono": True,
              "credit": "Malmedy War Crimes Trial, Dachau, 18 May 1946: US Army Signal Corps / NARA 19771, ADC-5973 (public domain, via Internet Archive)"},
 "pp_open": {"url": IA + "ADC-5967/ADC-5967.mov", "mono": True,
             "credit": "Malmedy War Crimes Trial, Dachau, 16 May 1946: US Army Signal Corps / NARA 19765, ADC-5967 (public domain, via Internet Archive)"},
 "ng_gen": {"url": IA + "ARC-39091/ARC-39091.mp4", "mono": True,
            "credit": "United News, November 1945, '287 German Generals in U.S. Detention Camp': Office of War Information / NARA 39091 (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Joachim Peiper",
 "sources": ["Joachim Peiper", "Kampfgruppe Peiper"],
 "title": "What Happened to Joachim Peiper, the SS Commander of Malmedy?",
 "question": "Sentenced to hang in 1946, free in 1956: was the commutation of Peiper's sentence justice or politics?",
 "summary": ("The life and death of Joachim Peiper: Himmler's adjutant, the 'Blowtorch Battalion' at Kharkov, Boves, the "
             "Malmedy massacre of 17 December 1944, the trap at La Gleize, his capture under false papers, the Dachau trial "
             "and death sentence, his release in 1956, Porsche and Volkswagen, and the fire in Traves on 14 July 1976, told "
             "with US Army film of the Malmedy trial, captured German newsreels and the Stars and Stripes."),
 "tags": ["Joachim Peiper", "Malmedy massacre", "Kampfgruppe Peiper", "Battle of the Bulge", "Waffen-SS", "war criminal",
          "Dachau trial", "what happened to", "Himmler", "Boves", "Traves", "WW2 history", "WW2 documentary",
          "world war 2", "Nazi war criminals"],
 "pronounce": {"Peiper": "Pie-per", "Joachim": "Yo-a-khim", "Malmedy": "Mal-meh-dee", "Himmler": "Him-ler",
               "Heinrich": "Hine-rikh", "Sigurd": "See-gurd", "Hinrichsen": "Hin-rikh-sen", "Poznań": "Poz-nan",
               "Leibstandarte": "Libe-shtan-dar-te", "Kharkov": "Kar-kov", "Boves": "Bo-ves", "Cuneo": "Koo-neh-o",
               "Meuse": "Merz", "Liège": "Lee-ezh", "Huy": "Wee", "Honsfeld": "Hons-felt", "Baugnez": "Bo-nyay",
               "Stavelot": "Stav-lo", "Amblève": "Am-blev", "Stoumont": "Stoo-mon", "Gleize": "Glez",
               "McCown": "Mac-Cown", "Krämer": "Kray-mer", "Rottach-Egern": "Rot-takh Ay-gern",
               "Waffen-SS": "Vaf-fen S S", "Schwäbisch Hall": "Shvay-bish Hal", "Dachau": "Da-khow",
               "Dietrich": "Dee-trikh", "Guderian": "Goo-day-ree-an", "Porsche": "Por-sha", "Traves": "Trahv",
               "Buschmann": "Boosh-man", "L'Humanité": "Loo-ma-nee-tay", "Ferry": "Fer-ry"},
 "films": FILMS,
 "period_audio": {
  "enemy": {"file": "The Enemy Strikes Malmedy 1945.mp3",
            "url": "https://archive.org/details/BPR-1155",
            "speaker": "Narrator of the War Department film 'The Enemy Strikes'", "date": "1945",
            "credit": "'The Enemy Strikes' (1944/45): War Department / Army Pictorial Service, NARA BPR-1155 (public domain, via Internet Archive)",
            "text": "Unarmed and defenseless American prisoners, comrades of these men, fell to the machine guns of our enemies.",
            "excerpt": "320-345 s of the film's sound"},
  "pros": {"file": "Malmedy Trial Prosecution 16 May 1946.mp3",
           "url": "https://archive.org/details/ADC-5967",
           "speaker": "The prosecution, Malmedy massacre trial", "date": "16 MAY 1946",
           "credit": "Malmedy War Crimes Trial, Dachau, 16 May 1946: US Army Signal Corps / NARA 19765, ADC-5967 (public domain, via Internet Archive)",
           "text": "Each accused became a cogwheel in a monstrous slaughter machine.",
           "excerpt": "30-60 s of the film's sound"},
  "everett": {"file": "Malmedy Trial Everett 11 July 1946.mp3",
              "url": "https://archive.org/details/ADC-6087",
              "speaker": "Lt. Col. Willis M. Everett, chief defence counsel", "date": "11 JULY 1946",
              "credit": "Malmedy War Crimes Trial, Dachau, 11 July 1946, closing argument of the defence: US Army Signal Corps / NARA 19885, ADC-6087 (public domain, via Internet Archive)",
              "text": "Does the Army of the United States generally conduct its affairs in this manner? You and I know the answer.",
              "excerpt": "160-190 s of the film's sound"}},
 "pre": [{"dur": 2.8, "film": "bg_enemy", "from": 195, "to": 197.8, "stamp": ["17 DECEMBER", "1944"],
          "sfx": "explosion_far"}],
 "tone": [PEIPER, HIMM, DIETRICH, GUDERIAN],
 "whole": [MILAN],
 "trims": {HIM8: [0.0, 0.0, 0.0, 0.07], HIM9: [0.0, 0.0, 0.0, 0.07], HPANZ: [0.0, 0.0, 0.0, 0.07],
           OFF5: [0.0, 0.0, 0.0, 0.07], METZ24: [0.0, 0.0, 0.0, 0.07], LUX: [0.0, 0.0, 0.0, 0.05],
           DCOURT: [0.0, 0.03, 0.0, 0.03]},
 "thumb": {"file": PEIPER},
 "cover": {"layout": "split", "file": PEIPER, "file2": MUG, "grade": "tone", "grade2": "mono", "x": 0.5, "y": 0.7,
           "x2": 0.5, "y2": 0.3, "plates": "1944|1945", "words": "SENTENCED TO HANG", "words_pos": "bottom",
           "text": ["JOACHIM PEIPER", "SENTENCED TO HANG"], "key": ["HANG"], "note": "sentenced to hang, free ten years later",
           "variants": [
            {"layout": "nickname", "file": PEIPER, "grade": "tone", "x": 0.5, "y": 0.6, "sub": "SENTENCED TO",
             "key": "HANG", "words": "JOACHIM PEIPER · 1946"},
            {"layout": "split", "file": PEIPER, "file2": PTRIAL, "grade": "tone", "grade2": "mono", "x": 0.5, "y": 0.65,
             "x2": 0.5, "y2": 0.4, "plates": "SS COMMANDER|ON TRIAL", "words": "WHAT HAPPENED?", "key": "", "sub": "",
             "words_pos": "bottom"}]},
 "promos": [
  {"id": "peiper_hang", "chapter": 7,
   "sentences": ["An American tribunal sentences the SS commander of Malmedy to hang.",
                 "Then a former Nazi general lobbies for him.",
                 "Ten years later, the man sentenced to death walks out: on parole."],
   "shots": [film(1, "pp_dock", 216, 4), pic(2, GUDERIAN, zoom=1.2, x=0.5, y=0.3), film(3, "pp_court", 270, 3.5)],
   "top": "SENTENCED|TO HANG", "key": ["HANG"],
   "cta": {"kind": "number", "big": "1956", "line": "THE YEAR HE WALKED FREE. HOW?"}, "end": "HOW DID HE GET OUT?",
   "name": "Sentenced to Hang for Malmedy, Free Ten Years Later"},
  {"id": "peiper_fire", "chapter": 10,
   "sentences": ["In 1976, an old SS commander lives in a French village.",
                 "Then flyers tell his neighbours who he is.",
                 "On Bastille Day, his house burns, and inside lies a man: holding a pistol."],
   "shots": [pic(1, MUG, zoom=1.3, x=0.5, y=0.3), film(2, "pp_court", 12, 3.5), pic(3, PEIPER, zoom=1.3, x=0.5, y=0.3)],
   "top": "SS COMMANDER|IN FRANCE", "key": ["FRANCE"],
   "cta": {"kind": "question"}, "end": "WHO WAS FOUND INSIDE?",
   "name": "The SS Commander Who Hid in a French Village"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "peiper.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
