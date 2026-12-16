"""How Every Major Nazi General Died, Dec 15 (docs/plan/schedule.md: Thu 17.12 21:00 London, F5 'How Every X Died';
'How Every Major Nazi General Died' did 3.3M in the niche; Andrii on Dec 15: more videos like 'How Every Major Nazi
Leader Died'): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 = Field
Marshal Friedrich Paulus in the Nuremberg witness box, 11 February 1946 (US Army Signal Corps ADC-5785, NARA 19583: the
interpreter asks 'Ihre letzte Stellung: Oberbefehlshaber der Sechsten Armee in Stalingrad?' and Paulus answers
'Jawohl.': NEW); second voices: United News 'Victory Round-Up' (May 1945, Rundstedt captured) and United News November
1945 ('287 generals are in Allied custody'); quotes of Paulus, Witzleben, Model, Alexander.
The leaders' video already told Hitler, Göring, Himmler, Goebbels, Bormann, Heydrich, Ribbentrop, Keitel, Jodl,
Rosenberg, Hess, Speer, Dönitz, Eichmann and Mengele: none of them here.
One open question (why does Paulus not shoot himself? answered in 'Stalingrad').
NO bodies, no executions: 111-adc-4326 432-496 (Mauthausen) and ARC-39091 440-628 NOT used; Plötzensee = words only.
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/nazigenerals/research.md.
Run: python tools/stories/nazigenerals_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
BA = "Bundesarchiv Bild "

CEREMONY = "Generaal-veldmaarschalkceremonie van 1940.png"
ROMMEL = BA + "146-1977-018-13A, Erwin Rommel.jpg"
ROMMEL_AW = BA + "101I-263-1597-16A, Frankreich, Rommel bei Inspektion des Atlantikwalls.jpg"
ROMMEL_FUN = BA + "183-J30702, Trauerfeier für Erwin Rommel, Ulm.jpg"
ROMMEL_FUN2 = BA + "183-J30704, Ulm, Beisetzung Rommel.jpg"
THREE = BA + "101I-719-0247-17A, Paris, Generale Blaskowitz, Rommel, Rundstedt.jpg"
KLUGE = BA + "146-1973-139-14, Günther v. Kluge.jpg"
MODEL = "Walther Model on the front.jpg"
MRK = BA + "146-1978-024-31, Model, v. Rundstedt und Krebs.jpg"
BECK = BA + "183-C13564, Ludwig Beck.jpg"
WITZ = BA + "151-12-16, Volksgerichtshof, Erwin v. Witzleben.jpg"
HOEPNER = BA + "151-25-07, Berlin, Volksgerichtshof, Erich Hoepner.jpg"
PAULUS = BA + "183-B24575, Friedrich Paulus.jpg"
PAULUS_SCOPE = "Gen. Friedrich Paulus w Stalingradzie (2-941).jpg"
PAULUS_CAP = "Пленение генерал-фельдмаршала Паулюса в г. Сталинграде.jpg"
PAULUS_POW = "Паулюс фото Копыта.jpg"
PAULUS_NUR = "Фридрих Паулюс свидетельствует на Нюрнбергском процессе.jpg"
PAULUS_54 = BA + "183-25343-0001, Berlin, Pressekonferenz, Friedrich Paulus.jpg"
BOCK = "Bock von bock.jpg"
REICH = BA + "183-B05284, Walter v. Reichenau.jpg"
REICH_FUN = BA + "183-J00243, Berlin, Beerdigung Generalfeldmarschall v. Reichenau.jpg"
KREBS = BA + "146-1978-111-10A, Hans Krebs.jpg"
KREBS_CHU = 'Фото "Генерал Ганс Кребс у штаба генерал-полковника Василия Чуйкова" (184991 4).jpg'
BRAU = BA + "183-E00780, Walther von Brauchitsch.jpg"
RUND = BA + "183-S37772, Gerd v. Rundstedt.jpg"
MANSTEIN = BA + "183-H01757, Erich von Manstein.jpg"
MANSTEIN_SEV = "Marszałek Erich von Manstein w ruinach Sewastopolu (2-679).jpg"
KESS = "Albert Kesselring portrait2.jpg"
KESS_NUR = "Field Marshal Albert Kesselring, a witness, at the Nuremberg War Crimes Trials.jpg"
GUDERIAN = "Heinz Guderian portrait.jpg"
SCHOERNER = BA + "183-L29176, Ferdinand Schörner.jpg"
LIST = "Wilhelm List, defendant in the Hostages Trial.jpg"
LEEB = "Wilhelm von Leeb, defendant in High Command Trial.jpg"
DIETL = BA + "146-1984-019-20, Eduard Dietl.jpg"
HUBE_FUN = BA + "183-J09741, Trauerfeier für Generaloberst Hans Hube.jpg"
FRITSCH = "Werner von Fritsch.jpg"
TRESCKOW = BA + "146-1976-130-53, Henning v. Tresckow.jpg"
FROMM = BA + "146-1969-168-07, Friedrich Fromm.jpg"
BLASK = "Johannes Blaskowitz surrenders in Holland.jpg"

PA_SRC = "FIELD MARSHAL FRIEDRICH PAULUS · NUREMBERG, 11 FEBRUARY 1946"
VR_SRC = "UNITED NEWS · MAY 1945"
GN_SRC = "UNITED NEWS · NOVEMBER 1945"

M_WAR = {"places": [{"label": "WARSAW", "lat": 52.23, "lon": 21.01, "side": "blue"},
                    {"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red"},
                    {"label": "POLTAVA", "lat": 49.59, "lon": 34.55, "side": "blue"},
                    {"label": "LEMBERG", "lat": 49.84, "lon": 24.03, "side": "blue"}], "routes": [[2, 3, "red", 0.2]], "pad": 2}
M_STAL = {"places": [{"label": "STALINGRAD", "lat": 48.71, "lon": 44.51, "side": "red"},
                     {"label": "MOSCOW", "lat": 55.75, "lon": 37.62, "side": "blue"},
                     {"label": "DON", "lat": 49.0, "lon": 42.0, "side": "blue"}], "routes": [], "pad": 4}
M_END = {"places": [{"label": "LENSAHN", "lat": 54.22, "lon": 10.88, "side": "red"},
                    {"label": "BERLIN", "lat": 52.52, "lon": 13.4, "side": "red"},
                    {"label": "RUHR", "lat": 51.43, "lon": 7.0, "side": "red"},
                    {"label": "BAD TÖLZ", "lat": 47.76, "lon": 11.56, "side": "blue", "text": "left"},
                    {"label": "SAALFELDEN", "lat": 47.43, "lon": 12.85, "side": "blue"}], "routes": [], "pad": 1.2}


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


C = [
 {"title": "", "mode": "people", "sentences": [
  "On 11 February 1946, at Nuremberg, a German field marshal is called into the witness box, and he is asked about his last command: the Sixth Army at Stalingrad.",
  "On one evening in 1940, Hitler had promoted twelve generals to field marshal.",
  "The man in the witness box is Friedrich Paulus, the first German field marshal ever captured alive.",
  "Hitler expected him to take his own life. Why didn't he?",
  "But the first of Hitler's generals to die falls in the very first month of the war."],
  "shots": [
   film(1, "ng_paulus", 284, 3.5, stamp=["NUREMBERG"]),
   film(1, "ng_paulus", 300, 3),
   pic(2, CEREMONY, zoom=1.1, note="12 FIELD MARSHALS"),
   pic(3, PAULUS, reveal=[0.72, 0.26], name="FRIEDRICH PAULUS", role="FIELD MARSHAL, SIXTH ARMY"),
   film(4, "ng_paulus", 330, 4),
   pic(5, FRITSCH, zoom=1.1, x=0.5, y=0.3)],
  "beats": [voice(1, "paulus", 4.1, 14.5, PA_SRC, (4.8, "ng_paulus", 341), (4.8, "ng_paulus", 349))]},

 {"title": "The First to Fall", "mode": "people", "stamp": ["WARSAW"], "sentences": [
  "But near Warsaw, on 22 September 1939, General Werner von Fritsch is with his regiment at the front.",
  "He is the former commander-in-chief of the German Army.",
  "A Polish bullet tears an artery in his thigh, and he dies within a minute.",
  "He is the second German general to die in the war.",
  "Two years later, Field Marshal Walter von Reichenau suffers a stroke after a run in the Russian cold.",
  "The plane flying him home crashes on landing at Lemberg.",
  "Whether he died from his stroke or from the crash is unknown.",
  "Hitler gives him a state funeral in Berlin."],
  "shots": [
   {"s": 1, "map": M_WAR},
   pic(2, FRITSCH, zoom=1.5, x=0.5, y=0.25, name="WERNER VON FRITSCH", role="COLONEL GENERAL"),
   film(3, "ng_dietl", 39, 3.5),
   film(4, "ng_dietl", 54, 3),
   pic(5, REICH, zoom=1.1, x=0.5, y=0.3, name="WALTER VON REICHENAU", role="FIELD MARSHAL"),
   film(6, "ng_dietl", 147, 4),
   film(7, "ng_dietl", 57, 3.5),
   pic(8, REICH_FUN, zoom=1.1, label="BERLIN · JANUARY 1942")]},

 {"title": "Stalingrad", "mode": "people", "stamp": ["STALINGRAD"], "sentences": [
  "But at Stalingrad, in January 1943, Paulus and his Sixth Army are surrounded.",
  "Hitler forbids a breakout, and then he promotes Paulus to field marshal.",
  "Hitler expects him to take his own life, because no German field marshal has ever been captured alive.",
  "Paulus reads the message.",
  "On 31 January 1943, he surrenders.",
  "Of the 100,000 German prisoners taken at Stalingrad, only about 6,000 survive and return home.",
  "In captivity, Paulus turns against Hitler.",
  "And in 1946, he testifies at Nuremberg, as a witness for the Soviet prosecution."],
  "shots": [
   {"s": 1, "map": M_STAL},
   pic(1, PAULUS_SCOPE, zoom=1.1),
   film(2, "ng_dietl", 105, 3.5),
   pic(3, PAULUS, zoom=1.5, x=0.5, y=0.25),
   film(4, "ng_paulus", 336, 3.5),
   pic(5, PAULUS_CAP, zoom=1.1, label="STALINGRAD · 31 JANUARY 1943"),
   pic(6, PAULUS_POW, zoom=1.1, note="ONLY 6,000 CAME HOME"),
   film(7, "ng_gen", 274, 4),
   pic(8, PAULUS_NUR, zoom=1.1),
   film(8, "ng_paulus", 400, 3)],
  "beats": [quote(4, "One can't help feeling it's an invitation to suicide. However I'm not going to do them such a favour.",
                  "FRIEDRICH PAULUS", "STALINGRAD, JANUARY 1943", (4.0, PAULUS_SCOPE, 0), (3.5, "ng_paulus", 470))]},

 {"title": "Air Crashes", "mode": "people", "stamp": ["APRIL", "1944"], "sentences": [
  "But in April 1944, Hitler gives General Hans-Valentin Hube one of Germany's highest awards.",
  "The next day, on 21 April 1944, Hube's plane crashes shortly after take-off.",
  "Two months later, on 23 June, General Eduard Dietl, the hero of Narvik, dies the same way.",
  "His plane crashes near the small village of Rettenegg, in Styria.",
  "Hitler stands at his coffin and speaks at his state funeral."],
  "shots": [
   film(1, "ng_dietl", 18, 3.5),
   pic(2, HUBE_FUN, zoom=1.1, label="BERLIN · APRIL 1944"),
   pic(3, DIETL, zoom=1.1, x=0.5, y=0.3, name="EDUARD DIETL", role="COLONEL GENERAL"),
   film(4, "ng_dietl", 123, 3.5),
   film(5, "ng_dietl", 87, 4),
   film(5, "ng_dietl", 100, 3.5)]},

 {"title": "20 July", "mode": "people", "stamp": ["20 JULY", "1944"], "sentences": [
  "But on 20 July 1944, a bomb explodes at Hitler's headquarters, and Hitler survives.",
  "In Berlin, the plot collapses the same night.",
  "General Ludwig Beck, the former chief of the general staff, shoots himself, but he only wounds himself.",
  "One of General Friedrich Fromm's men finishes him with a shot.",
  "The next day, General Henning von Tresckow stages a partisan attack at the front, and kills himself with a grenade.",
  "Field Marshal Erwin von Witzleben and General Erich Hoepner are put before the People's Court.",
  "Witzleben tells the judge that in three months the people will call him to account.",
  "On 8 August 1944, they are hanged.",
  "The rope is a thin hemp rope, often mistakenly reported as piano wire.",
  "Fromm, who had the plotters shot that night, is himself shot in March 1945."],
  "shots": [
   film(1, "ng_vru", 130, 4),
   film(2, "ng_vru", 136, 3),
   pic(3, BECK, zoom=1.1, x=0.5, y=0.3, name="LUDWIG BECK", role="COLONEL GENERAL"),
   pic(4, FROMM, zoom=1.1, x=0.5, y=0.3),
   pic(5, TRESCKOW, zoom=1.1, x=0.5, y=0.3, name="HENNING VON TRESCKOW", role="MAJOR GENERAL"),
   pic(6, WITZ, zoom=1.1, x=0.5, y=0.35, name="ERWIN VON WITZLEBEN", role="FIELD MARSHAL"),
   pic(6, HOEPNER, zoom=1.1, x=0.5, y=0.35),
   pic(7, WITZ, zoom=1.6, x=0.5, y=0.25),
   film(8, "ng_vru", 140, 2.5),
   film(9, "ng_dietl", 39, 3),
   pic(10, FROMM, zoom=1.5, x=0.5, y=0.25)],
  "beats": [quote(7, "You can turn us over to the executioner.", "ERWIN VON WITZLEBEN", "PEOPLE'S COURT, AUGUST 1944",
                  (3.5, HOEPNER, 0))]},

 {"title": "Two Field Marshals", "mode": "people", "stamp": ["AUGUST", "1944"], "sentences": [
  "But in August 1944, Field Marshal Günther von Kluge is recalled to Berlin.",
  "He is convinced that he has been implicated in the 20 July plot.",
  "On 19 August, Kluge takes potassium cyanide.",
  "His last letter to Hitler says the German people have undergone such untold suffering that it is time to end this frightfulness.",
  "Two months later, the most famous of all of Hitler's generals is suspected too.",
  "On 14 October 1944, two generals from Hitler's headquarters, Wilhelm Burgdorf and Ernst Maisel, visit Erwin Rommel at his home.",
  "They offer him a choice: a trial for treason, or suicide and a state funeral.",
  "In support of the suicide option, Burgdorf has brought a cyanide capsule.",
  "Wearing his Afrika Korps jacket and carrying his baton, Rommel gets into Burgdorf's car.",
  "He is driven out of the village, and he takes the poison.",
  "The German people are told that he died from the injuries of the strafing of his car in Normandy.",
  "He is given a state funeral, in Ulm.",
  "Field Marshal von Rundstedt lays Hitler's wreath on the coffin."],
  "shots": [
   pic(1, KLUGE, zoom=1.1, x=0.5, y=0.3, name="GÜNTHER VON KLUGE", role="FIELD MARSHAL"),
   pic(2, THREE, zoom=1.1, x=0.5, y=0.3),
   film(3, "ng_rommel", 678, 3),
   pic(4, KLUGE, zoom=1.6, x=0.5, y=0.25),
   pic(5, ROMMEL_AW, zoom=1.1),
   pic(6, ROMMEL, zoom=1.15, x=0.5, y=0.3, name="ERWIN ROMMEL", role="FIELD MARSHAL, THE DESERT FOX"),
   film(7, "ng_rommel", 655, 2.5),
   film(8, "ng_rommel", 676, 2),
   pic(9, ROMMEL, zoom=1.7, x=0.5, y=0.25),
   film(10, "ng_rommel", 660, 2),
   film(11, "ng_rommel", 670, 4),
   pic(12, ROMMEL_FUN, zoom=1.1, label="ULM · 18 OCTOBER 1944"),
   film(13, "ng_rommel", 685, 4),
   pic(13, ROMMEL_FUN2, zoom=1.1)]},

 {"title": "The Ruhr Pocket", "mode": "people", "stamp": ["RUHR"], "sentences": [
  "But in April 1945, Field Marshal Walter Model and his Army Group B are trapped in the Ruhr.",
  "Model dissolves his army group.",
  "He asks his staff what can be left for a commander in defeat.",
  "On 21 April 1945, Model shoots himself in a forest between Duisburg and the village of Lintorf.",
  "He is buried where he falls, in a field grave."],
  "shots": [
   pic(1, MODEL, zoom=1.1, x=0.5, y=0.25, name="WALTER MODEL", role="FIELD MARSHAL, ARMY GROUP B"),
   pic(2, MRK, zoom=1.1),
   film(3, "pt_rhine", 74, 3.5),
   pic(4, MODEL, zoom=1.6, x=0.5, y=0.2),
   film(5, "pt_rhine", 94, 3)],
  "beats": [quote(3, "In antiquity they took poison.", "WALTER MODEL", "RUHR POCKET, APRIL 1945", (3.0, MRK, 0))]},

 {"title": "The Bunker", "mode": "people", "stamp": ["BERLIN"], "sentences": [
  "But in Berlin, on 1 May 1945, the day after Hitler's suicide, General Hans Krebs walks across the lines under a white flag.",
  "Krebs, the last chief of the general staff, carries a letter from Goebbels to the Soviet general Vasily Chuikov.",
  "The Soviets refuse anything but unconditional surrender.",
  "In the early hours of 2 May, Krebs and General Wilhelm Burgdorf shoot themselves in the bunker.",
  "Burgdorf is the man who brought Rommel the poison."],
  "shots": [
   pic(1, KREBS_CHU, zoom=1.1, label="BERLIN · 1 MAY 1945"),
   pic(2, KREBS, zoom=1.1, x=0.5, y=0.3, name="HANS KREBS", role="CHIEF OF THE GENERAL STAFF"),
   pic(3, KREBS, zoom=1.6, x=0.5, y=0.25),
   film(4, "ng_vru", 140, 2.5),
   film(5, "ng_rommel", 703, 4)]},

 {"title": "The Last Week", "mode": "action", "stamp": ["MAY", "1945"], "sentences": [
  "But in May 1945, the war has only days left, and Field Marshal Fedor von Bock is on the road to Hamburg.",
  "On 3 May, his car is strafed by a Royal New Zealand Air Force Hawker Tempest.",
  "His wife and his stepdaughter are killed, and Bock dies of his injuries the next day.",
  "Gerd von Rundstedt, the oldest of the field marshals, is made a prisoner of war by troops of the 36th Infantry Division.",
  "On 9 May, Albert Kesselring surrenders to an American major at Saalfelden, near Salzburg.",
  "He laughs for the American cameras.",
  "And on 4 May, a British brigadier snatches Field Marshal Erhard Milch's baton and beats him over the head with it until it breaks."],
  "shots": [
   {"s": 1, "map": M_END},
   pic(1, BOCK, zoom=1.1, x=0.5, y=0.3, name="FEDOR VON BOCK", role="FIELD MARSHAL"),
   film(2, "ng_vru", 278, 3.5),
   pic(3, BOCK, zoom=1.6, x=0.5, y=0.25),
   film(4, "ng_rund", 34, 4),
   film(4, "ng_rund", 44, 4),
   film(5, "ng_kess", 208, 3),
   film(5, "ng_kess", 334, 4),
   film(6, "ng_kess", 369, 4),
   film(7, "ng_kess", 387, 4)],
  "beats": [voice(4, "vru", 24.2, 27.9, VR_SRC, (3.8, "ng_vru", 258))]},

 {"title": "Behind Barbed Wire", "mode": "people", "stamp": ["1945"], "sentences": [
  "But by the end of 1945, the rest of the German general staff sits in Allied camps.",
  "Walther von Brauchitsch, the army's commander until 1941, dies of pneumonia in a British military hospital in 1948, before his trial.",
  "On trial at Nuremberg, General Johannes Blaskowitz breaks away from his guards and jumps off a balcony.",
  "Wilhelm List is sentenced to life imprisonment, and he is released early in 1952.",
  "Wilhelm Ritter von Leeb gets three years, time served.",
  "A British court sentences Kesselring to death for the Ardeatine massacre.",
  "Field Marshal Alexander, his old enemy, says he has no complaints against him.",
  "The sentence is commuted to life imprisonment, and Kesselring is released in 1952.",
  "Paulus is set free in 1953, and he moves to East Germany.",
  "He lives out the rest of his life in Dresden, and he dies on 1 February 1957."],
  "shots": [
   film(1, "ng_gen", 281, 4),
   pic(2, BRAU, zoom=1.1, x=0.5, y=0.3, name="WALTHER VON BRAUCHITSCH", role="FIELD MARSHAL"),
   pic(3, BLASK, zoom=1.1),
   pic(4, LIST, zoom=1.1, x=0.5, y=0.35),
   film(4, "ng_gen", 317, 3.5),
   pic(5, LEEB, zoom=1.1, x=0.5, y=0.35),
   pic(6, KESS_NUR, zoom=1.1),
   pic(7, KESS, zoom=1.1, x=0.5, y=0.25, name="ALBERT KESSELRING", role="FIELD MARSHAL"),
   film(8, "ng_gen", 331, 4),
   pic(9, PAULUS_54, zoom=1.1, label="EAST BERLIN · 1954"),
   film(10, "ng_paulus", 440, 4)],
  "beats": [voice(1, "gen", 4.4, 11.8, GN_SRC, (3.7, "ng_gen", 274), (3.7, "ng_gen", 288)),
            quote(7, "I have no complaints against him. Kesselring and his soldiers fought against us hard but clean.",
                  "HAROLD ALEXANDER", "FIELD MARSHAL, 1947", (4.0, "ng_kess", 346), (3.5, KESS, 0))]},

 {"title": "The Last Field Marshals", "mode": "people", "stamp": ["1953"], "sentences": [
  "But in 1953, Erich von Manstein walks out of prison.",
  "He had been sentenced to 18 years for war crimes.",
  "Heinz Guderian, the father of the panzer arm, is interned until 1948 and never charged.",
  "He dies in 1954.",
  "Rundstedt is released in 1949, and he dies in 1953.",
  "Ferdinand Schörner, Hitler's last field marshal to be promoted, spends ten years in Soviet prisons.",
  "Manstein dies on 10 June 1973.",
  "Schörner dies three weeks later.",
  "At the time of his death, he is the last surviving field marshal of the Third Reich.",
  "Of the twelve men Hitler promoted on one evening in 1940, not one died a hero's death in battle."],
  "shots": [
   pic(1, MANSTEIN, zoom=1.1, x=0.5, y=0.3, name="ERICH VON MANSTEIN", role="FIELD MARSHAL"),
   pic(2, MANSTEIN_SEV, zoom=1.1),
   pic(3, GUDERIAN, zoom=1.1, x=0.5, y=0.3, name="HEINZ GUDERIAN", role="COLONEL GENERAL"),
   film(4, "ng_gen", 298, 3.5),
   pic(5, RUND, zoom=1.1, x=0.5, y=0.3),
   pic(6, SCHOERNER, zoom=1.1, x=0.5, y=0.3, name="FERDINAND SCHÖRNER", role="FIELD MARSHAL"),
   pic(7, MANSTEIN, zoom=1.6, x=0.5, y=0.25),
   pic(8, SCHOERNER, zoom=1.6, x=0.5, y=0.25),
   film(9, "ng_gen", 306, 3.5),
   pic(10, CEREMONY, zoom=1.5, x=0.5, y=0.45)]},
]

def insert(k, at, text, shots):
    """Sentences added after the first draft (check: words, Dec 15): shift chapter k's shots and beats from `at`."""
    c = C[k]
    text = text if isinstance(text, list) else [text]
    n = len(text)
    for sh in c["shots"]:
        sh["s"] += n if sh["s"] >= at else 0
    for b in c.get("beats") or []:
        b["after"] += n if b["after"] >= at else 0
    c["sentences"][at - 1:at - 1] = text
    c["shots"] = sorted(c["shots"] + shots, key=lambda x: x["s"])


# Stalingrad: the march east, the Free Germany committee
insert(2, 7, ["Half of them die on the march to the prison camps, and nearly as many die in captivity.",
              "Paulus himself is said to tell another general that he has no intention of shooting himself for this Bohemian corporal."],
       [pic(7, PAULUS_CAP, zoom=1.5, x=0.5, y=0.5), film(8, "ng_paulus", 380, 3.5)])
insert(2, 11, "He becomes a vocal critic of the Nazi regime, and joins the Soviet-sponsored National Committee for a Free Germany.",
       [film(11, "ng_paulus", 420, 3.5)])
# Air crashes: the Diamonds, no survivors
insert(3, 2, "On 20 April, at Hitler's birthday celebrations at the Obersalzberg, Hitler personally awards him the Diamonds to the Knight's Cross.",
       [film(2, "ng_dietl", 72, 3.5)])
insert(3, 6, "There are no survivors on board.", [film(6, "ng_dietl", 160, 3)])
# 20 July: Tresckow's words, Hoepner, the film
insert(4, 6, "Before he dies, he tells a friend: the whole world will vilify us now, but I am still totally convinced that we did the right thing.",
       [pic(6, TRESCKOW, zoom=1.6, x=0.5, y=0.25)])
insert(4, 8, "Hoepner had refused an opportunity to commit suicide, and demanded a trial.", [film(8, "ng_dietl", 44, 3)])
insert(4, 11, "Much of the trial is filmed for the newsreels, but Goebbels decides against releasing the footage.",
       [film(11, "ng_rommel", 662, 3)])
# Rommel: Rundstedt unaware
insert(5, 14, "Rundstedt is unaware that Rommel died on Hitler's orders.", [film(14, "ng_rommel", 681, 3.5)])
# Ruhr: reburied
insert(6, 6, "Ten years later, his son has his remains moved to a German military cemetery in the Hürtgen Forest.",
       [film(6, "pt_rhine", 109, 3)])
# Bunker: Krebs spoke Russian
insert(7, 2, "He was once the military attaché in Moscow, and he speaks excellent Russian.", [pic(2, KREBS_CHU, zoom=1.5, x=0.4, y=0.5)])
# Last week: Bock the only survivor at first, Schörner flies away
insert(8, 4, "At first, he is the only survivor of the attack.", [film(4, "ng_vru", 290, 3)])
insert(8, 9, "Ferdinand Schörner, the commander of an army group, deserts his men and flies to Austria.", [film(9, "ng_kess", 196, 3.5)])
# The last field marshals: Guderian's memoirs, Schörner's West German conviction
insert(10, 5, "He is released without charge, and he retires to write his memoirs.", [film(5, "ng_gen", 309, 3)])
insert(10, 9, "Back in West Germany, he is convicted again, for the execution of deserters, and released on 4 August 1960.",
       [film(9, "ng_gen", 336, 3)])

FILMS = {
 "ng_paulus": {"url": IA + "ADC-5785/ADC-5785.mp4", "mono": True,
               "credit": "War Crimes Trials, Nuremberg, 11 February 1946 (Field Marshal Friedrich Paulus testifies): US Army Signal Corps / NARA ADC-5785 (public domain, via Internet Archive)"},
 "ng_rommel": {"url": IA + "1944-10-18-Die-Deutsche-Wochenschau-737/1944-10-18-DieDeutscheWochenschauNr.73714m01s720x544.mkv",
               "mono": True, "crop": "640:360:20:100",
               "credit": "Die Deutsche Wochenschau 737 (October 1944) (public domain in the US as seized enemy property, via Internet Archive)"},
 "ng_dietl": {"url": IA + "1944-07-05-Die-Deutsche-Wochenschau-722/1944-07-05-DieDeutscheWochenschauNr.72211m53s720x544.mkv",
              "mono": True, "crop": "640:360:20:100",
              "credit": "Die Deutsche Wochenschau 722 (July 1944) (public domain in the US as seized enemy property, via Internet Archive)"},
 "ng_kess": {"url": IA + "111-adc-4326/111-adc-4326.mp4", "mono": True, "crop": "1472:1080:224:0",
             "credit": "Field Marshal Kesselring surrenders, May 1945: US Army Signal Corps / NARA 111-ADC-4326 (public domain, via Internet Archive)"},
 "ng_vru": {"url": IA + "gov.archives.arc.39171/gov.archives.arc.39171.mpeg", "mono": True,
            "credit": "United News, 'Victory Round-Up', May 1945: Office of War Information / NARA 208-UN-1053 (public domain, via Internet Archive)"},
 "ng_gen": {"url": IA + "ARC-39091/ARC-39091.mp4", "mono": True,
            "credit": "United News, November 1945, '287 German Generals in U.S. Detention Camp': Office of War Information / NARA 39091 (public domain, via Internet Archive)"},
 "pt_rhine": {"url": IA + "ADC-3752c/ADC-3752c.mov", "mono": True,
              "credit": "Generals Eisenhower, Bradley, Patton tour the Rhine bridgehead, March 1945: US Army Signal Corps / NARA ADC-3752c (public domain, via Internet Archive)"},
 "ng_rund": {"url": IA + "ADC-4267c/ADC-4267c.mp4", "mono": True,
             "credit": "Field Marshal von Rundstedt captured, May 1945: US Army Signal Corps / NARA ADC-4267c (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "1940 Field Marshal Ceremony",
 "sources": ["1940 Field Marshal Ceremony", "Friedrich Paulus", "Werner von Fritsch", "Walter von Reichenau",
             "Hans-Valentin Hube", "Eduard Dietl", "20 July plot", "Ludwig Beck", "Friedrich Fromm",
             "Henning von Tresckow", "Erwin von Witzleben", "Erich Hoepner", "Günther von Kluge", "Erwin Rommel",
             "Wilhelm Burgdorf", "Walter Model", "Ruhr pocket", "Hans Krebs (Wehrmacht general)", "Fedor von Bock",
             "Gerd von Rundstedt", "Albert Kesselring", "Erhard Milch", "Walther von Brauchitsch", "Johannes Blaskowitz",
             "Wilhelm List", "Wilhelm Ritter von Leeb", "High Command Trial", "Hostages Trial", "Heinz Guderian",
             "Erich von Manstein", "Ferdinand Schörner", "Battle of Stalingrad"],
 "title": "How Every Major Nazi General Died",
 "question": "Which general's fate surprised you most, and who do you think got off too lightly?",
 "summary": ("From Fritsch at Warsaw in 1939 to Paulus at Stalingrad, the air crashes of 1944, the 20 July plotters, "
             "Kluge's and Rommel's poison, Model in the Ruhr, Krebs and Burgdorf in the bunker, Bock on the road to "
             "Hamburg, the generals behind barbed wire and the last field marshals of the Third Reich: how every major "
             "Nazi general died, told with US Army film, newsreels and the voice of Field Marshal Paulus at Nuremberg."),
 "tags": ["Nazi generals", "how they died", "Rommel", "Paulus", "Stalingrad", "Model", "Kluge", "20 July plot",
          "Kesselring", "Rundstedt", "Manstein", "Guderian", "field marshals", "WW2 history", "WW2 documentary"],
 "pronounce": {"Paulus": "Pow-loos", "Nuremberg": "Nyoo-rem-berg", "Fritsch": "Fritch", "Reichenau": "Ry-khe-now",
               "Lemberg": "Lem-berg", "Hube": "Hoo-be", "Hans-Valentin": "Hans Va-len-teen", "Dietl": "Dee-tl",
               "Narvik": "Nar-vik", "Rettenegg": "Ret-ten-eg", "Styria": "Sti-ria", "Beck": "Bek", "Fromm": "From",
               "Tresckow": "Tres-ko", "Witzleben": "Vits-lay-ben", "Hoepner": "Hurp-ner", "Kluge": "Kloo-ge",
               "Günther": "Gun-ter", "Burgdorf": "Boorg-dorf", "Maisel": "My-zel", "Afrika Korps": "Afrika Kor",
               "Ulm": "Oolm", "Rundstedt": "Roont-shtet", "Model": "Mo-del", "Duisburg": "Dyoos-burg",
               "Lintorf": "Lin-torf", "Krebs": "Krebs", "Chuikov": "Choo-ee-kov", "Vasily": "Va-see-lee",
               "Bock": "Bok", "Fedor": "Fay-dor", "Kesselring": "Kes-sel-ring", "Saalfelden": "Zahl-fel-den",
               "Milch": "Milkh", "Erhard": "Air-hart", "Brauchitsch": "Brow-khitch", "Blaskowitz": "Blas-ko-vits",
               "Leeb": "Layb", "Ardeatine": "Ar-deh-a-tee-neh", "Manstein": "Man-shtine", "Guderian": "Goo-day-ree-an",
               "Schörner": "Shur-ner", "Ruhr": "Roor", "Stalingrad": "Sta-lin-grad", "Goebbels": "Gur-bels"},
 "films": FILMS,
 "period_audio": {
  "paulus": {"file": "Paulus Nuremberg 11 February 1946.mp3",
             "url": "https://archive.org/details/ADC-5785",
             "speaker": "Field Marshal Friedrich Paulus", "date": "11 FEBRUARY 1946",
             "credit": "Field Marshal Friedrich Paulus testifies at Nuremberg, 11 February 1946: US Army Signal Corps / NARA ADC-5785 (public domain, via Internet Archive)",
             "text": "Ihre letzte Stellung: Oberbefehlshaber der Sechsten Armee in Stalingrad? - Jawohl.",
             "excerpt": "340-360 s of the reel's sound, loudness normalised"},
  "vru": {"file": "United News Victory Round-Up May 1945.mp3",
          "url": "https://archive.org/details/gov.archives.arc.39171",
          "speaker": "United News narrator", "date": "MAY 1945",
          "credit": "United News, 'Victory Round-Up', May 1945: OWI / NARA 208-UN-1053 (public domain, via Internet Archive)",
          "text": "Field Marshal von Rundstedt, former commander in the West.",
          "excerpt": "230-265 s of the newsreel's sound, loudness normalised"},
  "gen": {"file": "United News 287 German Generals November 1945.mp3",
          "url": "https://archive.org/details/ARC-39091",
          "speaker": "United News narrator", "date": "NOVEMBER 1945",
          "credit": "United News, November 1945, '287 German Generals in U.S. Detention Camp': OWI / NARA 39091 (public domain, via Internet Archive)",
          "text": "Behind barbed wire in Germany is the cream of the German general staff. 287 generals are in Allied custody.",
          "excerpt": "270-345 s of the newsreel's sound, loudness normalised"}},
 "pre": [{"dur": 2.8, "film": "ng_paulus", "from": 280, "to": 282.8, "stamp": ["11 FEBRUARY", "1946"], "sfx": "low_rumble"}],
 "tone": [ROMMEL, KLUGE, BECK, PAULUS, REICH, KREBS, BRAU, RUND, MANSTEIN, SCHOERNER, DIETL, TRESCKOW, FROMM, WITZ,
          HOEPNER, MODEL],
 "whole": [LIST, LEEB],
 "trims": {},
 "thumb": {"file": ROMMEL},
 "cover": {"layout": "split", "file": ROMMEL, "file2": PAULUS, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.3,
           "x2": 0.5, "y2": 0.3, "plates": "ROMMEL|PAULUS", "words": "HOW THEY DIED", "words_pos": "bottom",
           "text": ["HOW THEY DIED"], "key": ["DIED"], "note": "the fate of every major Nazi general",
           "variants": [
            {"layout": "nickname", "file": ROMMEL, "grade": "tone", "x": 0.5, "y": 0.3, "sub": "POISON OR",
             "key": "TRIAL", "words": "ERWIN ROMMEL · 1944"},
            {"layout": "split", "file": MODEL, "file2": KESS, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.25,
             "x2": 0.5, "y2": 0.25, "plates": "MODEL|KESSELRING", "words": "HOW THEY DIED", "key": "", "sub": "",
             "words_pos": "bottom"}]},
 "promos": [
  {"id": "nazigenerals_rommel", "chapter": 5,
   "sentences": ["Two generals drive up to Erwin Rommel's house.",
                 "They bring a cyanide capsule, and a choice.",
                 "Rommel makes his decision: he puts on his Afrika Korps jacket."],
   "shots": [pic(1, ROMMEL_AW, zoom=1.1), pic(2, ROMMEL, zoom=1.3, x=0.5, y=0.28), film(3, "ng_rommel", 660, 2.5)],
   "top": "ROMMEL'S|LAST CHOICE", "key": ["ROMMEL'S"],
   "cta": {"kind": "redacted", "line": "ROMMEL CHOOSES", "hidden": "POISON"}, "end": "WHAT DID HE CHOOSE?",
   "name": "Hitler Gave Rommel a Choice: a Trial or Poison"},
  {"id": "nazigenerals_paulus", "chapter": 2,
   "sentences": ["Hitler makes Friedrich Paulus a field marshal at Stalingrad.",
                 "No German field marshal has ever been captured alive.",
                 "Paulus reads the message and gives his answer: I'm not going to do them such a favour."],
   "shots": [pic(1, PAULUS_SCOPE, zoom=1.1), pic(2, PAULUS, zoom=1.3, x=0.5, y=0.28), film(3, "ng_paulus", 336, 3)],
   "top": "HITLER WANTED|HIM DEAD", "key": ["HITLER"],
   "cta": {"kind": "number", "big": "6,000", "line": "OF 100,000 CAME HOME"}, "end": "WHAT DID PAULUS DO?",
   "name": "Hitler Made Him a Field Marshal So He Would Kill Himself"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "nazigenerals.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
