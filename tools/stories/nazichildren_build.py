"""What Happened to the Children of Nazi Leaders, Dec 24 (F4, slot Mon 28.12 02:00 London): a hand story in the NEW FORMAT
(CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 = Ed Herlihy, Universal Newsreel, 8 October 1946 ('These, then,
are the men whose crimes against humanity brought about a trial without parallel in legal annals.'); second voices: Herlihy on
Eichmann's sentence (December 1961) and Niklas Frank on his father (quote of the article).
Real people, some of them living: only public choices and statements as the articles give them, no guilt by descent, no
addresses, no health, no other relatives. The Goebbels children are not in it. Martin Adolf Bormann's accusation of 2011 is
said once, neutrally, with its outcome. Films of children: never named (Eva Braun's guests, 111-ADC-7203); the only filmed
child with a name is Edda Goering (nw_emmy, 12-77 s).
Films: nc_7203 = 111-ADC-7203 (Heidelberg, street and gate only: 270-365 s), nc_5441 = 111-ADC-5441 (roads in Germany, 1945),
nc_fin = 111-ADC-6163 (the defendants' final statements, 31 August 1946: Speer 360-430 s).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt).
Run: python tools/stories/nazichildren_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
FP = "https://commons.wikimedia.org/wiki/Special:FilePath/"
BA = "Bundesarchiv Bild "

HIM_F = BA + "146-1969-056-55, Heinrich Himmler mit Frau und Tochter Gudrun.jpg"
HIM_M = BA + "101III-Alber-090-14A, Marga Himmler mit Tochter.jpg"
HIM_D = BA + "152-08-35, Dachau, Konzentrationslager, Besuch Himmlers.jpg"
GUD45 = "Gudrun Burwitz.jpg"
GUD_M = "Margaret and Gudrun Himmler.jpg"
CARIN = "Goering Carinhall 1938.jpg"
CARIN_R = BA + "183-M0903-328, \"Carinhall\" zerstört.jpg"
MADONNA = "Maria mit dem Kinde - Lucas Cranach der Ältere - Wallraf-Richartz-Museum-2315 (cropped).jpg"
CELL_G = "Nazi official Hermann Göring in jail cell Nuremberg Trials 1945.jpeg"
LETTER = "Mevrouw Goering ontvangt brieven van haar man, Bestanddeelnr 901-7671.jpg"
BORM = "Adolf Hitler and Martin Bormann (cropped).jpg"
BORM2 = "242-EB-8-30A - DPLA - b17d0102cdf6d1544c9b1c94a09c98f7.jpg"
GERDA = "Gerda Bormann - portrait.jpg"
CONGO1 = "Armée National Congolaise (ANC) in Léopoldville, 1960.jpg"
CONGO2 = "ANC roadblock.jpg"
CONGO3 = "A C-130 of JTF Lao lands at Bukavu.jpg"
SP_KIDS = "Hilde Speer, Sepp Dietrich & Margret Speer, c. 1940.png"
SP_CELL = "Albert Speer in jail cell Nuremberg Germany 1945.jpeg"
SP_HEAD = "Albert Speer headshot.jpg"
SP_WALK = BA + "183-1987-0519-501, Speer, Buhle, Hitler, Keitel bei Spaziergang.jpg"
SP_45 = BA + "146III-372, Xaver Dorsch, Albert Speer, Karl Dönitz.jpg"
LIBERTY = "Statue of Liberty in 1955.jpg"
HEID = "Schlossheidelberg.png"
HEID2 = "Ottheinrichsbau 1953.jpg"
HESS33 = BA + "146II-849, Rudolf Heß.jpg"
HESS2 = BA + "183-1987-0313-507, Rudolf Hess.jpg"
SPAN51 = "6th Inf Regt Spandau Prison 1951.jpg"
SPAN83 = "Berlin Brigade, Spandau Prison (1983).jpg"
SPAN82 = "Караул в тюрьме Шпандау от Великобритании. Берлин 1982 год..jpg"
SPAN_IN = "Kriegsverbrechergefängnis Spandau - Haupteingang.jpg"
SPAN_GD = "Kriegsverbrechergefängnis Spandau - ehemaliger Garten.JPG"
SPAN_AB = "Kriegsverbrechergefängnis Spandau - während des Abrisses.jpg"
SPAN_TW = "Kriegsverbrechergefängnis Spandau - Wachturm Wilhelmstraße.jpg"
SPAN_CH = "Kriegsverbrechergefängnis Spandau - Wachablösung.JPG"
FR_MED = "Governor Hans Frank.jpg"
FR_GEN = "Niemieccy generałowie z wizytą u gubernatra Hansa Franka na Wawelu (3).jpg"
FR_WAW = "Wehrmacht soldiers with Teutonic banners, Wawel Castle 1940.jpg"
FR_P = BA + "121-0270, Polen, Krakau, Polizeiparade, Hans Frank.jpg"
FR_CELL = "Hans Frank 1945.jpg"
FR_DOCK = "Hans Frank at Nuremberg trials.jpg"
FR_BRIG = "Viering van de eerste verjaardag van het uitbreken van de Tweede Wereldoorlog.jpg"
KRAK41 = "Krakau 1941.jpg"
DENAZ = BA + "183-M0903-325, Berlin-Zehlendorf, Entnazifizierung.jpg"
COV2 = "Hermann Göring - Röhr (3x4 cropped).jpg"
GHETTO = "Ghetto Krakau.jpg"
GHETTO2 = "Jews register for apartments in the Kraków Ghetto.jpg"
ORDER = "Announcement by Hans Frank - Force Labor (1940).jpg"
HO_ALB = "Richard Baer, Josef Mengele, Rudolf Hoess, Auschwitz. Album Höcker.jpg"
HO_T = "Rudolf Höß.jpg"
HO_ARR = "Rudolf Höß immediately after his arrest in March 1946.jpg"
HO_EXT = "Extradition Höß to Poland.jpg"
HO_IG = "Heinrich Himmler, IG Farben Auschwitz plant, July 1942.jpeg"
AUS_AIR = "AerialAuschwitz1944.jpg"
AUS_GATE = BA + "175-04413, KZ Auschwitz, Einfahrt.jpg"
EI60 = "Adolf Eichmann 1960.jpg"
EI_ID = "Eichmann documento identità.jpg"
EI_COURT = "Adolf Eichmann extension of arrest1961.jpg"
EI_CELL = "Adolf Eichman in Ramle Prison1961.jpg"
BAUER = "Generalstaatsanwalt Fritz Bauer.jpg"
BA_CORR = "Avenida Corrientes y Esmeralda 1950.jpg"
BA_ALEM = "Av leandro alem bs as 1950s.jpg"
BA_NIGHT = "Avenida Corrientes 1957.jpg"
BA_TRAM = "Archivo General de la Nación Argentina 1950 aprox Buenos Aires, volviendo a casa en tranvía.jpg"
ME56 = "WP Josef Mengele 1956.jpg"
ME44 = "Josef Mengele, Auschwitz. Album Höcker (cropped).jpg"
ME_PASS = "Mengele2.jpg"
ME_GRP = "Kramer, Mengele, Baer, Höcker, Schmidetzki.jpg"
LUZERN = "Luzern Kapellbrücke 1956.jpg"
PLASZ = "PLASZOW-German concentration camp near Krakow PL.jpg"
KRAK9 = "WWII Krakow - 09.jpg"
EDDA_F = "pics/edda_goering_1945.jpg"          # a frame of nw_emmy, for the cover
HIM_P = BA + "183-S72707, Heinrich Himmler.jpg"
GOETH = "Amon goeth 1946.jpg"
GOETH2 = "Amon Göth-prisoner 1945.jpg"
GOETH_T = "Proces ludobójcy Amona Leopolda Goetha - foto - 18- s 361.tif"
SCHINDLER = "Schindler, Oskar.jpg"
GEHLEN = "Reinhard Gehlen 1945.jpg"
GEHLEN2 = BA + "183-27237-0001, Reinhard Gehlen.jpg"
BARBIE = "Klaus Barbie.jpg"
BARBIE2 = "Altmann Lima.jpg"
MUNICH = "Marienplatz Munich Germany 1950s.jpg"
MUNICH2 = "Lenbachplatz Munich Germany 1950s.jpg"

M_CONGO = {"places": [{"label": "SALZBURG", "lat": 47.8, "lon": 13.05, "side": "blue"},
                      {"label": "CONGO", "lat": -4.32, "lon": 15.31, "side": "blue"}],
           "routes": [[0, 1, "blue", 0.18]], "pad": 6}
M_SKI = {"places": [{"label": "BUENOS AIRES", "lat": -34.6, "lon": -58.4, "side": "red"},
                    {"label": "SWITZERLAND", "lat": 46.8, "lon": 8.2, "side": "red"}],
         "routes": [[0, 1, "red", 0.2]], "pad": 5}

FILMS = {
 "kl_ruins": {
  "url": "https://archive.org/download/ADC-9996/ADC-9996.mp4",
  "mono": True,
  "credit": "Reich Ruins, September 1945: US Army / NARA 111-ADC-9996 (public domain, via Internet Archive)"
 },
 "nz_guilty": {
  "url": "https://archive.org/download/1946-10-08_21_Nazi_Chiefs_Guilty/1946-10-08_21_Nazi_Chiefs_Guilty.mp4",
  "mono": True,
  "crop": "590:332:26:74",
  "credit": "Universal Newsreel, 8 October 1946, 'Twenty-one Nazi Chiefs Guilty' (public domain, via Internet Archive)"
 },
 "ng_vru": {
  "url": "https://archive.org/download/gov.archives.arc.39171/gov.archives.arc.39171.mpeg",
  "mono": True,
  "credit": "United News, 'Victory Round-Up', May 1945: Office of War Information / NARA 208-UN-1053 (public domain, via Internet Archive)"
 },
 "eva": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/b/b1/Eva_Braun-Reel_2_of_8-5HZEr9qCBVc.webm",
  "crop": "1440:810:240:135",
  "credit": "Eva Braun's home movies, reel 2, US National Archives 242-EB (public domain, via Wikimedia Commons)"
 },
 "kl_plea": {
  "url": "https://archive.org/download/ADC-9930/ADC-9930.mp4",
  "mono": True,
  "credit": "Nuremberg Trials, 21 November 1945: US Army / NARA 111-ADC-9930 (public domain, via Internet Archive)"
 },
 "kl_loot": {
  "url": "https://archive.org/download/1945-06-04_Allies_Sieze_German_Loot_and_Criminals/1945-06-04_Allies_Sieze_German_Loot_and_Criminals.mp4",
  "mono": True,
  "crop": "616:346:12:62",
  "credit": "Universal newsreel, 4 June 1945 (public domain, via Internet Archive)"
 },
 "kl_sent": {
  "url": "https://archive.org/download/ADC-10005/ADC-10005.mp4",
  "mono": True,
  "credit": "Sentencing of Nazi Leaders at Nuremberg, 1946: US Army / NARA 111-ADC-10005 (public domain, via Internet Archive)"
 },
 "kl_sent2": {
  "url": "https://archive.org/download/ADC-10018/ADC-10018.mp4",
  "mono": True,
  "credit": "Sentencing of Nazi War Leaders at Nuremberg, 1946: US Army / NARA 111-ADC-10018 (public domain, via Internet Archive)"
 },
 "rl_trial": {
  "url": "https://archive.org/download/1961-04-13_Eichmann_trial/1961-04-13_Eichmann_trial.mpeg",
  "mono": True,
  "crop": "720:405:0:37",
  "credit": "Universal Newsreel, 13 April 1961, the Eichmann trial (public domain, via Internet Archive)"
 },
 "rl_verdict": {
  "url": "https://commons.wikimedia.org/wiki/Special:FilePath/1961-04-13_Tale_Of_Century_-_Eichmann_Tried_For_War_Crimes.ogv",
  "mono": True,
  "crop": "392:220:0:28",
  "credit": "Universal Newsreel, 1961, 'Tale of Century: Eichmann Tried for War Crimes' (public domain, via Wikimedia Commons)"
 },
 "nw_emmy": {
  "url": "https://archive.org/download/111-adc-9771/111-adc-9771.mp4",
  "mono": True,
  "crop": "1440:1080:240:0",
  "credit": "Mrs. Hermann Goering and daughter, 12 May 1945: US Army Signal Corps / NARA 111-ADC-9771 (public domain, via Internet Archive)"
 },
 "nw_sack": {
  "url": "https://archive.org/download/111-adc-5872/111-adc-5872.mp4",
  "mono": True,
  "credit": "Frau Goering's new home, Sackdilling, April 1946: US Army Signal Corps / NARA 111-ADC-5872 (public domain, via Internet Archive)"
 },
 "nw_bolz": {
  "url": "https://archive.org/download/111-adc-4337/111-adc-4337.mp4",
  "mono": True,
  "credit": "Bolzano, Italy, 13 May 1945: US Army Signal Corps / NARA 111-ADC-4337 (public domain, via Internet Archive)"
 },
 "nw_bgh": {
  "url": "https://archive.org/download/111-adc-4490/111-adc-4490.mp4",
  "mono": True,
  "credit": "101st Airborne at Berchtesgaden, May 1945: US Army Signal Corps / NARA 111-ADC-4490 (public domain, via Internet Archive)"
 },
 "open45": {
  "url": "https://archive.org/download/1945-11-29_Nuremberg_War_Crimes_Trials_Open/1945-11-29_Nuremberg_War_Crimes_Trials_Open.mp4",
  "mono": True,
  "crop": "608:342:26:70",
  "credit": "Universal Newsreel, 29 November 1945, 'Nuremberg War Crimes Trials Open' (public domain, via Internet Archive)"
 },
 "nw_aus": {
  "url": "https://archive.org/download/ADC-8556/ADC-8556.mp4",
  "mono": True,
  "credit": "Soviet Army film of the liberation of Auschwitz, 1945, Nuremberg prosecution exhibit: US National Archives, ADC-8556 (public domain, via Internet Archive)"
 },
 "end46": {
  "url": "https://archive.org/download/September301946Newsreel-EndOfTheNuremburgTrial/September301946Newsreel-EndOfTheNuremburgTrial.mp4",
  "credit": "Newsreel: End of the Nuremberg Trial, 30 September 1946 (public domain, via Internet Archive)"
 },
 "rl_peron": {
  "url": "https://commons.wikimedia.org/wiki/Special:FilePath/El_Presidente_de_la_Naci%C3%B3n_Juan_D._Per%C3%B3n_manejando_un_autom%C3%B3vil_INSTITEC_Justicialista_Sport._A%C3%B1o_1953.webm",
  "crop": "477:268:81:96",
  "credit": "President Juan D. Perón driving the Justicialista Sport, 1953 (Wikimedia Commons, public domain in Argentina)"
 },
 "ss_himn": {
  "url": "https://archive.org/download/ARC-39066/ARC-39066.mov",
  "mono": True,
  "credit": "United News, May 1945: Office of War Information / NARA 39066 (public domain, via Internet Archive)"
 },
 "nc_7203": {
  "url": IA + "111-adc-7203/111-adc-7203.mp4",
  "mono": True,
  "credit": "DP children in American homes, Heidelberg, Germany: US Army Signal Corps / NARA 111-ADC-7203 (public domain, via Internet Archive)"
 },
 "nc_5441": {
  "url": IA + "111-adc-5441/111-adc-5441.mp4",
  "mono": True,
  "credit": "Mass movement of Germans, 1945: US Army Signal Corps / NARA 111-ADC-5441 (public domain, via Internet Archive)"
 },
 "nc_fin": {
  "url": FP + "WAR_CRIMES_TRIALS_-_NUREMBERG_Short_excerpts_from_the_final_speeches_made_by_defendants.webm",
  "mono": True,
  "crop": "660:371:24:50",
  "credit": "Nuremberg, the defendants' final speeches, 31 August 1946: US Army Signal Corps / NARA 111-ADC-6163 (public domain, via Wikimedia Commons)"
 }
}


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
    "On the first of October, 1946, at Nuremberg, the leaders of Nazi Germany hear their sentences.",
    "Behind these men there are children, and some of them called Hitler their uncle.",
    "This is Gudrun Himmler, and she is seventeen when the Allies let her go.",
    "Who will defend a father like that, and who will stand up and accuse him?",
    "It begins with a father who writes to his daughter every week."],
  "shots": [
    film(1, "nz_guilty", 26, 2.6, stamp=["NUREMBERG"]), film(1, "kl_sent2", 153.6, 3.6),
    film(2, "eva", 857.4, 3.4), film(2, "eva", 828, 3),
    pic(3, GUD_M, name="GUDRUN HIMMLER", role="DAUGHTER OF HEINRICH HIMMLER", x=0.85, y=0.35),
    film(4, "kl_sent2", 176, 3.4), film(4, "kl_plea", 290, 3),
    pic(5, HIM_M, zoom=1.5, x=0.7, y=0.35)],
  "beats": [voice(1, "these", 0, 7.0, "ED HERLIHY · UNIVERSAL NEWSREEL, OCTOBER 1946",
                  (2.4, "nz_guilty", 70), (2.3, "nz_guilty", 104), (2.4, "nz_guilty", 124))]},

 # ------------------------------------------------------------------ GUDRUN HIMMLER
 {"title": "Himmler's Daughter", "mode": "people", "stamp": ["MUNICH"], "sentences": [
    "But to one girl in Munich, the head of the SS is a father who telephones almost every day.",
    "Heinrich Himmler adores Gudrun, and he has her flown to his offices in Berlin.",
    "She calls Hitler Uncle Hitler, and every New Year he gives her a doll and chocolates.",
    "She even goes along on official duties, and one of them is a visit to Dachau.",
    "More than 30,000 prisoners died in that concentration camp.",
    "In 1945, American soldiers arrest Gudrun and her mother in northern Italy.",
    "They are held in camps in Italy, France and Germany, and in Rome the girl goes on a hunger strike.",
    "At Nuremberg, both of them have to testify.",
    "In November 1946 they are released, and Gudrun will call this the most difficult time of her life.",
    "She says that they were treated as though they had to atone for the sins of her father.",
    "Himmler killed himself in British captivity, but his daughter maintains that he was murdered.",
    "She never renounces the Nazi ideology, and we will meet her again at the end."],
  "shots": [
    pic(1, HIM_M, zoom=1.1, y=0.35), film(1, "ng_vru", 144.2, 3.2),
    pic(2, HIM_F, zoom=1.35, x=0.6, y=0.2, label="HIMMLER, HIS WIFE AND GUDRUN"),
    film(3, "eva", 178, 2.8), film(3, "eva", 835.4, 2.4),
    pic(4, HIM_D, name="HEINRICH HIMMLER", role="HEAD OF THE SS · AT DACHAU", zoom=1.05, y=0.3),
    pic(5, HIM_D, zoom=1.4, x=0.6, y=0.5, note="30,000 DEAD"),
    film(6, "nw_bolz", 91, 3.4, label="NORTHERN ITALY · MAY 1945"), film(6, "nw_bolz", 28, 3),
    film(7, "nw_bolz", 336, 4), film(7, "nc_5441", 600, 3.4),
    film(8, "open45", 7.3, 3.2), film(9, "open45", 18.3, 3),
    pic(9, GUD_M, zoom=1.05, y=0.35, label="NUREMBERG · NOVEMBER 1945"),
    film(10, "nz_guilty", 56, 2), film(10, "nc_5441", 592, 3.4),
    film(11, "ss_himn", 256, 3), film(11, "ss_himn", 350.2, 1.9),
    film(12, "kl_sent", 300, 3.4)],
  "beats": [fbeat(8, (2.8, "end46", 21, None), (2.8, "end46", 57, None))]},

 # ------------------------------------------------------------------ EDDA GOERING
 {"title": "The Little Princess", "mode": "people", "stamp": ["CARINHALL", "1938"], "sentences": [
    "But at Carinhall, in November 1938, another girl gets Hitler himself as her godfather.",
    "She is Edda Göring, and people call her the Little Princess.",
    "Her baptism presents include a Madonna by Lucas Cranach, from the City of Cologne.",
    "And in 1940, the Luftwaffe pays for her playhouse: a small palace, 50 metres long, with its own theatre.",
    "Then the war is lost, and she is allowed to visit her father in his prison at Nuremberg.",
    "Göring hears that his daughter hopes to meet her Daddy in heaven, and he weeps.",
    "Now Cologne wants its painting back.",
    "The first court agrees with the city, but Edda is studying law, and she appeals.",
    "In 1954, she wins.",
    "The case goes on until January 1968, when the Federal Court gives the Madonna back to Cologne.",
    "Edda Göring never comments in public on her father's role in the Third Reich.",
    "In an interview in the 1990s, she says: He was a good father to me."],
  "shots": [
    pic(1, CARIN, zoom=1.1, label="CARINHALL · GÖRING'S ESTATE"), film(1, "eva", 682.4, 2.8),
    film(2, "nw_emmy", 36, 4.6, name="EDDA GÖRING", role="DAUGHTER OF HERMANN GÖRING"),
    pic(3, MADONNA, zoom=1.0, y=0.3, label="LUCAS CRANACH THE ELDER"),
    pic(4, CARIN, zoom=1.35, x=0.4, y=0.5, note="50 METRES"), film(4, "nw_emmy", 45, 3.4),
    film(5, "open45", 11.3, 2.6), pic(5, CELL_G, zoom=1.05, label="NUREMBERG · 1945"),
    pic(6, CELL_G, zoom=1.45, x=0.42, y=0.3), film(6, "nw_emmy", 61.5, 3.4),
    film(7, "kl_loot", 105.2, 3.2), film(7, "kl_loot", 82, 3),
    pic(8, MUNICH, zoom=1.1, label="MUNICH · 1950s"), pic(8, MUNICH2, zoom=1.1),
    pic(9, MADONNA, zoom=1.7, x=0.5, y=0.22, note="1954"),
    pic(10, CARIN_R, zoom=1.1, y=0.4, label="CARINHALL · AFTER THE WAR"), film(10, "kl_loot", 112.6, 3),
    film(11, "nw_emmy", 20, 4), pic(11, LETTER, zoom=1.1, y=0.4, label="SACKDILLING · 1946"),
    film(12, "nw_emmy", 71, 4.4)],
  "beats": [fbeat(6, (2.8, "nw_sack", 350.5, None), (2.8, "nw_sack", 362.5, None))]},

 # ------------------------------------------------------------------ MARTIN ADOLF BORMANN
 {"title": "Hitler's Godson", "mode": "people", "stamp": ["SALZBURG", "1945"], "sentences": [
    "But in the mountains near Salzburg, in 1945, Hitler's godson is hiding with false papers.",
    "Martin Adolf Bormann is fifteen, the eldest of the ten children of Hitler's secretary.",
    "His nickname is Crown Prince, and for years he has been a pupil of the Nazi Party academy.",
    "A Catholic farmer, Nikolaus Hohenwarter, takes him in, and does not know who the boy is.",
    "Then he reads in a newspaper that his mother is dead, and he tells the farmer the truth.",
    "He becomes a Catholic, and in 1958 he is ordained a priest.",
    "In 1961, he is sent to the Congo as a missionary, and three years later a rebellion forces him to flee.",
    "In the early 1970s he leaves the priesthood, marries, and teaches theology.",
    "In 2001, he goes from school to school, and speaks about the horrors of the Third Reich.",
    "He even travels to Israel, and he meets survivors of the Holocaust."],
  "shots": [
    film(1, "eva", 100, 3.6), film(1, "eva", 380, 3.4),
    pic(2, BORM, name="MARTIN BORMANN", role="HITLER'S SECRETARY · RIGHT", x=0.65, y=0.35),
    pic(3, BORM2, zoom=1.1, x=0.4, y=0.3, label="THE BERGHOF"), film(3, "nw_bgh", 82, 3.6),
    film(4, "eva", 388, 2.6), film(4, "nw_sack", 389, 3.4),
    pic(5, GERDA, zoom=1.0, label="GERDA BORMANN"), film(5, "nc_5441", 560, 3.4),
    film(6, "eva", 116, 3.4), film(6, "eva", 284, 3.4),
    {"s": 7, "map": M_CONGO}, pic(7, CONGO1, zoom=1.1, label="LÉOPOLDVILLE · 1960"), pic(7, CONGO3, zoom=1.05, label="BUKAVU · 1964"),
    film(8, "eva", 372, 3.4), film(8, "eva", 156, 3.4),
    pic(9, BORM, zoom=1.5, x=0.72, y=0.25), film(9, "kl_plea", 182, 3.4),
    film(10, "rl_trial", 7.2, 2.4, label="JERUSALEM · 1961"), film(10, "rl_verdict", 6, 2.8)],
  "beats": [fbeat(5, (2.8, "eva", 420, None), (2.8, "eva", 868, None))]},

 # ------------------------------------------------------------------ THE SPEER CHILDREN
 {"title": "Nice Uncle", "mode": "people", "stamp": ["HEIDELBERG"], "sentences": [
    "But in Heidelberg, after the war, six children have a father who is locked up for twenty years.",
    "He is Albert Speer, Hitler's architect, and his minister of armaments.",
    "As a boy, his eldest son Albert visited the Berghof, and got sweets from a nice uncle: Hitler.",
    "After the war he becomes an architect too, and in the end he designs the central axis for the Olympics in Beijing.",
    "His sister Hilde wins a scholarship to the United States, but the American government refuses her a visa.",
    "The story becomes public, and several families offer her a home.",
    "Some of these families are Jewish.",
    "The government reverses its decision, and Hilde gets her visa.",
    "As Hilde Schramm, she becomes a Green politician in Berlin, and she is honoured for helping victims of antisemitism.",
    "In October 1966, their father walks out of Spandau Prison.",
    "But he can't re-establish a relationship with his children.",
    "One by one, says Hilde, my sister and brothers gave up."],
  "shots": [
    pic(1, HEID, zoom=1.08, label="HEIDELBERG · 1950"), film(1, "nc_7203", 270.5, 3.6),
    film(2, "nc_fin", 366, 4.4, name="ALBERT SPEER", role="MINISTER OF ARMAMENTS · NUREMBERG 1946"), pic(2, SP_WALK, zoom=1.2, y=0.4),
    film(3, "eva", 908, 3.4), pic(3, SP_KIDS, zoom=1.02, label="HILDE AND MARGRET SPEER, WITH SEPP DIETRICH"),
    pic(4, HEID2, zoom=1.1, y=0.4), pic(4, SP_HEAD, zoom=1.05, y=0.3, label="ALBERT SPEER SENIOR"),
    pic(5, LIBERTY, zoom=1.1, note="NO VISA"), film(5, "nc_7203", 344, 3.6),
    film(6, "nc_7203", 333.5, 3.2), film(7, "nc_7203", 311, 3.6),
    pic(8, LIBERTY, zoom=1.5, y=0.45),
    pic(9, SP_KIDS, zoom=1.7, x=0.12, y=0.55), film(9, "nc_7203", 322, 3.2),
    pic(10, SPAN51, zoom=1.08, label="SPANDAU PRISON, BERLIN"), pic(10, SP_CELL, zoom=1.05, y=0.3),
    film(11, "nc_fin", 414, 4), film(12, "nc_fin", 424, 3.6), pic(12, HEID, zoom=1.4, x=0.6, y=0.3)],
  "beats": [fbeat(8, (2.8, "nc_7203", 284, None), (2.8, "nc_7203", 296, None))]},

 # ------------------------------------------------------------------ WOLF RUEDIGER HESS
 {"title": "The Only Son", "mode": "people", "stamp": ["SPANDAU", "1987"], "sentences": [
    "But at Spandau, on 17 August 1987, the last prisoner is found dead, at the age of 93.",
    "He is Rudolf Hess, once Hitler's deputy, and he has one son.",
    "Wolf Rüdiger was three when his father flew to Scotland, in May 1941.",
    "Hess forbids his family to visit him, and they don't see him again until December 1969.",
    "By then, the son is already campaigning for his release, and by 1974 the petition has 350,000 names.",
    "But the Soviets veto it, again and again.",
    "After the death, the Four Powers rule that it was suicide.",
    "The son does not accept it: he says that the British secret service murdered his father.",
    "He arranges an autopsy of his own, and writes a book: Who Murdered My Father, Rudolf Hess?",
    "In 1989, a British investigation finds that the evidence does not support his claim.",
    "The prison is demolished, so that it can't become a shrine for neo-Nazis.",
    "Until his own death in 2001, the son leads the Rudolf Hess Society."],
  "shots": [
    pic(1, SPAN_CH, zoom=1.1, label="SPANDAU PRISON, WEST BERLIN"), pic(1, SPAN_GD, zoom=1.1, label="THE PRISON GARDEN"),
    face(2, HESS33, "RUDOLF HESS", "HITLER'S DEPUTY"),
    pic(3, HESS2, zoom=1.1, y=0.2), film(3, "eva", 700, 3.2),
    film(4, "kl_plea", 214, 3.6, label="NUREMBERG"), pic(4, SPAN51, zoom=1.35, x=0.5, y=0.45),
    pic(5, SPAN83, zoom=1.1, note="350,000 NAMES"), film(5, "kl_plea", 222, 3.6),
    pic(6, SPAN82, zoom=1.15, label="THE GUARD AT SPANDAU · 1982"),
    pic(7, SPAN_IN, zoom=1.12), film(7, "kl_sent", 372, 3.4),
    pic(8, SPAN_TW, zoom=1.0, y=0.4), pic(8, HESS33, zoom=1.35, y=0.25),
    pic(9, SPAN_GD, zoom=1.5, x=0.35), film(9, "open45", 25.6, 2.8),
    pic(10, SPAN_CH, zoom=1.5, y=0.6),
    pic(11, SPAN_AB, zoom=1.08, label="THE DEMOLITION · 1987"), pic(12, SPAN_AB, zoom=1.55, x=0.4),
    pic(12, SPAN_IN, zoom=1.5, x=0.45, y=0.45)],
  "beats": [fbeat(6, (2.8, "kl_sent2", 210, None), (2.8, "kl_sent2", 253, None))]},

 # ------------------------------------------------------------------ NIKLAS FRANK
 {"title": "The Accuser", "mode": "people", "stamp": ["KRAKOW"], "sentences": [
    "But in Krakow, the youngest son of Hans Frank grows up in the middle of the crime.",
    "His father governs occupied Poland for Hitler, with a policy of enslaving the Poles and exterminating the Polish Jews.",
    "Niklas is often taken to a concentration camp by his nanny.",
    "Once, for the boys' enjoyment, the guards put undernourished prisoners on a donkey, and it throws them to the ground.",
    "He's seven when his father is executed, on 16 October 1946.",
    "Niklas Frank becomes a journalist, and for 40 years he searches for the details of his father's life.",
    "His embarrassment turns into hatred.",
    "In 1987, he publishes The Father: A Settling of Accounts, and it causes controversy in Germany.",
    "He even questions his father's remorse before the execution.",
    "Then he writes about his mother, once called the Queen of Poland.",
    "And the last book is about his brother Norman, who saw their childhood in Poland differently."],
  "shots": [
    pic(1, FR_WAW, zoom=1.1, y=0.45, label="WAWEL CASTLE, KRAKOW · 1940"), pic(1, FR_GEN, zoom=1.1),
    face(2, FR_P, "HANS FRANK", "GOVERNOR-GENERAL OF POLAND"), pic(2, GHETTO2, zoom=1.1, label="THE KRAKOW GHETTO"),
    film(3, "nw_aus", 71, 3.4), film(4, "nw_aus", 91, 3.5), film(4, "nw_aus", 111, 3.6),
    pic(5, FR_DOCK, zoom=1.08, label="NUREMBERG · 1946"), film(5, "kl_sent2", 244, 3.2),
    pic(6, FR_CELL, zoom=1.08, y=0.3), pic(6, ORDER, zoom=1.0, y=0.2),
    pic(7, FR_CELL, zoom=1.6, x=0.55, y=0.2, note="HATRED"),
    pic(8, FR_P, zoom=1.35, y=0.15), pic(8, FR_MED, zoom=1.1),
    film(9, "kl_sent", 340, 3), pic(9, FR_DOCK, zoom=1.6, x=0.4, y=0.7),
    pic(10, FR_BRIG, zoom=1.15, x=0.42, label="BRIGITTE FRANK, IN WHITE · 1940"),
    pic(11, FR_WAW, zoom=1.5, y=0.25), pic(11, FR_GEN, zoom=1.45, x=0.7)],
  "beats": [quote(8, "A slime-hole of a Hitler fanatic.", "NIKLAS FRANK", "ON HIS FATHER, IN HIS BOOK",
                  (4.2, FR_MED, 0))]},

 # ------------------------------------------------------------------ THE HOESS CHILDREN
 {"title": "The Garden", "mode": "people", "stamp": ["AUSCHWITZ"], "sentences": [
    "But at Auschwitz, children run through a garden, and watch the prisoners work.",
    "They are the five children of the commandant, Rudolf Höss, and they live in a villa beside the camp.",
    "One day they want to play, and a Polish seamstress, Janina Szczurek, sews something for them.",
    "The oldest boy gets the armband of a kapo, and the others get coloured triangles, like the prisoners.",
    "Höss comes home, sees them, and tears the badges off.",
    "In 1946, British soldiers question his daughter Brigitte, and she does not give him up.",
    "Then, for a long time, she keeps her childhood a secret, even from her own children.",
    "In 2013, she gives her first interview, to the writer Thomas Harding.",
    "His great-uncle was the man who arrested her father.",
    "What happened at Auschwitz was very wrong, she says, but he was the nicest father in the world.",
    "Her brother Jürgen makes another choice: in a film of 2024, he meets Anita Lasker-Wallfisch, who survived Auschwitz."],
  "shots": [
    film(1, "nw_aus", 196.5, 3.4), film(1, "nw_aus", 219.8, 2.8),
    pic(2, HO_ALB, zoom=1.35, x=0.75, y=0.3, name="RUDOLF HÖSS", role="COMMANDANT OF AUSCHWITZ · RIGHT"), pic(2, AUS_AIR, zoom=1.1),
    pic(3, HO_IG, zoom=1.1), film(3, "nw_aus", 186.5, 3),
    film(4, "nw_aus", 76, 3.2), film(4, "nw_aus", 97, 3),
    pic(5, HO_ALB, zoom=1.7, x=0.85, y=0.2),
    pic(6, HO_ARR, zoom=1.05, y=0.25, label="HÖSS AFTER HIS ARREST · MARCH 1946"), film(6, "ss_himn", 285, 2),
    pic(7, AUS_GATE, zoom=1.08), film(7, "kl_ruins", 104.5, 3),
    pic(8, HO_EXT, zoom=1.08), pic(9, HO_EXT, zoom=1.5, x=0.6, y=0.3),
    pic(10, HO_T, zoom=1.1, y=0.35, label="HÖSS ON TRIAL · 1947"), pic(10, AUS_AIR, zoom=1.5, x=0.4),
    film(11, "nw_aus", 116, 3.4), pic(11, AUS_GATE, zoom=1.45)],
  "beats": [fbeat(5, (2.8, "nw_aus", 191, None), (2.8, "nw_aus", 202, None))]},

 # ------------------------------------------------------------------ THE EICHMANN SONS
 {"title": "The Boast", "mode": "people", "stamp": ["BUENOS AIRES", "1956"], "sentences": [
    "But in Buenos Aires, in 1956, a young man named Klaus boasts about his father's Nazi exploits.",
    "He is dating Sylvia Hermann, and her father is a German Jew.",
    "His full name is Klaus Eichmann.",
    "Lothar Hermann sends his daughter to the house, to find out more.",
    "A man opens the door, and says that he is the uncle.",
    "Then Klaus comes home, and calls him Father.",
    "Hermann alerts Fritz Bauer, a prosecutor in West Germany, and Bauer goes to the Mossad.",
    "In 1960, Israeli agents capture Adolf Eichmann, and he's sentenced to death in Jerusalem.",
    "His youngest son, Ricardo, is still a small child.",
    "As a teenager, he learns from books who his father was.",
    "He rejects the ideology, and he accepts that the execution was justified.",
    "He becomes a professor of archaeology, and in 1995 he meets Zvi Aharoni, one of the men who caught his father."],
  "shots": [
    pic(1, BA_CORR, zoom=1.1), film(1, "rl_peron", 0, 3.4),
    pic(2, BA_TRAM, zoom=1.08, label="BUENOS AIRES · 1950s"), pic(3, BA_ALEM, zoom=1.1, note="EICHMANN"),
    pic(4, BA_NIGHT, zoom=1.1), film(4, "rl_peron", 22, 3.4),
    pic(5, EI60, zoom=1.0, y=0.3), pic(6, EI_ID, zoom=1.0, label="HIS FALSE NAME: RICARDO KLEMENT"),
    pic(7, BAUER, name="FRITZ BAUER", role="PROSECUTOR, WEST GERMANY", zoom=1.0, y=0.3), pic(7, EI60, zoom=1.35, y=0.25),
    film(8, "rl_trial", 14, 3.4), film(8, "rl_trial", 48, 3.4, label="JERUSALEM · 1961"),
    pic(9, BA_CORR, zoom=1.5, x=0.3), film(9, "rl_peron", 27, 3),
    pic(10, EI_CELL, zoom=1.05, y=0.3), pic(11, EI_CELL, zoom=1.5, x=0.45, y=0.2), film(11, "rl_trial", 92, 3.4),
    pic(12, EI_COURT, zoom=1.1), film(12, "rl_verdict", 28, 3.4)],
  "beats": [voice(8, "trail", 0, 5.65, "ED HERLIHY · UNIVERSAL-INTERNATIONAL NEWS, DECEMBER 1961",
                  (2.8, "rl_verdict", 41), (2.85, "rl_verdict", 52))]},

 # ------------------------------------------------------------------ ROLF MENGELE
 {"title": "Uncle Fritz", "mode": "people", "stamp": ["SWITZERLAND", "1956"], "sentences": [
    "But in Switzerland, also in 1956, a boy named Rolf goes on a ski holiday with his Uncle Fritz.",
    "The boy is not told the truth: the man is his father, Josef Mengele.",
    "At Auschwitz, this doctor sent people to the gas chambers.",
    "They do not meet again until 1977, in a bungalow in Brazil.",
    "Rolf finds an unrepentant Nazi, who claims that he has never personally harmed anyone.",
    "Two years later, Mengele dies, and he is buried under a false name.",
    "But the hunt goes on, and in 1982 there's a reward of 100,000 dollars for a dead man.",
    "In June 1985, a grave in Brazil is opened, and Rolf Mengele breaks the silence.",
    "The body is his father's, he says.",
    "And the death was concealed, to protect the people who had sheltered him.",
    "In 1992, a DNA test confirms it."],
  "shots": [
    film(1, "eva", 954, 2.7), pic(1, LUZERN, zoom=1.08, label="LUCERNE · 1956"),
    face(2, ME56, "JOSEF MENGELE", "ALIAS UNCLE FRITZ · 1956"), {"s": 2, "map": M_SKI},
    pic(3, ME_GRP, zoom=1.1, y=0.35, label="SS OFFICERS NEAR AUSCHWITZ · 1944"), film(3, "nw_aus", 122, 3),
    film(4, "eva", 876, 3.4), pic(4, ME44, zoom=1.05, y=0.25),
    pic(5, ME44, zoom=1.45, y=0.2), film(5, "nw_aus", 102, 3),
    pic(6, ME_PASS, zoom=1.1), film(6, "eva", 235, 2.6),
    pic(7, ME56, zoom=1.35, y=0.25, note="$100,000"), film(7, "eva", 435, 2.8),
    pic(8, ME_PASS, zoom=1.6, x=0.6, y=0.45), film(8, "eva", 412, 3.4),
    film(9, "eva", 724, 3.4), film(10, "eva", 163.6, 2.8), pic(10, LUZERN, zoom=1.45, x=0.6),
    pic(11, ME_GRP, zoom=1.55, x=0.4, y=0.3)],
  "beats": [fbeat(3, (2.8, "nw_aus", 128, None), (2.8, "nw_aus", 81.7, None))]},

 # ------------------------------------------------------------------ MONIKA HERTWIG
 {"title": "The Maid", "mode": "people", "stamp": ["POLAND", "2004"], "sentences": [
    "But in Poland, in 2004, a daughter meets a woman who was her father's prisoner.",
    "Monika Hertwig was ten months old when her father was hanged, in 1946.",
    "He was Amon Göth, the commandant of the Płaszów concentration camp.",
    "But as a child, her mother told her that he was a good man, and a war hero.",
    "She discovered the truth only as a young adult.",
    "The other woman is Helen Jonas-Rosenzweig, who was forced to work as his maid.",
    "She survived with the help of Oskar Schindler.",
    "At first she hesitates, because the memories are so traumatic.",
    "Then Monika writes to her: We have to do it for the murdered people.",
    "They meet at the memorial in Płaszów, and together they walk through his villa.",
    "I am not my father, says Monika Hertwig."],
  "shots": [
    pic(1, KRAK41, zoom=1.0, y=0.5, label="KRAKOW · 1941"), pic(1, GHETTO2, zoom=1.5, x=0.7, y=0.6),
    pic(2, GOETH_T, zoom=1.05, label="THE TRIAL OF AMON GÖTH · 1946"),
    face(3, GOETH, "AMON GÖTH", "COMMANDANT OF PŁASZÓW"),
    pic(4, GOETH2, zoom=1.02), pic(5, PLASZ, zoom=1.05, label="THE PŁASZÓW CAMP"),
    pic(6, GHETTO, zoom=1.05, label="KRAKOW GHETTO · A POSTCARD"), pic(6, KRAK9, zoom=1.1, label="KRAKOW UNDER OCCUPATION"),
    pic(7, SCHINDLER, name="OSKAR SCHINDLER", role="GERMAN BUSINESSMAN", zoom=1.0, y=0.25),
    film(8, "kl_ruins", 557, 3.4), pic(9, GOETH2, zoom=1.5, x=0.25, y=0.3), pic(9, KRAK9, zoom=1.45, x=0.6, y=0.25),
    pic(10, PLASZ, zoom=1.5, x=0.7, y=0.4), pic(10, KRAK41, zoom=1.45, y=0.65),
    pic(11, GOETH, zoom=1.35, y=0.25)],
  "beats": [fbeat(9, (2.8, "kl_ruins", 221, None), (2.8, "kl_ruins", 409, None))]},

 # ------------------------------------------------------------------ GUDRUN AGAIN
 {"title": "The Nazi Princess", "mode": "people", "stamp": ["PULLACH", "1961"], "sentences": [
    "But in Pullach, near Munich, in 1961, a secretary of the West German secret service is working under an assumed name.",
    "She is Himmler's daughter.",
    "Her boss, Reinhard Gehlen, also hires former Nazis.",
    "Gudrun marries a writer of the far right, and becomes a prominent figure in Stille Hilfe, Silent Assistance.",
    "It supports former members of the SS, and it assists Klaus Barbie, the Butcher of Lyon.",
    "At their meetings in Austria, she is a star.",
    "The author Oliver Schröm calls her a flamboyant Nazi princess.",
    "She also gives money to Anton Malloth, a former prison guard, who is convicted in 2001 of beating at least 100 prisoners to death.",
    "Gudrun Himmler dies in May 2018, and Edda Göring in December of the same year.",
    "Gudrun defended her father, and Edda kept silent about his crimes.",
    "None of these children chose their fathers.",
    "But each of them chose what to say about them."],
  "shots": [
    pic(1, MUNICH2, zoom=1.35, x=0.4), film(1, "nw_bgh", 60, 3.4),
    pic(2, HIM_F, zoom=1.7, x=0.25, y=0.2),
    pic(3, GEHLEN2, name="REINHARD GEHLEN", role="HEAD OF THE BND", zoom=1.0, y=0.25), pic(3, GEHLEN, zoom=1.05),
    pic(4, MUNICH, zoom=1.45, x=0.6), pic(4, DENAZ, zoom=1.1),
    pic(5, BARBIE, name="KLAUS BARBIE", role="THE BUTCHER OF LYON", zoom=1.0, y=0.3), pic(5, BARBIE2, zoom=1.1),
    film(6, "eva", 124, 3.4), film(7, "eva", 1264, 3.4),
    pic(8, DENAZ, zoom=1.5, x=0.6), film(8, "kl_ruins", 291, 3), film(8, "kl_ruins", 425.5, 3.4),
    film(9, "nw_bgh", 44.6, 3), film(9, "nw_emmy", 51, 4),
    film(10, "nc_fin", 385, 3.4), film(11, "kl_sent", 292, 4),
    film(12, "eva", 76, 4.4)],
  "beats": [fbeat(8, (2.8, "kl_ruins", 498, None), (2.8, "kl_ruins", 512, None))]},
]

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Gudrun Burwitz",
 "sources": ["Gudrun Burwitz", "Edda Göring", "Martin Adolf Bormann", "Albert Speer", "Albert Speer (born 1934)", "Hilde Schramm",
             "Wolf Rüdiger Hess", "Rudolf Hess", "Spandau Prison", "Niklas Frank", "Hans Frank", "Rudolf Höss", "The Commandant's Shadow",
             "Adolf Eichmann", "Ricardo Eichmann", "Josef Mengele", "Inheritance (2006 film)", "Heinrich Himmler", "Nuremberg trials"],
 "title": "What Happened to the Children of Nazi Leaders",
 "question": "Himmler's daughter defended her father, Frank's son accused his. Could you judge your own father in public?",
 "summary": "Gudrun Himmler, Edda Göring, Hitler's godson Martin Adolf Bormann, the Speer children, Wolf Rüdiger Hess, Niklas Frank, the Höss "
            "children, the sons of Eichmann and Mengele and the daughter of Amon Göth: what they were told, what they found out, and whether "
            "they defended their fathers or accused them.",
 "tags": ["children of nazi leaders", "gudrun himmler", "edda goring", "niklas frank", "rolf mengele", "ricardo eichmann", "hilde schramm",
          "wolf rudiger hess", "martin adolf bormann", "brigitte hoss", "monika hertwig", "nazi leaders", "ww2 documentary", "nuremberg"],
 "pronounce": {"Gudrun": "Good-roon", "Edda": "Edda", "Göring": "Gur-ing", "Cranach": "Krah-nakh", "Hohenwarter": "Hoh-en-var-ter",
               "Rüdiger": "Roo-dee-ger", "Niklas": "Nik-las", "Höss": "Hurss", "Szczurek": "Shchoo-rek", "Janina": "Yah-nee-na",
               "Jürgen": "Yoor-gen", "Lasker-Wallfisch": "Lasker Val-fish", "Lothar": "Loh-tar", "Aharoni": "Aha-roh-nee",
               "Mengele": "Meng-uh-luh", "Göth": "Gurt", "Płaszów": "Pwah-shoof", "Hertwig": "Hairt-vig", "Pullach": "Pool-akh",
               "Gehlen": "Gay-len", "Stille Hilfe": "Shtilla Hilfa", "Schröm": "Shrurm", "Malloth": "Mal-lot", "Barbie": "Bar-bee",
               "Schramm": "Shrahm", "Spandau": "Shpan-dow", "Carinhall": "Kah-reen-hall", "Rolf": "Rolf"},
 "films": FILMS,
 "period_audio": {
  "these": {"file": "Universal Newsreel These Are the Men October 1946.mp3",
            "url": "https://archive.org/details/1946-10-08_21_Nazi_Chiefs_Guilty",
            "speaker": "Ed Herlihy, Universal Newsreel", "date": "OCTOBER 1946",
            "credit": "Universal Newsreel, 8 October 1946, 'Twenty-one Nazi Chiefs Guilty', narrated by Ed Herlihy (public domain, via Internet Archive)",
            "text": "These, then, are the men whose crimes against humanity brought about a trial without parallel in legal annals.",
            "excerpt": "7 s of the newsreel's sound"},
  "trail": {"file": "Herlihy End of the Trail Eichmann 1961.mp3",
            "url": "https://commons.wikimedia.org/wiki/File:1961-04-13_Tale_Of_Century_-_Eichmann_Tried_For_War_Crimes.ogv",
            "speaker": "Ed Herlihy, Universal-International News", "date": "DECEMBER 1961",
            "credit": "Universal-International Newsreel, December 1961, 'Guilty! Eichmann to Hang', narrated by Ed Herlihy (public domain, via Wikimedia Commons)",
            "text": "The end of a trail of blood and horror, the end of a man whose name will be written in infamy.",
            "excerpt": "5.7 s of the newsreel's sound"}},
 "pre": [{"dur": 2.8, "film": "nz_guilty", "from": 8.5, "to": 11.3, "stamp": ["OCTOBER 1", "1946"], "sfx": "low_rumble"}],
 "tone": [HIM_F, HIM_D, GUD_M, HESS33, FR_P, ME56, GOETH, GERDA, HIM_P, GEHLEN2, BARBIE, SP_HEAD, BAUER, SCHINDLER],
 "whole": [GERDA, ORDER, EI_ID, GOETH2],
 "trims": {HIM_F: [0, 0, 0, 0.06], HIM_M: [0, 0, 0, 0.06], HIM_D: [0, 0, 0, 0.07], CARIN_R: [0, 0, 0, 0.06], SP_WALK: [0, 0, 0, 0.07],
           HESS33: [0, 0, 0, 0.06], HESS2: [0, 0, 0, 0.06], FR_P: [0, 0, 0, 0.06], FR_CELL: [0, 0, 0, 0.1], FR_DOCK: [0, 0, 0, 0.05],
           AUS_GATE: [0, 0, 0, 0.05], AUS_AIR: [0, 0, 0, 0.18], HO_T: [0, 0, 0, 0.13], HO_EXT: [0, 0, 0.1, 0.08], DENAZ: [0, 0, 0, 0.07],
           GEHLEN2: [0, 0, 0, 0.06], CELL_G: [0.02, 0.03, 0.02, 0.03], BORM2: [0.06, 0.03, 0.03, 0.04], KRAK41: [0.03, 0.02, 0.04, 0.03],
           LIBERTY: [0.1, 0.06, 0.1, 0.1], BA_NIGHT: [0, 0, 0, 0.09]},
 "thumb": {"file": HIM_F},
 "cover": {"layout": "split", "file": HIM_P, "file2": COV2, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.2, "zoom": 1.0,
           "x2": 0.5, "y2": 0.4, "plates": "HIMMLER|GÖRING", "words": "THEIR CHILDREN", "words_pos": "bottom",
           "text": ["NAZI LEADERS", "THEIR CHILDREN"], "key": ["THEIR", "CHILDREN"],
           "note": "Gudrun Himmler defended her father, Edda Göring said he was a good father to her",
           "variants": [
            {"file": COV2, "file2": EI60, "x": 0.5, "y": 0.4, "x2": 0.5, "y2": 0.25, "plates": "GÖRING|EICHMANN", "words": "THEIR CHILDREN"},
            {"file2": EI60, "x2": 0.5, "y2": 0.25, "plates": "HIMMLER|EICHMANN", "words": "DEFEND OR ACCUSE?"}]},
 "promos": [
  {"id": "nazichildren_father", "chapter": 8,
   "sentences": ["Eichmann's son boasts to his girlfriend about his father.",
                 "At the house, a man says that he is the uncle.",
                 "Then the son comes home and calls him: Father."],
   "shots": [pic(1, BA_CORR, zoom=1.2), pic(1, BA_TRAM, zoom=1.2), pic(2, BA_ALEM, zoom=1.2), pic(2, EI60, zoom=1.15, y=0.3), pic(3, EI60, zoom=1.5, y=0.25)],
   "top": "EICHMANN'S SON|GAVE HIM AWAY", "key": ["EICHMANN'S"], "cta": {"kind": "question"}, "end": "WHAT DID HE CALL HIM?",
   "name": "How Eichmann's Son Gave Him Away"},
  {"id": "nazichildren_fritz", "chapter": 9,
   "sentences": ["A boy goes on a ski holiday with his Uncle Fritz.",
                 "The man is not his uncle, and he lives in Argentina.",
                 "But his real name is known from Auschwitz: Josef Mengele."],
   "shots": [film(1, "eva", 954, 2.7), film(2, "eva", 876, 3), pic(2, LUZERN, zoom=1.2), pic(3, ME56, zoom=1.25, y=0.25)],
   "top": "WHO IS|UNCLE FRITZ?", "key": ["FRITZ"],
   "cta": {"kind": "redacted", "line": "UNCLE FRITZ WAS", "hidden": "JOSEF MENGELE"}, "end": "WHO IS UNCLE FRITZ?",
   "name": "The Boy Who Went Skiing With Uncle Fritz"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "nazichildren.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
