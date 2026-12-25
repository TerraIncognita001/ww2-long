"""How Every Major Fascist Leader Died (NEW FORMAT, F5, slot Tue 29.12 02:00 London): the fascist rulers and party leaders
outside Germany, in the order of their deaths. Facts: work/fascists/sources (the full Wikipedia articles). Critical tone.
Speech after sentence 1 = Roosevelt on camera, July 1943 ('The first crack in the Axis has come', United News, NARA 38969).
Traps obeyed: Antonescu = a soldier who ruled with the Iron Guard, not a fascist party leader; Mussolini's killer = 'by the
official version'; Pavelić's attacker is not named; no picture of the bodies (Piazzale Loreto, Verona, Jilava);
NEVER seconds: fl_exec 45-53 (executions). The N_Anhang copies of the newsreels are CC BY-NC-ND: not used."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
B = "Bundesarchiv Bild "
GS = B + "101I-567-1503"


def cr(t):
    return t + " (public domain, via Internet Archive)"


def dw(t):
    return t + " (public domain in the US as seized enemy property, via Internet Archive)"


FILMS = {
 "fl_fdr43": {"url": IA + "ARC-38969/ARC-38969.mov", "mono": True,
              "credit": cr("United News, July 1943: Office of War Information / NARA 38969")},
 "fl_exec": {"url": IA + "1945-04-30_Mussolini_Executed/1945-04-30_Mussolini_Executed.mpeg", "mono": True, "crop": "640:360:36:52",
             "credit": cr("Universal Newsreel, 30 April 1945, 'Mussolini Executed'")},
 "fl_romebomb": {"url": IA + "NPC-10437/428-npc-10437_Italian_propaganda_film__Giornale_Luce_No_3.mp4", "mono": True,
                 "credit": cr("Giornale Luce, 1943, captured film: NARA 428-NPC-10437")},
 "pp_italy": {"url": IA + "1943-09-22-Die-Deutsche-Wochenschau-681/1943-09-22-DieDeutscheWochenschauNr.68124m53s720x544.mkv",
              "mono": True, "crop": "690:388:15:75", "credit": dw("Die Deutsche Wochenschau 681 (22 September 1943)")},
 "fl_w562": {"url": IA + "19410611DieDeutscheWochenschauNr.56226m19s720x544/1941-06-11%20-%20Die%20Deutsche%20Wochenschau%20Nr.%20562%20%2826m%2019s%2C%20720x544%29.mp4",
             "mono": True, "crop": "600:338:16:66", "credit": dw("Die Deutsche Wochenschau 562 (11 June 1941)")},
 "ng_dietl": {"url": IA + "1944-07-05-Die-Deutsche-Wochenschau-722/1944-07-05-DieDeutscheWochenschauNr.72211m53s720x544.mkv",
              "mono": True, "crop": "640:360:20:100", "credit": dw("Die Deutsche Wochenschau 722 (5 July 1944)")},
 "fl_wdesch": {"url": IA + "1944-01-xx-Descheg-Monatsschau-23/1944-01-xx-Descheg-monatsschauNr.2317m03s640x480.mkv",
               "mono": True, "crop": "600:338:20:66", "credit": dw("Descheg-Monatsschau 23 (January 1944)")},
 "pt_linz": {"url": "https://archive.org/download/ADC-4633b/ADC-4633b.mov", "mono": True,
             "credit": "US troops at Linz, Austria, May 1945: US Army Signal Corps / NARA ADC-4633b (public domain, via Internet Archive)"},
 "fl_milan": {"url": IA + "111-adc-4315/111-adc-4315.mp4", "mono": True, "crop": "600:338:28:68",
              "credit": cr("Milan, Italy, 30 April 1945: US Army Signal Corps / NARA 111-ADC-4315")},
 "fl_quis": {"url": IA + "111-adc-9794/111-adc-9794.mp4", "mono": True, "crop": "600:338:28:60",
             "credit": cr("Quisling in court, Oslo, 26 May 1945: US Army Signal Corps / NARA 111-ADC-9794")},
 "fl_oslo": {"url": IA + "youtube-62ZU9VSkGnk/62ZU9VSkGnk.mp4", "mono": True, "crop": "600:338:20:66",
             "credit": cr("United News, June 1945, 'Norway Returns to Freedom': Office of War Information / NARA 39067")},
}

MUS_40 = "Mussolini 1940 (retouched).jpg"
MUS_W = "Mussolini-dichiarazione-guerra.jpg"
MUS_44 = "Benito Mussolini 1944 (cropped).jpg"
MUS_MI = "Benito Mussolini a Milano il 25 aprile 1945.jpg"
MUS_BN = "Brigata Nera alpina 1945.jpg"
MUS_AD = "Benito Mussolini wśród swoich żołnierzy na froncie Adriatyckim (2-2090).jpg"
GS_HOT = GS + "B-06, Gran Sasso, Hotel Campo Imperatore.jpg"
GS_MUS = GS + "C-15, Gran Sasso, Mussolini vor Hotel.jpg"
CIA = "Ritratto del Conte Galeazzo Ciano.jpg"
CIA_M = B + "183-R99301, Münchener Abkommen, Chamberlain, Mussolini, Ciano.jpg"
CIA_T = "Signing ceremony for the Axis Powers Tripartite Pact.jpg"
CIA_D = "Galeazzo Ciano Diaries 1947 Title.jpg"
CIA_4 = "Mussolini-ciano-hitler-1000x600.jpg"
VER = "Processo Verona 1944.png"
VOTE = "Votazione odg Grandi.jpg"
BONO = "Général de Bono (Vianello) - btv1b53139640f.jpg"
NAP = "Naples Fascist rally on 24 October 1922.jpg"
STA = "Achille Starace.jpg"
STA_A = "Achille Starace in Africa Orientale.jpg"
STA_M = "Starace e Mussolini Pd-italy.jpg"
STA_45 = "Starace45.jpg"
FAR = "Roberto Farinacci 1940.jpg"
FAR_25 = "Roberto Farinacci 1925.jpg"
DOR = "Doriot, député de la Seine - btv1b90557709 Trim.jpg"
DOR_6 = "Duclos, Cachin, Barbé, Doriot, Alloyer, Thorez.jpg"
DOR_36 = "Jacques Doriot 1936.jpg"
DOR_G = "Jacques Doriot in German uniform.jpg"
DOR_N = "Jacques Doriot na froncie w Normandii. (2-364).jpg"
DOR_C = "1er Congrès du Parti populaire français - discours de M. Doriot - btv1b90453371.jpg"
DOR_P = "Le fasciste français Jacques Doriot descendant les Champs-Elysées, à Paris, lors d’une manifestation du Parti populaire français, août 1943.jpg"
QUI_K = "8. Parteitag – Hirdaufmarsch på Karl Johan. (8615545309).jpg"
QUI_G = "8. Parteitag. (8616649856).jpg"
QUI_S = "8. Parteitag – Gefallenenehrung (8615545057).jpg"
SZA = "Ferenc Szálasi.jpg"
SZA_41 = "Szálasi 1941.jpg"
SZA_T = "Szálasi trial 1945.jpg"
SZA_T2 = "Szálasi trial.jpg"
SZA_B = B + "101I-680-8284A-37A, Budapest, Ferenc Szálasi.jpg"
SZA_K = B + "101I-680-8283A-12A, Budapest, marschierende Pfeilkreuzler und Panzer VI.jpg"
SZA_M = B + "101I-680-8283A-13A, Budapest, marschierende Pfeilkreuzler.jpg"
SZA_P = "Arrow Cross Party.jpg"
SZA_G = "Szálasi graffiti.jpg"
MSS_C = "Anton Mussert in zijn cel, Bestanddeelnr 900-2940.jpg"
MSS = "Anton Mussert, Bestanddeelnr 900-2931.jpg"
MSS_45 = "Anton Mussert (1945).jpg"
MSS_33 = "Anton Mussert, Bestanddeelnr 900-2933.jpg"
MSS_34 = "Anton Mussert, Bestanddeelnr 900-2934.jpg"
MSS_H = "Hagespraak der Bevrijding - Anton Mussert.jpg"
MSS_I = "Inspectie door Anton Mussert NSB (serietitel), NG-2007-35-106.jpg"
MSS_K = "KesslerMussert1940.jpg"
MSS_J = "Jeugdstorm begroet Mussert Jeugdstorm (serietitel), NG-2007-35-57.jpg"
ANT_M = B + "183-B03212, München, Staatsbesuch Ion Antonescu bei Hitler.jpg"
ANT_R = B + "183-B23201, Joachim von Ribbentrop und Ion Antonescu.jpg"
ANT_S = "AntonescuYHoriaSimaOctubre1940.jpeg"      # trimmed to Sima, on the right
MANIU = "Bundesarchiv Bild 183-2000-0518-507, Julius Maniu.jpg"
ANT = "Bukarest- 1. Staatsjugendtag, Marschall Antonescu auf Tribüne, seitlich, nahe - LABW - Staatsarchiv Freiburg W 134 Nr. 032261.jpeg"
ANT_C = "Chisinau- Marschall Antonescu und Prof. Mihai Antonescu - LABW - Staatsarchiv Freiburg W 134 Nr. 032582.jpeg"
ANT_A = "Bukarest- 1. Staatsjugendtag, Marschall Antonescu steigt aus Auto - LABW - Staatsarchiv Freiburg W 134 Nr. 032259.jpeg"
ANT_CH = "Chisinau- Marschall Antonescu kommt aus Kathedrale - LABW - Staatsarchiv Freiburg W 134 Nr. 032577.jpeg"
ANT_K = "HoriaSimaIonAntonescuMiguelDeRumaniaPactoTripartito.jpeg"
TIS = B + "146-2010-0049, Josef Tiso.jpg"
TIS_B = "Jozef Tiso (Berlin).jpg"
TIS_H = "Jozef Tiso with Hitler in Salzburg, 1940.jpg"
TIS_M = "Jozef Tiso celebrating a catholic mass.jpg"
TIS_T = "Prinses Margriet Josef Tiso, Bestanddeelnr 901-9672.jpg"
TIS_D = "Jozef Tiso decorates German soldiers.jpg"
PAV = "Ante Pavelić StAF W 134 Nr. 026020 Bild 1 (5-92156-1).jpg"
PAV_H = "Adolf Hitler meets Ante Pavelić.1941.jpg"
PAV_57 = "Ante Pavelić in hospital.jpg"
PAV_L = "Ante Pavelić signs a law.jpg"
PAV_P = "Ante Pavelic Parlament.jpg"
DEG = "Léon Degrelle portrait.jpg"
DEG_1 = "Léon Degrelle à Charleroi - 01.jpg"
DEG_2 = "Léon Degrelle à Charleroi - 02.jpg"
HE = ("Aterrizaje en la playa de la Concha del bombardero modelo Heinkel 111, que venía directamente desde Noruega de Léon "
      "Degrelle, piloto belga y cabeza del partido nazi en Bélgica en la Segunda... (%d de 5) - Fondo Car-Kutxa Fototeka.jpg")

FDR_SRC = "PRESIDENT ROOSEVELT · 28 JULY 1943"


def film(s, key, t, n=4, **k):
    return {"s": s, "film": key, "from": t, "to": round(t + n, 2), **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def bshot(d, f, x):
    if str(f).lower().endswith((".jpg", ".jpeg", ".png")):
        return {"dur": d, "file": f, **({"reveal": x} if x else {})}
    return {"dur": d, "film": f, "from": x, "to": round(x + d, 2)}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role}, "shots": [bshot(*s) for s in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [bshot(*s) | {"source": source} for s in shots]}


def silent(after, *shots):
    return {"after": after, "shots": [bshot(d, f, x) | k for d, f, x, k in shots]}


FDR_AT, FDR_LEN = 515.05, 8.7               # set from the pauses of the reel's own sound (lips stay in step with it)

C = [
 {"title": "", "mode": "people", "sentences": [
  "On 25 July 1943, in Rome, Benito Mussolini leaves a meeting with the king, and is taken away in an ambulance: he is under arrest.",
  "After almost twenty-one years, the first fascist dictator has fallen, and from Norway to Romania, others still rule by his example.",
  "One of them, Vidkun Quisling, has given his own name to the word for a traitor.",
  "But one of these leaders will live in freedom until 1994. Who is he?",
  "And the first of them to die is a member of Mussolini's own family."],
  "shots": [film(1, "fl_romebomb", 215, 4, stamp=["ROME"]), film(1, "fl_romebomb", 225, 4.5),
            pic(2, MUS_40, reveal=[0.75, 0.3], name="BENITO MUSSOLINI", role="DICTATOR OF ITALY"), film(2, "fl_exec", 16, 3.5),
            film(3, "fl_quis", 53, 4.5, name="VIDKUN QUISLING", role="NORWAY"),
            pic(4, HE % 3, zoom=1.1), pic(5, CIA_M, zoom=1.15, x=0.85, y=0.3)],
  "beats": [voice(1, "crack", 0, FDR_LEN, FDR_SRC, (FDR_LEN, "fl_fdr43", FDR_AT))]},

 {"title": "The Son-in-Law", "mode": "people", "stamp": ["VERONA"], "stamp_shot": film(0, "fl_wdesch", 107, 3.5), "sentences": [
  "But in Verona, in January 1944, one of the men on trial for his life is Mussolini's own son-in-law.",
  "Count Galeazzo Ciano married the dictator's daughter, Edda, and in 1936, he became the foreign minister of Italy.",
  "On the day when Mussolini went to war, he opened his diary.",
  "In July 1943, in the Grand Council, he voted against his father-in-law.",
  "Then he made a mistake: he asked the Germans for help.",
  "They flew the family to Munich, and handed him over to Mussolini's new government.",
  "Edda offers them his secret diaries in return for his life, but Hitler says no.",
  "Next to Ciano sits an old marshal, Emilio De Bono, who once organised the March on Rome.",
  "When he hears the sentence, he is said to joke that they barely got him: he is seventy-eight.",
  "On 11 January, five men are tied to chairs, to be shot in the back, as traitors.",
  "At the last moment, Ciano twists around, to face the men with the rifles.",
  "Edda escapes to Switzerland with five of the diaries, and at Nuremberg, the prosecutors use them against Hitler's foreign minister."],
  "shots": [film(1, "fl_exec", 40, 2.9), pic(1, VER, zoom=1.05), pic(2, CIA, reveal=[0.6, 0.24], name="GALEAZZO CIANO", role="FOREIGN MINISTER OF ITALY"),
            pic(3, MUS_W, zoom=1.3, x=0.5, y=0.45), pic(4, VOTE, zoom=1.05, note="19 AGAINST 8"), pic(5, CIA_4, zoom=1.1, x=0.8, y=0.3),
            film(6, "pp_italy", 1335, 4), pic(7, CIA_M, zoom=1.15, x=0.85, y=0.3),
            pic(8, BONO, reveal=[0.7, 0.38], name="EMILIO DE BONO", role="MARSHAL OF ITALY"), pic(8, NAP, zoom=1.1),
            film(9, "fl_wdesch", 131, 4), film(10, "fl_wdesch", 107, 3.5), film(10, "fl_wdesch", 138, 3.5),
            pic(11, CIA, zoom=1.7, x=0.6, y=0.2), pic(12, CIA_D, zoom=1.0), pic(12, CIA_T, zoom=1.1)],
  "beats": [quote(3, "I am sad, very sad. The adventure begins. May God help Italy!", "GALEAZZO CIANO", "DIARY, JUNE 1940",
                  (3, "fl_exec", 23.2), (3, "fl_exec", 26.3))]},

 {"title": "The Communist", "mode": "people", "stamp": ["PARIS"], "stamp_shot": pic(0, DOR_G, zoom=1.05), "sentences": [
  "But near Paris, one of Hitler's most loyal friends in France used to be a communist.",
  "Jacques Doriot was the mayor of Saint-Denis, and one of the major leaders of his party.",
  "In 1934, the party threw him out, and he wanted revenge.",
  "Two years later, he founded a party of his own, on the model of Italy and Germany.",
  "In the war, he put on a German uniform, and fought on the Eastern Front as a lieutenant.",
  "When France is free again, Doriot follows the men of the old Vichy regime to Germany.",
  "He starts his own radio station, and dreams of being the leader of all the French there.",
  "On 22 February 1945, he is on the road to meet them, in a car.",
  "Allied fighter planes see it, and open fire.",
  "Jacques Doriot is dead, at the age of forty-six."],
  "shots": [pic(1, DOR_P, zoom=1.15, x=0.5, y=0.35), pic(2, DOR, reveal=[0.7, 0.33], name="JACQUES DORIOT", role="LEADER OF THE FRENCH POPULAR PARTY"),
            pic(3, DOR_6, zoom=1.1), pic(4, DOR_36, zoom=1.05), pic(4, DOR_C, zoom=1.05), pic(5, DOR_G, zoom=1.05),
            pic(6, DOR_N, zoom=1.1), pic(7, DOR_36, zoom=1.4, x=0.55, y=0.5), film(8, "fl_fdr43", 438.5, 4), film(9, "fl_fdr43", 444, 3),
            film(9, "fl_fdr43", 469.8, 3), pic(10, DOR, zoom=1.35, x=0.5, y=0.25)],
  "beats": [silent(5, (3.5, DOR_N, 0, {}), (3, "ng_dietl", 202.3, {}))]},

 {"title": "Truck Number 34", "mode": "action", "stamp": ["LAKE COMO"], "stamp_shot": film(0, "pp_italy", 1015, 3.5), "sentences": [
  "But in April 1945, on the shore of Lake Como, Mussolini himself is on the run.",
  "German paratroopers had freed him from a hotel in the mountains, and Hitler had made him the head of a puppet state.",
  "Now that state is finished, and he leaves Milan, in the direction of the Swiss border.",
  "On 27 April, near the village of Dongo, partisans stop his column.",
  "The German soldiers may go on, but they must hand over the Italians.",
  "So Mussolini puts on a German overcoat and a helmet, and hides in the back of truck number thirty-four, under a blanket.",
  "A partisan finds him there, under a bench.",
  "That evening, he asks his guards to send his regards to a lady in the convoy.",
  "She is Clara Petacci, his mistress, and she asks to join him.",
  "The next afternoon, both of them are shot by the wall of a villa.",
  "By the official version, the man with the gun is a communist who calls himself Colonel Valerio.",
  "Their bodies are taken to a square in Milan, where fifteen partisans had been shot the year before.",
  "Hitler learns of it on 29 April, and the next day, he kills himself in Berlin."],
  "shots": [pic(1, MUS_MI, zoom=1.1, x=0.55, y=0.35), film(2, "pp_italy", 1230, 4), film(2, "pp_italy", 1250.7, 3.6, name="BENITO MUSSOLINI", role="SEPTEMBER 1943"),
            film(2, "pp_italy", 1370, 3.5), pic(3, MUS_BN, zoom=1.1, x=0.6, y=0.3), film(4, "pp_italy", 1015, 3.5), film(5, "pp_italy", 1035, 3.5),
            pic(6, MUS_44, zoom=1.1, x=0.5, y=0.3, note="TRUCK NO. 34"), film(6, "pp_italy", 920, 3.5), film(7, "pp_italy", 1290, 3.5),
            film(8, "pp_italy", 1200, 3.5), film(9, "pp_italy", 1280, 3.5), pic(10, MUS_AD, zoom=1.2, x=0.5, y=0.6), film(10, "fl_milan", 68, 4),
            film(11, "fl_milan", 32, 4), film(12, "fl_milan", 275, 4), film(12, "fl_milan", 266, 3.5),
            film(13, "pp_italy", 1375, 3), film(13, "pp_italy", 1470, 3)],
  "beats": [quote(7, "His face was like wax and his stare glassy, but somehow blind.", "URBANO LAZZARO", "THE PARTISAN WHO ARRESTED HIM",
                  (4.5, "fl_milan", 161)),
            silent(12, (3.5, "fl_milan", 293, {}), (3, "fl_milan", 356, {}))]},

 {"title": "The Morning Run", "mode": "people", "stamp": ["MILAN"], "stamp_shot": film(0, "fl_milan", 322, 3.5), "sentences": [
  "But in Milan, on the morning of 29 April, a famous fascist goes out for a run.",
  "Achille Starace was the secretary of the Fascist Party for eight years.",
  "He loved sport, and once he even jumped through a ring of fire, to show how fit a fascist should be.",
  "Now he has no power left: his own old comrades had put him in a camp, and let him go again.",
  "On the street, partisans recognise him.",
  "They take him to the square, and show him the body of Mussolini.",
  "Starace salutes it, and then he is shot.",
  "The day before, Roberto Farinacci dies, the man who urged Mussolini to join Hitler's war.",
  "Partisans stop his car, and in it, they find twelve suitcases, full of money and jewels.",
  "He asks to be taken to Cremona: the people there, he says, will tell you that I did good.",
  "Like Ciano, he turns around at the last second, to face the guns."],
  "shots": [film(1, "fl_milan", 347, 4), pic(2, STA, reveal=[0.7, 0.36], name="ACHILLE STARACE", role="SECRETARY OF THE FASCIST PARTY"),
            pic(3, STA_M, zoom=1.15, x=0.6, y=0.15), film(3, "fl_exec", 17, 2.8), pic(4, STA_A, zoom=1.15, x=0.5, y=0.2),
            film(5, "fl_milan", 284, 4), film(6, "fl_milan", 257, 4), pic(7, STA, zoom=1.35, x=0.5, y=0.25),
            pic(8, FAR, reveal=[0.75, 0.36], name="ROBERTO FARINACCI", role="FASCIST PARTY BOSS"), film(9, "fl_milan", 239, 4),
            film(9, "fl_milan", 212, 4), pic(10, FAR_25, zoom=1.1, x=0.5, y=0.3), film(11, "fl_milan", 41, 4)]},

 {"title": "Cell Number Twelve", "mode": "people", "stamp": ["OSLO"], "stamp_shot": film(0, "fl_quis", 314, 3.5), "sentences": [
  "But in Oslo, in May 1945, a cell is waiting for a man whose name is already an insult.",
  "Five years earlier, on the first day of the German invasion, Vidkun Quisling walked into a radio studio, and declared himself prime minister.",
  "The king refused: he would rather give up his throne.",
  "So the Germans pushed Quisling aside, and only in 1942 did they let him lead a government.",
  "With the help of his police, the Jews of Norway were arrested, and deported to Auschwitz.",
  "On 9 May, he gives himself up, and moves into cell number twelve, with a tiny table and a bucket.",
  "In court, he says that he always worked for a free Norway.",
  "On 10 September, he is sentenced to death.",
  "On 24 October, at twenty to three in the morning, he stands in front of a firing squad.",
  "For decades, there is no name on his grave.",
  "But in the dictionary, a quisling is still a traitor."],
  "shots": [film(1, "fl_quis", 306, 4), film(2, "fl_quis", 64, 4.5, name="VIDKUN QUISLING", role="LEADER OF NATIONAL UNION"), pic(2, QUI_G, zoom=1.15, x=0.35, y=0.35),
            film(3, "fl_oslo", 62, 4), pic(4, QUI_K, zoom=1.05), pic(5, QUI_S, zoom=1.05), film(6, "fl_quis", 17, 4), film(6, "fl_quis", 24, 4),
            film(7, "fl_quis", 76, 4.5), film(8, "fl_quis", 45, 4), film(8, "fl_quis", 38, 3), film(9, "fl_quis", 314, 4.5),
            film(10, "fl_quis", 82, 3.5), film(11, "fl_oslo", 74, 4)],
  "beats": [quote(9, "I'm convicted unfairly and I die innocent.", "VIDKUN QUISLING", "HIS LAST WORDS", (4, "fl_quis", 54)),
            silent(5, (3, "fl_oslo", 50.5, {}), (3, "fl_oslo", 43, {}))]},

 {"title": "The Papers Came Late", "mode": "people", "stamp": ["BUDAPEST"], "stamp_shot": pic(0, SZA_M, zoom=1.05), "sentences": [
  "But in Budapest, in February 1946, a man on trial still wants to be called the Leader of the Nation.",
  "Ferenc Szálasi was the head of the Arrow Cross, and in October 1944, the Germans put him in power.",
  "The Red Army was already deep inside Hungary, and his rule lasted only 163 days.",
  "It was enough: his militia murdered thousands of Jews, many of them on the banks of the Danube.",
  "He himself left the capital before the siege.",
  "On 1 May 1945, in Munich, he told his ministers that the war would still be won.",
  "Five days later, American troops caught him in Austria.",
  "In court, he talks about secret coded messages in the speeches of world leaders.",
  "On 12 March 1946, he is hanged, with three of his men.",
  "And three days after that, the president of Hungary approves the sentence."],
  "shots": [pic(1, SZA_T, zoom=1.1, x=0.4, y=0.3), pic(2, SZA, reveal=[0.7, 0.3], name="FERENC SZÁLASI", role="LEADER OF THE ARROW CROSS"),
            pic(3, SZA_K, zoom=1.05, note="163 DAYS"), pic(4, SZA_M, zoom=1.05), pic(5, SZA_B, zoom=1.1), pic(6, SZA_P, zoom=1.05),
            film(7, "pt_linz", 3, 3.5), pic(8, SZA_T2, zoom=1.05), pic(9, SZA_41, zoom=1.1, x=0.6, y=0.3), pic(10, SZA_T, zoom=1.6, x=0.42, y=0.3)],
  "beats": [silent(4, (3.5, SZA_G, 0, {}), (3, SZA_K, 0, {}))]},

 {"title": "Exactly One Year", "mode": "people", "stamp": ["THE HAGUE"], "sentences": [
  "But in The Hague, another man has a great title, and almost no power.",
  "Anton Mussert led the Dutch Nazi party, and in 1942, Hitler named him the Leader of the Dutch People.",
  "A few months later, Hitler also told him that he would never govern the country.",
  "In the last winter of the war, eighteen thousand people died of hunger.",
  "Mussert said nothing, because he was afraid to lose the little power that he had.",
  "On 7 May 1945, he is arrested in the office of his party.",
  "His trial takes two days, and he is sentenced to death.",
  "He asks Queen Wilhelmina for mercy.",
  "She refuses.",
  "On 7 May 1946, exactly one year after his arrest, he is shot, in the place where the Germans had killed hundreds of Dutch citizens."],
  "shots": [pic(1, MSS_I, zoom=1.1, x=0.5, y=0.5), pic(2, MSS, zoom=1.1, x=0.5, y=0.45, name="ANTON MUSSERT", role="LEADER OF THE DUTCH NAZIS"),
            pic(3, MSS_K, zoom=1.05), pic(4, MSS_H, zoom=1.05), pic(5, MSS_J, zoom=1.05), pic(6, MSS_C, zoom=1.1, x=0.4, y=0.4),
            pic(7, MSS_C, zoom=1.7, x=0.45, y=0.35), pic(8, MSS_45, zoom=1.1, x=0.5, y=0.3), pic(9, MSS, zoom=1.7, x=0.5, y=0.45), pic(10, MSS_34, zoom=1.1, x=0.5, y=0.4),
            pic(10, MSS_33, zoom=1.2, x=0.5, y=0.4)]},

 {"title": "The Raised Hat", "mode": "people", "stamp": ["BUCHAREST"], "stamp_shot": pic(0, ANT_A, zoom=1.05), "sentences": [
  "But in Bucharest, on 23 August 1944, the king asks his dictator to come to the palace.",
  "Marshal Ion Antonescu was a soldier, and at first, he ruled together with the fascists of the Iron Guard.",
  "Then they rebelled, and he crushed them: their leader, Horia Sima, escaped, and died in exile in 1993.",
  "Antonescu went to war beside Hitler, and under his rule, at least 280,000 Jews were killed.",
  "Now King Michael wants to leave the war, and the marshal says no.",
  "The guards arrest him at once.",
  "Two days later, Romania declares war on Germany.",
  "Antonescu is taken to Moscow, first to a mansion, and then to the Lubyanka prison.",
  "At his trial in Bucharest, an old political enemy walks up to him, and shakes his hand.",
  "On 1 June 1946, he refuses a blindfold.",
  "When the order is given, he raises his hat."],
  "shots": [pic(1, ANT_K, zoom=1.05), pic(2, ANT, zoom=1.1, x=0.55, y=0.4, name="ION ANTONESCU", role="DICTATOR OF ROMANIA"),
            pic(3, ANT_S, reveal=[0.7, 0.31], name="HORIA SIMA", role="LEADER OF THE IRON GUARD"), pic(4, ANT_M, zoom=1.1, x=0.5, y=0.55),
            pic(4, ANT_R, zoom=1.05), pic(5, ANT_K, zoom=1.4, x=0.6, y=0.4), pic(6, ANT_C, zoom=1.1, x=0.35, y=0.5), pic(7, ANT_A, zoom=1.05),
            pic(8, ANT_CH, zoom=1.1), pic(9, ANT_R, zoom=1.4, x=0.75, y=0.4), pic(10, ANT_C, zoom=1.6, x=0.3, y=0.5), pic(11, ANT, zoom=1.5, x=0.6, y=0.4)],
  "beats": [quote(9, "Political adversaries, not cannibals.", "IULIU MANIU", "WITNESS AT THE TRIAL, 1946", (4, MANIU, [0.6, 0.32]))]},

 {"title": "The President Was a Priest", "mode": "people", "stamp": ["BRATISLAVA"], "sentences": [
  "But in Bratislava, in April 1947, the man who waits for the hangman is a Catholic priest.",
  "Jozef Tiso was the president of Slovakia, a client state of Nazi Germany.",
  "His government sent its Jews to the German camps, and more than two thirds of them were murdered.",
  "When the Red Army came, he fled to a monastery in Bavaria.",
  "The Americans arrested him, and sent him back.",
  "Even his prosecutor recommends mercy.",
  "But the president, Edvard Beneš, does not give it.",
  "On 18 April, Tiso goes to the gallows in his priest's clothes, with a metal cross in his hand.",
  "He is buried in secret, so that his grave cannot become a shrine.",
  "In 2008, a DNA test proves that the bones are his, and they are buried again, in a cathedral."],
  "shots": [pic(1, TIS_T, zoom=1.1, x=0.35, y=0.65), pic(2, TIS, reveal=[0.75, 0.44], name="JOZEF TISO", role="PRESIDENT OF SLOVAKIA"),
            pic(3, TIS_B, zoom=1.05), pic(3, TIS_H, zoom=1.05), film(4, "fl_wdesch", 162, 4), pic(5, TIS_D, zoom=1.1, x=0.3, y=0.4),
            film(6, "fl_wdesch", 191, 3), film(7, "fl_wdesch", 184.5, 4), pic(8, TIS_M, zoom=1.1, x=0.6, y=0.3), pic(9, TIS_T, zoom=1.5, x=0.3, y=0.7),
            film(10, "fl_wdesch", 171, 4), pic(10, TIS, zoom=1.4, x=0.5, y=0.25)],
  "beats": [silent(3, (3.5, "fl_wdesch", 179, {}), (3, "fl_wdesch", 195.2, {}))]},

 {"title": "The Man on the Bus", "mode": "people", "stamp": ["ROME", "1946"], "stamp_shot": film(0, "fl_romebomb", 426, 3.5), "sentences": [
  "But in Rome, in 1946, another priest, with a passport from Peru, is no priest at all.",
  "He is Ante Pavelić, the dictator of Croatia.",
  "In one of his camps, Jasenovac, at least eighty thousand people died.",
  "Yugoslavia wants him, but he hides in houses that belong to the Vatican, and then he escapes to Argentina.",
  "There, he owns a building company, and works for President Perón as a security adviser.",
  "On 10 April 1957, he gets off a bus near his home, in a suburb of Buenos Aires.",
  "It is the anniversary of the state that he founded.",
  "Someone shoots him in the back.",
  "In the hospital, they find out who he really is.",
  "With a bullet in his spine, he runs again, to Chile, and then to Spain.",
  "He dies in Madrid, in December 1959, of the wounds from that day."],
  "shots": [film(1, "fl_romebomb", 361, 3.5), film(1, "fl_romebomb", 448, 3.5), pic(2, PAV, reveal=[0.75, 0.43], name="ANTE PAVELIĆ", role="DICTATOR OF CROATIA"),
            pic(3, PAV_P, zoom=1.1, x=0.5, y=0.45), film(3, "fl_w562", 108, 4), film(4, "fl_romebomb", 426, 4), film(4, "fl_romebomb", 341, 3.5),
            pic(5, PAV_L, zoom=1.05), film(6, "fl_w562", 113, 3.5), pic(7, PAV_H, zoom=1.05), pic(8, PAV, zoom=1.35, x=0.5, y=0.25),
            pic(9, PAV_57, reveal=[0.6, 0.25], name="ANTE PAVELIĆ", role="BUENOS AIRES, 1957"), film(10, "fl_w562", 118, 4), pic(11, PAV_57, zoom=1.5, x=0.5, y=0.12)],
  "beats": [silent(8, (3, PAV_P, 0, {}), (3.5, PAV_L, 0, {}))]},

 {"title": "The Plane on the Beach", "mode": "people", "stamp": ["8 MAY", "1945"], "sentences": [
  "But on 8 May 1945, the last day of the war in Europe, a German bomber crashes on a beach in Spain.",
  "On board is Léon Degrelle, the leader of the Belgian fascists, and an officer of the Waffen-SS.",
  "He has come all the way from Norway, and he has a broken leg.",
  "Belgium has already sentenced him to death.",
  "But Spain does not want to give him back, and one night in 1946, he disappears from the hospital.",
  "The government says that he has left the country.",
  "In fact, it helps him to hide.",
  "In 1954, a Spanish woman adopts him, and he gets Spanish citizenship, and a new name.",
  "He makes his money with a company that helps to build American air bases.",
  "In 1969, at his daughter's wedding, he wears his SS uniform.",
  "But he denies the Holocaust, and a survivor of Auschwitz, Violeta Friedman, takes him to court.",
  "In 1991, the Supreme Court of Spain decides, and she wins.",
  "Degrelle dies in Málaga in 1994, at the age of eighty-seven.",
  "Belgium does not let even his remains come home.",
  "Most of these men died in front of a wall, or under a rope.",
  "The last of them had almost fifty years more than his victims."],
  "shots": [pic(1, HE % 1, zoom=1.05), pic(1, HE % 2, zoom=1.1), pic(2, DEG, reveal=[0.65, 0.28], name="LÉON DEGRELLE", role="LEADER OF THE BELGIAN FASCISTS"),
            pic(3, HE % 4, zoom=1.2, x=0.55, y=0.5), film(4, "ng_dietl", 189.5, 3.5), pic(5, HE % 5, zoom=1.05), film(6, "ng_dietl", 216, 3.5),
            pic(7, DEG, zoom=1.35, x=0.5, y=0.2), pic(8, DEG_1, zoom=1.1, x=0.4, y=0.5), film(9, "fl_fdr43", 369, 4), pic(10, DEG_2, zoom=1.15, x=0.35, y=0.45),
            film(11, "ng_dietl", 192.5, 3.5), film(11, "ng_dietl", 225, 3.5), film(12, "ng_dietl", 204, 3), pic(13, DEG_1, zoom=1.5, x=0.4, y=0.4), film(14, "ng_dietl", 177, 3.5),
            film(15, "fl_exec", 6, 3.5), film(15, "fl_quis", 78, 3.5), pic(16, HE % 2, zoom=1.35, x=0.4, y=0.6)],
  "beats": [silent(7, (3.5, HE % 3, 0, {}), (3, "ng_dietl", 231, {}))]},
]

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Benito Mussolini",
 "sources": ["Benito Mussolini", "Death of Benito Mussolini", "Fall of the Fascist regime in Italy", "Gran Sasso raid", "Galeazzo Ciano",
             "Verona trial", "Emilio De Bono", "Achille Starace", "Roberto Farinacci", "Jacques Doriot", "Vidkun Quisling",
             "Ferenc Szálasi", "Anton Mussert", "Ion Antonescu", "Horia Sima", "Jozef Tiso", "Ante Pavelić", "Léon Degrelle"],
 "title": "How Every Major Fascist Leader Died",
 "question": "Which of these fascist leaders got away with the most: Pavelić, Degrelle or Sima?",
 "summary": "Mussolini hid in a German truck. His son-in-law turned to face the rifles. Starace was out for a morning run. Quisling, Szálasi, "
            "Mussert, Antonescu and Tiso went on trial. Pavelić was shot at a bus stop in Argentina, and one fascist leader fell out of the sky "
            "onto a Spanish beach and lived until 1994.",
 "tags": ["fascist leaders", "how fascist leaders died", "Benito Mussolini", "death of Mussolini", "Galeazzo Ciano", "Vidkun Quisling",
          "Ion Antonescu", "Ferenc Szálasi", "Ante Pavelić", "Jozef Tiso", "Leon Degrelle", "Anton Mussert", "WW2 history", "WW2 documentary"],
 "pronounce": {"Ciano": "Chah-no", "Szálasi": "Sah-lah-shee", "Pavelić": "Pah-veh-litch", "Degrelle": "Duh-grell", "Doriot": "Dorry-oh",
               "Starace": "Stah-rah-cheh", "Farinacci": "Fah-ree-nah-chee", "Jasenovac": "Yah-seh-no-vats", "Beneš": "Beh-nesh",
               "Tiso": "Tee-so", "Jozef": "Yo-zef", "Horia": "Hor-ya", "Sima": "See-mah", "Saint-Denis": "San Deh-nee", "Léon": "Lay-on",
               "Mussert": "Muh-sert", "Perón": "Peh-ron", "Málaga": "Mah-lah-gah", "Dongo": "Don-go"},
 "films": FILMS,
 "period_audio": {
  "crack": {"file": "Roosevelt First Crack in the Axis July 1943.mp3", "url": "https://archive.org/details/ARC-38969",
            "speaker": "President Franklin D. Roosevelt", "date": "28 JULY 1943",
            "credit": cr("President Roosevelt, 28 July 1943, United News: Office of War Information / NARA 38969"),
            "text": "The first crack in the Axis has come. The criminal, corrupt fascist regime in Italy is going to pieces.",
            "excerpt": "515.05-523.75 s of the newsreel's sound"}},
 "pre": [{"dur": 2.8, "film": "fl_exec", "from": 9.0, "to": 11.8, "stamp": ["25 JULY", "1943"], "sfx": "low_rumble"}],
 "tone": [MUS_40, MUS_44, CIA_M, BONO, STA, FAR, FAR_25, DOR, SZA, SZA_41, MSS, ANT, ANT_S, MANIU, TIS, PAV, PAV_57, DEG],
 "whole": [CIA_D, VOTE],
 "trims": {ANT_S: [0.56, 0.42, 0.06, 0.1], BONO: [0.13, 0.05, 0.05, 0.06], MSS_I: [0.04, 0.05, 0.04, 0.07], MSS_J: [0.04, 0.05, 0.04, 0.07], TIS_T: [0.02, 0.02, 0.02, 0.08],
           GS_HOT: [0, 0, 0, 0.05], DOR_C: [0.02, 0.02, 0.02, 0.08], CIA: [0, 0, 0, 0.06]},
 "thumb": {"file": MUS_40},
 "cover": {"layout": "split", "file": MUS_40, "file2": DEG, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.1, "x2": 0.5, "y2": 0.12,
           "plates": "MUSSOLINI|DEGRELLE", "words": "WHO GOT AWAY?", "words_pos": "bottom", "text": ["FASCIST LEADERS", "WHO GOT AWAY?"], "key": ["FASCIST"],
           "note": "Degrelle lived freely in Spain until 1994",
           "variants": []},
 "promos": [
  {"id": "fascists_truck", "chapter": 3,
   "sentences": ["The dictator of Italy hides in a German truck, under a blanket.", "He even wears a German helmet.",
                 "But a partisan looks under the bench, and finds him: Mussolini."],
   "shots": [film(1, "pp_italy", 1370, 4), film(2, "pp_italy", 920, 4), film(3, "pp_italy", 1035, 4.5)],
   "top": "MUSSOLINI|IN A GERMAN HELMET", "key": ["MUSSOLINI"],
   "cta": {"kind": "number", "big": "34", "line": "THE TRUCK. DID HE GET AWAY?"}, "end": "DID HE GET AWAY?",
   "name": "Mussolini Hid Under a Blanket in Truck Number 34"},
  {"id": "fascists_beach", "chapter": 11,
   "sentences": ["On the last day of the war, a German bomber crashes in Spain.", "On board is a fascist leader, already sentenced to death.",
                 "And Spain makes a strange decision: it hides him."],
   "shots": [pic(1, HE % 2, zoom=1.1), pic(2, DEG, zoom=1.15, x=0.5, y=0.15), pic(3, HE % 5, zoom=1.1)],
   "top": "A FASCIST LEADER|FELL ON A BEACH", "key": ["FASCIST"],
   "cta": {"kind": "redacted", "line": "SPAIN DECIDES TO", "hidden": "HIDE HIM"}, "end": "WHAT DID SPAIN DO?",
   "name": "The Fascist Leader Who Crashed on a Spanish Beach"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "fascists.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
