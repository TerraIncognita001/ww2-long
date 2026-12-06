"""How Every Major Nazi Leader Died, Dec 6 (docs/plan/schedule.md: Wed 9.12 02:00 London, F5 'How Every X Died', a
test): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 = Lord Justice
Lawrence pronouncing Göring's sentence, Nuremberg, 1 October 1946 ('...the International Military Tribunal sentences
you to death by hanging', US Army Signal Corps 111-ADC-10024, NARA 23788, an audio-only reel: NEW); second voices:
Göring's plea (period/ already, ADC-9930) and Universal's 'Twenty-one Nazi Chiefs Guilty' (8 Oct 1946, Ed Herlihy).
One open question (how does Göring escape the gallows? answered in 'The Verdict').
The fates in the order of the deaths: Heydrich 1942, Hitler, Goebbels and Bormann, Himmler 1945, Göring and the ten
hanged 1946, Spandau (Dönitz, Speer, Hess 1987), Eichmann 1962 and Mengele 1979.
NO bodies, no execution pictures, no noose (Universal 1946-10-08 132-156 / 187-194 / 270+ NOT used), no camp film.
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/nazideaths/research.md.
Films (seconds from 1-second sheets work/nazideaths/s1_*.jpg).
Run: python tools/stories/nazideaths_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
BA = "Bundesarchiv Bild "

HITLER = BA + "183-H1216-0500-002, Adolf Hitler.jpg"
GOEB = BA + "146-1968-101-20A, Joseph Goebbels.jpg"
HIMM = BA + "183-S72707, Heinrich Himmler.jpg"
GOER = "Hermann Goering - Nuremberg2.jpg"
GOER32 = BA + "102-13805, Hermann Göring.jpg"
BORM = BA + "183-R14128A, Martin Bormann.jpg"
HEYD = "Reinhard Heydrich 1940 Portrait (3x4 cropped).jpg"
HEYDCAR = BA + "146-1972-039-44, Heydrich-Attentat.jpg"
RIBB = BA + "183-H04810, Joachim von Ribbentrop.jpg"
KEIT = BA + "183-H30220, Wilhelm Keitel.jpg"
JODL = BA + "146-1971-033-01, Alfred Jodl.jpg"
KALT = "Ernst-Kaltenbrunner-72-916.jpg"
ROSE = BA + "146-1969-067-10, Alfred Rosenberg.jpg"
FRANK = BA + "146-1989-011-13, Hans Frank.jpg"
STREI = BA + "146-1997-011-24, Julius Streicher.jpg"
HESS = BA + "183-1987-0313-507, Rudolf Hess.jpg"
HESS_T = "Rudolf hess.jpg"
DOEN = BA + "146-1976-127-06A, Karl Dönitz.jpg"
SPEER = "Albert-Speer-72-929.jpg"
EICH = "Adolf Eichmann is sentenced to death at the conclusion of the Eichmann Trial USHMM 65289.jpg"
MENG = "Josef Mengele, Auschwitz. Album Höcker (cropped).jpg"
DOCK = "Nuremberg Trials. Looking down on defendants dock, circa 1945-1946. - NARA - 540127.jpg"
FRONT = "Nuremberg trials 28-1431M original.jpg"
BENCH = "Color photograph of judges' bench at IMT.jpg"
CELL = "German War Crimes Trials. Nuernberg & Dachau - NARA - 292606.jpg"
REICHSK = BA + "183-M1204-318, Berlin, zerstörte Reichskanzlei.jpg"
SPAND51 = "6th Inf Regt Spandau Prison 1951.jpg"
SPAND83 = "Berlin Brigade, Spandau Prison (1983).jpg"
SPGATE = "Kriegsverbrechergefängnis Spandau - Haupteingang.jpg"

LW_SRC = "LORD JUSTICE LAWRENCE · NUREMBERG, 1 OCTOBER 1946"
UN_SRC = "UNIVERSAL NEWSREEL · OCTOBER 1946"
P_SRC = "HERMANN GÖRING · NUREMBERG, 21 NOVEMBER 1945"

M_PRAGUE = {"places": [{"label": "PRAGUE", "lat": 50.08, "lon": 14.44, "side": "red"},
                       {"label": "LIDICE", "lat": 50.14, "lon": 14.19, "side": "blue"},
                       {"label": "LEZAKY", "lat": 49.83, "lon": 15.94, "side": "blue"}], "routes": [], "pad": 0.8}
M_HIMM = {"places": [{"label": "BREMERVORDE", "lat": 53.48, "lon": 9.14, "side": "red"},
                     {"label": "LUNEBURG", "lat": 53.25, "lon": 10.41, "side": "blue"},
                     {"label": "HAMBURG", "lat": 53.55, "lon": 9.99, "side": "blue"}],
          "routes": [[0, 1, "red", 0.2]], "pad": 0.7}
M_SA = {"places": [{"label": "BUENOS AIRES", "lat": -34.6, "lon": -58.38, "side": "red"},
                   {"label": "BERTIOGA", "lat": -23.85, "lon": -46.14, "side": "red"},
                   {"label": "JERUSALEM", "lat": 31.77, "lon": 35.21, "side": "blue"}], "routes": [[0, 2, "blue", 0.2]],
        "pad": 6}


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d} if not str(f).endswith((".jpg", ".jpeg", ".tif"))
                      else {"dur": d, "file": f} for d, f, x in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d, "source": source} for d, f, x in shots]}


C = [
 {"title": "", "mode": "action", "sentences": [
  "On 1 October 1946, in the Palace of Justice at Nuremberg, the judges pronounce their sentences on the leaders of Nazi Germany.",
  "Twelve of them are sentenced to death, but only ten will hang.",
  "The most powerful of them is Hermann Göring, the man Hitler once named as his successor.",
  "Göring never reaches the gallows. How?",
  "But the first of Hitler's leaders to die is killed three years before the war ends, on a street in Prague."],
  "shots": [
   film(1, "nz_guilty", 26, 2.6, stamp=["NUREMBERG"]),
   film(1, "nz_guilty", 41, 3),
   film(2, "nz_guilty", 69, 3.5, note="12 DEATH SENTENCES"),
   pic(3, GOER, reveal=[0.72, 0.26], name="HERMANN GÖRING", role="REICHSMARSCHALL"),
   film(4, "kl_sent", 30, 3.5),
   pic(5, HEYD, zoom=1.1, x=0.5, y=0.3)],
  "beats": [voice(1, "lw", 144.95, 152.5, LW_SRC, (3.8, "kl_sent", 4), (3.7, "nz_guilty", 220))]},

 {"title": "Operation Anthropoid", "mode": "people", "stamp": ["PRAGUE"], "sentences": [
  "But in Prague, on 27 May 1942, two soldiers wait at a tram stop for Reinhard Heydrich.",
  "Heydrich is one of the main architects of the Holocaust.",
  "He is also Acting Reich Protector of Bohemia and Moravia, the ruler of the occupied Czech lands.",
  "In January 1942, he chaired the Wannsee Conference, which formalised the plans for the genocide of the Jews of Europe.",
  "His car slows to round a corner, and Jozef Gabčík raises his gun to shoot.",
  "But the gun jams.",
  "Jan Kubiš throws a bomb at the car, and the blast wounds Heydrich.",
  "Fragments of the car and its upholstery are driven into his body.",
  "He is taken to Bulovka Hospital, where surgeons operate on him.",
  "He dies of his wounds on 4 June 1942.",
  "Nazi intelligence falsely links the attackers to the villages of Lidice and Ležáky.",
  "Both villages are destroyed in the reprisals.",
  "The attackers hide in the Cathedral of Saints Cyril and Methodius in Prague, until the Germans find them."],
  "shots": [
   {"s": 1, "map": M_PRAGUE},
   pic(2, HEYD, zoom=1.6, x=0.5, y=0.22, name="REINHARD HEYDRICH", role="SS-OBERGRUPPENFÜHRER"),
   {"s": 3, "map": {"places": [{"label": "PRAGUE", "lat": 50.08, "lon": 14.44, "side": "red"},
                               {"label": "BRNO", "lat": 49.19, "lon": 16.61, "side": "red"}], "routes": [], "pad": 1.5}},
   {"s": 4, "map": {"places": [{"label": "WANNSEE", "lat": 52.43, "lon": 13.16, "side": "red"},
                               {"label": "PRAGUE", "lat": 50.08, "lon": 14.44, "side": "red"}], "routes": [], "pad": 1.2}},
   pic(5, HEYDCAR, zoom=1.0, label="PRAGUE · 27 MAY 1942"),
   film(6, "nz_guilty", 12, 3),
   pic(7, HEYDCAR, zoom=1.6, x=0.45, y=0.5, sfx="explosion_close"),
   film(8, "nz_guilty", 9, 3),
   {"s": 9, "map": {"places": [{"label": "BULOVKA HOSPITAL", "lat": 50.116, "lon": 14.465, "side": "red"}], "routes": [], "pad": 0.3}},
   film(10, "nz_heyday", 62, 3),
   {"s": 11, "map": {"places": [{"label": "LIDICE", "lat": 50.14, "lon": 14.19, "side": "blue"},
                                {"label": "LEZAKY", "lat": 49.83, "lon": 15.94, "side": "blue"}], "routes": [], "pad": 0.6}},
   film(12, "nz_heyday", 105, 3),
   {"s": 13, "map": {"places": [{"label": "PRAGUE", "lat": 50.08, "lon": 14.44, "side": "red"}], "routes": [], "pad": 0.5}}]},

 {"title": "The Bunker", "mode": "people", "stamp": ["BERLIN"], "sentences": [
  "But by April 1945, Hitler is hiding in a bunker under Berlin, and the Battle of Berlin is lost.",
  "On 29 April, he marries Eva Braun.",
  "He orders a cyanide capsule to be tested on his dog, Blondi.",
  "On 30 April, at around half past two in the afternoon, Hitler and his wife go into his study.",
  "Eva Braun takes cyanide, and Hitler shoots himself.",
  "Their bodies are carried up to the garden behind the Reich Chancellery and burned with petrol.",
  "Only his dental remains are known to have been found.",
  "They are matched with his dental records in May 1945.",
  "But the Soviets put out two stories: that he took poison, or that he escaped to another country.",
  "In 1956, West Germany reviews the evidence.",
  "A death certificate is issued, with a report of more than 1,500 pages."],
  "shots": [
   pic(1, HITLER, zoom=1.1, x=0.5, y=0.3, name="ADOLF HITLER", role="FÜHRER"),
   film(2, "nz_heyday", 14, 3.5),
   film(2, "nz_heyday", 36, 3),
   film(3, "nz_heyday", 40, 3.5),
   film(4, "nz_heyday", 47, 3.5, note="30 APRIL 1945"),
   film(5, "nz_heyday", 95, 3),
   pic(6, REICHSK, zoom=1.1),
   pic(7, HITLER, zoom=1.6, x=0.5, y=0.2),
   film(8, "nz_heyday", 102, 3),
   film(9, "nz_heyday", 65, 3),
   film(10, "nz_guilty", 162, 3),
   film(11, "nz_guilty", 166, 3)],
  "beats": [quote(10, "There can no longer be the slightest doubt that on 30 April 1945 Adolf Hitler put an end to his life in the Chancellery by his own hand, by means of a shot into his right temple.",
                  "HEINRICH STEPHANUS", "GERMAN JUDGE, 1956", (5, "nz_heyday", 84), (5, "nz_heyday", 28))]},

 {"title": "Chancellor for a Day", "mode": "people", "stamp": ["1 MAY 1945"], "sentences": [
  "But on 1 May 1945, Germany has a new Chancellor: Joseph Goebbels.",
  "Under Hitler's will, he succeeds him, and serves for one day.",
  "He tells the men around him what he will do.",
  "That evening, an SS dentist injects his six children with morphine, and then they are poisoned with cyanide.",
  "Then Goebbels and his wife, Magda, take their own lives.",
  "The same night, Martin Bormann, Hitler's private secretary, tries to escape from Berlin.",
  "He walks along the railway tracks to the Lehrter station.",
  "He most likely kills himself on a bridge near the station.",
  "Eyewitnesses report his death, but his body is not found.",
  "For years, rumours say he escaped to South America.",
  "At Nuremberg, he is sentenced to death in his absence.",
  "In 1972, his remains are found in Berlin, and DNA tests confirm them in 1998."],
  "shots": [
   pic(1, GOEB, zoom=1.1, x=0.5, y=0.3, name="JOSEPH GOEBBELS", role="REICH MINISTER OF PROPAGANDA"),
   pic(2, REICHSK, zoom=1.5, x=0.5, y=0.5),
   pic(3, GOEB, zoom=1.6, x=0.5, y=0.25),
   film(4, "nz_heyday", 50, 3),
   film(5, "nz_heyday", 55, 3),
   pic(6, BORM, zoom=1.1, x=0.5, y=0.3, name="MARTIN BORMANN", role="HITLER'S PRIVATE SECRETARY"),
   film(7, "nz_heyday", 59, 2.5),
   {"s": 8, "map": {"places": [{"label": "LEHRTER STATION", "lat": 52.525, "lon": 13.369, "side": "red"},
                               {"label": "REICH CHANCELLERY", "lat": 52.512, "lon": 13.383, "side": "red"}],
                    "routes": [[1, 0, "red", 0.1]], "pad": 0.05}},
   film(9, "nz_heyday", 66, 3),
   pic(10, BORM, zoom=1.6, x=0.5, y=0.25),
   film(11, "nz_guilty", 112, 3),
   film(12, "nz_guilty", 117, 3)],
  "beats": [quote(3, "It is a great pity that such a man [Hitler] is not with us any longer. But there is nothing to be done. For us, everything is lost now and the only way out left for us is the one Hitler chose. I shall follow his example.",
                  "JOSEPH GOEBBELS", "1 MAY 1945, AS RECOUNTED BY VOSS", (5, "nz_heyday", 30), (5, "nz_heyday", 32.5))]},

 {"title": "Sergeant Hitzinger", "mode": "people", "stamp": ["BREMERVÖRDE"], "sentences": [
  "But on 21 May 1945, at a checkpoint in Bremervörde, a man with a paybook in the name of Sergeant Heinrich Hitzinger is stopped.",
  "He is Heinrich Himmler, the head of the SS, and one of the main architects of the Holocaust.",
  "In the last weeks of the war, he tried to negotiate a peace settlement independently, through Count Folke Bernadotte of the Swedish Red Cross.",
  "On 23 April, he met Bernadotte in Lübeck.",
  "For two days, he is moved from camp to camp.",
  "On 23 May, he is taken to the headquarters of the British Second Army in Lüneburg.",
  "There, a doctor examines him.",
  "Himmler bites into a hidden potassium cyanide pill, and collapses.",
  "He is dead within fifteen minutes, despite efforts to expel the poison.",
  "He is buried in an unmarked grave near Lüneburg."],
  "shots": [
   {"s": 1, "map": M_HIMM},
   pic(2, HIMM, zoom=1.1, x=0.5, y=0.3, name="HEINRICH HIMMLER", role="REICHSFÜHRER-SS"),
   film(3, "nz_heyday", 80, 3),
   {"s": 4, "map": {"places": [{"label": "LUBECK", "lat": 53.87, "lon": 10.69, "side": "red"},
                               {"label": "SWEDEN", "lat": 57.7, "lon": 12.0, "side": "blue"}], "routes": [], "pad": 2}},
   film(5, "kl_loot", 16, 3),
   {"s": 6, "map": {"places": [{"label": "LUNEBURG", "lat": 53.25, "lon": 10.41, "side": "blue"}], "routes": [], "pad": 1.5}},
   film(7, "kl_loot", 22, 3),
   pic(8, HIMM, zoom=1.6, x=0.5, y=0.25),
   film(9, "kl_loot", 24, 2.5),
   film(10, "nz_heyday", 106, 2.5)]},

 {"title": "The Verdict", "mode": "people", "stamp": ["PALACE OF JUSTICE"], "sentences": [
  "But the leaders who are caught alive face a court in the Palace of Justice at Nuremberg.",
  "From 20 November 1945, the International Military Tribunal tries 22 of them.",
  "Göring pleads not guilty.",
  "The Palace of Justice has its own prison, where the defendants are held.",
  "Everything is translated into English, French, Russian and German.",
  "In the dock, he still behaves like the leader of the defendants.",
  "On 1 October 1946, he is sentenced to death by hanging.",
  "He asks to be shot by a firing squad instead, but the request is denied.",
  "He is guarded around the clock.",
  "But the night before he is to be hanged, the guards look into his cell.",
  "They see him twisting in convulsions.",
  "Göring has taken a potassium cyanide capsule.",
  "No one knows for certain how he obtained the poison."],
  "shots": [
   pic(1, BENCH, zoom=1.0),
   film(1, "nz_guilty", 80, 2.5),
   pic(2, DOCK, zoom=1.1, note="22 DEFENDANTS"),
   film(3, "kl_plea", 200, 3),
   film(4, "nz_guilty", 56, 2),
   film(5, "nz_guilty", 83, 3),
   film(6, "nz_guilty", 102, 3.5),
   film(7, "nz_guilty", 215, 3.5),
   film(8, "nz_guilty", 225, 3),
   pic(9, CELL, zoom=1.1, x=0.5, y=0.45, trim=[0.0, 0.0, 0.0, 0.05]),
   pic(10, CELL, zoom=1.6, x=0.5, y=0.4, trim=[0.0, 0.0, 0.0, 0.05]),
   pic(11, GOER32, zoom=1.1, x=0.5, y=0.3),
   film(12, "kl_sent", 50, 3),
   pic(13, GOER, zoom=1.6, x=0.5, y=0.3)],
  "beats": [voice(3, "plea", 0.0, 6.6, P_SRC, (3.4, "kl_plea", 162.5), (3.2, "kl_plea", 182))]},

 {"title": "The Night of 16 October", "mode": "action", "stamp": ["16 OCTOBER"], "sentences": [
  "But for the others there is no way out, and on 16 October, after one o'clock in the morning, the hangings begin.",
  "They take place in the gymnasium of Nuremberg prison.",
  "The first to hang is Joachim von Ribbentrop, Hitler's foreign minister.",
  "He is escorted up the thirteen steps of the gallows, and asked for his last words.",
  "Field Marshal Wilhelm Keitel asked to be shot by a firing squad, and was refused.",
  "His last words call on God to have mercy on the German people.",
  "General Alfred Jodl, who signed Germany's surrender at Reims, hangs too.",
  "In 1953, a German court declares him not guilty, but the ruling is revoked the same year.",
  "Kaltenbrunner, Rosenberg, Frank, Frick, Streicher, Sauckel and Seyss-Inquart follow.",
  "Asked for a last statement, Rosenberg says only one word: No.",
  "Hans Frank thanks his guards for the kind treatment during his captivity.",
  "The hangman, Master Sergeant John Woods, uses a short drop, and some of the men strangle slowly.",
  "The bodies are cremated in Munich, and the ashes are scattered over the river Isar."],
  "shots": [
   film(1, "kl_sent2", 233, 3.5, sfx="low_rumble"),
   pic(2, FRONT, zoom=1.1),
   pic(3, RIBB, zoom=1.1, x=0.5, y=0.35, name="JOACHIM VON RIBBENTROP", role="FOREIGN MINISTER"),
   film(4, "kl_sent2", 190, 3),
   pic(5, KEIT, zoom=1.1, x=0.5, y=0.3, name="WILHELM KEITEL", role="FIELD MARSHAL"),
   film(6, "nz_guilty", 244, 3),
   film(7, "nz_reims", 8, 3.5, name="ALFRED JODL", role="GENERAL"),
   film(7, "nz_reims", 47, 3),
   film(8, "nz_reims", 60, 3),
   pic(8, JODL, zoom=1.2, x=0.5, y=0.3),
   pic(9, KALT, zoom=1.0),
   pic(9, STREI, zoom=1.2, x=0.5, y=0.35),
   pic(10, ROSE, zoom=1.1, x=0.5, y=0.3),
   pic(11, FRANK, zoom=1.1, x=0.5, y=0.3, name="HANS FRANK", role="GOVERNOR-GENERAL OF OCCUPIED POLAND"),
   film(12, "kl_sent2", 244, 3),
   film(13, "kl_sent2", 253, 3)],
  "beats": [quote(4, "God protect Germany. God have mercy on my soul.", "JOACHIM VON RIBBENTROP", "HIS LAST WORDS",
                  (4, RIBB, 0)),
            voice(11, "un", 5.7, 16.1, UN_SRC, (3.5, "nz_guilty", 231), (3.4, "nz_guilty", 258), (3.4, "kl_sent2", 205))]},

 {"title": "The Last Prisoner", "mode": "people", "stamp": ["SPANDAU"], "sentences": [
  "But seven of the convicted men are sent to Spandau prison, in Berlin.",
  "Karl Dönitz, Hitler's successor as head of state, serves ten years.",
  "He dies in December 1980, in a village near Hamburg.",
  "Albert Speer serves twenty years, and is released at midnight on 1 October 1966.",
  "He dies of a stroke in 1981.",
  "Rudolf Hess flew solo to Scotland in 1941, to negotiate peace with Britain.",
  "At Nuremberg, he is sentenced to life.",
  "Of the seven, three serve their full sentences, and three are released early because of ill health.",
  "From 1966, Hess is the only prisoner in Spandau.",
  "His only companion is the American warden, Eugene Bird, who becomes a close friend.",
  "On 17 August 1987, aged 93, he is found dead in a summer house in the prison garden: he has hanged himself.",
  "The prison is then demolished, so that it can never become a neo-Nazi shrine.",
  "His grave carries the words: I dared to do it."],
  "shots": [
   pic(1, SPAND51, zoom=1.0, label="SPANDAU · 1951"),
   pic(2, DOEN, zoom=1.1, x=0.5, y=0.3, trim=[0.0, 0.0, 0.0, 0.1], name="KARL DÖNITZ", role="GRAND ADMIRAL"),
   film(3, "kl_sent", 300, 3),
   pic(4, SPEER, zoom=1.1, x=0.5, y=0.35, name="ALBERT SPEER", role="ARMAMENTS MINISTER"),
   film(5, "kl_sent2", 200, 3),
   pic(6, HESS, zoom=1.1, x=0.5, y=0.3, name="RUDOLF HESS", role="DEPUTY FÜHRER"),
   film(7, "nz_guilty", 238, 3.5),
   pic(8, SPGATE, zoom=1.0),
   pic(9, SPAND83, zoom=1.0, label="SPANDAU · 1983"),
   pic(10, HESS_T, zoom=1.2),
   pic(11, SPAND83, zoom=1.5, x=0.5, y=0.5),
   pic(12, SPGATE, zoom=1.5, x=0.5, y=0.5),
   pic(13, HESS, zoom=1.6, x=0.5, y=0.25)]},

 {"title": "The Hunted", "mode": "people", "stamp": ["BUENOS AIRES"], "sentences": [
  "But some escape: in Buenos Aires, Adolf Eichmann lives under the name Ricardo Klement.",
  "He is one of the major organizers of the Holocaust.",
  "He reached Argentina in 1948 with false papers, through an organisation run by an Austrian bishop, Alois Hudal.",
  "Israeli agents confirm who he is by comparing the shape of his ears with photographs in his SS file.",
  "On 11 May 1960, they capture him near his home.",
  "He is smuggled out of Argentina on an El Al aircraft.",
  "He is put on trial in Jerusalem on fifteen criminal charges, and found guilty on all of them.",
  "He is hanged on 1 June 1962.",
  "Josef Mengele, the doctor of Auschwitz, is never caught.",
  "He lives in Buenos Aires, in Paraguay, and then in Brazil, under a false name.",
  "In 1977, his son Rolf visits him, and finds an unrepentant Nazi.",
  "On 7 February 1979, he has a stroke while swimming off the coast of Bertioga, and drowns.",
  "He is buried under the name of Wolfgang Gerhard.",
  "His remains are identified in 1985, and DNA analysis confirms it in 1992.",
  "Some of Hitler's leaders die by their own hand, some by the rope, and one is never brought before a court."],
  "shots": [
   {"s": 1, "map": M_SA},
   film(2, "rl_trial", 48, 3.5, name="ADOLF EICHMANN", role="SS-OBERSTURMBANNFÜHRER"),
   film(3, "rl_trial", 14, 3),
   film(4, "rl_trial", 73, 3.5),
   film(5, "rl_trial", 79, 3),
   film(6, "rl_trial", 92, 3),
   film(7, "rl_trial", 100, 3),
   pic(7, EICH, zoom=1.1),
   film(8, "rl_verdict", 61, 3.5),
   pic(9, MENG, zoom=1.1, x=0.5, y=0.3, name="JOSEF MENGELE", role="SS DOCTOR, AUSCHWITZ"),
   {"s": 10, "map": {"places": [{"label": "BUENOS AIRES", "lat": -34.6, "lon": -58.38, "side": "red"},
                                {"label": "PARAGUAY", "lat": -25.3, "lon": -57.6, "side": "red"},
                                {"label": "BERTIOGA", "lat": -23.85, "lon": -46.14, "side": "red"}],
                     "routes": [[0, 1, "red", 0.1], [1, 2, "red", 0.1]], "pad": 4}},
   film(11, "rl_verdict", 5, 3),
   pic(12, MENG, zoom=1.6, x=0.5, y=0.25),
   film(13, "rl_verdict", 36, 3),
   film(14, "kl_sent2", 262, 2.5),
   film(15, "kl_sent", 292, 4)]},
]

def insert(k, at, text, shots, n=1):
    """A sentence added after the first draft (check: words, Dec 6): shift chapter k's shots and beats from sentence
    `at` on by n, put the sentence in and add its shots."""
    c = C[k]
    for sh in c["shots"]:
        sh["s"] += n if sh["s"] >= at else 0
    for b in c.get("beats") or []:
        b["after"] += n if b["after"] >= at else 0
    c["sentences"][at - 1:at - 1] = text if isinstance(text, list) else [text]
    c["shots"] = sorted(c["shots"] + shots, key=lambda x: x["s"])


insert(2, 6, "His adjutant, Otto Günsche, later testifies that Hitler's body smelled of gunpowder, not of cyanide.",
       [film(6, "nz_heyday", 86, 2.5)])
insert(5, 3, "Six German organisations are also put on trial.", [film(3, "nz_guilty", 90, 3)])
insert(6, 13, "Three gallows stand in the gymnasium, and two of them are used in turn.", [film(13, "kl_sent", 340, 3)])
insert(7, 11, "Bird later writes a book about him: The Loneliest Man in the World.", [film(11, "kl_sent2", 210, 3)])
insert(8, 9, "His body is cremated, and his ashes are scattered in the Mediterranean, outside Israeli waters.",
       [film(9, "rl_verdict", 66, 3)])

FILMS = {
 "nz_guilty": {"url": IA + "1946-10-08_21_Nazi_Chiefs_Guilty/1946-10-08_21_Nazi_Chiefs_Guilty.mp4", "mono": True,
               "crop": "640:360:0:60",
               "credit": "Universal Newsreel, 8 October 1946, 'Twenty-one Nazi Chiefs Guilty' (public domain, via Internet Archive)"},
 "nz_heyday": {"url": IA + "1947-02-20_Hitlers_Heyday/1947-02-20_Hitlers_Heyday.mpeg", "mono": True,
               "crop": "720:405:0:37",
               "credit": "Universal Newsreel, 20 February 1947, 'Hitler's Heyday' (Eva Braun's confiscated films; public domain, via Internet Archive)"},
 "nz_reims": {"url": IA + "1945-05-14_Beaten_Nazis_Sign_Historic_Surrender/1945-05-14_Beaten_Nazis_Sign_Historic_Surrender.mp4",
              "mono": True, "crop": "640:360:0:60",
              "credit": "Universal Newsreel, 14 May 1945, 'Beaten Nazis Sign Historic Surrender' (public domain, via Internet Archive)"},
 "kl_sent": {"url": IA + "ADC-10005/ADC-10005.mp4", "mono": True,
             "credit": "Sentencing of Nazi Leaders at Nuremberg, 1946: US Army Signal Corps / NARA ADC-10005 (public domain, via Internet Archive)"},
 "kl_sent2": {"url": IA + "ADC-10018/ADC-10018.mp4", "mono": True,
              "credit": "Sentencing of Nazi War Leaders, 1946: US Army Signal Corps / NARA ADC-10018 (public domain, via Internet Archive)"},
 "kl_plea": {"url": IA + "ADC-9930/ADC-9930.mp4", "mono": True,
             "credit": "The pleas at Nuremberg, 21 November 1945: US Army Signal Corps / NARA ADC-9930 (public domain, via Internet Archive)"},
 "kl_loot": {"url": IA + "1945-06-04_Allies_Sieze_German_Loot_and_Criminals/1945-06-04_Allies_Sieze_German_Loot_and_Criminals.mp4",
             "mono": True, "crop": "616:346:12:62",
             "credit": "Universal Newsreel, 4 June 1945, 'Allies Seize German Loot and Criminals' (public domain, via Internet Archive)"},
 "rl_trial": {"url": IA + "1961-04-13_Eichmann_trial/1961-04-13_Eichmann_trial.mpeg", "mono": True, "crop": "720:405:0:37",
              "credit": "Universal Newsreel, 13 April 1961, the Eichmann trial (public domain, via Internet Archive)"},
 "rl_verdict": {"url": "https://commons.wikimedia.org/wiki/Special:FilePath/1961-04-13_Tale_Of_Century_-_Eichmann_Tried_For_War_Crimes.ogv",
                "mono": True, "crop": "392:220:0:28",
                "credit": "Universal Newsreel, 1961, 'Tale of Century: Eichmann Tried for War Crimes' (public domain, via Wikimedia Commons)"},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Nuremberg trials",
 "sources": ["Nuremberg trials", "Nuremberg executions", "Hermann Göring", "Assassination of Reinhard Heydrich",
             "Reinhard Heydrich", "Death of Adolf Hitler", "Joseph Goebbels", "Martin Bormann", "Heinrich Himmler",
             "Joachim von Ribbentrop", "Wilhelm Keitel", "Alfred Jodl", "Alfred Rosenberg", "Rudolf Hess",
             "Spandau Prison", "Albert Speer", "Karl Dönitz", "Adolf Eichmann", "Josef Mengele"],
 "title": "How Every Major Nazi Leader Died",
 "question": "Which of these fates surprised you most, and who do you think escaped justice?",
 "summary": ("From Heydrich's assassination in Prague in 1942 to Hitler and Goebbels in the bunker, Bormann's last night, "
             "Himmler's false name, Göring's poison on the eve of his hanging, the ten men hanged at Nuremberg, the last "
             "prisoner of Spandau, Eichmann's capture and Mengele's drowning in Brazil: how every major Nazi leader died, "
             "told with US Army film, Universal newsreels and the recording of the Nuremberg sentences of 1 October 1946."),
 "tags": ["Nazi leaders", "how they died", "Nuremberg trials", "Hermann Goering", "Himmler", "Goebbels", "Hitler death",
          "Rudolf Hess", "Spandau", "Eichmann", "Mengele", "Heydrich", "WW2 history", "WW2 documentary", "world war 2"],
 "pronounce": {"Göring": "Gur-ring", "Heydrich": "Hi-drik", "Gabčík": "Gab-cheek", "Kubiš": "Koo-bish",
               "Lidice": "Lee-dyi-tse", "Ležáky": "Le-zha-kee", "Goebbels": "Gur-bels", "Bormann": "Bor-man",
               "Lehrter": "Lair-ter", "Himmler": "Him-ler", "Hitzinger": "Hit-sing-er", "Bremervörde": "Bray-mer-fur-de",
               "Lüneburg": "Loo-ne-burg", "Ribbentrop": "Rib-ben-trop", "Keitel": "Ky-tel", "Jodl": "Yo-dl",
               "Reims": "Rance", "Kaltenbrunner": "Kal-ten-broo-ner", "Rosenberg": "Ro-zen-berg", "Frick": "Frik",
               "Streicher": "Shtry-kher", "Sauckel": "Zow-kel", "Seyss-Inquart": "Zyce In-kvart", "Isar": "Ee-zar",
               "Dönitz": "Dur-nits", "Speer": "Shpair", "Spandau": "Shpan-dow", "Eichmann": "Ikh-man",
               "Klement": "Kleh-ment", "Mengele": "Meng-e-le", "Bertioga": "Ber-tyo-ga", "Gerhard": "Gair-hart",
               "Magda": "Mag-da", "Blondi": "Blon-dee", "Bohemia": "Bo-hee-mia", "Moravia": "Mo-ray-via",
               "Hess": "Hess", "Woods": "Woods"},
 "films": FILMS,
 "period_audio": {
  "lw": {"file": "Lawrence Nuremberg sentences 1 October 1946.mp3",
         "url": "https://archive.org/details/111-adc-10024",
         "speaker": "Lord Justice Geoffrey Lawrence", "date": "1 OCTOBER 1946",
         "credit": "Lord Justice Geoffrey Lawrence pronounces the sentences, Nuremberg, 1 October 1946: US Army Signal Corps / NARA 111-ADC-10024 (public domain, via Internet Archive)",
         "text": "...the International Military Tribunal sentences you to death by hanging.",
         "excerpt": "100-370 s of the reel's sound, loudness normalised"},
  "plea": {"file": "Goering plea Nuremberg 21 November 1945.mp3",
           "url": IA + "ADC-9930/period_excerpt_is_in_the_repo",
           "speaker": "Hermann Göring", "date": "21 NOVEMBER 1945",
           "credit": "Hermann Göring pleads at Nuremberg, 21 November 1945: US Army film / NARA 111-ADC-9930 (public domain)",
           "text": "You must plead guilty or not guilty. Ich bekenne mich im Sinne der Anklage nicht schuldig."},
  "un": {"file": "Universal Newsreel 21 Nazi Chiefs Guilty October 1946.mp3",
         "url": "https://archive.org/details/1946-10-08_21_Nazi_Chiefs_Guilty",
         "speaker": "Ed Herlihy, Universal Newsreel", "date": "OCTOBER 1946",
         "credit": "Universal Newsreel, 8 October 1946, 'Twenty-one Nazi Chiefs Guilty', narrator Ed Herlihy (public domain, via Internet Archive)",
         "text": "For five savage and bloody years humanity has waited for this moment of retribution when the insane ambitions of men like these would come up against the stone wall of world justice.",
         "excerpt": "190-210 s of the newsreel's sound"}},
 "pre": [{"dur": 2.8, "film": "nz_guilty", "from": 19.6, "to": 22.4, "stamp": ["1 OCTOBER", "1946"], "sfx": "low_rumble"}],
 "tone": [HITLER, GOEB, HIMM, GOER32, BORM, RIBB, KEIT, JODL, ROSE, FRANK, STREI, HESS, DOEN],
 "whole": [],
 "trims": {CELL: [0.0, 0.0, 0.0, 0.05], DOEN: [0.0, 0.0, 0.0, 0.1]},
 "thumb": {"file": GOER},
 "cover": {"layout": "split", "file": HITLER, "file2": GOER, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.3,
           "x2": 0.5, "y2": 0.35, "plates": "HITLER|GÖRING", "words": "HOW THEY DIED", "words_pos": "bottom",
           "text": ["HOW THEY DIED"], "key": ["DIED"], "note": "the fate of every major Nazi leader",
           "variants": [
            {"layout": "nickname", "file": GOER, "grade": "tone", "x": 0.5, "y": 0.35, "sub": "HE CHEATED THE",
             "key": "GALLOWS", "words": "HERMANN GÖRING · 1946"},
            {"layout": "split", "file": HIMM, "file2": HESS, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.3,
             "x2": 0.5, "y2": 0.3, "plates": "HIMMLER|HESS", "words": "HOW THEY DIED", "key": "", "sub": ""}]},
 "promos": [
  {"id": "nazideaths_goering", "chapter": 5,
   "sentences": ["Hermann Göring is sentenced to hang at Nuremberg.",
                 "He is guarded around the clock, day and night.",
                 "But the night before his hanging, the guards look into his cell: he is twisting in convulsions."],
   "shots": [film(1, "nz_guilty", 220, 4), film(2, "kl_sent", 60, 4), film(3, "nz_guilty", 56, 2)],
   "top": "GÖRING CHEATED|THE GALLOWS", "key": ["GÖRING"],
   "cta": {"kind": "redacted", "line": "HE HAS TAKEN", "hidden": "CYANIDE"}, "end": "HOW DID HE DO IT?",
   "name": "Göring Was Guarded Day and Night. He Still Cheated the Gallows."},
  {"id": "nazideaths_hess", "chapter": 7,
   "sentences": ["Seven Nazi leaders are locked up in Spandau prison in Berlin.",
                 "One by one, the others are released.",
                 "From 1966, the whole prison guards just one man: Rudolf Hess."],
   "shots": [pic(1, SPAND51, zoom=1.1), film(2, "kl_sent2", 250, 4), pic(3, HESS_T, zoom=1.3)],
   "top": "THE LAST|PRISONER", "key": ["PRISONER"],
   "cta": {"kind": "number", "big": "93", "line": "YEARS OLD. HOW DID IT END?"}, "end": "HOW DID IT END?",
   "name": "For 21 Years, a Whole Prison Guarded One Nazi"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "nazideaths.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
