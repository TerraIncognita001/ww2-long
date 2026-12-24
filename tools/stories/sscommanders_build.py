"""How Every Feared SS Commander Died, Dec 24 (F5, twin of nazideaths / nazigenerals): NEW FORMAT, voice No. 3.
Speech after sentence 1 = Robert H. Jackson's closing speech at Nuremberg, July 1946, on camera (NARA ADC-6094, 220-229 s).
Second voices: Kaltenbrunner's own testimony (ADC-5850), United News on Himmler (ARC-39066; the PICTURE there shows his body: the
sound runs over other shots). Himmler, Heydrich, Kaltenbrunner were told in nazideaths: here only new material. Critical tone.
Facts: Wikipedia articles of STORY['sources']. Research, films (NEVER seconds = bodies), photos, traps: work/sscommanders/research.md.
Traps obeyed: Eicke south of Kharkov; Dirlewanger's death = conflicting reports; Meyer acquitted of directly ordering the killings;
57,065 = captured or killed; Kaltenbrunner = head of the security office, not of the Gestapo."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
B = "Bundesarchiv Bild "
HIM_MAU = B + "183-45534-0005, Kz Mauthausen, Besuch Heinrich Himmler, Franz Ziereis.jpg"
KAL_MAU = B + "192-029, KZ Mauthausen, Himmler, Kaltenbrunner, Ziereis.jpg"
KAL_VIE = B + "101III-Zschaeckel-112-08A, Wien, TFK-Schule, Krüger, Kaltenbrunner.jpg"
KAL_CHAIR = "Ernst Kaltenbrunner.jpg"
HIM = B + "183-R99621, Heinrich Himmler.jpg"
EICKE = B + "146-1974-160-13A, Theodor Eicke.jpg"
EICKE_F = B + "101III-Wiegand-116-03, Theodor Eicke.jpg"
EICKE_H = B + "183-B17532, Heinrich Himmler und Theodor Eicke.jpg"
GLO = B + "146-2007-0188, Odilo Globocnik.jpg"
GLO_V = B + "183-2004-0920-500, Wien, Gauleiter Odilio Globocnik.jpg"
GLO_D = B + "183-S41858, Odilo Globocnik.jpg"
GLO_ST = "O Globocnik.jpg"
DIR = B + "183-S73495, Oskar Dirlewanger.jpg"
DIR_37 = "Oskar Dirlewanger in Heilbronn, 1937.jpg"
DIR_43 = "SS-Obersturmbannführer Dirlewanger and Battalion Staff, 1943.jpg"
DIR_GR = "Grave of Oskar Dirlewanger in 1960.jpg"
WAR_SS = B + "183-R97906 Warschauer Aufstand, Straßenkampf, SS.jpg"
JEC = "FriedrichJeckeln.jpg"
JEC_C = "Friedrich Jeckeln in Soviet custody.JPG"
JEC_T = "Friedrich Jeckeln on trial.jpg"
RIGA = B + "146-1970-043-42, Lettland-Riga, Ankunft von Hinrich Lohse mit Offizieren am Bahnhof.jpg"
HOSS_A = "Rudolf Höß immediately after his arrest in March 1946.jpg"
HOSS_X = "Extradition of Rudolf Höß to Poland.jpg"
HOSS_C = "Rudolf Höß in the Polish Court.jpg"
HOSS_D = "Rudolf Höß.jpg"
HOSS_N = "Rudof Höss depondo no Tribunal de Nuremberg.jpg"
HOSS_44 = "Richard Baer, Josef Mengele, Rudolf Hoess, Auschwitz. Album Höcker.jpg"
STR = "Jürgen Stroop.jpg"
STR_T = "Stroop-1951v.jpg"
STR_P = "Jürgen Stroop Poland.jpg"
STR_N = "Obwieszczenie Jurgen Stroop 23 kwietnia 1943.jpg"
POHL = "Pohl front.jpg"
POHL_S = "Pohl Death Sentence.jpg"
POHL_2 = "Pohl, Oswald.JPG"
POHL_J = "Judges Phillips, Toms, Musmanno and Speight at the Pohl Trial.jpg"
MEY = B + "101III-Ludwig-006-19, Kurt Meyer.jpg"
MEY_D = "Kurt Meyer detained.jpg"
MEY_T = "MeyerTrial.jpg"
MEY_W = B + "146-1989-099-06, Frankreich, Kurt Meyer, Fritz Witt, Max Wünsche.jpg"
DIE = "Bundesarchiv, Sepp Dietrich.jpg"
DIE_L = B + "183-J28625, Sepp Dietrich.jpg"
DIE_M = B + "101III-Gayk-006-07A, Russland, Sepp Dietrich mit Männern der LSSAH.jpg"
DIE_G = B + "101III-Mayr-033-32, Griechenland, Heinrich Himmler mit Sepp Dietrich.jpg"
DIE_R = "Marszałek Gerd von Rundstedt podczas inspekcji na Wale Atlantyckim (2-337).jpg"
WOL = B + "146-1969-171-29, Karl Wolff.jpg"
BOLZ = "Gero von Schulze-Gaevernitz visits German headquarters in Bolzano.jpg"
WOL_H = B + "183-R99057, Führerhauptquartier, Adolf Hitler mit Stab.jpg"
DOCK = B + "183-V01057-3, Nürnberger Prozess, Angeklagte.jpg"
LANDS = "Landsberg Prison (west side).jpg"

JACK_SRC = "ROBERT H. JACKSON · CLOSING SPEECH, NUREMBERG, JULY 1946"
KALT_SRC = "KALTENBRUNNER, 1946: 'AS TO WHEN THESE TWO CAMPS WERE SET UP, I AM NOT INFORMED.'"
UN_SRC = "UNITED NEWS · MAY 1945"


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def isfile(f):
    return str(f).lower().endswith((".jpg", ".jpeg", ".png"))


def bshot(d, f, x):
    return {"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": x + d}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role}, "shots": [bshot(*s) for s in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [bshot(*s) | {"source": source} for s in shots]}


def silent(after, *shots):
    return {"after": after, "shots": [bshot(d, f, x) | k for d, f, x, k in shots]}


C = [
 {"title": "", "mode": "people", "sentences": [
  "In July 1946, at Nuremberg, the American prosecutor Robert Jackson describes the men who led the terror of the SS.",
  "The court declares the SS a criminal organisation, responsible for the murder of millions.",
  "Its head, Heinrich Himmler, has already bitten on a cyanide pill, two days after he was detained.",
  "But the men who carried out his orders are hiding on farms, in mountain huts and under false names. How many of them will ever pay?",
  "The first of them never sees a court at all."],
  "shots": [film(1, "ss_jack", 14, 4, stamp=["NUREMBERG"]),
            film(2, "ss_kwit", 590, 4, note="CRIMINAL"),
            pic(3, HIM, reveal=[0.7, 0.27], name="HEINRICH HIMMLER", role="HEAD OF THE SS"),
            film(4, "ss_bunk", 22, 4), film(4, "ss_bunk", 78, 3.5),
            film(5, "ss_w654", 1053, 4)],
  "beats": [voice(1, "jackson", 0.2, 9.3, JACK_SRC, (5, "ss_jack", 209), (4.1, "ss_jack", 215))]},

 {"title": "The Man Who Built the Camps", "mode": "action", "stamp": ["KHARKOV"], "sentences": [
  "But south of Kharkov, on 26 February 1943, Theodor Eicke, a division commander of the SS, is flying over the front.",
  "Before the war, he shaped the whole system of the concentration camps, as their first inspector.",
  "It was Eicke who introduced the striped clothes of the prisoners, and the death's head on the collars of the guards.",
  "He told his men that any SS man with a soft heart should go to a monastery.",
  "In 1940, soldiers of his Totenkopf Division murdered ninety-seven British prisoners at Le Paradis, in France.",
  "One historian calls him a thug with no real military skill.",
  "Now, at about half past four in the afternoon, his small Storch plane comes over the Soviet lines.",
  "Anti-aircraft guns and rifles bring it down between two villages.",
  "The Axis press calls him a hero, and one of his regiments receives his name.",
  "When the Germans retreat, Himmler has his body moved to another cemetery in Ukraine.",
  "It was never brought home, and the grave was probably destroyed by bulldozers."],
  "shots": [film(1, "ss_w654", 1077, 2), film(1, "ss_w618", 50, 2, name="THEODOR EICKE", role="COMMANDER, SS DIVISION TOTENKOPF"),
            pic(2, EICKE, zoom=1.15, x=0.5, y=0.25), film(3, "ss_bunk", 5, 4), pic(4, EICKE_H, zoom=1.05),
            pic(5, EICKE_F, zoom=1.1, x=0.5, y=0.3, note="97 PRISONERS"), film(6, "ss_w618", 43, 4), film(7, "ss_w654", 591, 2.5),
            film(8, "ss_w654", 1058.2, 3.4), film(9, "ss_w618", 53, 2), pic(9, EICKE, zoom=1.6, x=0.5, y=0.22),
            pic(10, EICKE_H, zoom=1.5, x=0.4, y=0.3), film(11, "ss_w654", 1102.5, 2.4)],
  "beats": [silent(8, (3, "ss_w654", 1055, {"sfx": "explosion_far"}), (3, "ss_w719", 933, {}))]},

 {"title": "The Mountain Hut", "mode": "people", "stamp": ["CARINTHIA"], "sentences": [
  "But in Carinthia, in Austria, on 31 May 1945, British soldiers climb a mountain to find a man who ran death camps.",
  "Odilo Globocnik led Operation Reinhard, the murder of around one and a half million Jews.",
  "The camps of Belzec, Sobibor and Treblinka were under his control.",
  "He proposed to Himmler himself that people should be murdered as on an assembly line.",
  "Now the soldiers find him in the high meadows, with seven other wanted Nazis.",
  "He is taken down to Paternion, to be questioned.",
  "Before the first question, he bites on a cyanide capsule.",
  "Himmler had died in the same way, eight days before.",
  "In the village, the priest reportedly refuses to have such a man in consecrated ground.",
  "So he is buried outside the churchyard, next to the outer wall, without ceremony."],
  "shots": [film(1, "ss_himn", 263, 4), film(1, "ss_himn", 285, 2),
            pic(2, GLO, reveal=[0.7, 0.27], name="ODILO GLOBOCNIK", role="SS AND POLICE LEADER, LUBLIN"),
            pic(3, GLO_ST, zoom=1.2, x=0.5, y=0.2), pic(4, HIM_MAU, zoom=1.05), film(5, "ss_himn", 276, 4),
            pic(6, GLO_V, zoom=1.1), film(7, "ss_himn", 364, 2.6), film(8, "ss_w746", 198, 1.6), film(8, "ss_gcf", 185, 2.6),
            pic(9, GLO_D, zoom=1.1), pic(10, GLO_ST, zoom=1.7, x=0.5, y=0.15)],
  "beats": [quote(3, "the vilest individual in the vilest organization ever known", "MICHAEL ALLEN", "HISTORIAN, ON GLOBOCNIK",
                  (5, "ss_bunk", 14.2)),   # not Globocnik's photo: the plate names the historian
            voice(8, "unhim", 0.2, 8.1, UN_SRC, (3.9, "ss_himn", 256), (4.0, "ss_w746", 170.6))]},

 {"title": "The Hunting Lodge", "mode": "people", "stamp": ["ALTSHAUSEN"], "sentences": [
  "But near Altshausen, in southern Germany, a man in civilian clothes still hopes to disappear.",
  "He is Oskar Dirlewanger, the commander of an SS unit first formed from convicted poachers.",
  "In Belarus, his men locked villagers in barns, and set the barns on fire.",
  "In Warsaw, in 1944, he was responsible for up to thirty thousand deaths, most of them civilians.",
  "Even the SS general in command there wanted him removed from the city.",
  "On 1 June 1945, the French authorities arrest him in a remote hunting lodge, under a false name.",
  "A Jewish survivor of one of the camps has recognised him.",
  "Within a week, he is dead.",
  "Officially, the causes are natural; other reports say that he was beaten to death by Polish guards.",
  "For years, rumours place him in Egypt, as a bodyguard of the president.",
  "In 1960, the grave in Altshausen is opened.",
  "The old war injuries on the skeleton match his.",
  "He had been lying there since 1945."],
  "shots": [film(1, "ss_himn", 285, 2), pic(1, DIR_37, zoom=1.1), pic(2, DIR, reveal=[0.7, 0.28], name="OSKAR DIRLEWANGER", role="COMMANDER, SS SPECIAL UNIT"),
            pic(3, DIR_43, zoom=1.05), film(4, "ss_w729", 385, 4, note="30,000 DEATHS"), film(4, "ss_w731", 592, 4), pic(5, WAR_SS, zoom=1.05),
            pic(6, DIR, zoom=1.5, x=0.5, y=0.25), film(7, "ss_bunk", 98, 4), film(8, "ss_bunk", 31, 4), film(9, "ss_bunk", 176, 4),
            pic(9, DIR_43, zoom=1.5, x=0.45, y=0.35), pic(10, DIR_37, zoom=1.5, x=0.5, y=0.4),
            pic(11, DIR_GR, zoom=1.1, x=0.5, y=0.35), film(12, "ss_w731", 608, 2.5), pic(13, DIR_GR, zoom=1.5, x=0.5, y=0.6)],
  "beats": [silent(4, (3, "ss_w731", 619, {"sfx": "fire_burning"}), (3, "ss_w729", 393, {}))]},

 {"title": "The Doctor in the Cabin", "mode": "people", "stamp": ["12 MAY", "1945"], "sentences": [
  "But on 12 May 1945, in a cabin high above the Austrian town of Altaussee, the head of the SS security office says that he is a doctor.",
  "Ernst Kaltenbrunner took over the office of Reinhard Heydrich, who was killed by Czech and Slovak soldiers in Prague.",
  "An American patrol has climbed for six hours in the dark, over mountains and ice, to reach him.",
  "He comes out without a shot, and shows false papers.",
  "It almost works.",
  "But when the prisoners are led into the town, his mistress sees him, calls out, and embraces him.",
  "At Nuremberg, he denies almost everything.",
  "He even says that he never visited the camp of Mauthausen, but there are documents of his visit.",
  "People in the courtroom laugh.",
  "On 16 October 1946, he is hanged."],
  "shots": [pic(1, KAL_VIE, zoom=1.1), pic(1, KAL_VIE, zoom=1.6, x=0.6, y=0.35, name="ERNST KALTENBRUNNER", role="HEAD OF THE REICH SECURITY MAIN OFFICE"),
            film(2, "ss_w615", 218, 2), film(2, "ss_w615", 222, 4), film(3, "ss_bunk", 145, 3.3), film(4, "ss_kdock", 465, 4),
            film(5, "ss_kdock", 421, 3), film(6, "ss_kdock", 426, 4), film(7, "ss_kwit", 609, 4),
            pic(8, KAL_MAU, zoom=1.05), pic(8, KAL_MAU, zoom=1.6, x=0.55, y=0.3), pic(9, DOCK, zoom=1.05),
            pic(10, KAL_CHAIR, zoom=1.05)],
  "beats": [voice(7, "kalt", 0.15, 8.2, KALT_SRC, (4.0, "ss_kwit", 629), (4.0, "ss_kwit", 641))]},

 {"title": "One Day in Riga", "mode": "people", "stamp": ["RIGA"], "sentences": [
  "But in Riga, in January 1946, one SS general does not deny what he did.",
  "Friedrich Jeckeln commanded death squads in the occupied Soviet Union.",
  "He invented his own system for shooting thousands of people in a day.",
  "At Babi Yar, 33,771 people were killed with it in two days.",
  "At Rumbula, outside Riga, he watched as twenty-five thousand more were murdered.",
  "He received a medal for it.",
  "The Red Army captured him in the Battle of Halbe, south of Berlin.",
  "Now a Soviet military tribunal tries him in the city where he gave the orders.",
  "On 3 February 1946, he is found guilty, and sentenced to death.",
  "He is hanged the same day, in front of about four thousand people."],
  "shots": [pic(1, JEC_T, zoom=1.1), pic(2, JEC, reveal=[0.6, 0.25], name="FRIEDRICH JECKELN", role="HIGHER SS AND POLICE LEADER"),
            film(3, "ss_w622", 501, 3), film(4, "ss_w654", 1054, 3.5, note="33,771 PEOPLE"), pic(5, RIGA, zoom=1.05),
            film(6, "ss_w746", 190, 3), film(7, "ss_himn", 265, 3), pic(8, JEC_C, zoom=1.1, x=0.5, y=0.25),
            pic(9, JEC_T, zoom=1.5, x=0.3, y=0.4), pic(10, RIGA, zoom=1.5, x=0.5, y=0.4), film(10, "ss_bunk", 8, 3.5)],
  "beats": [quote(8, "I have to take full responsibility for what happened in the borders of Ostland, within SS, SD and the Gestapo.",
                  "FRIEDRICH JECKELN", "TO THE TRIBUNAL IN RIGA, 1946", (4.5, JEC_C, 0), (5, "ss_kdock", 220))]},

 {"title": "The Gardener", "mode": "people", "stamp": ["GOTTRUPEL"], "sentences": [
  "But in Gottrupel, in the north of Germany, a gardener called Franz Lang lives quietly for almost a year.",
  "In 1946, British soldiers come to his house.",
  "Their captain is Hanns Alexander, a German Jew who fled to England ten years before.",
  "The man insists that he is only a gardener.",
  "Alexander sees his wedding ring, and orders him to take it off.",
  "Inside the ring is a name: Rudolf Höss.",
  "He was the commandant of Auschwitz.",
  "At Nuremberg, he gives a detailed account of his crimes.",
  "An American psychologist talks to him, and finds no sign of remorse.",
  "Then he is handed over to Poland, and sentenced to death.",
  "On 16 April 1947, he is hanged at Auschwitz, beside the crematorium.",
  "Former prisoners had asked for it to be done there."],
  "shots": [film(1, "ss_himn", 350.2, 1.9), film(1, "ss_himn", 256, 3), film(2, "ss_himn", 264, 2.6), film(3, "ss_bunk", 100, 3.2), film(4, "ss_bunk", 80, 3.8),
            pic(5, HOSS_A, zoom=1.5, x=0.5, y=0.3), pic(6, HOSS_A, zoom=1.05, name="RUDOLF HÖSS", role="COMMANDANT OF AUSCHWITZ"),
            pic(7, HOSS_44, zoom=1.05), pic(8, HOSS_N, zoom=1.1, x=0.5, y=0.3), film(9, "ss_kdock", 397, 4), pic(10, HOSS_X, zoom=1.05),
            pic(10, HOSS_C, zoom=1.1, x=0.5, y=0.3), pic(11, HOSS_D, zoom=1.1, x=0.5, y=0.3), pic(12, HOSS_D, zoom=1.6, x=0.5, y=0.25)],
  "beats": [quote(10, "In the solitude of my prison cell, I have come to the bitter recognition that I have sinned gravely against humanity.",
                  "RUDOLF HÖSS", "FOUR DAYS BEFORE HIS EXECUTION", (4.5, HOSS_C, 0), (4.5, "ss_land", 41))]},

 {"title": "The Cell in Warsaw", "mode": "action", "stamp": ["WARSAW"], "sentences": [
  "But in Warsaw, in May 1943, another SS general is celebrating a victory over people who had almost no weapons.",
  "Jürgen Stroop has crushed the uprising of the Warsaw Ghetto.",
  "He reports 57,065 people captured or killed, in a book bound in black leather.",
  "He presses the button that blows up the Great Synagogue himself.",
  "In May 1945, he gives himself up to the Americans, with false papers and a cyanide tablet.",
  "At Nuremberg, his own report is used as evidence.",
  "An American court convicts him for the murder of captured airmen, and he is handed over to Poland.",
  "In Warsaw, he spends 255 days in a cell with Kazimierz Moczarski, a man of the Polish resistance who once had orders to kill him.",
  "Moczarski asks him why he did not take the poison.",
  "Later, he writes these conversations down in a book.",
  "The court calls Stroop a being devoid of human feeling.",
  "On 6 March 1952, he is hanged in Warsaw, and says that he feels no guilt."],
  "shots": [film(1, "ss_w731", 572, 4), pic(2, STR, zoom=1.1, x=0.5, y=0.3, name="JÜRGEN STROOP", role="SS AND POLICE LEADER, WARSAW"),
            pic(3, STR_N, zoom=1.0, note="57,065 PEOPLE"), film(4, "ss_w731", 641, 4), pic(5, STR, zoom=1.6, x=0.5, y=0.28), film(6, "ss_jack", 30, 4),
            film(7, "ss_d45", 57, 4), film(7, "ss_d45", 33, 2), pic(8, STR_P, zoom=1.05), film(8, "ss_bunk", 101, 2.5), film(9, "ss_land", 42, 4),
            film(10, "ss_land", 26, 4), pic(11, STR_T, zoom=1.1, x=0.5, y=0.3), pic(12, STR_T, zoom=1.6, x=0.5, y=0.2), film(12, "ss_land", 114, 3.5)],
  "beats": [quote(9, "It's really quite simple. I was afraid.", "JÜRGEN STROOP", "TO HIS CELLMATE", (4.5, STR_P, 0)),
            silent(4, (3, "ss_w731", 596, {"sfx": "explosion_far"}), (3, "ss_w729", 404, {}))]},

 {"title": "The Farmhand", "mode": "people", "stamp": ["BREMEN"], "sentences": [
  "But near Bremen, in May 1946, British soldiers take a farmhand out of his field.",
  "He is Oswald Pohl, the head of the SS economic office, and all the concentration camps were under him.",
  "He rented out the prisoners as slave labour, and counted the profit.",
  "His office collected the gold, the clothes and the hair of the dead.",
  "An American court at Nuremberg tries him in 1947.",
  "Pohl does not deny that he knew of the murders, but calls himself a mere administrator.",
  "On 3 November 1947, he is sentenced to death.",
  "He appeals again and again, for more than three years.",
  "In prison, he returns to the Catholic Church, and publishes a book about his way to God.",
  "Shortly after midnight on 7 June 1951, he is hanged in Landsberg prison."],
  "shots": [pic(1, POHL_2, zoom=1.0), pic(2, POHL, zoom=1.1, x=0.5, y=0.3, name="OSWALD POHL", role="HEAD OF THE SS ECONOMIC OFFICE"),
            film(3, "ss_pohl", 98, 4), pic(4, HIM_MAU, zoom=1.5, x=0.4, y=0.4), film(5, "ss_pohl", 455, 4), film(6, "ss_pohl", 8, 4),
            pic(7, POHL_S, zoom=1.05), film(8, "ss_land", 8, 4), film(9, "ss_land", 44, 3), pic(9, POHL, zoom=1.6, x=0.5, y=0.3),
            film(10, "ss_land", 122, 4), film(10, "ss_land", 19, 3)],
  "beats": [silent(7, (3, "ss_pohl", 345, {}), (3, "ss_pohl", 14, {}))]},

 {"title": "The Cancelled Execution", "mode": "action", "stamp": ["7 JANUARY", "1946"], "sentences": [
  "But on 7 January 1946, a Canadian firing squad is supposed to shoot an SS general, and it is told to wait.",
  "Kurt Meyer led the SS division Hitler Youth in Normandy.",
  "At his headquarters, the Abbaye Ardenne, his troops murdered eighteen Canadian prisoners.",
  "In September 1944, he hid in a barn in Belgium, and a farmer told the resistance.",
  "A Canadian court finds him responsible, and sentences him to be shot.",
  "The place is chosen, and the firing party is ready.",
  "Then the Canadian general Christopher Vokes changes the sentence to prison for life.",
  "In 1954, Meyer is a free man.",
  "He tells about eight thousand former SS men that, except for one massacre, their troops committed no crimes.",
  "He dies of a heart attack on 23 December 1961, his fifty-first birthday.",
  "Fifteen thousand people come to his funeral."],
  "shots": [pic(1, MEY_D, zoom=1.1, x=0.5, y=0.3), film(1, "ss_land", 30, 3), pic(2, MEY, zoom=1.1, x=0.5, y=0.25, name="KURT MEYER", role="COMMANDER, 12TH SS PANZER DIVISION"),
            film(2, "ss_w719", 728, 3), film(3, "ss_w719", 577, 4, note="18 PRISONERS"), film(3, "ss_w719", 567, 1), film(4, "ss_w719", 922, 4),
            pic(5, MEY_T, zoom=1.05), pic(6, MEY_D, zoom=1.7, x=0.4, y=0.25), pic(7, MEY_T, zoom=1.5, x=0.5, y=0.4),
            film(8, "ss_land", 11, 4), pic(9, MEY_W, zoom=1.05), film(9, "ss_w622", 568, 4), pic(10, MEY, zoom=1.6, x=0.5, y=0.25),
            film(11, "ss_w622", 544, 4)],
  "beats": [quote(6, "A volley will crack out in a sandpit somewhere and my body will disappear into a nameless grave.",
                  "KURT MEYER", "BEFORE THE PLANNED EXECUTION", (4, "ss_land", 116), (4, "ss_bunk", 45)),
            silent(3, (3, "ss_w719", 863, {"sfx": "machine_gun"}), (3, "ss_w719", 940, {}))]},

 {"title": "Defendant Number Eleven", "mode": "people", "stamp": ["DACHAU"], "sentences": [
  "But at Dachau, in the summer of 1946, the first commander of Hitler's bodyguard sits in the dock as defendant number eleven.",
  "He is Sepp Dietrich, a general of the Waffen-SS.",
  "In 1934, he provided the firing squad for Hitler's rivals in the SA.",
  "In December 1944, soldiers of his army murdered American prisoners near Malmedy.",
  "An American court sentences him to prison for life, and later shortens it to twenty-five years.",
  "After ten, he walks out of Landsberg prison.",
  "But the shootings of 1934 come back.",
  "A German court gives him eighteen months, and he returns to the same prison.",
  "He is let out because of a bad heart, and dies of a heart attack in 1966.",
  "Six thousand people come to his funeral, many of them former SS men."],
  "shots": [film(1, "ss_mal", 306, 4), film(1, "ss_bunk", 105.2, 2.6), pic(2, DIE, zoom=1.1, x=0.5, y=0.28, name="SEPP DIETRICH", role="GENERAL OF THE WAFFEN-SS"),
            film(3, "ss_w594", 172, 4), film(4, "ss_w654", 1159, 3.5), pic(4, DIE_L, zoom=1.05), film(5, "ss_mal", 353, 4), film(5, "ss_mal", 3, 3.5),
            pic(6, LANDS, zoom=1.0, trim=[0, 0, 0, 0.1]), pic(7, DIE_G, zoom=1.1, trim=[0, 0, 0, 0.06]), film(8, "ss_land", 34, 3.5),
            pic(9, DIE_L, zoom=1.6, x=0.45, y=0.35), film(10, "ss_w622", 586, 3), pic(10, DIE_M, zoom=1.05)],
  "beats": [silent(4, (3, "ss_w594", 167, {}), (3, "ss_w594", 181, {}))]},

 {"title": "The Witness", "mode": "people", "stamp": ["ITALY"], "sentences": [
  "But in Italy, in the spring of 1945, one SS general finds a better way out than poison or flight.",
  "Karl Wolff, once the chief of Himmler's personal staff, secretly offers the Americans the surrender of the German forces there.",
  "It ends the war in Italy several days before the rest of Europe.",
  "At Nuremberg, he is not a defendant, but a witness.",
  "In 1962, the trial of Adolf Eichmann brings his name back.",
  "In 1964, a German court finds him guilty of deporting three hundred thousand Jews to Treblinka.",
  "He is sentenced to fifteen years, and released after seven.",
  "He appears in television documentaries about the SS, and dies in a hospital in 1984.",
  "Of the seventy thousand SS members involved in crimes in the camps, fewer than two thousand were ever tried.",
  "Some of the most feared men in Europe ended on the gallows, and some of them simply grew old."],
  "shots": [film(1, "ss_himn", 276.5, 3.5), pic(2, WOL, reveal=[0.65, 0.27], name="KARL WOLFF", role="CHIEF OF HIMMLER'S PERSONAL STAFF"), pic(3, BOLZ, zoom=1.05),
            film(4, "ss_jack", 50, 4), film(5, "ss_mal", 334, 4), pic(6, BOLZ, zoom=1.6, x=0.6, y=0.4), film(6, "ss_jack", 60, 4), film(7, "ss_land", 128, 4),
            pic(8, WOL, zoom=1.5, x=0.5, y=0.25), film(9, "ss_mal", 518, 4, note="70,000"), film(9, "ss_bunk", 25, 4), film(10, "ss_bunk", 188, 6)]},
]


def cr(t):
    return t + " (public domain, via Internet Archive)"


def wo(n, date, path, crop):
    return {"url": IA + path, "mono": True, "crop": crop,
            "credit": f"Die Deutsche Wochenschau {n} ({date}) (public domain in the US as seized enemy property, via Internet Archive)"}


FILMS = {
 "ss_jack": {"url": IA + "ADC-6094/ADC-6094.mov", "mono": True, "credit": cr("War Crimes Trials, Nuremberg, July 1946 (Justice Jackson's closing speech): US Army Signal Corps / NARA ADC-6094")},
 "ss_kwit": {"url": IA + "ADC-5850/ADC-5850.mov", "mono": True, "credit": cr("War Crimes Trials, Nuremberg, 12 April 1946 (Kaltenbrunner testifies): US Army Signal Corps / NARA ADC-5850")},
 "ss_kdock": {"url": IA + "ADC-5871/ADC-5871.mov", "mono": True, "credit": cr("War Crimes Trials, Nuremberg, 1946 (Kaltenbrunner in the dock): US Army Signal Corps / NARA ADC-5871")},
 "ss_himn": {"url": IA + "ARC-39066/ARC-39066.mov", "mono": True, "credit": cr("United News, May 1945: Office of War Information / NARA 39066")},
 "ss_pohl": {"url": IA + "111-adc-6440/111-adc-6440.mp4", "mono": True, "crop": "710:400:0:20", "credit": cr("Pohl case, Nuremberg, March 1947: US Army Signal Corps / NARA 111-ADC-6440")},
 "ss_bunk": {"url": IA + "ADC-6009b/ADC-6009b.mov", "mono": True, "credit": cr("SS compound and bunker, Dachau, May 1946: US Army Signal Corps / NARA ADC-6009b")},
 "ss_land": {"url": IA + "ADC-4196a/ADC-4196a.mov", "mono": True, "credit": cr("Landsberg prison, 30 April 1945: US Army Signal Corps / NARA ADC-4196a")},
 "ss_mal": {"url": IA + "ADC-6086/ADC-6086.mov", "mono": True, "credit": cr("Malmedy massacre trial, Dachau, 1946: US Army Signal Corps / NARA ADC-6086")},
 "ss_d45": {"url": IA + "1945-10-22_Nazi_War_Criminal_Sentenced/1945-10-22_Nazi_War_Criminal_Sentenced.mp4", "mono": True, "crop": "596:336:4:50", "credit": cr("Universal Newsreel, 22 October 1945")},
 "ss_w594": wo(594, "January 1942", "1942-01-21-Die-Deutsche-Wochenschau-594/1942-01-21-DieDeutscheWochenschauNr.59422m18s720x544.mkv", "694:390:16:8"),
 "ss_w615": wo(615, "June 1942", "1942-06-18-Die-Deutsche-Wochenschau-615/1942-06-18-DieDeutscheWochenschauNr.61529m17s720x544.mkv", "700:394:10:66"),
 "ss_w618": wo(618, "July 1942", "1942-07-08-Die-Deutsche-Wochenschau-618/1942-07-08-DieDeutscheWochenschauNr.61831m05s720x544.mkv", "694:390:16:8"),
 "ss_w622": wo(622, "August 1942", "1942-08-05-Die-Deutsche-Wochenschau-622/1942-08-05-DieDeutscheWochenschauNr.62224m26s720x544AuszugTonstoerungen.mkv", "630:354:20:130"),
 "ss_w654": wo(654, "March 1943", "1943-03-17-Die-Deutsche-Wochenschau-654/1943-03-17-DieDeutscheWochenschauNr.65420m50s720x544.mkv", "700:394:10:66"),
 "ss_w719": wo(719, "June 1944", "1944-06-14-Die-Deutsche-Wochenschau-719/1944-06-14-DieDeutscheWochenschauNr.71916m10s720x544.mkv", "700:394:10:66"),
 "ss_w729": wo(729, "August 1944", "1944-08-23-Die-Deutsche-Wochenschau-729/1944-08-23-DieDeutscheWochenschauNr.72912m58s720x544.mkv", "700:394:10:70"),
 "ss_w731": wo(731, "September 1944", "1944-09-06-Die-Deutsche-Wochenschau-731/1944-09-06-DieDeutscheWochenschauNr.73111m54s720x544.mkv", "700:394:10:70"),
 "ss_w746": wo(746, "December 1944", "1944-12-21-Die-Deutsche-Wochenschau-746/1944-12-21-DieDeutscheWochenschauNr.74613m17s720x544.mkv", "694:390:16:8"),
 "ss_gcf": {"url": IA + "GermanConfiscatedFilm/German%20Confiscated%20Film%201939-1945.mp4", "mono": True, "credit": cr("German Confiscated Film 1939-1945: US National Archives")},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Schutzstaffel",
 "sources": ["Schutzstaffel", "Heinrich Himmler", "Theodor Eicke", "Odilo Globocnik", "Oskar Dirlewanger", "Ernst Kaltenbrunner",
             "Reinhard Heydrich", "Friedrich Jeckeln", "Rudolf Höss", "Jürgen Stroop", "Oswald Pohl", "Kurt Meyer",
             "Sepp Dietrich", "Karl Wolff", "Robert H. Jackson", "Nuremberg trials"],
 "title": "How Every Feared SS Commander Died",
 "question": "Who got off too lightly: Kurt Meyer, Sepp Dietrich or Karl Wolff?",
 "summary": ("Eicke shot down near Kharkov, Globocnik's cyanide, Dirlewanger's grave opened in 1960, Kaltenbrunner given away by an "
             "embrace, Jeckeln hanged in Riga, the commandant of Auschwitz betrayed by his wedding ring, Stroop and his cellmate, "
             "Pohl in Landsberg, and the ones who went free: Kurt Meyer, Sepp Dietrich and Karl Wolff. How the most feared "
             "commanders of the SS ended, told with US Army film of the trials and the voices of Nuremberg."),
 "tags": ["SS commanders", "Waffen-SS", "how they died", "Heinrich Himmler", "Kaltenbrunner", "Dirlewanger", "Rudolf Hoss",
          "Jurgen Stroop", "Sepp Dietrich", "Kurt Meyer", "Karl Wolff", "Nuremberg trials", "war criminals", "WW2 history",
          "WW2 documentary"],
 "pronounce": {"Eicke": "Eye-ke", "Theodor": "Tay-oh-dor", "Totenkopf": "Toh-ten-kopf", "Storch": "Shtorkh", "Kharkov": "Har-kov",
               "Le Paradis": "Luh Pa-ra-dee", "Globocnik": "Glo-botch-nik", "Odilo": "Oh-dee-lo", "Carinthia": "Ka-rin-thee-a",
               "Paternion": "Pa-ter-nee-on", "Belzec": "Bel-zhets", "Sobibor": "So-bee-bor", "Treblinka": "Tre-blin-ka",
               "Dirlewanger": "Deer-le-vang-er", "Altshausen": "Alts-how-zen", "Kaltenbrunner": "Kal-ten-broon-er",
               "Heydrich": "High-drikh", "Altaussee": "Alt-ow-say", "Mauthausen": "Mowt-how-zen", "Nuremberg": "Nyoo-rem-berg",
               "Jeckeln": "Yek-eln", "Babi Yar": "Ba-bee Yar", "Rumbula": "Room-boo-la", "Riga": "Ree-ga", "Halbe": "Hal-be",
               "Gottrupel": "Got-troo-pel", "Höss": "Hurss", "Hanns": "Hans", "Stroop": "Shtrohp", "Jürgen": "Yoor-gen",
               "Kazimierz Moczarski": "Ka-zhee-myesh Mo-char-skee", "Moczarski": "Mo-char-skee", "Oswald": "Oz-valt", "Pohl": "Pole",
               "Landsberg": "Lants-berg", "Meyer": "My-er", "Abbaye Ardenne": "Ab-bay Ar-den", "Vokes": "Vohks",
               "Dietrich": "Deet-rikh", "Waffen": "Vaf-fen", "Malmedy": "Mal-may-dee", "Dachau": "Dakh-ow", "Wolff": "Volf",
               "Eichmann": "Eyekh-man", "Himmler": "Him-ler"},
 "films": FILMS,
 "period_audio": {
  "jackson": {"file": "Jackson Closing Speech Nuremberg July 1946.mp3", "url": "https://archive.org/details/ADC-6094",
              "speaker": "Justice Robert H. Jackson", "date": "JULY 1946",
              "credit": "Justice Robert H. Jackson, closing speech at Nuremberg, July 1946: US Army Signal Corps / NARA ADC-6094 (public domain, via Internet Archive)",
              "text": "Kaltenbrunner, the grand inquisitor, took up the bloody mantle of Heydrich to stifle opposition and terrorize compliance",
              "excerpt": "219.7-235 s of the reel's sound, highpass, light denoise, loudness normalised"},
  "kalt": {"file": "Kaltenbrunner Testimony Nuremberg April 1946.mp3", "url": "https://archive.org/details/ADC-5850",
           "speaker": "Ernst Kaltenbrunner", "date": "APRIL 1946",
           "credit": "Ernst Kaltenbrunner testifies at Nuremberg, 12 April 1946: US Army Signal Corps / NARA ADC-5850 (public domain, via Internet Archive)",
           "text": "Über den Zeitpunkt der Errichtung dieser beiden Konzentrationslager bin ich nicht orientiert.",
           "excerpt": "628.8-637.1 s of the reel's sound"},
  "unhim": {"file": "United News Himmler May 1945.mp3", "url": "https://archive.org/details/ARC-39066",
            "speaker": "United News narrator", "date": "MAY 1945",
            "credit": "United News, May 1945: Office of War Information / NARA 39066 (public domain, via Internet Archive)",
            "text": "In Lüneburg lies the body of the most hated man in Europe, Heinrich Himmler, chief of the Nazi secret police and the savage SS troops.",
            "excerpt": "350.1-358.4 s of the newsreel's sound"}},
 "pre": [{"dur": 2.8, "film": "ss_jack", "from": 111.5, "to": 114.3, "stamp": ["JULY", "1946"], "sfx": "low_rumble"}],
 "tone": [HIM, EICKE, GLO, DIR, JEC, JEC_C, HOSS_A, STR, STR_T, POHL, MEY, DIE, WOL],
 "whole": [STR_N, POHL_2, LANDS],
 "trims": {HOSS_C: [0, 0, 0, 0.12], HOSS_D: [0, 0, 0, 0.12], STR_P: [0, 0.12, 0, 0]},
 "thumb": {"file": DIE},
 "cover": {"layout": "split", "file": HIM, "file2": DIR, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.28, "x2": 0.5, "y2": 0.25,
           "plates": "HIMMLER|DIRLEWANGER", "words": "HOW THEY DIED", "words_pos": "bottom", "text": ["HOW THEY DIED"], "key": ["DIED"],
           "note": "the fate of every feared SS commander",
           "variants": [
            {"layout": "nickname", "file": HOSS_A, "grade": "tone", "x": 0.5, "y": 0.3, "sub": "BETRAYED BY HIS", "key": "RING",
             "words": "RUDOLF HÖSS · 1946"},
            {"layout": "split", "file": DIE, "file2": STR, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.28, "x2": 0.5, "y2": 0.3,
             "plates": "DIETRICH|STROOP", "words": "HOW THEY DIED", "key": "", "sub": "", "words_pos": "bottom"}]},
 "promos": [
  {"id": "sscommanders_hoss", "chapter": 6,
   "sentences": ["A gardener in northern Germany has a secret.", "A British captain notices his wedding ring, and orders him to take it off.",
                 "Inside the ring is a name: Rudolf Höss."],
   "shots": [film(1, "ss_himn", 350.2, 1.9), film(2, "ss_bunk", 80, 4), pic(3, HOSS_A, zoom=1.5, x=0.5, y=0.3)],
   "top": "BETRAYED BY|HIS RING", "key": ["RING"],
   "cta": {"kind": "redacted", "line": "THE COMMANDANT OF", "hidden": "AUSCHWITZ"}, "end": "WHO WAS HE?",
   "name": "The Gardener's Wedding Ring Gave Him Away"},
  {"id": "sscommanders_meyer", "chapter": 9,
   "sentences": ["A Canadian firing squad is ready to shoot an SS general.", "The place is chosen, and so is the day.",
                 "Then a Canadian general makes his decision: prison for life."],
   "shots": [pic(1, MEY_D, zoom=1.2, x=0.5, y=0.3), film(2, "ss_land", 116, 4), pic(3, MEY_T, zoom=1.2)],
   "top": "SS GENERAL|TO BE SHOT", "key": ["SS"],
   "cta": {"kind": "number", "big": "15,000", "line": "PEOPLE AT HIS FUNERAL. WHY?"}, "end": "WAS HE SHOT?",
   "name": "The Firing Squad Was Ready for This SS General"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "sscommanders.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
