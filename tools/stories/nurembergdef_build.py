"""How Every Defendant at Nuremberg Ended (NEW FORMAT, F5, slot Mon 28.12 21:00 London): the 24 men indicted before the
International Military Tribunal, grouped by fate. Facts: work/nurembergdef/sources (the full Wikipedia articles).
Not repeated from earlier videos: Göring + Kelley, the bunker, Kaltenbrunner's capture and testimony, the wives, the
hangings themselves. New reels (Nuremberg close-ups of nearly every defendant): nd_close (ADC-5912), nd_funk (ADC-5914),
nd_jodl (ADC-6014), nd_speer (ADC-6041), nd_papen (ADC-6449), nd_strei (ADC-5906)."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
B = "Bundesarchiv Bild "
SP = "Kriegsverbrechergefängnis Spandau - "


def cr(t):
    return t + " (public domain, via Internet Archive)"


SQ = "704:472:8:4,scale=640:472"          # 720x480 with 10:11 pixels: black edge off, square pixels (faces keep their shape)
FILMS = {
 "nd_close": {"url": IA + "111-adc-5912/111-adc-5912.mp4", "mono": True, "crop": SQ,
              "credit": cr("Close-ups, War Crimes Trials, Nuremberg, 5-6 May 1946: US Army Signal Corps / NARA 111-ADC-5912")},
 "nd_funk": {"url": IA + "ADC-5914/ADC-5914.mov", "mono": True,
             "credit": cr("War Crimes Trials, Nuremberg, 4 May 1946 (Funk testifies): US Army Signal Corps / NARA ADC-5914")},
 "nd_jodl": {"url": IA + "ADC-6014/ADC-6014.mov", "mono": True,
             "credit": cr("War Crimes Trials, Nuremberg, 4 June 1946 (Jodl testifies): US Army Signal Corps / NARA ADC-6014")},
 "nd_speer": {"url": IA + "111-adc-6041/111-adc-6041.mp4", "mono": True, "crop": SQ,
              "credit": cr("War Crimes Trials, Nuremberg, June 1946 (Speer testifies): US Army Signal Corps / NARA 111-ADC-6041")},
 "nd_papen": {"url": IA + "111-adc-6449/111-adc-6449.mp4", "mono": True, "crop": SQ,
              "credit": cr("Von Papen verdict, Nuremberg, 24 February 1947: US Army Signal Corps / NARA 111-ADC-6449")},
 "nd_strei": {"url": IA + "ADC-5906/ADC-5906.mov", "mono": True,
              "credit": cr("War Crimes Trials, Nuremberg, 26 April 1946 (Streicher testifies): US Army Signal Corps / NARA ADC-5906")},
 "nc_fin": {"url": "https://commons.wikimedia.org/wiki/Special:FilePath/WAR_CRIMES_TRIALS_-_NUREMBERG_Short_excerpts_from_the_final_speeches_made_by_defendants.webm",
            "crop": "660:371:24:50", "mono": True,
            "credit": "Nuremberg, the defendants' final speeches, 31 August 1946: US Army Signal Corps / NARA 111-ADC-6163 (public domain, via Wikimedia Commons)"},
 "kl_sent2": {"url": IA + "ADC-10018/ADC-10018.mp4", "mono": True,
              "credit": cr("Sentencing of Nazi War Leaders, 1946: US Army Signal Corps / NARA ADC-10018")},
 "kl_plea": {"url": IA + "ADC-9930/ADC-9930.mp4", "mono": True,
             "credit": cr("The pleas at Nuremberg, 21 November 1945: US Army Signal Corps / NARA ADC-9930")},
}
FILMS |= {
 "nw_bgh": {"url": IA + "111-adc-4490/111-adc-4490.mp4", "mono": True,
            "credit": cr("101st Airborne at Berchtesgaden, May 1945: US Army Signal Corps / NARA 111-ADC-4490")},
 "ss_himn": {"url": IA + "ARC-39066/ARC-39066.mov", "mono": True,
             "credit": cr("United News, May 1945: Office of War Information / NARA 39066")},
 "ss_kdock": {"url": IA + "ADC-5871/ADC-5871.mov", "mono": True,
              "credit": cr("War Crimes Trials, Nuremberg, 1946: US Army Signal Corps / NARA ADC-5871")},
 "open45": {"url": IA + "1945-11-29_Nuremberg_War_Crimes_Trials_Open/1945-11-29_Nuremberg_War_Crimes_Trials_Open.mp4",
            "mono": True, "crop": "608:342:26:70",
            "credit": cr("Universal Newsreel, 29 November 1945, 'Nuremberg War Crimes Trials Open'")},
 "nz_guilty": {"url": IA + "1946-10-08_21_Nazi_Chiefs_Guilty/1946-10-08_21_Nazi_Chiefs_Guilty.mp4", "mono": True,
               "crop": "590:332:26:74", "credit": cr("Universal Newsreel, 8 October 1946, 'Twenty-one Nazi Chiefs Guilty'")},
 "kl_ruins": {"url": IA + "ADC-9996/ADC-9996.mp4", "mono": True,
              "credit": cr("Reich Ruins, September 1945: US Army / NARA 111-ADC-9996")},
}

NARA_W = "German War Crimes Trials. Nuernberg & Dachau - NARA - "
CELL = NARA_W + "292606.jpg"
CORR = NARA_W + "292605.jpg"
LEY = B + "183-2008-0922-501, Robert Ley.jpg"
LEY_W = B + "183-E08933, Hamburg, KdF-Leistungsschau.jpg"
LEY_M = "Anton Mussert, Wilhelm Ritterbusch und Robert Ley.jpg"
KRU = "Krupp von Bohlen LCCN2014703648.jpg"
KRU_T = B + "102-12331, Gustav Krupp von Bohlen und Halbach.jpg"
KRU_H = "Adolf Hitler and Gustav Krupp von Bohlen und Halbach (1870-1950).jpg"
ALF = "Alfried Krupp von Bohlen und Halbach 1946.jpg"
ALF_P = "Alfried Krupp pleads not guilty - DPLA - 89b5080996cd76a0f19b686bc3775101.jpg"
ALF_S = "Alfried Krupp during sentencing, Krupp Trial.jpg"
KRU_P = B + "183-R93432, Nürnberg, Krupp-Prozess, Angeklagte.jpg"
ALF_61 = "Bundesarchiv B 145 Bild-F010287-0003, Villa Hügel Essen, Präsident von Togo.jpg"
BOR = B + "183-R14128A, Martin Bormann.jpg"
GOE = "Hermann Goering - Nuremberg2.jpg"
KAL = "Ernst-Kaltenbrunner-72-916.jpg"
RIB = B + "183-H04810, Joachim von Ribbentrop.jpg"
RIB_C = "Joachim von Ribbentrop in his cell Nuremberg Trials 1945.jpeg"
KEI = B + "183-H30220, Wilhelm Keitel.jpg"
KEI_N = "Wilhelm Keitel at Nuremberg Trials November 1945.jpeg"
JOD = B + "146-1971-033-01, Alfred Jodl.jpg"
JOD_F = "208-PU-52-P-7 (34371206316).jpg"
JOD_R = "Colonal General Alfred Jodl, Chief of Staff under the Doenitz Regime, signs the document of unconditional surrender.... - NARA - 195338.jpg"
FRA = B + "146-1989-011-13, Hans Frank.jpg"
FRA_G = "Governor Hans Frank.jpg"
FRA_3 = "Hans Frank, Herbert Becker and Rudolf Mueller-Boenigk.jpg"
FRI = "Wilhelm Frick 72-919.jpg"
FRI_S = B + "121-0016, Sudetenland, Besuch Wilhelm Frick.jpg"
ROS = B + "146-1969-067-10, Alfred Rosenberg.jpg"
ROS_T = "Alfred Rosenberg testifies at IMT.jpg"
ROS_U = B + "183-J14605, Ukraine, Besuch Rosenberg bei Koch.jpg"
ROS_K = B + "146-1994-006-30A, Kiew, Alfred Rosenberg.jpg"
SAU = "Leipzig International Fair 1937 (Fritz Sauckel).jpg"
SAU_D = "Fritz Sauckel.jpg"
SAU_A = B + "146-1991-033-00, Festnahme von Fritz Sauckel.jpg"
SAU_P = "Europe, réveille-toi Appel du Gauleiter Sauckel aux ouvriers français. affiche, non identifié.jpg"
OST_L = B + "183-B25444, Russland, Abtransport von Ostarbeitern.jpg"
OST_C = B + "183-J10842, Gruppe von Ostarbeitern vor Fahrt nach Deutschland (cropped).jpg"
OST_W = B + "183-J05126, Ausländische Arbeitskräfte im III. Reich, Ostarbeiterinnen.jpg"
OST_R = B + "183-B19880, Ausländische Arbeitskräfte im III. Reich, Ostarbeiter.jpg"
OST_M = B + "183-J30417, Ausländische Arbeitskräfte, Kundgebung (cropped).jpg"
SPE = B + "146II-277, Albert Speer.jpg"
SPE_N = "Albert-Speer-72-929.jpg"
SPE_C = "Albert Speer in jail cell Nuremberg Germany 1945.jpeg"
STREI = B + "146-1997-011-24, Julius Streicher.jpg"
STREI_S = B + "146-1995-012-00A, Nürnberg, Kundgebung vor Synagoge.jpg"
STREI_W = "Frankish leader Julius Streicher in conversation with Reich Medical Leader Dr. Wagner.png"
SEY = "Arthur Seyss-Inquart, Bestanddeelnr 901-7985.jpg"
SEY_T = "Arthur Seyss-Inquart at Nurenberg Trial.jpg"
SEY_P = "Defilé van de Duitse Reichsarbeitsdienst, NG-2006-49-20.jpg"
SEY_H = "Bezoek Himmler - Fotodienst der NSB - NIOD - 48067.jpeg"
KIND = B + "183-S69279, London, Ankunft jüdische Flüchtlinge.jpg"
KIND_B = "Kindertransport-arrive-uk.jpg"
FRITZ = "Hans Fritzsche.jpg"
ACQ = "Fritzsche, Papen, Schacht with Andrus.jpg"
ACQ_P = B + "183-V01715, Nürnberger Prozess, Papen, Schacht, Fritzsche.jpg"
PAP_33 = B + "102-15348, Reichskabinett Adolf Hitler.jpg"
PAP_S = B + "183-S00017, Franz von Papen.jpg"
SCH = B + "183-R98364, Hjalmar Schacht, Adolf Hitler.jpg"
SCH_50 = "Dr. Hjalmar Schacht tijdens het denazificatieproces in 1950, RP-F-F01645.jpg"
SPAN_51 = "6th Inf Regt Spandau Prison 1951.jpg"
SPAN_83 = "Berlin Brigade, Spandau Prison (1983).jpg"
SP_G = SP + "ehemaliger Garten.JPG"
SP_T = SP + "Wachturm.JPG"
SP_H = SP + "Haupteingang.jpg"
SP_A = SP + "während des Abrisses.jpg"
SP_Z = SP + "Abriss abgeschlossen.JPG"
RAE = B + "146-1980-128-63, Erich Raeder.jpg"
RAE_55 = B + "183-60485-0028, Berlin, Raeder mit Ehefrau.jpg"
DOE = B + "146-1976-127-06A, Karl Dönitz.jpg"
HES_C = "Rudolf Hess at Nuremberg prison.jpg"
HES = B + "183-1987-0313-507, Rudolf Hess.jpg"
HES_P = "Actie voor vrijlating van Rudolf Hess. Poster, Bestanddeelnr 921-5764.jpg"
DOCK_4 = B + "183-V01032-3, Nürnberger Prozess, Angeklagte.jpg"
DOCK_T = "DefendantsTalk Nuremberg.jpg"
HALL = B + "183-H27798, Nürnberger Prozess, Verhandlungssaal.jpg"
BENCH = "Color photograph of judges' bench at IMT.jpg"

LAW_SRC = "LORD JUSTICE GEOFFREY LAWRENCE · NUREMBERG, 1 OCTOBER 1946"
UNI_SRC = "UNIVERSAL NEWSREEL · OCTOBER 1946"
BID_SRC = "JUDGE FRANCIS BIDDLE · NUREMBERG, 1 OCTOBER 1946"


def film(s, key, t, n=4, **k):
    if key == "nd_close":
        k.setdefault("y", 0.4)             # 4:3 close-ups: the whole face
    return {"s": s, "film": key, "from": t, "to": round(t + n, 2), **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def isfile(f):
    return str(f).lower().endswith((".jpg", ".jpeg", ".png"))


def bshot(d, f, x):
    if isfile(f):
        return {"dur": d, "file": f}
    return {"dur": d, "film": f, "from": x, "to": round(x + d, 2)} | ({"y": 0.4} if f == "nd_close" else {})


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role}, "shots": [bshot(*s) for s in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [bshot(*s) | {"source": source} for s in shots]}


def silent(after, *shots):
    return {"after": after, "shots": [bshot(d, f, x) | k for d, f, x, k in shots]}


C = [
 {"title": "", "mode": "people", "sentences": [
  "On 1 October 1946, in Nuremberg, a British judge is about to read out the fate of the men who ruled Nazi Germany.",
  "Twenty-four were indicted: ministers, generals, a banker, and even a voice from the radio.",
  "One of them, Rudolf Hess, will still be a prisoner forty years later.",
  "But three of these men will walk out of the courtroom free. How is that possible?",
  "And one of them is gone before the trial even begins."],
  "shots": [film(1, "kl_sent2", 138, 4.5, stamp=["NUREMBERG"]),
            film(2, "nd_close", 442, 4.5, y=0.6), film(2, "nd_close", 428.5, 2.6),
            pic(3, HES_C, reveal=[0.62, 0.31], name="RUDOLF HESS", role="ONCE HITLER'S DEPUTY"),
            film(4, "nd_close", 352, 2.6), film(4, "nd_close", 199.5, 3.8, y=0.3),
            pic(5, CELL, zoom=1.1, x=0.5, y=0.3)],
  "beats": [voice(1, "pronounce", 0, 10.4, LAW_SRC, (5.4, "ss_kdock", 225), (5, "ss_kdock", 232))]},

 {"title": "Doctor Distelmeyer", "mode": "people", "stamp": ["SCHLECHING"], "sentences": [
  "But in Schleching, a village in the mountains of Bavaria, American paratroopers catch a man in the house of a shoemaker.",
  "It is May 1945, and he says that he is Doctor Ernst Distelmeyer.",
  "In fact, he is Robert Ley, the head of the German Labour Front, which took over all the trade unions.",
  "An old enemy, the treasurer of the Nazi Party, tells the Americans who he really is.",
  "Only weeks before, Ley was full of hope for a new weapon: a death ray, offered in a letter by an unknown inventor.",
  "But it needed a part that nobody had made for forty years.",
  "At Nuremberg, he is furious that he is called a war criminal.",
  "On 24 October, three days after he receives the indictment, he takes his own life in his cell.",
  "From then on, the guards watch every other prisoner around the clock.",
  "Robert Ley is never judged, and now there are twenty-three."],
  "shots": [film(1, "nw_bgh", 124, 4), film(1, "nw_bgh", 300, 3.5), film(2, "nw_bgh", 396, 4),
            pic(3, LEY, reveal=[0.8, 0.44], name="ROBERT LEY", role="HEAD OF THE GERMAN LABOUR FRONT"),
            pic(4, LEY_M, zoom=1.05), pic(5, LEY_W, zoom=1.05, x=0.4, y=0.3, note="A DEATH RAY"),
            film(6, "kl_ruins", 354, 4), pic(7, CORR, zoom=1.05),
            pic(8, LEY, zoom=1.35, x=0.5, y=0.25), pic(9, CELL, zoom=1.4, x=0.5, y=0.25), film(10, "ss_kdock", 12, 4)],
  "beats": [quote(7, "Stand us against a wall and shoot us, well and good, you are victors.", "ROBERT LEY",
                  "TO THE PRISON PSYCHOLOGIST, 1945", (5, LEY_W, 0))]},

 {"title": "The Other Krupp", "mode": "people", "stamp": ["NOVEMBER", "1945"], "sentences": [
  "But when the trial opens in November 1945, another man is missing: Gustav Krupp.",
  "For more than thirty years, he was the head of the great German steel and arms company.",
  "In 1933, after a secret meeting with Hitler, he gave one million marks for the Nazi election.",
  "Now he is bedridden and senile, and cannot be tried.",
  "So the American, French and Soviet prosecutors ask for another Krupp in his place: his son, Alfried.",
  "The judges refuse.",
  "Gustav Krupp dies in Austria in 1950, and no court ever judges him.",
  "But Alfried gets a trial of his own, and twelve years in prison, for slave labour and plunder.",
  "In 1951, an American order sets him free, and gives him back his whole fortune.",
  "Years later, a British newspaper asks him if he has any sense of guilt.",
  "By then, Krupp is a leading German company again."],
  "shots": [film(1, "open45", 41.2, 2.1), pic(1, KRU_T, zoom=1.05), pic(2, KRU, reveal=[0.75, 0.4], name="GUSTAV KRUPP", role="ARMS MAKER"),
            pic(3, KRU_H, zoom=1.05, note="ONE MILLION MARKS"), pic(4, KRU_T, zoom=1.5, x=0.5, y=0.25),
            film(5, "nd_jodl", 58, 3), pic(5, ALF, zoom=1.1, x=0.5, y=0.2, name="ALFRIED KRUPP", role="HIS SON"),
            film(6, "nd_speer", 126, 4), pic(7, KRU, zoom=1.35, x=0.5, y=0.2),
            pic(8, KRU_P, zoom=1.05), pic(8, ALF_S, zoom=1.1), pic(9, ALF, zoom=1.4, x=0.5, y=0.18),
            pic(10, ALF_61, zoom=1.15, x=0.5, y=0.5), pic(11, ALF_61, zoom=1.4, x=0.6, y=0.5)],
  "beats": [voice(6, "newsreel", 0.6, 12.95, UNI_SRC, (6.3, "nd_strei", 112), (6.1, "nd_strei", 171.5)),
            quote(10, "What guilt? For what happened under Hitler? No.", "ALFRIED KRUPP", "INTERVIEW, 1959", (4.5, ALF_P, 0))]},

 {"title": "The Empty Chair", "mode": "people", "stamp": ["BERLIN"], "sentences": [
  "But one of the defendants disappeared in Berlin, and nobody can say if he is alive.",
  "Martin Bormann, Hitler's private secretary, tried to flee the city on 2 May 1945.",
  "His lawyer has an unusual argument: the court cannot convict a man who is already dead.",
  "The judges do not accept it, and they sentence the empty chair to death.",
  "In 1972, construction workers find his remains.",
  "The lawyer was right: Bormann was dead before the trial began.",
  "Hermann Göring, the highest man in the dock, gets the same sentence, and takes poison the night before the execution.",
  "Ernst Kaltenbrunner, the head of the security office, says that his signatures were only rubber stamps.",
  "The court does not believe him.",
  "In all, twelve men are sentenced to death, and Bormann is the only one who never hears it."],
  "shots": [film(1, "nd_close", 317, 4), pic(2, BOR, reveal=[0.68, 0.36], name="MARTIN BORMANN", role="HITLER'S PRIVATE SECRETARY"),
            film(3, "nd_funk", 84, 4.5), film(4, "nd_jodl", 143, 4), film(5, "kl_ruins", 230, 4),
            film(6, "nd_funk", 96, 4), film(7, "nd_close", 384, 4.5, name="HERMANN GÖRING", role="ONCE HITLER'S CHOSEN SUCCESSOR"), film(7, "nd_close", 410, 3.5, y=0.85),
            pic(8, KAL, zoom=1.15, x=0.5, y=0.2, name="ERNST KALTENBRUNNER", role="HEAD OF THE SECURITY OFFICE"),
            film(9, "open45", 33.2, 2.8), film(10, "kl_sent2", 146, 4), pic(10, BOR, zoom=1.4, x=0.5, y=0.2)],
  "beats": [silent(4, (3, "nd_jodl", 154, {}), (3.5, "nd_strei", 3, {}))]},

 {"title": "Herr Reiser", "mode": "people", "stamp": ["HAMBURG"], "sentences": [
  "But in Hamburg, in June 1945, a man who calls himself Herr Reiser is still in hiding.",
  "When he is arrested, he turns out to be Joachim von Ribbentrop, Hitler's foreign minister.",
  "He carries a long letter to the British prime minister, and even the first name of Churchill is spelled wrong.",
  "In prison, he dismisses his lawyer, who has not wished him a happy New Year.",
  "And even now, he is loyal to Hitler.",
  "Field Marshal Wilhelm Keitel put his name on dozens of orders to kill.",
  "One of them, the Night and Fog Decree, made people disappear, without a word about their fate.",
  "In court, Keitel admits that he knew many of the orders were illegal, but says that he had to obey.",
  "The judges answer that there is nothing in mitigation.",
  "Both men are sentenced to death."],
  "shots": [film(1, "ss_himn", 264, 2), film(1, "ss_himn", 274.2, 2.4), pic(2, RIB, reveal=[0.6, 0.28], name="JOACHIM VON RIBBENTROP", role="FOREIGN MINISTER"),
            pic(3, RIB_C, zoom=1.1, x=0.5, y=0.2), film(4, "nd_close", 393.5, 4.2), film(5, "nd_close", 397.7, 2.4),
            pic(6, KEI, reveal=[0.62, 0.3], name="WILHELM KEITEL", role="FIELD MARSHAL"),
            pic(7, KEI_N, zoom=1.1, x=0.5, y=0.2), film(8, "kl_plea", 374, 5), pic(8, KEI, zoom=1.4, x=0.5, y=0.2),
            film(9, "ss_kdock", 238.5, 3.5), film(10, "nd_close", 422.3, 2.6)],
  "beats": [quote(5, "Even with all I know, if in this cell Hitler should come to me and say 'do this!', I would still do it.",
                  "JOACHIM VON RIBBENTROP", "IN HIS CELL AT NUREMBERG", (4, RIB_C, 0), (4, RIB, 0))]},

 {"title": "Not Guilty, for Six Months", "mode": "people", "stamp": ["FEBRUARY", "1953"], "sentences": [
  "But in February 1953, one of the men who were hanged at Nuremberg is found not guilty.",
  "General Alfred Jodl was the chief of operations of the German high command.",
  "He pleads not guilty, before God, before history and his people.",
  "His wife, Luise, joins the team of his defence.",
  "Even one of the judges, the Frenchman, does not agree with every part of the verdict.",
  "Still, on 16 October 1946, Jodl is hanged with the others.",
  "But Luise does not give up: she goes to court for her pension and his estate.",
  "And on 28 February, a West German court declares that Alfred Jodl was not guilty.",
  "The United States objects, and in September, a minister in Bavaria takes the decision back.",
  "The widow keeps the estate.",
  "And in 2019, a court in Munich still has to decide about a cross that remembers him, on the family grave by a lake.",
  "It lets the family keep the grave."],
  "shots": [film(1, "nd_jodl", 357, 4), pic(2, JOD, reveal=[0.62, 0.3], name="ALFRED JODL", role="CHIEF OF OPERATIONS"),
            film(3, "nd_jodl", 330, 4.5), film(4, "nd_jodl", 178, 4), film(5, "kl_sent2", 503.2, 3), film(6, "nc_fin", 185, 4.5),
            pic(7, JOD_F, zoom=1.05), pic(8, JOD, zoom=1.35, x=0.5, y=0.2, note="NOT GUILTY"),
            film(9, "nd_papen", 303, 4), film(10, "nd_close", 219, 4.5), film(11, "nw_bgh", 86, 4), film(11, "nw_bgh", 30, 4),
            film(12, "nd_close", 226, 4)],
  "beats": [silent(6, (3.5, "nc_fin", 194, {}), (3, "kl_sent2", 255.5, {}))]},

 {"title": "Forty-Three Diaries", "mode": "people", "stamp": ["TEGERNSEE"], "sentences": [
  "But at Tegernsee, in Bavaria, in May 1945, a prisoner hands over the evidence against himself.",
  "Hans Frank was the governor of occupied Poland, and he gives the Allies forty-three volumes of his diaries.",
  "He believes that they will save him, because they show his fights with other Nazi officials.",
  "Instead, the prosecutors use them against him.",
  "Wilhelm Frick, for ten years the minister of the interior, drafted the laws against the Jews.",
  "When it is his turn to speak for himself, he refuses.",
  "Alfred Rosenberg, the thinker of the party, sold more than a million copies of his book.",
  "It is said that few people ever read beyond the first chapter.",
  "But he was also the minister for the occupied East, and he is found guilty on all four counts.",
  "All three are sentenced to death.",
  "Only Frank, like Albert Speer, shows any remorse."],
  "shots": [film(1, "nw_bgh", 62, 4), film(1, "nw_bgh", 316, 3), pic(2, FRA, reveal=[0.75, 0.4], name="HANS FRANK", role="GOVERNOR OF OCCUPIED POLAND"),
            pic(2, FRA_G, zoom=1.1, note="43 VOLUMES"), pic(3, FRA_3, zoom=1.1, x=0.5, y=0.2), film(4, "nd_close", 291.5, 4.5, y=0.65),
            pic(5, FRI, zoom=1.15, x=0.5, y=0.2, name="WILHELM FRICK", role="MINISTER OF THE INTERIOR"), film(6, "nd_close", 429.5, 2.8, x=0.6),
            pic(7, ROS, reveal=[0.7, 0.36], name="ALFRED ROSENBERG", role="PARTY THINKER"), film(8, "nd_close", 358, 4),
            pic(9, ROS_K, zoom=1.1), pic(9, ROS_U, zoom=1.05), film(10, "nd_close", 426, 2.4), film(11, "nd_close", 295, 3.2, y=0.65)]},

 {"title": "Two Men, Two Sentences", "mode": "people", "stamp": ["MARCH", "1942"], "sentences": [
  "But in March 1942, a former sailor gets the power to move millions of people.",
  "Fritz Sauckel becomes Hitler's labour chief, and he must find workers for the war industry.",
  "About five million people are brought to Germany from other countries.",
  "By his own count, only around two hundred thousand of them came of their own will.",
  "Many of them work in the factories of Albert Speer, the minister of armaments.",
  "In the dock, Sauckel blames Speer: he only delivered what Speer demanded.",
  "But on the witness stand, Speer is calm, and shows regret.",
  "The judges think that this man can change.",
  "Speer gets twenty years in prison, and Sauckel gets death.",
  "He dies on 16 October, saying that his sentence is unjust."],
  "shots": [pic(1, OST_C, zoom=1.05), pic(1, SAU_A, zoom=1.05), pic(2, SAU, zoom=1.1, x=0.5, y=0.25, name="FRITZ SAUCKEL", role="HITLER'S LABOUR CHIEF"),
            pic(3, OST_L, zoom=1.05, note="5 MILLION PEOPLE"), pic(4, OST_R, zoom=1.05),
            pic(5, OST_M, zoom=1.05), pic(5, SPE, reveal=[0.75, 0.43], name="ALBERT SPEER", role="MINISTER OF ARMAMENTS"),
            film(6, "nd_close", 235, 4.5), film(7, "nd_speer", 8, 4, y=0.0), film(8, "nd_speer", 184, 4),
            film(9, "nd_close", 187.5, 3), film(9, "nd_close", 246, 3), film(10, "nc_fin", 110, 4.5)],
  "beats": [quote(4, "To exploit them to the highest possible extent at the lowest conceivable degree of expenditure.",
                  "FRITZ SAUCKEL", "HIS ORDER ON FOREIGN WORKERS", (4, SAU_P, 0), (4, OST_W, 0))]},

 {"title": "Nobody Eats with Him", "mode": "people", "stamp": ["NUREMBERG"], "sentences": [
  "But Julius Streicher knows Nuremberg better than anyone else in the dock, because he used to rule it.",
  "He walked through its streets with a whip, and his newspaper, Der Stürmer, preached hatred of the Jews.",
  "In 1940, even the party had enough of him, and took away his offices.",
  "In May 1945, he marries his former secretary, and a few days later, American officers capture him in Austria.",
  "In prison, the other Nazis refuse to eat with him, or even to speak to him.",
  "Admiral Karl Dönitz writes a petition to keep him away from the table.",
  "Streicher was not a soldier, and he did not take part in the planning of the murder.",
  "So the judges must decide: can words be a crime against humanity?",
  "Their answer is yes, and he is sentenced to death.",
  "He is the first man of the Nazi regime to answer for inciting genocide."],
  "shots": [pic(1, STREI_S, zoom=1.1), film(1, "nd_strei", 567.5, 3.2), pic(2, STREI, reveal=[0.65, 0.31], name="JULIUS STREICHER", role="PUBLISHER OF DER STÜRMER"),
            pic(3, STREI_W, zoom=1.1, x=0.3, y=0.2), film(4, "nw_bgh", 324, 3.5), film(4, "nw_bgh", 348, 3.5),
            film(5, "nd_close", 434, 4, y=0.8), pic(6, DOE, zoom=1.15, x=0.5, y=0.12, name="KARL DÖNITZ", role="ADMIRAL"),
            film(7, "nd_strei", 502, 4), film(8, "nd_strei", 454, 4), film(9, "nd_strei", 528, 4), film(10, "nd_strei", 545, 4.5)],
  "beats": [silent(8, (3.5, "nd_strei", 556, {}), (3, "nd_speer", 131, {}))]},

 {"title": "The Soldier on the Bridge", "mode": "people", "stamp": ["ELBE BRIDGE"], "sentences": [
  "But on the Elbe Bridge, in Hamburg, two British soldiers arrest the man who ruled the Netherlands.",
  "Arthur Seyss-Inquart was Hitler's governor there for five years.",
  "Of 140,000 Jews who were registered in the country, only 30,000 survived the war.",
  "One of the two soldiers is called Norman Miller.",
  "But he was born as Norbert Mueller, and he is a German Jew.",
  "At the age of fifteen, he escaped to Britain on a children's transport.",
  "And his home town is Nuremberg.",
  "So the man he helped to arrest will be judged in the city that he had to leave.",
  "Seyss-Inquart hears his sentence without surprise.",
  "On 16 October, he is the last of ten men to be hanged.",
  "He says that he hopes his death is the last act of the tragedy of the Second World War."],
  "shots": [film(1, "ss_himn", 267.5, 1.9), film(1, "ss_himn", 298, 3), pic(2, SEY, zoom=1.15, x=0.5, y=0.3, name="ARTHUR SEYSS-INQUART", role="GOVERNOR OF THE NETHERLANDS"),
            pic(2, SEY_P, zoom=1.1, x=0.5, y=0.3), pic(3, SEY_H, zoom=1.05, note="30,000 SURVIVED"), film(4, "ss_himn", 272.3, 1.8),
            pic(5, KIND, zoom=1.05), pic(6, KIND_B, zoom=1.1, x=0.5, y=0.4), film(7, "nz_guilty", 13.2, 2.6),
            film(8, "open45", 7.6, 2.2), pic(8, SEY_T, zoom=1.1, x=0.4, y=0.5), film(9, "nd_close", 303, 4), film(10, "nc_fin", 318, 4.5),
            film(11, "nc_fin", 332, 4.5), pic(11, SEY_T, zoom=1.5, x=0.35, y=0.6)],
  "beats": [quote(9, "In view of the whole situation, I never expected anything different. It's all right.", "ARTHUR SEYSS-INQUART",
                  "AFTER THE SENTENCE", (5.5, "nd_close", 306.5))]},

 {"title": "Three Men Walk Free", "mode": "people", "stamp": ["1 OCTOBER", "1946"], "sentences": [
  "But on 1 October 1946, three men in the dock hear two words that surprise everybody: not guilty.",
  "Hans Fritzsche was a voice on the radio, and a reporter writes that nobody in the courtroom seems to know why he is there.",
  "In the last days of Berlin, he had tried to surrender the city, and a drunken general pulled a pistol on him.",
  "Franz von Papen helped to bring Hitler to power, and became his vice-chancellor.",
  "Hjalmar Schacht ran the bank of the Reich for Hitler, and later became a prisoner in Dachau.",
  "About all three, the judges cannot agree, and so all three go free.",
  "The Soviet judge protests against every acquittal.",
  "But the German courts are waiting: they give Schacht and Papen eight years of hard labour, and Fritzsche nine.",
  "By the end of 1950, all three are out again.",
  "In 1959, the Pope even gives Papen back an old title of honour.",
  "And a prosecutor later says that evidence the court never saw would have convicted Fritzsche."],
  "shots": [film(1, "nd_strei", 122, 3), pic(1, ACQ_P, zoom=1.05), pic(2, FRITZ, reveal=[0.75, 0.42], name="HANS FRITZSCHE", role="RADIO COMMENTATOR"), film(2, "nc_fin", 474, 4),
            film(3, "kl_ruins", 390, 4), film(3, "kl_ruins", 424, 4),
            pic(4, PAP_33, zoom=1.1, name="FRANZ VON PAPEN", role="VICE-CHANCELLOR, 1933"), film(4, "nd_close", 205, 3.5),
            pic(5, SCH, zoom=1.1, name="HJALMAR SCHACHT", role="PRESIDENT OF THE REICHSBANK"), pic(6, BENCH, zoom=1.05), film(7, "ss_kdock", 219, 4),
            film(8, "nd_papen", 243, 4), pic(8, SCH_50, zoom=1.1, x=0.5, y=0.3), film(9, "nd_papen", 262, 4),
            film(10, "nd_papen", 393.3, 4), film(11, "nc_fin", 562, 4.5), pic(11, FRITZ, zoom=1.4, x=0.5, y=0.2)],
  "beats": [voice(2, "biddle", 1.25, 11.3, BID_SRC, (5, "nc_fin", 533), (5.1, "nc_fin", 545))]},

 {"title": "The Admiralty", "mode": "people", "stamp": ["SPANDAU"], "sentences": [
  "But seven men must go to prison, and in July 1947, they arrive at Spandau, in Berlin.",
  "Three of them have a sentence for life: Rudolf Hess, the banker Walther Funk, and Admiral Erich Raeder.",
  "Funk had cried in the courtroom when the evidence of the camps was shown.",
  "Sixty soldiers guard the seven men, and six towers with machine guns stand around them.",
  "The cell between two prisoners stays empty, so that they cannot send each other messages in Morse code.",
  "In the garden, Dönitz grows beans, Funk grows tomatoes, and Speer grows daisies.",
  "The two admirals, Raeder and Dönitz, run the library, and the others call them the Admiralty.",
  "They argue all the time: who lost the war, the battleships or the U-boats?",
  "Often, it ends in a fist fight."],
  "shots": [pic(1, SPAN_51, zoom=1.05), film(2, "nd_close", 413, 3, y=0.85), film(2, "nd_funk", 244, 3, name="WALTHER FUNK", role="PRESIDENT OF THE REICHSBANK"),
            film(3, "nd_funk", 258, 4.5), pic(4, SPAN_83, zoom=1.05), pic(4, SP_T, zoom=1.05), pic(5, SP_H, zoom=1.1),
            pic(6, SP_G, zoom=1.05), film(6, "nd_funk", 228, 3), pic(7, RAE, zoom=1.15, x=0.5, y=0.2, name="ERICH RAEDER", role="ADMIRAL"), film(7, "ss_himn", 333, 3, name="KARL DÖNITZ", role="ADMIRAL"),
            film(8, "nd_close", 258.5, 3), film(8, "ss_himn", 345, 2.8), pic(9, RAE, zoom=1.5, x=0.5, y=0.15)],
  "beats": [voice(2, "raeder", 0, 11.7, LAW_SRC, (6, "nd_close", 254), (5.8, "nd_close", 281.7))]},

 {"title": "The Last Prisoner", "mode": "people", "stamp": ["1954"], "sentences": [
  "But in 1954, the gate of Spandau begins to open.",
  "Konstantin von Neurath, a former foreign minister, leaves first, Raeder a year later, and Funk in 1957.",
  "Karl Dönitz serves all of his ten years, and says that he did nothing wrong.",
  "Speer walks around the garden for thirty thousand kilometres, and in his mind, he arrives in Mexico.",
  "In 1966, after twenty years, he goes free, together with Baldur von Schirach, the leader of the Hitler Youth.",
  "Speer tells the world that he did not know about the murder of the Jews.",
  "But a letter that he wrote in 1971 shows that he did.",
  "Now sixty soldiers guard one old man.",
  "In 1987, at the age of ninety-three, Rudolf Hess dies in Spandau.",
  "The prison is torn down, and its stones are ground to powder, so that it cannot become a shrine.",
  "Of the twenty-four, twelve were sentenced to death, and seven to prison.",
  "Three walked free, and two were never judged.",
  "And only two of them ever showed remorse in that dock."],
  "shots": [pic(1, SP_H, zoom=1.35, x=0.5, y=0.5), film(2, "nd_close", 157, 4.5, name="KONSTANTIN VON NEURATH", role="FORMER FOREIGN MINISTER"), pic(2, RAE_55, zoom=1.05),
            pic(3, DOE, zoom=1.5, x=0.5, y=0.08), pic(4, SP_G, zoom=1.35, x=0.4, y=0.6), pic(4, SPE_C, zoom=1.1, x=0.5, y=0.3),
            film(5, "nd_close", 270, 4.5, name="BALDUR VON SCHIRACH", role="LEADER OF THE HITLER YOUTH"), pic(6, SPE_N, zoom=1.15, x=0.5, y=0.4),
            film(7, "nd_speer", 200, 4.5), pic(8, HES_P, zoom=1.05), pic(8, SPAN_83, zoom=1.4),
            pic(9, HES, zoom=1.15, x=0.5, y=0.15, name="RUDOLF HESS", role="1894 – 1987"), pic(10, SP_A, zoom=1.05), pic(10, SP_Z, zoom=1.05),
            film(11, "nd_close", 446, 3.5, y=0.6), pic(11, DOCK_4, zoom=1.05), film(12, "kl_sent2", 246, 4), pic(13, HALL, zoom=1.05)],
  "beats": [silent(9, (3.5, SPAN_51, 0, {}), (3, SP_Z, 0, {}))]},
]

N = "US Army Signal Corps / NARA"
STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "List of defendants at the International Military Tribunal",
 "sources": ["List of defendants at the International Military Tribunal", "Nuremberg trials", "Nuremberg executions", "Robert Ley",
             "Gustav Krupp von Bohlen und Halbach", "Alfried Krupp von Bohlen und Halbach", "Martin Bormann", "Hermann Göring",
             "Ernst Kaltenbrunner", "Joachim von Ribbentrop", "Wilhelm Keitel", "Alfred Jodl", "Hans Frank", "Wilhelm Frick",
             "Alfred Rosenberg", "Fritz Sauckel", "Albert Speer", "Julius Streicher", "Arthur Seyss-Inquart", "Hans Fritzsche",
             "Franz von Papen", "Hjalmar Schacht", "Walther Funk", "Erich Raeder", "Karl Dönitz", "Konstantin von Neurath",
             "Baldur von Schirach", "Rudolf Hess", "Spandau Prison"],
 "title": "How Every Defendant at Nuremberg Ended",
 "question": "Who got the wrong sentence at Nuremberg: Speer, Schacht or Papen?",
 "summary": "Twenty-four men were indicted at Nuremberg. Ley, who was gone before the trial; Krupp, who was too ill for it; Bormann and the "
            "empty chair; Jodl, not guilty for six months; Sauckel and Speer; Streicher, whom nobody would eat with; Seyss-Inquart, arrested "
            "by a Jewish refugee from Nuremberg; the three who walked free; and the seven of Spandau, down to its last prisoner.",
 "tags": ["Nuremberg trials", "Nuremberg defendants", "Nazi leaders", "how Nazi leaders died", "Albert Speer", "Rudolf Hess",
          "Spandau prison", "Hermann Göring", "Alfred Jodl", "Julius Streicher", "Franz von Papen", "Krupp trial", "WW2 history", "WW2 documentary"],
 "pronounce": {},
 "films": FILMS,
 "period_audio": {
  "pronounce": {"file": "Lawrence Will Now Pronounce 1 October 1946.mp3", "url": "https://archive.org/details/111-adc-10024",
                "speaker": "Lord Justice Geoffrey Lawrence", "date": "1 OCTOBER 1946",
                "credit": cr(f"Lord Justice Lawrence at Nuremberg, 1 October 1946: {N} 111-ADC-10024"),
                "text": "The International Military Tribunal will now pronounce the sentences on the defendants convicted on this indictment.",
                "excerpt": "111.5-121.95 s of the reel's sound"},
  "raeder": {"file": "Lawrence Raeder Sentence 1 October 1946.mp3", "url": "https://archive.org/details/111-adc-10024",
             "speaker": "Lord Justice Geoffrey Lawrence", "date": "1 OCTOBER 1946",
             "credit": cr(f"Lord Justice Lawrence at Nuremberg, 1 October 1946: {N} 111-ADC-10024"),
             "text": "Defendant Erich Raeder, on the counts of the indictment on which you have been convicted, the Tribunal sentences you to imprisonment for life.",
             "excerpt": "571.8-583.6 s of the reel's sound"},
  "biddle": {"file": "Biddle Fritzsche Not Guilty 1 October 1946.mp3", "url": "https://archive.org/details/ADC-10018",
             "speaker": "Judge Francis Biddle", "date": "1 OCTOBER 1946",
             "credit": cr(f"Judge Francis Biddle at Nuremberg, 1 October 1946: {N} ADC-10018"),
             "text": "Fritzsche is not guilty under this indictment, and directs that he shall be discharged by the marshal when the Tribunal presently adjourns.",
             "excerpt": "117.8-133 s of the reel's sound"},
  "newsreel": {"file": "Universal Newsreel 24 Defendants October 1946.mp3", "url": "https://archive.org/details/1946-10-08_21_Nazi_Chiefs_Guilty",
               "speaker": "Universal Newsreel narrator", "date": "OCTOBER 1946",
               "credit": cr("Universal Newsreel, 8 October 1946, 'Twenty-one Nazi Chiefs Guilty'"),
               "text": "The trial started with 24 defendants. One committed suicide, another was excused for health, and one is tried in absentia. There are 21 left in the dock to face civilization's accusation.",
               "excerpt": "56.5-69.7 s of the newsreel's sound"}},
 "pre": [{"dur": 2.8, "film": "nd_speer", "from": 122.5, "to": 125.3, "stamp": ["1 OCTOBER", "1946"], "sfx": "low_rumble"}],
 "tone": [HES_C, HES, LEY, KRU, ALF, BOR, KAL, RIB, RIB_C, KEI, KEI_N, JOD, FRA, FRI, ROS, SPE, SPE_N, SPE_C, STREI, SEY, FRITZ, DOE, RAE, GOE, SAU_D],
 "whole": [SAU_P, HES_P],
 "trims": {LEY_W: [0, 0, 0, 0.05], OST_L: [0, 0, 0, 0.05], ROS_U: [0, 0, 0, 0.05], RAE: [0, 0, 0, 0.12], RAE_55: [0, 0, 0, 0.05],
           DOE: [0, 0, 0, 0.05], SAU_A: [0, 0, 0, 0.05], CORR: [0, 0.02, 0, 0.06], SEY: [0.1, 0.08, 0.1, 0.12],
           SEY_T: [0, 0, 0, 0.03], SEY_P: [0.05, 0.08, 0.06, 0.18], KRU: [0.05, 0.05, 0.05, 0.05], SCH_50: [0.04, 0.05, 0.04, 0.06], ALF_S: [0.05, 0.04, 0.05, 0.04],
           ALF_P: [0.05, 0.04, 0.05, 0.04], FRA_G: [0, 0, 0, 0.03], CELL: [0.03, 0.02, 0.04, 0.06]},
 "thumb": {"file": GOE},
 "cover": {"layout": "split", "file": GOE, "file2": HES_C, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.0, "x2": 0.5, "y2": 0.22,
           "plates": "GÖRING|HESS", "words": "24 MEN, 24 FATES", "words_pos": "bottom", "text": ["NUREMBERG", "24 FATES"], "key": ["NUREMBERG"],
           "note": "24 men were indicted; the video tells the end of every one",
           "variants": [
            {"layout": "split", "file": SPE_N, "file2": SAU_D, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.4, "x2": 0.5, "y2": 0.3,
             "plates": "SPEER|SAUCKEL", "words": "WHO WAS HANGED?", "key": "", "sub": "", "words_pos": "bottom"},
            {"layout": "nickname", "file": HES_C, "grade": "tone", "x": 0.5, "y": 0.25, "sub": "THE LAST", "key": "PRISONER",
             "words": "RUDOLF HESS · 1987"}]},
 "promos": [
  {"id": "nurembergdef_bridge", "chapter": 9,
   "sentences": ["The Nazi governor of the Netherlands is arrested in Hamburg.", "But one of the British soldiers is really a German Jew.",
                 "And his home town is a famous one: Nuremberg."],
   "shots": [film(1, "nd_close", 303, 4.4), film(2, "ss_himn", 272.3, 1.8), pic(3, KIND, zoom=1.05)],
   "top": "ARRESTED BY|A REFUGEE", "key": ["REFUGEE"],
   "cta": {"kind": "redacted", "line": "HE CAME FROM", "hidden": "NUREMBERG"}, "end": "WHERE WAS HE FROM?",
   "name": "The Refugee Who Arrested a Nazi Governor"},
  {"id": "nurembergdef_jodl", "chapter": 5,
   "sentences": ["A German general is hanged for war crimes.", "But his widow does not give up, and goes to court.",
                 "In 1953, the court gives its answer: Jodl was not guilty."],
   "shots": [film(1, "nd_jodl", 330, 4.4), film(2, "nd_jodl", 178, 4), film(3, "nc_fin", 185, 4)],
   "top": "HANGED IN 1946|BUT GUILTY?", "key": ["GUILTY"],
   "cta": {"kind": "number", "big": "1953", "line": "WHAT DID THE COURT SAY?"}, "end": "WHAT DID THE COURT SAY?",
   "name": "His Widow Took the Nuremberg Verdict to Court"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "nurembergdef.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
