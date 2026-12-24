"""How Every Major Allied Leader Died, Dec 16 (F5 'How Every X Died', the pair of 'How Every Major Nazi Leader Died'
and 'How Every Major Nazi General Died'): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech
after sentence 1 = the United News narrator of 'Funeral of President Roosevelt' (April 1945, NARA 208-UN-151, ARC-39058):
'From his beloved second home at Warm Springs, Georgia, the body of Franklin Delano Roosevelt moves on the first stages
of his journey to his final resting place.' (NEW); second voices: President Truman before Congress, 16 April 1945 (the
same reel: 'With great humility, I call upon all Americans to help me keep our nation united in defense of those ideals
which have been so eloquently proclaimed by Franklin Roosevelt.'), the United News burial story of Patton (Dec 1945,
cut of patton_build) and Eisenhower's last words (a quote of the article).
Order = the order of their deaths: Roosevelt 1945, Patton 1945, Stalin 1953, Marshall 1959, MacArthur 1964, Churchill
1965, Eisenhower 1969, de Gaulle 1970, Truman 1972, Zhukov 1974, Chiang Kai-shek 1975, Montgomery 1976 (the last).
One open question (was Stalin murdered? answered in 'The Locked Room': no firm evidence, the autopsy = a stroke).
NO bodies: the MacArthur funeral reel 111-LC-47725 shows the open casket at 45-52 s and 128-152 s: NOT used (only the
guards 10-28, 85-102, the Armory 155-172 and the street 420-446); no lying-in-state pictures with a visible body.
Films (seconds from 5 s / 1 s sheets in /tmp/story_tools/films/al_*): ARC-39058 (FDR funeral + Truman), 111-ADC-9701
(Yalta), NPC-2656 (Roosevelt, Churchill, Stalin, Chiang, de Gaulle 1943; burnt-in timecode cropped away), Universal
1945-06-14 (Eisenhower, Zhukov, Montgomery in Berlin), 111-LC-47725 (MacArthur, 1964), Universal 1959-01-12 (de Gaulle).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt).
Run: python tools/stories/allied_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

# Roosevelt, Truman
FDR = "FDR 1944 Color Portrait.jpg"
FDR_WS = "FDR-Warm-Springs-April-1945.jpg"
FDR_PROC = "Franklin Roosevelt funeral procession 1945.jpg"
TRUMAN = "Harry S Truman, bw half-length photo portrait, facing front, 1945.jpg"
OATH = "Harry S. Truman taking the oath of office.jpg"
POTSDAM = ("L to R, British Prime Minister Winston Churchill, President Harry S. Truman, and Soviet leader Josef "
           "Stalin in the... - NARA - 198958.jpg")
YALTA = "Yalta Conference (Churchill, Roosevelt, Stalin) (B&W).jpg"
# Patton
NPG = ("General George Patton by Robert F. Cranston, Lee Elkins, and Harry Warnecke, 1945, color carbro print, from the "
       "National Portrait Gallery - NPG-NPG 95 404Patton-000002.jpg")
P45 = "George S. Patton 1945.jpg"
CAR1 = "General George S. Patton Car Accident 1945.jpg"
CAR2 = "General George S. Patton Car Accident.jpg"
GRAVE = "Gravesite of Gen. George Patton at the American Army Cemetery in Hamm, Luxembourg.jpg"
# Stalin
STALIN_P = "Joseph Stalin official portrait.jpg"
STALIN45 = "Joseph_Stalin_1945.jpg"
BERIA = "Lavrentiy Beria portrait 2.jpg"
PRAVDA = "Stalin funeral. Stalin disease first reported by Pravda.jpg"
ST_FUN = "Stalin's funeral.jpg"
ST_OKH = "Stalin's funeral procession on Okhotny Ryad.jpg"
ST_MAN = "Manezhnaya Square after Stalin's funeral.jpg"
# Marshall, MacArthur
MARSHALL = "General George C. Marshall, official military photo, 1946.JPEG"
BRADLEY = "General Omar Bradley and General George C. Marshall.jpg"
MAC = "General of the Army Douglas MacArthur.jpg"
MAC_51 = "Douglas MacArthur speaking at Soldier Field HD-SN-99-03036.JPEG"
MAC_PIPE = "Douglas MacArthur smoking his corncob pipe.jpg"
MAC_SIGN = "Douglas MacArthur signs formal surrender.jpg"
# Churchill
CHURCHILL = "Winston Churchill As Prime Minister 1940-1945 MH26392.jpg"
CH_V = "Churchill V sign HU 55521.jpg"
CH_F1 = "The State Funeral of Sir Winston Churchill - geograph.org.uk - 7648301.jpg"
CH_F2 = "The State Funeral of Sir Winston Churchill - geograph.org.uk - 7648290.jpg"
CH_F3 = "The State Funeral of Sir Winston Churchill - geograph.org.uk - 7648306.jpg"
CH_TRAIN = "Clapham Junction Sir Winston Churchill's Funeral Train geograph-2675150-by-Ben-Brooksbank.jpg"
# Eisenhower
IKE = "Dwight D. Eisenhower as General of the Army.jpg"
IKE59 = "Dwight D. Eisenhower, official photo portrait, May 29, 1959.jpg"
IKE3 = "Dwight D. Eisenhower, Omar N. Bradley, and George S. Patton.jpg"
IKE_FUN = "Funeral services for Dwight D. Eisenhower, March 1969.jpg"
IKE_CASKET = ("Photographs of the Funeral Ceremonies of Dwight D. Eisenhower - DPLA - 885d80e9b033924c5b2e93e20ebfde8d "
              "(page 10).jpg")
# de Gaulle
DG42 = "De Gaulle-OWI.jpg"
DG63 = "Charles de Gaulle-1963.jpg"
# Zhukov
ZH_SURR = "Lot 8988-19 (SC-111-27435) (22065879869).jpg"
ZH_TOAST = "Zhukov Eisenhower Montgomery de Lattre.jpg"
ZH_MONTY = "Montgomery receives Order of Victory HD-SN-99-02756.JPG"
ZH_PARADE = "Marshal Zhukov at 1945 Moscow Victory Parade.jpg"
# Chiang
CHIANG = "Chiang Kai-shek.jpg"
CHIANG_A = "Generalissimo Chiang Kai-shek, Bestanddeelnr 900-6779.jpg"
CAIRO = "Cairo conference.jpg"
MAO = "1945 Mao and Chiang.jpg"
# Montgomery
MONTY = "Field Marshal Sir Bernard Montgomery, 1944 TR2721.jpg"
MONTY_LUN = "Teilkapitulation – 040545.jpg"
MONTY_NL = "Veldmaarschalk Montgomery, NG-2006-50-6.jpg"
MONTY_PATTON = "Gen. Bernard Law Montgomery and Lt. Gen. George S. Patton, Jr.,.jpg"

FDR_SRC = "UNITED NEWS · APRIL 1945"
TR_SRC = "PRESIDENT TRUMAN · CONGRESS, 16 APRIL 1945"
UN_SRC = "UNITED NEWS · DECEMBER 1945"


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def isfile(f):
    return str(f).lower().endswith((".jpg", ".jpeg", ".png"))


def fbeat(after, *shots):
    return {"after": after, "shots": [{"dur": d, "film": f, "from": x, "to": x + d, **({"sfx": s} if s else {})}
                                      for d, f, x, s in shots]}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": x + d}
                      for d, f, x in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [({"dur": d, "file": f} if isfile(f) else {"dur": d, "film": f, "from": x, "to": x + d})
                      | {"source": source} for d, f, x in shots]}


def paper(after, *pages):
    return {"after": after, "shots": [{"dur": 4.5, "file": f, "focus": fo, "sfx": "typewriter", **({"trim": tr} if tr else {})}
                                      for f, fo, tr in pages]}


C = [
 {"title": "", "mode": "action", "sentences": [
  "On 12 April 1945, at Warm Springs, in Georgia, President Franklin D. Roosevelt is sitting for a portrait when he says that he has a terrific headache.",
  "Over the next three decades, the other men who led the Allies to victory follow him, one by one.",
  "Among them is Joseph Stalin, the Soviet dictator, who will be found lying on the floor of his own room.",
  "Was he murdered?",
  "But for Roosevelt, the end comes within hours."],
  "shots": [
   pic(1, FDR_WS, zoom=1.1, x=0.4, y=0.45, stamp=["WARM SPRINGS"]),
   film(1, "al_yalta", 161, 3.5),
   film(2, "al_yalta", 182, 4),
   pic(3, STALIN_P, reveal=[0.72, 0.26], name="JOSEPH STALIN", role="SOVIET LEADER"),
   film(4, "al_yalta", 215, 3),
   film(5, "al_fdrfun", 472, 3.5)],
  "beats": [voice(1, "fdr", 6.45, 16.3, FDR_SRC, (3.3, "al_fdrfun", 42), (3.3, "al_fdrfun", 47.5), (3.25, "al_fdrfun", 62))]},

 {"title": "The President", "mode": "people", "stamp": ["3:35 P.M."], "sentences": [
  "But at 3:35 p.m., his doctor diagnoses a massive bleeding in the brain, and pronounces him dead at the age of 63.",
  "Since the Yalta Conference, everyone who sees him has been shocked by how old and frail he looks.",
  "At 7:09 p.m., in the White House, Harry S. Truman is sworn in as president.",
  "Roosevelt has told him nothing about the Manhattan Project, the atomic bomb.",
  "There is no state funeral in wartime, and a train carries Roosevelt's flag-draped coffin back to Washington.",
  "Thousands flock to the route to pay their respects.",
  "On 15 April, he is buried in the rose garden of his estate at Hyde Park.",
  "Less than a month later, Germany surrenders, while the nation is still in mourning.",
  "Truman dedicates the victory celebrations to Roosevelt's memory."],
  "shots": [
   pic(1, FDR, zoom=1.1, x=0.5, y=0.3, name="FRANKLIN D. ROOSEVELT", role="PRESIDENT, 1933-1945"),
   film(2, "al_yalta", 295, 3.5),
   pic(2, YALTA, zoom=1.1, label="YALTA · FEBRUARY 1945"),
   pic(3, OATH, zoom=1.05, label="WHITE HOUSE · 12 APRIL 1945"),
   pic(4, TRUMAN, zoom=1.1, x=0.5, y=0.3, name="HARRY S. TRUMAN", role="THE NEW PRESIDENT"),
   film(5, "al_fdrfun", 65, 3.5),
   film(5, "al_fdrfun", 71, 3),
   film(6, "al_fdrfun", 80, 3.5),
   film(6, "al_fdrfun", 91, 3),
   film(7, "al_fdrfun", 286, 3.5),
   film(7, "al_fdrfun", 300, 3),
   film(8, "nz_reims", 47, 4),
   pic(9, FDR_PROC, zoom=1.1, label="WASHINGTON · 14 APRIL 1945")],
  "beats": [voice(7, "truman", 7.1, 23.4, TR_SRC, (5.4, "al_fdrfun", 556), (5.4, "al_fdrfun", 563), (5.5, "al_fdrfun", 612))]},

 {"title": "The Last Drive", "mode": "action", "stamp": ["9 DECEMBER", "1945"], "sentences": [
  "But on 9 December 1945, near Speyer, in Germany, General George S. Patton sets off to hunt pheasants.",
  "He sees wrecked cars along the side of the road, and says: How awful war is.",
  "Moments later, his Cadillac collides with an American army truck.",
  "Patton hits his head on the glass partition between the front and back seats.",
  "The others are only slightly injured, but Patton's neck is broken.",
  "In a hospital in Heidelberg, he is paralyzed from the neck down, and told that he will never ride a horse again.",
  "He says: This is a hell of a way to die.",
  "On 21 December, he dies in his sleep, at the age of 60.",
  "He is buried in Luxembourg, with the men of his Third Army, as he asked."],
  "shots": [
   pic(1, NPG, zoom=1.1, x=0.5, y=0.3, name="GEORGE S. PATTON", role="GENERAL, THIRD ARMY"),
   film(1, "pt_fun", 25, 3.5),
   film(2, "pt_fun", 41, 3),
   pic(3, CAR1, zoom=1.0, sfx="explosion_close"),
   pic(4, CAR2, zoom=1.3, x=0.5, y=0.55),
   film(5, "pt_fun", 32, 3),
   film(6, "pt_fun", 8, 4, label="HEIDELBERG · DECEMBER 1945"),
   pic(7, P45, zoom=1.2, x=0.5, y=0.3),
   film(8, "pt_fun", 150, 3),
   film(9, "pt_un46", 302, 3),
   pic(9, GRAVE, zoom=1.1, x=0.5, y=0.45)],
  "beats": [fbeat(5, (3, "pt_fun", 173, "low_rumble"), (3, "pt_fun", 145, None)),
            voice(8, "un", 25.3, 31.7, UN_SRC, (3.2, "pt_un46", 268), (3.2, "pt_un46", 272))]},

 {"title": "The Locked Room", "mode": "action", "stamp": ["1 MARCH", "1953"], "sentences": [
  "But on 1 March 1953, at his dacha at Kuntsevo, Joseph Stalin does not come out of his room.",
  "The night before, he has been drinking with his inner circle until about 5 a.m.",
  "All day, no sound comes from his room.",
  "At about 11 p.m., his housekeeper goes in, and finds him lying on the floor, unconscious.",
  "Beria and the doctors are summoned only at 7 a.m. the next morning.",
  "Stalin has had a stroke, and the doctors put leeches on his neck and face.",
  "Pravda reports his illness only on 4 March.",
  "At 9:50 p.m. on 5 March, Stalin dies.",
  "Beria is later said to boast that he did him in.",
  "But no firm evidence has ever appeared, and the autopsy is consistent with a stroke.",
  "That same year, Beria himself is arrested, and shot.",
  "At Stalin's funeral, mourners are crushed and trampled to death, and Khrushchev later estimates that 109 people died.",
  "Stalin's embalmed body lies in Lenin's Mausoleum until 1961, when it is moved to the Kremlin Wall."],
  "shots": [
   film(1, "al_big", 83, 3.5),
   film(2, "al_yalta", 222, 2.5),
   film(3, "al_yalta", 130, 3),
   pic(4, STALIN45, zoom=1.1, x=0.5, y=0.3),
   pic(5, BERIA, zoom=1.1, x=0.5, y=0.3, name="LAVRENTIY BERIA", role="HEAD OF THE SECRET POLICE"),
   film(6, "al_yalta", 155, 3.5),
   film(7, "al_yalta", 218, 3),
   pic(8, STALIN45, zoom=1.6, x=0.5, y=0.25),
   pic(9, BERIA, zoom=1.6, x=0.5, y=0.25),
   pic(10, STALIN_P, zoom=1.5, x=0.5, y=0.3),
   film(11, "al_yalta", 120, 3.5),
   pic(12, ST_FUN, zoom=1.1, label="MOSCOW · 9 MARCH 1953"),
   pic(12, ST_OKH, zoom=1.1),
   pic(13, ST_MAN, zoom=1.1)],
  "beats": [paper(7, (PRAVDA, [0.06, 0.31, 0.96, 0.48], None))]},

 {"title": "Walter Reed", "mode": "people", "stamp": ["WASHINGTON"], "sentences": [
  "But in Washington, on 16 October 1959, General George C. Marshall dies at Walter Reed Hospital, after a series of strokes.",
  "Churchill called him the organizer of victory.",
  "As he wished, there is no eulogy at his funeral.",
  "Five years later, General Douglas MacArthur is brought to the same hospital with stomach pains.",
  "In 1951, after Truman relieved him of his command, he told Congress that old soldiers never die, they just fade away.",
  "On 5 April 1964, after surgery, he dies at the age of 84.",
  "An estimated 150,000 people file past his coffin at the Capitol.",
  "He is buried in Norfolk, Virginia, where his mother was born."],
  "shots": [
   pic(1, MARSHALL, zoom=1.1, x=0.5, y=0.3, name="GEORGE C. MARSHALL", role="U.S. ARMY CHIEF OF STAFF"),
   pic(2, BRADLEY, zoom=1.1),
   film(3, "al_fdrfun", 330, 3.5),
   pic(4, MAC, zoom=1.1, x=0.5, y=0.3, name="DOUGLAS MACARTHUR", role="GENERAL OF THE ARMY"),
   pic(5, MAC_51, zoom=1.1),
   film(5, "tk_surr", 336, 3),
   pic(6, MAC_PIPE, zoom=1.2, x=0.5, y=0.25),
   film(7, "al_mac", 87, 3.5, label="APRIL 1964"),
   film(7, "al_mac", 12, 3),
   film(8, "al_mac", 430, 3.5)]},

 {"title": "Operation Hope Not", "mode": "people", "stamp": ["LONDON"], "sentences": [
  "But in London, in January 1965, Winston Churchill suffers his last stroke.",
  "It is his eighth since 1949.",
  "His funeral has been planned since 1953, under the code name Operation Hope Not.",
  "The plan has to be changed again and again, because, as Lord Mountbatten explains, the pallbearers kept dying.",
  "His last words, to his son-in-law, are: I'm so bored with it all.",
  "On 24 January, he dies at his home in London, exactly 70 years after the death of his father.",
  "As he lies in state, 321,360 people pay homage to him.",
  "On the Thames, dockers lower their cranes in salute as his coffin passes.",
  "Over 350 million people watch the largest state funeral in British history."],
  "shots": [
   pic(1, CHURCHILL, zoom=1.1, x=0.6, y=0.35, name="WINSTON CHURCHILL", role="PRIME MINISTER, 1940-1945"),
   film(2, "al_big", 110, 3),
   film(3, "al_yalta", 200, 3.5),
   pic(4, CH_F1, zoom=1.1),
   film(5, "al_yalta", 270, 3),
   film(6, "al_yalta", 312, 3),
   pic(7, CH_F2, zoom=1.1, label="LONDON · 30 JANUARY 1965"),
   pic(8, CH_F3, zoom=1.1),
   pic(9, CH_TRAIN, zoom=1.1)]},

 {"title": "Last Words", "mode": "people", "stamp": ["28 MARCH", "1969"], "sentences": [
  "But on 28 March 1969, Dwight D. Eisenhower dies of heart failure at Walter Reed, the hospital of Marshall and MacArthur.",
  "Since 1955, he has had seven heart attacks.",
  "His last words are about his family, and his country.",
  "He lies in state in the Capitol Rotunda.",
  "Among the guests at his funeral is President Charles de Gaulle of France.",
  "A funeral train carries him home to Abilene, Kansas.",
  "As he asked, he is buried in a Government Issue casket, in his Second World War uniform."],
  "shots": [
   pic(1, IKE, zoom=1.1, x=0.5, y=0.3, name="DWIGHT D. EISENHOWER", role="SUPREME ALLIED COMMANDER"),
   film(1, "pt_grave", 33, 3.5),
   pic(2, IKE59, zoom=1.1, x=0.5, y=0.3),
   film(3, "pt_rhine", 74, 3.5),
   pic(4, IKE_CASKET, zoom=1.1),
   pic(5, IKE_FUN, zoom=1.1, label="WASHINGTON · 31 MARCH 1969"),
   film(6, "pt_grave", 40, 3),
   pic(7, IKE3, zoom=1.1)],
  "beats": [quote(3, "I've always loved my wife, my children, and my grandchildren, and I've always loved my country. I want to go. God, take me.",
                  "DWIGHT D. EISENHOWER", "HIS LAST WORDS, 28 MARCH 1969", (4.5, IKE59, 0), (4.0, "pt_grave", 81))]},

 {"title": "France Is a Widow", "mode": "people", "stamp": ["COLOMBEY"], "sentences": [
  "But at Colombey-les-Deux-Églises, on the evening of 9 November 1970, Charles de Gaulle is watching the news on television.",
  "An aneurysm kills him suddenly.",
  "His wife asks to tell the family before the news is released.",
  "The next morning, President Georges Pompidou announces it on television: General de Gaulle is dead. France is a widow.",
  "De Gaulle wanted no presidents or ministers at his funeral, only his comrades of the Liberation.",
  "So the world's leaders gather at a separate service, in Notre-Dame.",
  "Eight young men of Colombey carry him to his grave, next to his daughter Anne.",
  "As his coffin is lowered, the bells of every church in France toll."],
  "shots": [
   pic(1, DG63, zoom=1.1, x=0.5, y=0.3, name="CHARLES DE GAULLE", role="PRESIDENT OF FRANCE"),
   film(1, "al_dg59", 54, 3.5),
   film(2, "al_big", 102, 2.5),
   pic(3, DG42, zoom=1.1, x=0.5, y=0.3),
   film(4, "al_dg59", 16, 3),
   film(4, "al_dg59", 23, 3),
   film(5, "al_dg59", 60, 3),
   film(6, "al_dg59", 43, 3.5),
   pic(7, DG63, zoom=1.6, x=0.5, y=0.25),
   pic(8, DG42, zoom=1.6, x=0.5, y=0.25)]},

 {"title": "The Folk Hero", "mode": "people", "stamp": ["KANSAS CITY"], "sentences": [
  "But in Kansas City, on 5 December 1972, Harry S. Truman is taken to hospital with pneumonia.",
  "His organs fail, he falls into a coma, and on 26 December he dies, at the age of 88.",
  "He is the oldest living president.",
  "His wife Bess chooses a simple private service at his library, instead of a state funeral.",
  "When he left office, he was one of the most unpopular presidents in history.",
  "After his death, he becomes a kind of political folk hero."],
  "shots": [
   film(1, "al_fdrfun", 381, 3.5),
   film(2, "al_fdrfun", 401, 3.5),
   pic(3, TRUMAN, zoom=1.6, x=0.5, y=0.25),
   film(4, "al_fdrfun", 421, 3.5),
   pic(5, POTSDAM, zoom=1.1),
   film(6, "al_fdrfun", 486, 3)]},

 {"title": "The Marshal", "mode": "people", "stamp": ["MOSCOW"], "sentences": [
  "But in Moscow, on 18 June 1974, Marshal Georgy Zhukov dies after a stroke.",
  "He led the Soviet victory in the Battle of Berlin, and accepted the German surrender.",
  "After the war, Stalin sends him far from Moscow, to Odessa, and then to the Urals.",
  "After Stalin's death, Zhukov sits on the military tribunal at Beria's trial.",
  "A stroke in 1967 leaves him paralysed on his left side.",
  "His ashes are buried in the Kremlin Wall, alongside the other marshals of the Soviet Union."],
  "shots": [
   pic(1, ZH_SURR, zoom=1.1, x=0.5, y=0.3, name="GEORGY ZHUKOV", role="MARSHAL OF THE SOVIET UNION"),
   film(2, "al_berlin", 34.6, 2.9, label="BERLIN · JUNE 1945"),
   pic(2, ZH_TOAST, zoom=1.1),
   pic(3, ZH_PARADE, zoom=1.1, label="MOSCOW · 24 JUNE 1945"),
   film(4, "al_berlin", 38.3, 2.2),
   pic(5, ZH_MONTY, zoom=1.1),
   pic(6, ZH_SURR, zoom=1.6, x=0.5, y=0.25)]},

 {"title": "The Old Rival", "mode": "people", "stamp": ["TAIPEI"], "sentences": [
  "But in Taipei, on 5 April 1975, Chiang Kai-shek dies of kidney failure and heart failure, at the age of 87.",
  "It is the same day of the year on which MacArthur died.",
  "26 years earlier, he came to Taiwan, after he lost the civil war to Mao's Communists.",
  "In mainland China, the Communist papers print only a brief headline: Chiang Kai-shek Has Died.",
  "But Mao Zedong privately takes an entire day off to mourn his old rival.",
  "Chiang's body is put in a copper coffin, and only temporarily interred, at Cihu.",
  "His family hopes to bury him one day at his birthplace, on the mainland."],
  "shots": [
   pic(1, CHIANG, zoom=1.1, x=0.5, y=0.3, name="CHIANG KAI-SHEK", role="LEADER OF NATIONALIST CHINA"),
   film(2, "al_big", 89, 3),
   pic(3, CAIRO, zoom=1.1, label="CAIRO · NOVEMBER 1943"),
   pic(4, CHIANG_A, zoom=1.1, x=0.5, y=0.3),
   pic(5, MAO, zoom=1.1, name="MAO ZEDONG", role="COMMUNIST LEADER"),
   pic(6, CHIANG, zoom=1.6, x=0.5, y=0.25),
   film(7, "al_big", 114, 2.5)]},

 {"title": "The Last of Them", "mode": "people", "stamp": ["24 MARCH", "1976"], "sentences": [
  "But on 24 March 1976, Field Marshal Bernard Montgomery dies at his home, Isington Mill, in Hampshire, at the age of 88.",
  "He is Viscount Montgomery of Alamein, the commander of the Eighth Army in the desert.",
  "In his memoirs, he attacked many of his wartime comrades, Eisenhower among them.",
  "Once, told that his secret diary might be worth 100,000 dollars, he grinned: Well, I guess I won't die in the poor house after all.",
  "After a funeral at St George's Chapel, Windsor, he is buried in the churchyard at Binsted.",
  "Of all the men who led the Allies to victory, not one dies in battle."],
  "shots": [
   pic(1, MONTY, zoom=1.1, x=0.5, y=0.3, name="BERNARD MONTGOMERY", role="FIELD MARSHAL"),
   pic(2, MONTY_LUN, zoom=1.1, label="LÜNEBURG HEATH · 4 MAY 1945"),
   pic(3, MONTY_PATTON, zoom=1.1),
   pic(4, MONTY_NL, zoom=1.15),
   pic(5, MONTY, zoom=1.6, x=0.5, y=0.25),
   film(6, "al_yalta", 186, 4)]},
]


def insert(k, at, text, shots):
    """Sentences added after the first draft: shift chapter k's shots and beats from `at`."""
    c = C[k]
    text = text if isinstance(text, list) else [text]
    n = len(text)
    for sh in c["shots"]:
        sh["s"] += n if sh["s"] >= at else 0
    for b in c.get("beats") or []:
        b["after"] += n if b["after"] >= at else 0
    c["sentences"][at - 1:at - 1] = text
    c["shots"] = sorted(c["shots"] + shots, key=lambda x: x["s"])


# more sentences (check: 1,312 words, want 1,400+)
insert(1, 3, "In his address to Congress after Yalta, he even has to speak sitting down.", [film(3, "al_fdrfun", 490, 3)])
insert(1, 8, "Instead of lying in state at the Capitol, he lies in the East Room of the White House, for a simple service.",
       [film(8, "al_fdrfun", 261, 3.5)])
insert(2, 7, "For twelve days, he lies in spinal traction, and only his wife, Beatrice, is allowed to see him.",
       [film(7, "pt_fun", 14, 3.5)])
insert(3, 4, "His room is said to be fitted with sensors that alert the guards to any movement.", [film(4, "al_yalta", 125, 2.5)])
insert(3, 10, "Radio Moscow announces his death the next day.", [film(10, "al_yalta", 291.5, 2.3)])
insert(4, 3, "He is the only Army general ever to receive the Nobel Peace Prize.", [pic(3, MARSHALL, zoom=1.6, x=0.5, y=0.25)])
insert(4, 8, "President Johnson orders that he be buried with all the honor a grateful nation can bestow on a departed hero.",
       [film(8, "al_mac", 157, 3.5)])
insert(5, 7, "The BBC plays Beethoven's Fifth Symphony, whose opening notes spell the letter V, for victory, in Morse code.",
       [pic(7, CH_V, zoom=1.15, x=0.5, y=0.3)])
insert(5, 9, "At St Paul's Cathedral, Clement Attlee, aged 82, stumbles on the steps, and the pallbearers almost drop the coffin.",
       [pic(9, CH_F1, zoom=1.5, x=0.5, y=0.5)])
insert(6, 8, "He lies next to his son Doud, who died at the age of three.", [film(8, "pt_grave", 132, 3)])
insert(7, 9, "His tombstone carries only his name, and the years of his birth and death.", [film(9, "al_dg59", 66, 3)])
insert(8, 7, "He is buried at his library, in Independence, Missouri.", [film(7, "al_fdrfun", 426, 3)])
insert(9, 5, "His memoirs wait a decade for the censors, because he refuses to inflate Brezhnev's part in the war.",
       [pic(5, ZH_TOAST, zoom=1.5, x=0.5, y=0.4)])
insert(10, 2, "A month of mourning is declared.", [pic(2, CHIANG_A, zoom=1.3, x=0.5, y=0.3)])


FILMS = {
 "al_fdrfun": {"url": IA + "ARC-39058/ARC-39058.mp4", "mono": True,
               "credit": "United News, April 1945, 'Funeral of President Roosevelt' / 'Harry S. Truman, New President of the U.S.': Office of War Information / NARA 208-UN-151, ARC 39058 (public domain, via Internet Archive)"},
 "al_yalta": {"url": IA + "111-adc-9701/111-adc-9701.mp4", "mono": True, "crop": "720:405:0:38",
              "credit": "The Yalta Conference, February 1945: US Army Signal Corps / NARA 111-ADC-9701 (public domain, via Internet Archive)"},
 "al_big": {"url": IA + "NPC-2656/NPC-2656.mp4", "mono": True, "crop": "496:279:72:0",
            "credit": "Roosevelt, Churchill, De Gaulle, Chiang Kai-shek and Stalin, 1943: Naval Photographic Center / NARA 428-NPC-2656 (public domain, via Internet Archive)"},
 "al_berlin": {"url": IA + "1945-06-14_Allies_Sign_Control_Law_For_Germany/1945-06-14_Allies_Sign_Control_Law_For_Germany.mp4",
               "mono": True, "crop": "640:360:0:60",
               "credit": "Universal Newsreel, 14 June 1945, 'Allies Sign Control Law for Germany' (public domain, via Internet Archive)"},
 "al_mac": {"url": IA + "111-lc-47725/111-lc-47725.mp4", "mono": True, "crop": "720:405:0:38",
            "credit": "Funeral of General of the Army Douglas MacArthur, April 1964: US Army / NARA 111-LC-47725 (public domain, via Internet Archive)"},
 "al_dg59": {"url": IA + "1959-01-12_5th_Republic/1959-01-12_5th_Republic.mp4", "mono": True, "crop": "640:360:0:60",
             "credit": "Universal-International News, 12 January 1959, '5th Republic, New Era Dawns as De Gaulle Invested' (public domain, via Internet Archive)"},
 "nz_reims": {"url": IA + "1945-05-14_Beaten_Nazis_Sign_Historic_Surrender/1945-05-14_Beaten_Nazis_Sign_Historic_Surrender.mp4",
              "mono": True, "crop": "640:360:0:60",
              "credit": "Universal Newsreel, 14 May 1945, 'Beaten Nazis Sign Historic Surrender' (public domain, via Internet Archive)"},
 "pt_fun": {"url": IA + "PattonFuneral/PattonFuneral.mov", "mono": True,
            "credit": "General George S. Patton Jr. Funeral, Heidelberg, December 1945: US Army Signal Corps (public domain, via Internet Archive)"},
 "pt_un46": {"url": IA + "ARC-39096/ARC-39096.mov", "mono": True,
             "credit": "United News, December 1945 / January 1946, 'General Patton Laid to Rest in Luxemburg': OWI / NARA 39096 (public domain, via Internet Archive)"},
 "pt_rhine": {"url": IA + "ADC-3752c/ADC-3752c.mov", "mono": True,
              "credit": "Generals Eisenhower, Bradley, Patton tour the Rhine bridgehead, March 1945: US Army Signal Corps / NARA ADC-3752c (public domain, via Internet Archive)"},
 "pt_grave": {"url": IA + "ADC-6219/ADC-6219.mov", "mono": True,
              "credit": "Eisenhower visits Patton's grave, Luxembourg, September 1946: US Army Signal Corps / NARA ADC-6219 (public domain, via Internet Archive)"},
 "tk_surr": {"url": IA + "ARC-39079/ARC-39079.mp4", "mono": True,
             "credit": "United News, 'Japanese Sign Final Surrender!', September 1945: Office of War Information / NARA 39079 (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "Franklin D. Roosevelt",
 "sources": ["Franklin D. Roosevelt", "George S. Patton", "Joseph Stalin", "Death and state funeral of Joseph Stalin",
             "George Marshall", "Douglas MacArthur", "Winston Churchill", "Death and state funeral of Winston Churchill",
             "Dwight D. Eisenhower", "Charles de Gaulle", "Harry S. Truman", "Georgy Zhukov", "Chiang Kai-shek",
             "Bernard Montgomery"],
 "title": "How Every Major Allied Leader Died",
 "question": "Which leader's death surprised you most, and do you think Stalin died of natural causes?",
 "summary": ("From Roosevelt's last afternoon at Warm Springs and Patton's car crash on a German road to Stalin on the "
             "floor of his dacha, Marshall and MacArthur at Walter Reed, Churchill's Operation Hope Not, Eisenhower's last "
             "words, de Gaulle in front of his television, Truman, Zhukov, Chiang Kai-shek and Montgomery, the last of "
             "them: how every major Allied leader of the Second World War died, told with newsreels, US Army film and "
             "the voices of 1945."),
 "tags": ["Allied leaders", "how they died", "Roosevelt", "Stalin", "Churchill", "Eisenhower", "Patton", "MacArthur",
          "de Gaulle", "Truman", "Zhukov", "Chiang Kai-shek", "Montgomery", "WW2 history", "WW2 documentary"],
 "pronounce": {"Speyer": "Shpy-er", "Heidelberg": "Hi-del-berg", "Kuntsevo": "Koon-tse-vo", "Beria": "Beh-ree-a",
               "Lavrentiy": "La-vren-tee", "Khrushchev": "Kroosh-chov", "Pravda": "Prav-da",
               "Colombey-les-Deux-Églises": "Ko-lom-bay lay Duh Zay-gleez", "Colombey": "Ko-lom-bay",
               "Pompidou": "Pom-pee-doo", "Notre-Dame": "Notr Dahm", "Zhukov": "Zhoo-kov", "Georgy": "Gay-or-gee",
               "Odessa": "O-des-sa", "Urals": "Yoo-rals", "Chiang Kai-shek": "Chang Kai-shek", "Chiang": "Chang",
               "Taipei": "Tie-pay", "Cihu": "Tsuh-hoo", "Mao Zedong": "Mao Dzuh-dong", "Isington": "Iz-ing-ton",
               "Binsted": "Bin-sted", "Alamein": "Ala-main", "Abilene": "A-bi-leen", "Mountbatten": "Mount-bat-ten",
               "Yalta": "Yahl-ta", "Luxembourg": "Luk-sem-burg", "Warm Springs": "Warm Springs"},
 "films": FILMS,
 "period_audio": {
  "fdr": {"file": "United News Funeral of President Roosevelt April 1945.mp3",
          "url": "https://archive.org/details/ARC-39058",
          "speaker": "United News narrator", "date": "APRIL 1945",
          "credit": "United News, 'Funeral of President Roosevelt', April 1945: OWI / NARA 208-UN-151 (public domain, via Internet Archive)",
          "text": "From his beloved second home at Warm Springs, Georgia, the body of Franklin Delano Roosevelt moves on the first stages of his journey to his final resting place.",
          "excerpt": "28-58 s of the newsreel's sound"},
  "truman": {"file": "Truman Address to Congress 16 April 1945.mp3",
             "url": "https://archive.org/details/ARC-39058",
             "speaker": "President Harry S. Truman", "date": "16 APRIL 1945",
             "credit": "President Harry S. Truman before a joint session of Congress, 16 April 1945, in United News, April 1945: OWI / NARA 208-UN-151 (public domain, via Internet Archive)",
             "text": "With great humility, I call upon all Americans to help me keep our nation united in defense of those ideals which have been so eloquently proclaimed by Franklin Roosevelt.",
             "excerpt": "550-580 s of the newsreel's sound"},
  "un": {"file": "United News Patton Laid to Rest December 1945.mp3",
         "url": "https://archive.org/details/ARC-39096",
         "speaker": "United News narrator", "date": "DECEMBER 1945",
         "credit": "United News, 'General Patton Laid to Rest in Luxemburg', December 1945: OWI / NARA 39096 (public domain, via Internet Archive)",
         "text": "...the famous general who survived two wars only to die of injuries received in an automobile accident.",
         "excerpt": "260-330 s of the film's sound"}},
 "pre": [{"dur": 2.8, "film": "al_fdrfun", "from": 34.2, "to": 37.0, "stamp": ["12 APRIL", "1945"], "sfx": "low_rumble"}],
 "tone": [NPG, FDR_WS, TRUMAN, STALIN_P, STALIN45, BERIA, MARSHALL, MAC, MAC_PIPE, CHURCHILL, CH_V, IKE, DG42, DG63,
          ZH_SURR, CHIANG, CHIANG_A, MONTY, P45, NPG],
 "whole": [],
 "trims": {MONTY_NL: [0.03, 0.03, 0.03, 0.06]},
 "thumb": {"file": STALIN_P},
 "cover": {"layout": "split", "file": CHURCHILL, "file2": STALIN_P, "grade": "tone", "grade2": "tone", "x": 0.6, "y": 0.3,
           "x2": 0.5, "y2": 0.28, "plates": "CHURCHILL|STALIN", "words": "HOW THEY DIED", "words_pos": "bottom",
           "text": ["HOW THEY DIED"], "key": ["DIED"], "note": "the fate of every major Allied leader of WW2",
           "variants": [
            {"layout": "nickname", "file": STALIN_P, "grade": "tone", "x": 0.5, "y": 0.28, "sub": "FOUND ON",
             "key": "THE FLOOR", "words": "JOSEPH STALIN · 1953"},
            {"layout": "split", "file": FDR, "file2": IKE59, "grade": "color", "grade2": "color", "x": 0.5, "y": 0.3,
             "x2": 0.5, "y2": 0.3, "plates": "ROOSEVELT|EISENHOWER", "words": "HOW THEY DIED", "key": "", "sub": "",
             "words_pos": "bottom"}]},
 "promos": [
  {"id": "allied_stalin", "chapter": 3,
   "sentences": ["All day, no sound comes from Joseph Stalin's room.",
                 "At about 11 p.m., his housekeeper finally goes in.",
                 "And she finds the Soviet leader: lying on the floor, unconscious."],
   "shots": [film(1, "al_yalta", 130, 3), film(2, "al_yalta", 225, 3), pic(3, STALIN45, zoom=1.3, x=0.5, y=0.28)],
   "top": "THE DEATH|OF STALIN", "key": ["STALIN"],
   "cta": {"kind": "number", "big": "109", "line": "DEAD AT HIS FUNERAL"}, "end": "WHAT HAPPENED TO STALIN?",
   "name": "What Stalin's Housekeeper Found at 11 p.m."},
  {"id": "allied_churchill", "chapter": 5,
   "sentences": ["Winston Churchill's funeral is planned for twelve years.",
                 "The plan has to be rewritten again and again.",
                 "Lord Mountbatten explains why: the pallbearers kept dying."],
   "shots": [pic(1, CHURCHILL, zoom=1.3, x=0.6, y=0.3), pic(2, CH_F1, zoom=1.1), film(3, "al_yalta", 200, 3)],
   "top": "CHURCHILL'S|SECRET FUNERAL", "key": ["CHURCHILL'S"],
   "cta": {"kind": "redacted", "line": "CODE NAME: OPERATION", "hidden": "HOPE NOT"}, "end": "WHY WAS IT REWRITTEN?",
   "name": "Churchill's Funeral Was Planned for 12 Years"}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "allied.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
