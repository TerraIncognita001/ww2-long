"""What Happened to the Wives of Nazi Leaders, Dec 24 (F4, slot Sat 26.12 02:00 London): a hand story in the NEW FORMAT
(CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 = the Universal Newsreel narrator, 4 June 1945 ('Prize
thief among the high Nazis was Hermann Goering, who looted museums and private collections in all parts of Europe.');
second voices: Universal Newsreel, 29 Nov 1945 (the trial opens: Goering, Hess and von Ribbentrop in the dock), Hitler's
answer to Henriette von Schirach and Hans Frank's answer to his wife (quotes of the articles).
Nine women: Emmy Goering, Margarete Himmler, Lina Heydrich, Gerda Bormann, Henriette von Schirach, Brigitte Frank,
Anna Elisabeth von Ribbentrop, Hedwig Hoess, Ilse Hess. Magda Goebbels and Eva Braun only in passing (other videos).
What each knew, did or kept defending = as the articles state it. No sympathy tone, no suicides, no living relatives named.
Films: nw_emmy = 111-ADC-9771 (Emmy and her daughter, 12 May 1945; ONLY 12-77 s, other people after it), nw_sack =
111-ADC-5872 (Sackdilling, 17 April 1946, 344-408 s), nw_h615 = Wochenschau 615 (Heydrich's funeral, June 1942; no
body is shown, a covered coffin), nw_bolz = 111-ADC-4337 (Bolzano, 13 May 1945), nw_bgh = 111-ADC-4490 (Obersalzberg,
May 1945). NOT used: the British Pathe copy of the funeral (watermark).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt) + sources/NARA_Emmy_Goering_films.txt.
Run: python tools/stories/naziwives_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

EMMY45 = "pics/emmy_goering_1945.jpg"
COV_G = "pics/goering_wedding_panel.jpg"     # 640:720 crops of WED_TABLE / MARGA_F for the split cover
COV_H = "pics/himmler_wife_panel.jpg"
EMMY_W = "pics/emmy_goering_witness.jpg"
NAC = "Narodowe Archiwum Cyfrowe 3 1 0 17 10510 "
WED_OUT = NAC + "5 1 7555 Hermann Goering Emma Emmy Sonnemann Trauung wedding 1935-04-10 Berliner Dom Berlin Cathedral congratulations after church ceremony Nazi greetings salutes Hitler PD.jpg"
WED_CROWD = NAC + "6 1 7562 Hermann Goering Emma Emmy Sonnemann Trauung wedding 1935-04-10 Berliner Dom Berlin Cathedral congratulations after church ceremony Nazi greetings salutes flags uniforms PD.jpg"
WED_TABLE = NAC + "7 1 7581 Hermann Goering Emma Emmy Sonnemann Trauung wedding 1935-04-10 Reception Adolf Hitler table waiters flowers (Public domain).jpg"
STAGE = "Bundesarchiv Bild 183-2005-1206-501, Emmy Sonnemann als Königin Luise.jpg"
CONCERT = "Bundesarchiv Bild 183-1990-0309-506, Eröffnung des Deutsch-Polnischen Instituts.jpg"
GALA = "Bild 183-E07081.jpg"
LETTER = "Mevrouw Goering ontvangt brieven van haar man, Bestanddeelnr 901-7671.jpg"
CELL_G = "Nazi official Hermann Göring in jail cell Nuremberg Trials 1945.jpeg"
CARIN = "Goering Carinhall 1938.jpg"
CARIN_R = "Bundesarchiv Bild 183-M0903-328, \"Carinhall\" zerstört.jpg"
MARGA18 = "Bundesarchiv Bild 146-1990-080-04, Marga Himmler.jpg"
MARGA43 = "Bundesarchiv Bild 101III-Alber-090-14A, Marga Himmler mit Tochter.jpg"
MARGA_W = "Bundesarchiv Bild 146-1969-056-11, Heinrich Himmler mit seiner Frau, Wiesbaden.jpg"
MARGA_F = "Bundesarchiv Bild 146-1969-056-55, Heinrich Himmler mit Frau und Tochter Gudrun.jpg"
MARGA36 = "Bundesarchiv Bild 146-1974-080-36, Heinrich Himmler mit Ehefrau in Wiesbaden.jpg"
RALLY = "Bundesarchiv Bild 183-H12115, Nürnberg, Reichsparteitag, Diplomaten-Empfang.jpg"
POTTHAST = "Bundesarchiv, Bild N 1126 Bild-38-002 Hedwig Potthast.jpg"
HEY_LINA = "Bundesarchiv Bild 146-1972-039-24, Reinhard Heydrich mit Frau.jpg"
HEY_WED = "Pruchtnow and Himmler.jpg"
HEY = "Bundesarchiv Bild 146-1969-054-16, Reinhard Heydrich.jpg"
HEY2 = "R-Heydrich.jpg"
GERDA = "Gerda Bormann - portrait.jpg"
BORM = "Adolf Hitler and Martin Bormann (cropped).jpg"
BORM2 = "242-EB-8-30A - DPLA - b17d0102cdf6d1544c9b1c94a09c98f7.jpg"
NEWYEAR = "Adolf Hitler and staff - Berghof - New Year 1938-1939 (242-EB-28-18).jpg"
BOMB = "Bomb exploding near the Berghof on 25 April 1945.jpg"
BOMB2 = "Obersalzberg, Royal Air Force Bomber Command, 1942-1945 C5242.jpg"
HENR = "Henriette von Schirach.jpg"
HENR2 = "Henriette von Schirach - portrait no. 1 of 2 (242-EB-7-11B).jpg"
SCH_OB = "Bundesarchiv B 145 Bild-F051620-0041, Hitler, Göring, v. Schirach auf Obersalzberg.jpg"
SCH_CELL = "Baldur von Schirach in Nuremberg Court Prison Nov. 26, 1945.jpg"
FRANK_P = "Bundesarchiv Bild 121-0270, Polen, Krakau, Polizeiparade, Hans Frank.jpg"
FRANK_P2 = "Bundesarchiv Bild 121-0267, Polen, Krakau, Polizeiparade, Hans Frank.jpg"
FRANK_T = "Frank i Krzeptowski.jpg"
FRANK_C = "Hans Frank 1945.jpg"
FRANK_D = "Hans Frank at Nuremberg trials.jpg"
BRIG = "Viering van de eerste verjaardag van het uitbreken van de Tweede Wereldoorlog.jpg"
ORDER = "Announcement by Hans Frank - Force Labor (1940).jpg"
RIBB = "Bundesarchiv Bild 102-18083, Joachim von Ribbentrop.jpg"
MAGDA = "Bundesarchiv Bild 146-1970-011-23, Joseph Goebbels und Frau Magda.jpg"
HOESS_ALB = "Richard Baer, Josef Mengele, Rudolf Hoess, Auschwitz. Album Höcker.jpg"
HOESS_T = "Rudolf Höß.jpg"
AUS_AIR = "AerialAuschwitz1944.jpg"
AUS_GATE = "Bundesarchiv Bild 175-04413, KZ Auschwitz, Einfahrt.jpg"
BRACHT = "Fritz Bracht.jpg"
HESS33 = "Bundesarchiv Bild 146II-849, Rudolf Heß.jpg"
HESS36 = "Bundesarchiv Bild 102-17355, Berlin, Rudolf Hess mit Kriegsversehrten.jpg"
DENAZ = "Bundesarchiv Bild 183-M0903-325, Berlin-Zehlendorf, Entnazifizierung.jpg"
FORM = "Denazification questionnaire (Meldebogen) of Karl Fiehler.jpg"
DOCC = "Bundesarchiv Bild 183-M1129-307, Berlin-Zehlendorf, Document Center.jpg"
HINDEL = "AK - Hindelang - Bergwirtshaus z Horn - 1928.jpg"
MUNICH = "Marienplatz Munich Germany 1950s.jpg"
MUNICH2 = "Lenbachplatz Munich Germany 1950s.jpg"


def film(s, key, x, n=4, **k): return {"s": s, "film": key, "from": x, "to": round(x + n, 2), **k}
def pic(s, f, **k): return {"s": s, "file": f, **k}
def isfile(f): return str(f).lower().endswith((".jpg", ".jpeg", ".png"))
def face(s, f, name, role, **k): return pic(s, f, name=name, role=role, reveal=[0.72, 0.26], **k)


def fbeat(after, *shots):
    return {"after": after, "shots": [{"dur": d, "film": f, "from": x, "to": round(x + d, 2), **({"sfx": s} if s else {})}
                                      for d, f, x, s in shots]}


def _sh(d, f, x): return {"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": round(x + d, 2)}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role}, "shots": [_sh(*q) for q in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [_sh(*q) | {"source": source} for q in shots]}


C = [
 # ------------------------------------------------------------------ INTRO
 {"title": "", "mode": "action", "sentences": [
    "On the twelfth of May, 1945, in the Alps, an American cameraman films a woman in a white hat.",
    "Germany has just surrendered, and the wives of Himmler, Göring and Hess will all be arrested.",
    "This is Emmy Göring, and she claimed the title of First Lady of the Third Reich.",
    "What did these women know, and what would they still be defending forty years later?",
    "It begins with a wedding, and the best man is Adolf Hitler."],
  "shots": [
    film(1, "nw_emmy", 42, 3.4, stamp=["THE ALPS"]), film(1, "nw_emmy", 20, 3.4),
    film(2, "nw_emmy", 51, 3), pic(2, MARGA_W, zoom=1.15, y=0.3),
    film(3, "nw_emmy", 29.2, 5.4, name="EMMY GÖRING", role="WIFE OF HERMANN GÖRING"),
    pic(4, HENR2, zoom=1.1, y=0.3), film(4, "eva", 568, 3.5),
    pic(5, WED_TABLE, zoom=1.1, x=0.4, y=0.4)],
  "beats": [voice(1, "loot", 0, 7.15, "UNIVERSAL NEWSREEL · JUNE 1945",
                  (2.4, "kl_loot", 87.4), (2.3, "kl_loot", 96.4), (2.45, "kl_loot", 105.2))]},

 # ------------------------------------------------------------------ EMMY
 {"title": "The First Lady", "mode": "people", "stamp": ["BERLIN", "1935"], "sentences": [
    "But in Berlin, in April 1935, Emmy Sonnemann is still an actress, from the National Theatre in Weimar.",
    "She marries Hermann Göring, and fighter aircraft fly over the wedding.",
    "Hitler never shows the public his companion, Eva Braun.",
    "So at state functions, the hostess beside him is Emmy.",
    "She calls herself the First Lady, but Magda Goebbels, the wife of the propaganda minister, wants to outshine her.",
    "Both women host lavish parties, and both dress like royalty.",
    "When Emmy's daughter is born, Göring orders 500 planes to fly over Berlin.",
    "For a son, he says, it would have been a thousand.",
    "And her husband is a major beneficiary of the art and the wealth that the Nazis take from Jews.",
    "Then Emmy makes a mistake: she openly despises Eva Braun.",
    "Hitler is angry, and the First Lady is no longer invited to the Berghof, his house in the mountains."],
  "shots": [
    pic(1, STAGE, zoom=1.05, y=0.3, label="WEIMAR · THE STAGE"), pic(1, WED_CROWD, zoom=1.1),
    pic(2, WED_OUT, zoom=1.15, y=0.45, label="BERLIN · 10 APRIL 1935"),
    film(3, "eva", 545, 4), film(4, "eva", 858.5, 3.5),
    pic(5, GALA, zoom=1.1, x=0.6), pic(5, MAGDA, name="MAGDA GOEBBELS", role="WIFE OF JOSEPH GOEBBELS", zoom=1.05, y=0.25),
    pic(6, CONCERT, zoom=1.15, x=0.25, y=0.35),
    film(7, "nw_emmy", 35.8, 4.4, note="500 PLANES"), film(8, "nw_emmy", 61.5, 3.4),
    film(9, "kl_loot", 82, 3.2), pic(9, CARIN, zoom=1.08, label="CARINHALL · GÖRING'S ESTATE"),
    film(10, "nz_heyday", 13, 3.8), film(11, "nz_heyday", 62.6, 3, label="THE BERGHOF"), film(11, "eva", 640.5, 3.6)],
  "beats": [fbeat(9, (2.7, "kl_loot", 109.3, None), (2.7, "kl_loot", 112.6, None))]},

 # ------------------------------------------------------------------ MARGARETE HIMMLER
 {"title": "Himmler's Wife", "mode": "people", "stamp": ["BOLZANO", "MAY 1945"], "sentences": [
    "But in Bolzano, in northern Italy, in May 1945, the wife of Heinrich Himmler is arrested, and she says that she knew nothing.",
    "Margarete Himmler is a nurse, seven years older than her husband, and a party member since 1928.",
    "That year she wrote to him about a doctor who worked with her.",
    "Those Jews, her letter said, are all the same.",
    "During the war she is a colonel in the German Red Cross, and in 1940 she travels through occupied Poland.",
    "In her journal she writes that most of the people there don't look like human beings.",
    "At home, the marriage is already over.",
    "In 1941 she learns about Hedwig Potthast, Himmler's young secretary, who will have two children with him.",
    "Margarete decides to tolerate it, for the sake of her own daughter.",
    "In February 1945, with the Reich collapsing, she still writes that the whole of Germany is looking to her husband.",
    "Her interrogators find that she was not told about his official business, and they note her small-town mentality.",
    "A historian agrees that she probably did not know his secrets, but she remained a committed National Socialist.",
    "In 1953, a hearing in Munich rules that she profited from the regime.",
    "She gets thirty days of punitive work, and she loses her pension and the right to vote."],
  "shots": [
    film(1, "nw_bolz", 28, 4, label="BOLZANO · MAY 1945"), film(1, "nw_bolz", 91, 3.6),
    face(2, MARGA18, "MARGARETE HIMMLER", "WIFE OF HEINRICH HIMMLER"),
    pic(3, MARGA36, zoom=1.1, y=0.3), pic(4, MARGA_F, zoom=1.15, y=0.3),
    pic(5, MARGA43, zoom=1.1, y=0.25, label="MARGARETE AND HER DAUGHTER · 1943"), pic(6, FRANK_T, zoom=1.1, x=0.6, y=0.3, label="OCCUPIED POLAND · 1940"),
    pic(7, MARGA_W, zoom=1.3, x=0.42, y=0.4), pic(8, POTTHAST, name="HEDWIG POTTHAST", role="HIMMLER'S SECRETARY", zoom=1.05, y=0.35),
    pic(9, MARGA43, zoom=1.5, x=0.6, y=0.45),
    pic(10, RALLY, zoom=1.15, x=0.5, y=0.6), film(11, "nw_bolz", 336, 4), pic(11, DOCC, zoom=1.1),
    pic(12, MARGA_F, zoom=1.5, x=0.5, y=0.2),
    pic(13, FORM, zoom=1.2, y=0.15, label="MUNICH · 1953"), pic(14, DENAZ, zoom=1.12, note="30 DAYS")]},

 # ------------------------------------------------------------------ LINA HEYDRICH
 {"title": "The Widow's Castle", "mode": "action", "stamp": ["PRAGUE", "JUNE 1942"], "sentences": [
    "But in Prague, in June 1942, one widow is rewarded with a castle.",
    "Her husband, Reinhard Heydrich, has been assassinated, and the Reich gives him a grand funeral.",
    "Lina Heydrich had joined the Nazi Party before he did.",
    "In 1931, when he lost his career in the navy, it was Lina who pushed him towards the SS.",
    "Himmler cancelled the interview at the last minute.",
    "She ignored the message, packed her husband's suitcase, and sent him to Munich.",
    "Now Hitler gives her a country estate, taken from Ferdinand Bloch-Bauer, a Jewish sugar magnate.",
    "Himmler arranges the workers: about thirty Jewish forced labourers.",
    "After the war, survivors testified that she physically abused them.",
    "In October 1943, her elder son dies after a small truck hits him outside the gates.",
    "Lina wants the driver and the passengers executed, but the investigation acquits them.",
    "In April 1945, the Red Army is coming, and she flees.",
    "Czechoslovakia tries her in absentia, and the sentence is life imprisonment.",
    "She never serves it."],
  "shots": [
    film(1, "nw_h615", 8, 3, label="PRAGUE CASTLE · JUNE 1942"), film(1, "nw_h615", 26, 2.8),
    film(2, "nw_h615", 113.6, 3.2, label="HEYDRICH'S FUNERAL"), film(2, "nw_h615", 95, 3.6),
    face(3, HEY_LINA, "LINA HEYDRICH", "WIFE OF REINHARD HEYDRICH"),
    face(4, HEY2, "REINHARD HEYDRICH", "HEAD OF THE REICH SECURITY MAIN OFFICE"),
    pic(5, HEY_WED, zoom=1.35, x=0.2, y=0.35), pic(6, HEY_WED, zoom=1.6, x=0.85, y=0.35),
    film(7, "nw_h615", 226, 4), film(8, "nw_h615", 107.6, 2.3, note="30 FORCED LABOURERS"), film(8, "nw_h615", 104.4, 2.8),
    pic(9, DOCC, zoom=1.35, x=0.4), film(10, "nw_h615", 204.9, 2.5), film(10, "nw_h615", 39.2, 2),
    film(11, "nw_h615", 102.4, 1.6), film(11, "nw_h615", 124, 2),
    film(12, "nw_h615", 11.4, 3.6), film(13, "nw_h615", 117.2, 2.8), film(14, "nw_h615", 31.4, 3.2)],
  "beats": [fbeat(2, (3.0, "nw_h615", 98.9, None), (2.8, "nw_h615", 120.3, "ov/church_bells"))]},

 # ------------------------------------------------------------------ GERDA BORMANN
 {"title": "Ten Children", "mode": "action", "stamp": ["OBERSALZBERG", "APRIL 1945"], "sentences": [
    "But on the Obersalzberg, in April 1945, the bombs reach the mountain of the Nazi leaders.",
    "Gerda Bormann takes the children and flees to Italy.",
    "She was nineteen when she married Martin Bormann, and the witnesses were Adolf Hitler and Rudolf Hess.",
    "The couple had ten children, and the first was named after Hitler.",
    "Martin Bormann became Hitler's personal secretary, and he followed him everywhere.",
    "He also had a series of mistresses, and one of them was an actress, Manja Behrens.",
    "A week after her escape, on the second of May, her husband dies in Berlin.",
    "In March 1946, she dies of cancer in Merano, in Italy.",
    "Nine children are left, and they grow up in foster homes.",
    "The eldest, the boy named after Hitler, becomes a Catholic priest, and works in Africa as a missionary."],
  "shots": [
    pic(1, BOMB, zoom=1.05, label="OBERSALZBERG · 25 APRIL 1945", sfx="explosion_far"), pic(1, BOMB2, zoom=1.15),
    pic(2, GERDA, name="GERDA BORMANN", role="WIFE OF MARTIN BORMANN"),
    pic(3, BORM, name="MARTIN BORMANN", role="HITLER'S SECRETARY", zoom=1.15, x=0.75, y=0.3), film(3, "eva", 500.5, 4),
    film(4, "eva", 448.5, 4, note="TEN CHILDREN"), pic(5, BORM, zoom=1.45, x=0.85, y=0.25),
    pic(6, BORM2, zoom=1.15, y=0.3), film(7, "kl_ruins", 498, 4),
    film(8, "nw_bolz", 116, 3.6), film(9, "eva", 1466, 4), film(10, "eva", 1510, 4), film(10, "nw_bgh", 82, 3.6)],
  "beats": [fbeat(2, (2.8, "nw_bgh", 24, "bomb_drop"), (3.0, "kl_loot", 47.5, "low_rumble"))]},

 # ------------------------------------------------------------------ HENRIETTE VON SCHIRACH
 {"title": "The Question", "mode": "people", "stamp": ["THE BERGHOF", "JUNE 1943"], "sentences": [
    "But at the Berghof, in June 1943, one wife does ask Hitler about the Jews.",
    "Henriette von Schirach is the daughter of Hitler's photographer, and she has known him since she was nine.",
    "Her husband, Baldur von Schirach, led the Hitler Youth, and now he governs Vienna.",
    "She has seen a group of Jewish women deported from Amsterdam.",
    "An SS soldier offered to sell her the valuables that were stolen from them.",
    "She raises it in front of the guests, and Hitler is enraged.",
    "The Schirachs leave in disgrace, and they are never invited again.",
    "But there is another version of that evening.",
    "Hitler's secretary, Traudl Junge, remembered that the Jews in question were being deported from Vienna.",
    "And the man responsible for that was Henriette's own husband.",
    "At Nuremberg he is sentenced to twenty years.",
    "Henriette is arrested too, and according to her memoirs, she has to clean the prison toilets with Hitler Youth flags.",
    "In 1949, while he sits in Spandau, she files for divorce."],
  "shots": [
    film(1, "eva", 684.5, 4, label="THE BERGHOF"), film(1, "eva", 741, 3.5),
    face(2, HENR, "HENRIETTE VON SCHIRACH", "WIFE OF BALDUR VON SCHIRACH"), pic(2, HENR2, zoom=1.2, y=0.25),
    pic(3, SCH_OB, zoom=1.35, x=0.85, y=0.3, label="BALDUR VON SCHIRACH, RIGHT"),
    film(4, "eva", 696.5, 4), film(5, "eva", 812.5, 4), film(6, "nz_heyday", 47, 2.6),
    film(7, "nz_heyday", 64.2, 3), film(8, "eva", 584.5, 4), film(9, "eva", 512.5, 4), film(9, "eva", 728.5, 3.5),
    pic(10, SCH_OB, zoom=1.7, x=0.9, y=0.25),
    pic(11, SCH_CELL, zoom=1.1, y=0.25, note="20 YEARS"), pic(12, HENR, zoom=1.3, y=0.35), film(12, "open45", 11.3, 2.6),
    pic(13, SCH_CELL, zoom=1.45, x=0.55, y=0.25)],
  "beats": [quote(6, "That's all I need, you coming to me with this sentimental twaddle. What concern are these Jewish women to you?",
                  "ADOLF HITLER", "THE BERGHOF, 24 JUNE 1943", (3.2, "nz_heyday", 36.5), (3.2, "eva", 755), (3.0, "eva", 680.5))]},

 # ------------------------------------------------------------------ BRIGITTE FRANK, ANNA VON RIBBENTROP
 {"title": "The Queen of Poland", "mode": "people", "stamp": ["POLAND", "1942"], "sentences": [
    "But in occupied Poland, in 1942, one wife is about to lose her crown.",
    "Brigitte Frank is married to Hans Frank, the governor, and she calls herself a queen of Poland.",
    "Her husband's rule is a reign of terror.",
    "Four of the six extermination camps stand on his territory.",
    "Then he falls in love with another woman, and asks for a divorce.",
    "Brigitte answers that she would rather be widowed than divorced from a Reich minister.",
    "She turns to Himmler and to Magda Goebbels, and Hitler personally forbids the divorce.",
    "In October 1946, Hans Frank is hanged at Nuremberg, and Brigitte is a widow.",
    "So is Anna von Ribbentrop, the wife of the foreign minister.",
    "She was a wine producer's daughter, and she joined the Nazi Party on the same day as her husband.",
    "In December 1937, the two of them sat down and wrote documents for Hitler that denounced Britain.",
    "He was hanged on the same night as Hans Frank."],
  "shots": [
    pic(1, FRANK_P2, zoom=1.1, label="KRAKOW · 1939"), pic(2, BRIG, zoom=1.5, x=0.2, y=0.35, name="BRIGITTE FRANK", role="WIFE OF HANS FRANK"),
    pic(3, FRANK_P, zoom=1.1, y=0.25, name="HANS FRANK", role="GOVERNOR OF OCCUPIED POLAND"),
    pic(4, AUS_GATE, zoom=1.08), pic(5, FRANK_T, zoom=1.3, x=0.2, y=0.25), pic(6, BRIG, zoom=1.1, x=0.4),
    pic(7, CONCERT, zoom=1.35, x=0.8, y=0.3), film(7, "eva", 488.5, 3.5),
    pic(8, FRANK_C, zoom=1.12, x=0.4, y=0.3, label="NUREMBERG · 1945"), pic(8, FRANK_D, zoom=1.1, y=0.3),
    face(9, RIBB, "JOACHIM VON RIBBENTROP", "FOREIGN MINISTER"),
    film(10, "open45", 45.3, 3.4, label="RIBBENTROP, RIGHT"), pic(11, NEWYEAR, zoom=1.15, y=0.5), film(12, "open45", 50.2, 3)],
  "beats": [quote(6, "So you are my deadly enemy!", "HANS FRANK", "TO HIS WIFE, 1942", (2.8, FRANK_P, 0))]},

 # ------------------------------------------------------------------ HEDWIG HÖSS
 {"title": "The Villa at Auschwitz", "mode": "people", "stamp": ["AUSCHWITZ", "1943"], "sentences": [
    "But at Auschwitz, in November 1943, a child is born to the family of the commandant.",
    "The mother is Hedwig Höss, and this is her fifth.",
    "She lives in a villa at Auschwitz with her husband, Rudolf Höss.",
    "By his own account, everyone there had promised to keep the utmost secrecy about the killing.",
    "But at the end of 1942, he told his wife what the camp was for.",
    "She already knew, from Fritz Bracht, a Nazi official.",
    "So this wife knew.",
    "And a year later, the family was still there.",
    "Her husband is hanged in 1947, beside the crematorium.",
    "Hedwig Höss lives until 1989.",
    "In 2023, the film The Zone of Interest shows her garden, and the camp on the other side of the wall."],
  "shots": [
    pic(1, AUS_AIR, zoom=1.12, x=0.4, y=0.4, label="AUSCHWITZ · 1944"), film(1, "nw_aus", 91, 3.5),
    pic(2, HOESS_ALB, zoom=1.1),
    pic(3, HOESS_ALB, zoom=1.6, x=0.85, y=0.35, name="RUDOLF HÖSS", role="COMMANDANT OF AUSCHWITZ"),
    film(4, "nw_aus", 186.5, 3), film(4, "nw_aus", 196.5, 3.4), film(5, "nw_aus", 111, 4),
    pic(6, BRACHT, name="FRITZ BRACHT", role="NAZI OFFICIAL", y=0.3), pic(7, AUS_AIR, zoom=1.5, x=0.45, y=0.3),
    film(8, "nw_aus", 71, 3.4), pic(9, HOESS_T, zoom=1.1, y=0.3, label="WARSAW · 1947"), pic(10, HOESS_T, zoom=1.4, y=0.35),
    film(11, "nw_aus", 219.8, 2.8), pic(11, AUS_GATE, zoom=1.3, y=0.3)]},

 # ------------------------------------------------------------------ ILSE HESS AND ALL THE WIVES
 {"title": "All the Wives", "mode": "action", "stamp": ["AUGSBURG", "JUNE 1947"], "sentences": [
    "But in Augsburg, in June 1947, a camp fills with women who all have famous names.",
    "The wives of the men condemned at Nuremberg have been arrested, all of them.",
    "One of them is Ilse Hess.",
    "She was among the first women to study at the university in Munich.",
    "She joined the Nazi Party in 1921, and it was Ilse who introduced Rudolf Hess to Adolf Hitler.",
    "Her husband became Hitler's deputy, and the whole world saw him in the dock.",
    "He was sentenced to life in prison.",
    "Ilse is released in March 1948.",
    "She settles in the mountains of the Allgäu, and later opens a guest house.",
    "And she supports Stille Hilfe, an organization that helps SS men who are in prison or on the run."],
  "shots": [
    pic(1, DENAZ, zoom=1.2, x=0.7),
    film(2, "open45", 7.3, 3.2, label="NUREMBERG · PALACE OF JUSTICE"), film(2, "open45", 18.3, 3),
    face(3, HESS33, "RUDOLF HESS", "HUSBAND OF ILSE HESS"), pic(4, MUNICH2, zoom=1.1, label="MUNICH"),
    pic(5, HESS36, zoom=1.2, x=0.25, y=0.4, label="HESS WITH WAR VETERANS · 1936"), film(6, "open45", 25.6, 2.8),
    film(7, "kl_sent", 60, 3.6), film(8, "nw_bgh", 60, 3.6), pic(9, HINDEL, zoom=1.0, y=0.1, label="THE ALLGÄU"),
    pic(10, MUNICH, zoom=1.3, x=0.7), film(10, "nw_bgh", 44.6, 3)],
  "beats": [voice(6, "trial", 0, 9.5, "UNIVERSAL NEWSREEL · NOVEMBER 1945",
                  (2.8, "open45", 41.6), (3.4, "open45", 45.8), (3.3, "open45", 29))]},

 # ------------------------------------------------------------------ EMMY IN COURT
 {"title": "Letters from a Cell", "mode": "people", "stamp": ["SACKDILLING"], "sentences": [
    "But at Sackdilling, in Bavaria, the woman in the white hat is under arrest as well.",
    "The Americans suspect that Emmy Göring was an accomplice in her husband's art thefts.",
    "She is locked up at Straubing, and her daughter is held ten miles away, with no contact allowed.",
    "At Nuremberg, the American psychiatrist Douglas Kelley sees what this does to Göring, and he puts pressure on the authorities.",
    "Mother and daughter are reunited.",
    "In 1946, letters arrive from the cell at Nuremberg, and by the end of that year Emmy is a widow.",
    "She even takes the stand as a witness for the defense in a later trial.",
    "Then a German court convicts her of being a Nazi.",
    "The sentence is one year in jail, and thirty percent of her property is confiscated.",
    "The actress is also banned from the stage for five years, and her career never comes back.",
    "She spends the rest of her life in a very small flat in Munich, and writes a book about her years at Göring's side."],
  "shots": [
    film(1, "nw_sack", 350.5, 4, label="SACKDILLING · APRIL 1946"), film(1, "nw_emmy", 71.5, 3.5),
    film(2, "kl_loot", 118.8, 3), film(2, "nw_sack", 362.5, 3.6),
    film(3, "nw_sack", 358, 3), film(3, "nw_emmy", 38.5, 2.8),
    pic(4, CELL_G, zoom=1.1, x=0.5, label="GÖRING'S CELL · NUREMBERG"), film(4, "ng_vru", 207, 3.5),
    film(5, "nw_emmy", 65.5, 4), pic(6, LETTER, zoom=1.1, y=0.3, label="EMMY GÖRING · MAY 1946"), film(6, "nw_sack", 373, 4),
    pic(7, EMMY_W, zoom=1.15, x=0.6, y=0.3, label="EMMY GÖRING ON THE WITNESS STAND"), pic(8, EMMY_W, zoom=1.7, x=0.68, y=0.2),
    pic(9, CARIN_R, zoom=1.1, y=0.45, label="THE RUINS OF CARINHALL", note="30 PERCENT"), pic(10, STAGE, zoom=1.35, y=0.25),
    pic(11, MUNICH, zoom=1.08, label="MUNICH · 1950s"), film(11, "nw_emmy", 32.2, 2.6)],
  "beats": [fbeat(5, (2.8, "nw_emmy", 47, None), (2.8, "nw_emmy", 25, None))]},

 # ------------------------------------------------------------------ THE PENSION
 {"title": "The Pension", "mode": "people", "stamp": ["FEHMARN", "1956"], "sentences": [
    "But on the island of Fehmarn, in 1956, one widow is fighting the West German government for money.",
    "Lina Heydrich has been cleared in the denazification proceedings, and now she wants a general's pension.",
    "The government refuses, because of her husband's role in the Holocaust.",
    "She goes to court, and she wins.",
    "The law sees Heydrich as a police general killed in action.",
    "Henriette von Schirach also gets something back: works of art, some of them stolen from Jews.",
    "In 2019, her own grandson called it a second guilt.",
    "In 1976, Lina publishes a memoir with the title Life with a War Criminal.",
    "But she denies that the war criminal had anything to do with the Holocaust.",
    "She says that he told her about a big reservation for the Jews in Russia.",
    "She defends him until she dies, in 1985.",
    "Ilse Hess remains loyal to Hitler until her own death, in 1995.",
    "They had forty years to think about it, and they did not change their minds."],
  "shots": [
    pic(1, HEY_LINA, zoom=1.45, x=0.42, y=0.4, label="LINA HEYDRICH"), pic(1, HEY, zoom=1.1, y=0.25),
    pic(2, FORM, zoom=1.5, y=0.6), pic(3, HEY, zoom=1.35, y=0.25), film(4, "nw_h615", 185.9, 2.7, note="SHE WINS"),
    film(5, "nw_h615", 281.4, 3.2), film(6, "kl_loot", 80, 2), film(6, "kl_loot", 115.6, 2.6),
    pic(7, MUNICH2, zoom=1.3, x=0.3), film(8, "nw_h615", 164, 3.4), film(9, "nw_h615", 150.5, 3.6),
    pic(10, HEY2, zoom=1.4, y=0.3), film(11, "nw_h615", 46.2, 2.6),
    pic(12, HESS33, zoom=1.3, y=0.3), film(13, "nw_emmy", 13, 4)]},
]

WIKI = "https://en.wikipedia.org/wiki/"
STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Emmy Göring",
 "sources": [a.replace("_", " ") for a in ("Emmy_Göring", "Margarete_Himmler", "Lina_Heydrich", "Martin_Bormann",
             "Henriette_von_Schirach", "Hans_Frank", "Joachim_von_Ribbentrop", "Rudolf_Höss", "Ilse_Hess", "Rudolf_Hess",
             "Hermann_Göring", "Eva_Braun", "Hedwig_Potthast", "Stille_Hilfe", "Reinhard_Heydrich",
             "The_Zone_of_Interest_(film)", "Nuremberg_trials")],
 "title": "What Happened to the Wives of Nazi Leaders",
 "question": "Which of these women should have been put on trial, and for what?",
 "summary": "Emmy Göring, Margarete Himmler, Lina Heydrich, Gerda Bormann, Henriette von Schirach, Brigitte Frank, "
            "Anna von Ribbentrop, Hedwig Höss and Ilse Hess: what the wives of the Nazi leaders knew, what they did, and "
            "what happened to them after 1945. One asked Hitler about the Jews, one won a pension, and two defended their "
            "husbands' cause until they died.",
 "tags": ["nazi wives", "wives of nazi leaders", "emmy goring", "margarete himmler", "lina heydrich", "gerda bormann",
          "henriette von schirach", "brigitte frank", "hedwig hoss", "ilse hess", "zone of interest", "nuremberg trials",
          "world war 2", "ww2 history", "ww2 documentary"],
 "pronounce": {"Göring": "Gering", "Emmy": "Emmy", "Sonnemann": "Zonneman", "Goebbels": "Gerbels", "Margarete": "Margareta",
               "Potthast": "Pot-hast", "Heydrich": "Hydrick", "Lina": "Leena", "Bormann": "Borman", "Gerda": "Gairda",
               "Obersalzberg": "Oh-ber-zalts-berg", "Berghof": "Bairg-hoff", "Schirach": "Sheerakh", "Schirachs": "Sheerakhs",
               "Traudl Junge": "Trowdl Yoonga", "Brigitte": "Brigitta", "Höss": "Hurss",
               "Bracht": "Brakht", "Bolzano": "Boltsahno", "Merano": "Merahno", "Behrens": "Bairens", "Manja": "Manya",
               "Sackdilling": "Zak-dilling", "Straubing": "Shtrow-bing", "Allgäu": "Al-goy", "Stille Hilfe": "Shtilla Hilfa",
               "Fehmarn": "Fay-marn", "Ilse": "Il-za", "Weimar": "Vy-mar", "Bloch-Bauer": "Block Bower"},
 "films": {
  "nw_emmy": {"url": IA + "111-adc-9771/111-adc-9771.mp4", "mono": True, "crop": "1440:1080:240:0",
              "credit": "Mrs. Hermann Goering and daughter, 12 May 1945: US Army Signal Corps / NARA 111-ADC-9771 (public domain, via Internet Archive)"},
  "nw_sack": {"url": IA + "111-adc-5872/111-adc-5872.mp4", "mono": True,
              "credit": "Frau Goering's new home, Sackdilling, April 1946: US Army Signal Corps / NARA 111-ADC-5872 (public domain, via Internet Archive)"},
  "nw_bolz": {"url": IA + "111-adc-4337/111-adc-4337.mp4", "mono": True,
              "credit": "Bolzano, Italy, 13 May 1945: US Army Signal Corps / NARA 111-ADC-4337 (public domain, via Internet Archive)"},
  "nw_bgh": {"url": IA + "111-adc-4490/111-adc-4490.mp4", "mono": True,
             "credit": "101st Airborne at Berchtesgaden, May 1945: US Army Signal Corps / NARA 111-ADC-4490 (public domain, via Internet Archive)"},
  "nw_h615": {"url": IA + "n-anhang-trauerfeierlichkeiten-fur-heydrich-615-video/N_Anhang%20-%20Trauerfeierlichkeiten%20f%C3%BCr%20Heydrich%20615%20-%20VIDEO.mp4", "mono": True,
              "credit": "Die Deutsche Wochenschau Nr. 615, June 1942 (public domain, via Internet Archive)"},
  "eva": {"url": "https://upload.wikimedia.org/wikipedia/commons/b/b1/Eva_Braun-Reel_2_of_8-5HZEr9qCBVc.webm", "crop": "1440:810:240:135",
          "credit": "Eva Braun's home movies, reel 2, US National Archives 242-EB (public domain, via Wikimedia Commons)"},
  "nz_heyday": {"url": IA + "1947-02-20_Hitlers_Heyday/1947-02-20_Hitlers_Heyday.mpeg", "mono": True, "crop": "656:369:24:55",
                "credit": "Universal Newsreel, 20 February 1947, 'Hitler's Heyday' (Eva Braun's confiscated films; public domain, via Internet Archive)"},
  "kl_loot": {"url": IA + "1945-06-04_Allies_Sieze_German_Loot_and_Criminals/1945-06-04_Allies_Sieze_German_Loot_and_Criminals.mp4",
              "mono": True, "crop": "616:346:12:62",
              "credit": "Universal Newsreel, 4 June 1945, 'Allies Seize German Loot and Criminals' (public domain, via Internet Archive)"},
  "open45": {"url": IA + "1945-11-29_Nuremberg_War_Crimes_Trials_Open/1945-11-29_Nuremberg_War_Crimes_Trials_Open.mp4",
             "mono": True, "crop": "608:342:26:70",
             "credit": "Universal Newsreel, 29 November 1945, 'Nuremberg War Crimes Trials Open' (public domain, via Internet Archive)"},
  "ng_vru": {"url": IA + "gov.archives.arc.39171/gov.archives.arc.39171.mpeg", "mono": True,
             "credit": "United News, 'Victory Round-Up', May 1945: Office of War Information / NARA 208-UN-1053 (public domain, via Internet Archive)"},
  "kl_ruins": {"url": IA + "ADC-9996/ADC-9996.mp4", "mono": True,
               "credit": "Reich Ruins, September 1945: US Army / NARA 111-ADC-9996 (public domain, via Internet Archive)"},
  "nw_aus": {"url": IA + "ADC-8556/ADC-8556.mp4", "mono": True,
             "credit": "Soviet Army film of the liberation of Auschwitz, 1945, Nuremberg prosecution exhibit: US National Archives, ADC-8556 (public domain, via Internet Archive)"},
  "kl_sent": {"url": IA + "ADC-10005/ADC-10005.mp4", "mono": True,
              "credit": "Sentencing of Nazi Leaders at Nuremberg, 1946: US Army Signal Corps / NARA ADC-10005 (public domain, via Internet Archive)"},
 },
 "period_audio": {
  "loot": {"file": "Universal Newsreel German Loot and Criminals June 1945.mp3",
           "url": "https://archive.org/details/1945-06-04_Allies_Sieze_German_Loot_and_Criminals",
           "speaker": "Universal Newsreel narrator", "date": "JUNE 1945",
           "credit": "Universal Newsreel, 4 June 1945, 'Allies Seize German Loot and Criminals' (public domain, via Internet Archive)",
           "text": "Prize thief among the high Nazis was Hermann Göring, who looted museums and private collections in all parts of Europe.",
           "excerpt": "7 s of the newsreel's sound"},
  "trial": {"file": "Universal Newsreel Nuremberg Trial Opens November 1945.mp3",
            "url": "https://archive.org/details/1945-11-29_Nuremberg_War_Crimes_Trials_Open",
            "speaker": "Ed Herlihy, Universal Newsreel", "date": "NOVEMBER 1945",
            "credit": "Universal Newsreel, 29 November 1945, 'Nuremberg War Crimes Trials Open', narrated by Ed Herlihy (public domain, via Internet Archive)",
            "text": "The leaders of Hitler's Reich, including the still defiant Hermann Göring, the former number two Nazi Rudolf Hess, and ex-Foreign Minister von Ribbentrop, face their accusers.",
            "excerpt": "9.5 s of the newsreel's sound"}},
 "pre": [{"dur": 2.8, "film": "nw_emmy", "from": 13, "to": 15.8, "stamp": ["MAY 12", "1945"], "sfx": "low_rumble"}],
 "tone": [HENR, HENR2, MARGA18, HESS33, HEY, HEY2, RIBB, POTTHAST, GERDA, EMMY45],
 "whole": [GERDA, HINDEL],
 "trims": {WED_OUT: [0, 0, 0, 0.05], WED_CROWD: [0, 0, 0, 0.05], WED_TABLE: [0, 0, 0, 0.07],
           STAGE: [0, 0, 0, 0.06], CONCERT: [0, 0, 0, 0.06], GALA: [0, 0, 0, 0.06], CARIN_R: [0, 0, 0, 0.06],
           MARGA18: [0, 0, 0, 0.06], MARGA43: [0, 0, 0, 0.06], MARGA_W: [0, 0, 0, 0.06], MARGA_F: [0, 0, 0, 0.06],
           MARGA36: [0, 0, 0, 0.06], RALLY: [0, 0, 0, 0.07], POTTHAST: [0, 0, 0, 0.06], HEY_LINA: [0, 0, 0, 0.06],
           HEY: [0, 0, 0, 0.06], SCH_OB: [0, 0, 0, 0.05], FRANK_P: [0, 0, 0, 0.06], FRANK_P2: [0, 0, 0, 0.06],
           FRANK_C: [0, 0, 0, 0.1], FRANK_D: [0, 0, 0, 0.05],
           RIBB: [0, 0, 0, 0.06], MAGDA: [0, 0, 0, 0.06], HESS33: [0, 0, 0, 0.06], HESS36: [0, 0, 0, 0.07],
           DENAZ: [0, 0, 0, 0.07], DOCC: [0, 0, 0, 0.07], AUS_GATE: [0, 0, 0, 0.05], HOESS_T: [0, 0, 0, 0.13],
           HINDEL: [0, 0, 0, 0.5], AUS_AIR: [0, 0, 0, 0.18], SCH_CELL: [0.02, 0.02, 0.03, 0.03],
           CELL_G: [0.02, 0.03, 0.02, 0.03], BORM2: [0.06, 0.03, 0.03, 0.04]},
 "thumb": {"file": WED_TABLE},
 "cover": {"layout": "split", "file": COV_G, "file2": COV_H, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.5,
           "x2": 0.5, "y2": 0.5, "plates": "GÖRING|HIMMLER", "words": "JAIL OR PENSION?", "words_pos": "bottom",
           "text": ["NAZI WIVES", "JAIL OR PENSION?"], "key": ["NAZI", "WIVES"],
           "note": "Emmy Göring got a year in jail, Lina Heydrich won a general's pension",
           "variants": [
            {"file2": HENR2, "x2": 0.4, "y2": 0.3, "plates": "GÖRING|SCHIRACH"},
            {"file": EMMY45, "x": 0.5, "y": 0.4, "words": "NAZI WIVES: WHAT THEY KNEW"}]},
 "promos": [
  {"id": "naziwives_question", "chapter": 5,
   "sentences": ["One woman dares to ask Hitler about the Jews.",
                 "Henriette von Schirach has known him since she was nine.",
                 "In front of his guests, Hitler gives his answer: he is enraged."],
   "shots": [pic(1, HENR, zoom=1.25, x=0.5, y=0.35), pic(2, HENR2, zoom=1.15, y=0.25), film(3, "nz_heyday", 47, 2.6)],
   "top": "SHE ASKED|HITLER", "key": ["HITLER"], "cta": {"kind": "question"}, "end": "WHAT DID HITLER ANSWER?",
   "name": "The Woman Who Asked Hitler About the Jews"},
  {"id": "naziwives_pension", "chapter": 10,
   "sentences": ["Heydrich's widow wants a pension from the government.",
                 "It refuses, because of her husband's role in the Holocaust.",
                 "So Lina Heydrich goes to court, and the judges decide: she wins."],
   "shots": [pic(1, HEY_LINA, zoom=1.45, x=0.42, y=0.4), pic(2, HEY, zoom=1.2, y=0.25), film(3, "nw_h615", 281.4, 3.2)],
   "top": "HEYDRICH'S|WIDOW", "key": ["HEYDRICH'S"],
   "cta": {"kind": "redacted", "line": "THE COURT GAVE HER", "hidden": "THE PENSION"}, "end": "DID SHE GET THE MONEY?",
   "name": "Heydrich's Widow Went to Court for His Pension"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "naziwives.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
