"""How Every Major Japanese Leader Died, Dec 15 (docs/plan/schedule.md: Wed 16.12 21:00 London, F5 'How Every X Died',
the sister of 'How Every Major Nazi Leader Died', which Andrii asked for more of on Dec 15): a hand story in the NEW
FORMAT (CLAUDE.md, Nov 23): voice No. 3; the speech after sentence 1 = Sir William Webb, President of the Tokyo
Tribunal, 12 November 1948 ('The accused will be removed from the dock and then returned singly for sentence...',
US Army Signal Corps ADC-7423, NARA 21195: NEW); second voices: Hirohito's broadcast (period/ already), MacArthur on the
Missouri (NARA 2363637: NEW), Maj. Gen. Reynolds sentencing Yamashita (United News ARC-39095: NEW), Webb's verdict on
Tojo (count 54). One open question (why is Tojo still alive? answered in 'The Pistol').
Fates in the order of the deaths: Yamamoto 1943, Nagumo / Kuribayashi / Ushijima 1944-45, Anami / Ugaki / Onishi
15-16 Aug 1945, the surrender, Tojo's pistol and Konoe 1945, Yamashita and Homma 1946, the Tokyo Trial, the seven
hanged 23 Dec 1948, those who walked free (Kishi, Shigemitsu, Togo, Hirohito).
NO bodies, no wounds: 111-adc-9891 156-246 (blood donor, Tojo in bed) and 438-462 NOT used; Warlord newsreel (licence
unclear) NOT used; no execution pictures exist (MacArthur barred photography).
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/japanleaders/research.md.
Run: python tools/stories/japanleaders_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"

YAMA = "Portrait of Yamamoto Isoroku (cropped).jpg"
YAMA_LAST = "Yamamoto last image alive.jpg"
YAMA_ASH = "Yamamoto's ashes on Musashi.jpg"
TOJO_BOW = "Hideki Tojo bows to family members of Admiral Isoroku Yamamoto.jpg"
NAGUMO = "Chuichi Nagumo.jpg"
KURI = "Tadamichi Kuribayashi (cropped).jpg"
USHI = "Mitsuru Ushijima.jpg"
ANAMI = "Korechika Anami.jpg"
ONISHI = "Takijirō Ōnishi (cropped).jpg"
UGAKI = "Admiral Matome Ugaki with Yokosuka D4Y3 before final Kamikaze attack off Okinawa 15 August 1945.jpg"
UGAKI2 = "Imperial Japanese Navy 5th Air Fleet Headquarters.jpg"
KONOE = "Fumimaro Konoe (cropped).jpg"
KONOE_TOJO = "Fumimaro Konoe and Hideki Tōjō 1941-10-20.jpg"
TOJO = "Hideki Tojo Portrait 1941 (3x4 cropped)(2).jpg"
HIROTA = "Kohki Hirota suit cropped.jpg"
MATSUI = "松井 石根.jpg"
DOIHARA = "General Kenji Doihara IJA.jpg"
ITAGAKI = "Seishiro Itagaki (cropped).jpg"
MUTO = "Akira Mutō at the International Military Tribunal for the Far East, January 1947 (cropped).jpg"
YAMASHITA = "Yamashita Tomoyuki.jpg"
YAMASHITA_SURR = "General Yamashita Surrenders.jpg"
YAMASHITA_TRIAL = "Japanese War Crimes Trials. Manila - NARA - 292613.jpg"
HOMMA = "Portrait of General Masaharu Homma, 1943 (cropped).jpg"
HOMMA_SENT = "111-SCA-Album 2919 184.jpg"
TOGO = "Shigenori Tōgō.jpg"
KISHI = "KISHI Nobusuke.jpg"
KISHI_FREE = "Kishi and Sato.jpg"
HIROHITO = "Hirohito in dress uniform (cropped).jpg"
SHIGE_SIGN = "Mamoru Shigemitsu signs the Instrument of Surrender, officially ending the Second World War.jpg"
MAC_SIGN = "Douglas MacArthur signs formal surrender.jpg"
MAC_HIRO = "Macarthur hirohito.jpg"
RADIO = "Japanese civilians listening to the surrender broadcast.jpg"
DOCK = "IMTFE defendants.jpg"
JUDGES = "International-Military-Tribunal-Far-East-11-Judges-July-29-1946.jpg"
TOJO_SENT = "Japanese War Crimes Trials. Manila - NARA - 292614.jpg"
HIROTA_SENT = "Japanese War Crimes Trials. Manila - NARA - 292617.jpg"
OKAWA = "Okawa Shumei in court.jpg"
SUGAMO = "Sugamo-Prison-Tokyo-1949.png"
LAST = "Last writing of Muto, Tojo, Matsui, Doihara.jpg"
IMTFE = "IMTFE.jpg"

WB_SRC = "SIR WILLIAM WEBB · TOKYO TRIBUNAL, 12 NOVEMBER 1948"
EM_SRC = "EMPEROR HIROHITO · RADIO BROADCAST, 15 AUGUST 1945"
MA_SRC = "GENERAL DOUGLAS MACARTHUR · USS MISSOURI, 2 SEPTEMBER 1945"
RE_SRC = "MAJ. GEN. RUSSEL B. REYNOLDS · MANILA, DECEMBER 1945"

M_BOUG = {"places": [{"label": "RABAUL", "lat": -4.2, "lon": 152.18, "side": "red"},
                     {"label": "BOUGAINVILLE", "lat": -6.22, "lon": 155.55, "side": "red"},
                     {"label": "GUADALCANAL", "lat": -9.6, "lon": 160.15, "side": "blue"}],
          "routes": [[0, 1, "red", 0.1], [2, 1, "blue", 0.2]], "pad": 3}
M_ISL = {"places": [{"label": "SAIPAN", "lat": 15.18, "lon": 145.75, "side": "blue"},
                    {"label": "IWO JIMA", "lat": 24.78, "lon": 141.32, "side": "blue"},
                    {"label": "OKINAWA", "lat": 26.33, "lon": 127.8, "side": "blue"},
                    {"label": "TOKYO", "lat": 35.68, "lon": 139.69, "side": "red"}],
         "routes": [[0, 1, "blue", 0.15], [1, 2, "blue", 0.15]], "pad": 4}
M_MANILA = {"places": [{"label": "MANILA", "lat": 14.6, "lon": 120.98, "side": "blue"},
                       {"label": "LOS BAÑOS", "lat": 14.17, "lon": 121.24, "side": "blue"},
                       {"label": "BATAAN", "lat": 14.68, "lon": 120.48, "side": "red"}], "routes": [], "pad": 1.2}
M_ASH = {"places": [{"label": "TOKYO", "lat": 35.68, "lon": 139.69, "side": "red"},
                    {"label": "YOKOHAMA", "lat": 35.44, "lon": 139.64, "side": "red"},
                    {"label": "PACIFIC OCEAN", "lat": 35.3, "lon": 140.3, "side": "blue"}],
         "routes": [[1, 2, "blue", 0.2]], "pad": 0.8}


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d} if not str(f).lower().endswith((".jpg", ".jpeg", ".png"))
                      else {"dur": d, "file": f} for d, f, x in shots]}


def voice(after, src, a, b, source, *shots):
    return {"after": after, "audio": {"src": src, "from": a, "to": b}, "source": source,
            "shots": [({"dur": d, "file": f} if str(f).lower().endswith((".jpg", ".jpeg", ".png"))
                       else {"dur": d, "film": f, "from": x, "to": x + d}) | {"source": source} for d, f, x in shots]}


C = [
 {"title": "", "mode": "action", "sentences": [
  "On 12 November 1948, in Tokyo, an international tribunal finishes reading its judgment on the leaders of wartime Japan.",
  "Seven of them are sentenced to death by hanging.",
  "The most famous of them is Hideki Tojo, Japan's prime minister from 1941 to 1944.",
  "Three years earlier, Tojo tried to make sure he would never face this court. So why is he still alive?",
  "But the first of Japan's war leaders to die is killed in the sky, more than two years before the surrender."],
  "shots": [
   film(1, "tk_dock", 348, 3, stamp=["TOKYO"]),
   film(1, "tk_webb", 60, 3),
   film(2, "tk_dock", 372, 3.5, note="7 DEATH SENTENCES"),
   pic(3, TOJO, reveal=[0.72, 0.26], name="HIDEKI TOJO", role="PRIME MINISTER OF JAPAN, 1941-1944"),
   film(4, "tk_dock", 458, 4),
   film(5, "tk_asia", 240, 3.5)],
  "beats": [voice(1, "webb", 228.8, 238.4, WB_SRC, (4.8, "tk_webb", 300), (4.8, "tk_dock", 18))]},

 {"title": "Operation Vengeance", "mode": "people", "stamp": ["BOUGAINVILLE"], "sentences": [
  "But over Bougainville, on 18 April 1943, sixteen American P-38 fighters are waiting for one airplane.",
  "On board is Admiral Isoroku Yamamoto, the commander of Japan's Combined Fleet.",
  "He is the man who planned the attack on Pearl Harbor.",
  "American code breakers have read the message with his travel plans.",
  "His bomber is shot down, and it crashes in the jungle.",
  "A second bomber falls into the sea, and its passenger, Admiral Matome Ugaki, survives.",
  "A Japanese search party reaches Yamamoto's wreck the next day.",
  "He has been thrown clear of the plane, still upright in his seat under a tree.",
  "His staff cremate his remains, and his ashes return to Tokyo aboard the battleship Musashi.",
  "In Tokyo, Prime Minister Tojo bows low to Yamamoto's family.",
  "Japan gives the admiral a state funeral.",
  "Who fired the fatal shots is still argued about, and most modern historians credit Rex Barber."],
  "shots": [
   {"s": 1, "map": M_BOUG},
   pic(2, YAMA, zoom=1.15, x=0.5, y=0.3, name="ISOROKU YAMAMOTO", role="COMMANDER, COMBINED FLEET"),
   film(3, "tk_asia", 125, 4),
   film(3, "tk_asia", 12, 3),
   film(4, "tk_asia", 66, 3.5),
   pic(5, YAMA_LAST, zoom=1.1),
   film(5, "z_aslito", 226, 3),
   film(6, "fall", 20, 3.5),
   film(7, "tk_asia", 48, 3),
   pic(8, YAMA, zoom=1.6, x=0.5, y=0.25),
   pic(9, YAMA_ASH, zoom=1.1),
   pic(10, TOJO_BOW, zoom=1.1, label="TOKYO · MAY 1943"),
   film(11, "tk_asia", 162, 4),
   film(12, "tk_asia", 270, 4)]},

 {"title": "The Islands", "mode": "action", "stamp": ["SAIPAN"], "sentences": [
  "But by July 1944, the Americans are on Saipan, and the admiral who led the carriers to Pearl Harbor is trapped there.",
  "Admiral Chuichi Nagumo cannot defend his position any longer.",
  "Refusing to be taken captive, he kills himself with a pistol on 6 July 1944.",
  "In February 1945, the Marines land on Iwo Jima.",
  "Its commander, General Tadamichi Kuribayashi, has dug his men deep into the island.",
  "The Marines expect to capture Iwo Jima in five days, but Kuribayashi and his men hold out for 36 days.",
  "Kuribayashi is believed to die leading a night attack, but his body is never identified.",
  "On Okinawa, General Mitsuru Ushijima fights on until June 1945.",
  "One of his officers asks permission to kill himself, and Ushijima refuses.",
  "If you die, he says, there will be no one left who knows the truth about the battle of Okinawa.",
  "In the early hours of 22 June 1945, Ushijima and his chief of staff take their own lives."],
  "shots": [
   {"s": 1, "map": M_ISL},
   film(1, "z_aslito", 236, 3),
   pic(2, NAGUMO, zoom=1.2, x=0.5, y=0.25, name="CHUICHI NAGUMO", role="ADMIRAL"),
   film(3, "z_aslito", 244, 4),
   film(4, "iwo", 236, 4, label="IWO JIMA · FEBRUARY 1945"),
   pic(5, KURI, zoom=1.1, x=0.5, y=0.3, name="TADAMICHI KURIBAYASHI", role="GENERAL, IWO JIMA"),
   film(6, "iwo", 160, 4, note="36 DAYS"),
   film(7, "iwo", 320, 4),
   pic(8, USHI, zoom=1.15, x=0.5, y=0.3, name="MITSURU USHIJIMA", role="GENERAL, OKINAWA"),
   film(8, "flak", 240, 3),
   film(9, "flak", 60, 3.5),
   film(10, "kam", 40, 4),
   film(11, "flak", 196, 4)],
  "beats": [quote(6, "Our ammunition is gone and our water dried up.", "TADAMICHI KURIBAYASHI",
                  "IWO JIMA, MARCH 1945", (3.5, "iwo", 244), (3.0, KURI, 0))]},

 {"title": "The Last Day of the War", "mode": "people", "stamp": ["15 AUGUST", "1945"], "sentences": [
  "But on 15 August 1945, the Emperor's voice is heard on the radio, and Japan learns that it has surrendered.",
  "It is reportedly the first time that ordinary Japanese have heard the voice of their Emperor.",
  "The day before, the war minister, General Korechika Anami, signed the surrender document with the rest of the cabinet.",
  "Early the next morning, Anami commits ritual suicide.",
  "Later that day, Admiral Matome Ugaki poses for pictures beside a dive bomber.",
  "He removes his rank insignia and takes only a short sword, given to him by Admiral Yamamoto.",
  "Then he leads the last of his planes on one final mission against the American ships.",
  "None of them returns.",
  "The next day, Admiral Takijiro Onishi takes his own life.",
  "He is known as the father of the kamikaze.",
  "His note apologises to the approximately 4,000 pilots he had sent to their deaths.",
  "It urges the young to work for rebuilding Japan and for peace among nations."],
  "shots": [
   film(1, "surr", 75, 3),
   pic(2, RADIO, zoom=1.1),
   pic(3, ANAMI, zoom=1.1, x=0.5, y=0.3, name="KORECHIKA ANAMI", role="WAR MINISTER"),
   film(4, "surr", 220, 3.5),
   pic(5, UGAKI, zoom=1.1, name="MATOME UGAKI", role="ADMIRAL, 5TH AIR FLEET"),
   pic(6, UGAKI2, zoom=1.15),
   film(7, "hit", 50, 3.5),
   film(8, "fall", 60, 3.5),
   pic(9, ONISHI, zoom=1.1, x=0.5, y=0.3, name="TAKIJIRO ONISHI", role="ADMIRAL"),
   film(10, "hit", 126, 3),
   film(11, "flak", 100, 3.5, note="4,000 PILOTS"),
   film(12, "japan", 207, 4)],
  "beats": [voice(1, "emperor", 193.6, 200.5, EM_SRC, (3.6, RADIO, 0), (3.5, HIROHITO, 0))]},

 {"title": "Tokyo Bay", "mode": "action", "stamp": ["TOKYO BAY"], "sentences": [
  "But on 2 September 1945, in Tokyo Bay, Japan's leaders sign the surrender aboard the battleship Missouri.",
  "Foreign Minister Mamoru Shigemitsu signs for the government, in a top hat.",
  "General Yoshijiro Umezu signs for the army.",
  "General Douglas MacArthur accepts the surrender for the Allied powers.",
  "Within days, MacArthur orders the arrest of 43 people suspected of war crimes.",
  "One of them is Hideki Tojo."],
  "shots": [
   film(1, "tk_surr", 42, 3.5),
   film(1, "tk_surr", 120, 3.5),
   film(2, "tk_surr", 269, 4, name="MAMORU SHIGEMITSU", role="FOREIGN MINISTER"),
   pic(2, SHIGE_SIGN, zoom=1.1),
   film(3, "tk_surr", 306, 4),
   film(4, "tk_surr", 336, 4),
   pic(4, MAC_SIGN, zoom=1.1),
   film(5, "tk_surr", 492, 4),
   film(6, "tk_dock", 470, 4)],
  "beats": [voice(4, "mac", 24.3, 32.8, MA_SRC, (4.3, "tk_surr", 162), (4.2, "tk_surr", 252))]},

 {"title": "The Pistol", "mode": "people", "stamp": ["11 SEPTEMBER", "1945"], "sentences": [
  "But on 11 September 1945, American soldiers surround Tojo's house.",
  "Tojo shoots himself in the chest with a pistol, but he misses his heart.",
  "As he bleeds, he begins to talk, and two Japanese reporters record his words.",
  "He recovers from his injuries and is moved to Sugamo Prison.",
  "Three months later, the former prime minister Fumimaro Konoe is ordered to the same prison.",
  "Konoe led Japan into its war with China in 1937.",
  "In October 1941, he resigned, and Hideki Tojo replaced him.",
  "The night before Konoe is due at Sugamo, his son searches his room for weapons and poison.",
  "The next morning, 16 December 1945, Konoe takes potassium cyanide."],
  "shots": [
   film(1, "tk_hosp", 474, 4),
   film(2, "tk_hosp", 12, 4, note="HE MISSED"),
   film(2, "tk_hosp", 54, 3),
   film(3, "tk_hosp", 84, 3.5),
   film(4, "tk_hosp", 102, 4),
   pic(4, SUGAMO, zoom=1.1, label="SUGAMO PRISON · TOKYO"),
   pic(5, KONOE, zoom=1.15, x=0.5, y=0.3, name="FUMIMARO KONOE", role="PRIME MINISTER, 1937-1939 AND 1940-1941"),
   film(6, "japan", 264, 4),
   pic(7, KONOE_TOJO, zoom=1.1, label="TOKYO · 20 OCTOBER 1941"),
   pic(8, KONOE, zoom=1.6, x=0.5, y=0.25),
   film(9, "tr_ruins", 104, 4)],
  "beats": [quote(3, "I am very sorry it is taking me so long to die.", "HIDEKI TOJO", "11 SEPTEMBER 1945",
                  (3.5, "tk_hosp", 30), (3.0, "tk_hosp", 60))]},

 {"title": "Manila", "mode": "action", "stamp": ["MANILA"], "sentences": [
  "But the first general to face an American court is tried in Manila, in October 1945.",
  "He is Tomoyuki Yamashita, the Tiger of Malaya.",
  "His conquest of Malaya and Singapore in 70 days made him famous.",
  "Now he is accused of the atrocities of his troops in the Philippines.",
  "In December 1945, the commission gives its verdict.",
  "Yamashita appeals to the Supreme Court of the United States, which declines to review it.",
  "President Truman denies his petition for clemency.",
  "On 23 February 1946, Yamashita is hanged at Los Baños, south of Manila.",
  "General Masaharu Homma is tried in the same city.",
  "His 14th Army invaded the Philippines and carried out the Bataan Death March.",
  "Homma is sentenced to be shot to death with musketry, which is considered more honourable than hanging.",
  "His wife visits Douglas MacArthur to urge a careful review of the case.",
  "On 3 April 1946, Homma is executed by firing squad."],
  "shots": [
   {"s": 1, "map": M_MANILA},
   film(1, "tk_yama", 507, 3),
   pic(2, YAMASHITA, zoom=1.15, x=0.5, y=0.3, name="TOMOYUKI YAMASHITA", role="THE TIGER OF MALAYA"),
   pic(3, YAMASHITA_SURR, zoom=1.2, x=0.5, y=0.4),
   film(4, "tk_yama", 389, 4),
   film(4, "tk_yama", 419, 3),
   film(5, "tk_yama", 455, 4),
   pic(6, YAMASHITA_TRIAL, zoom=1.15, x=0.5, y=0.4),
   film(7, "tk_yama", 548, 4),
   film(8, "tk_yama", 560, 3.5),
   pic(9, HOMMA, zoom=1.15, x=0.5, y=0.3, name="MASAHARU HOMMA", role="GENERAL, 14TH ARMY"),
   film(10, "tk_yama", 431, 3.5),
   pic(11, HOMMA_SENT, zoom=1.2, x=0.5, y=0.45, label="MANILA · 11 FEBRUARY 1946"),
   film(12, "tk_yama", 467, 3.5),
   film(13, "tk_yama", 566, 2.5)],
  "beats": [voice(5, "rey", 34.7, 40.2, RE_SRC, (3.0, "tk_yama", 524), (3.0, "tk_yama", 544))]},

 {"title": "The Tokyo Trial", "mode": "people", "stamp": ["APRIL", "1946"], "sentences": [
  "But the biggest trial of all convenes in Tokyo on 29 April 1946.",
  "Its judges come from eleven nations, and its president is the Australian Sir William Webb.",
  "In the dock sit Tojo and the other leaders of wartime Japan.",
  "One of them, Shumei Okawa, comes to court in pyjamas.",
  "He slaps the head of Hideki Tojo, and he is later found mentally unfit for trial.",
  "Two other defendants, Yosuke Matsuoka and Osami Nagano, die before the verdict.",
  "The trial lasts two and a half years.",
  "In November 1948, Webb reads the judgment on Tojo."],
  "shots": [
   film(1, "tk_tojo", 200, 4),
   pic(2, JUDGES, zoom=1.1),
   film(2, "tk_webb", 100, 3.5, name="SIR WILLIAM WEBB", role="PRESIDENT OF THE TRIBUNAL"),
   pic(3, DOCK, zoom=1.1),
   film(3, "tk_tojo", 352, 3.5),
   pic(4, OKAWA, zoom=1.2, x=0.5, y=0.35, name="SHUMEI OKAWA", role="DEFENDANT"),
   film(5, "tk_tojo", 96, 3.5),
   film(6, "tk_dock", 108, 4),
   film(7, "tk_tojo", 72, 4),
   film(7, "tk_tojo", 584, 3),
   film(8, "tk_webb", 400, 4)],
  "beats": [voice(8, "webb", 14.7, 18.8, WB_SRC, (4.5, "tk_dock", 462))]},

 {"title": "The Verdict", "mode": "people", "stamp": ["12 NOVEMBER", "1948"], "sentences": [
  "But the verdicts are not unanimous, and on 12 November 1948, the last sentences are read.",
  "The judge from India, Radhabinod Pal, holds that every one of the accused must be found not guilty.",
  "Sixteen men are sentenced to life imprisonment.",
  "Shigenori Togo, the foreign minister when the war began, is sentenced to 20 years.",
  "Mamoru Shigemitsu, the man who signed the surrender, gets seven.",
  "And seven men are sentenced to death by hanging.",
  "One of them is Tojo, who listens to his sentence through headphones.",
  "Another is Koki Hirota, a former prime minister, the only civilian among them."],
  "shots": [
   film(1, "tk_webb", 20, 3.5),
   film(2, "tk_webb", 160, 4),
   film(3, "tk_dock", 216, 4),
   pic(4, TOGO, zoom=1.0, name="SHIGENORI TOGO", role="FOREIGN MINISTER, 1941"),
   film(5, "tk_dock", 78, 4),
   film(6, "tk_dock", 162, 4, note="DEATH BY HANGING"),
   pic(7, TOJO_SENT, zoom=1.2, x=0.5, y=0.35),
   pic(8, HIROTA_SENT, zoom=1.2, x=0.5, y=0.35, name="KOKI HIROTA", role="PRIME MINISTER, 1936-1937")]},

 {"title": "Sugamo", "mode": "people", "stamp": ["SUGAMO"], "sentences": [
  "But on the night of 22 December 1948, in Sugamo Prison, four of the condemned men meet in the prison chapel.",
  "As the oldest of the group, General Iwane Matsui is asked to lead three cheers of banzai to the Emperor.",
  "Matsui commanded the army that captured Nanjing in 1937.",
  "Shortly after midnight, the seven are hanged.",
  "With Tojo, Hirota and Matsui die the generals Kenji Doihara, Seishiro Itagaki, Heitaro Kimura and Akira Muto.",
  "MacArthur bars photography of any kind.",
  "That afternoon, a US Army aircraft scatters their ashes over the Pacific Ocean, about thirty miles east of Yokohama.",
  "The fate of Tojo's remains is only made public in 2021."],
  "shots": [
   pic(1, SUGAMO, zoom=1.25, x=0.5, y=0.5),
   pic(1, LAST, zoom=1.0),
   pic(2, MATSUI, zoom=1.15, x=0.5, y=0.3, name="IWANE MATSUI", role="GENERAL"),
   film(3, "tk_dock", 138, 4),
   film(4, "tk_dock", 324, 4),
   pic(5, DOIHARA, zoom=1.0),
   pic(5, ITAGAKI, zoom=1.1, x=0.5, y=0.3),
   pic(5, MUTO, zoom=1.1, x=0.5, y=0.3),
   film(6, "tk_webb", 516, 4),
   {"s": 7, "map": M_ASH},
   film(7, "tk_asia", 125, 3),
   pic(8, TOJO, zoom=1.8, x=0.5, y=0.22)]},

 {"title": "Walking Free", "mode": "people", "stamp": ["DECEMBER", "1948"], "sentences": [
  "But in December 1948, the same month Tojo is hanged, another prisoner walks out of Sugamo: Nobusuke Kishi.",
  "In 1941, Kishi voted in the cabinet for war with the United States and co-signed the declaration of war.",
  "He is never charged or tried.",
  "In 1957, Kishi becomes Prime Minister of Japan.",
  "Togo dies in Sugamo Prison in 1950.",
  "Shigemitsu is paroled the same year, and from 1954 he is Japan's foreign minister again.",
  "He takes the country into the United Nations, which Japan joins as its 80th member in 1956.",
  "The men sentenced to life are paroled between 1952 and 1958.",
  "And the Emperor, in whose name the war was waged, is never prosecuted.",
  "Hirohito reigns until his death, on 7 January 1989.",
  "He outlives his prime minister, Tojo, by forty years."],
  "shots": [
   pic(1, KISHI_FREE, zoom=1.0, label="TOKYO · DECEMBER 1948"),
   pic(2, KISHI, zoom=1.1, x=0.5, y=0.3, name="NOBUSUKE KISHI", role="MINISTER, TOJO CABINET"),
   film(3, "tk_dock", 270, 3.5),
   pic(4, KISHI, zoom=1.6, x=0.5, y=0.25),
   pic(5, TOGO, zoom=1.3, x=0.5, y=0.3),
   film(6, "tk_surr", 274, 4),
   film(7, "tk_surr", 120, 3),
   film(8, "tk_dock", 294, 4),
   pic(9, MAC_HIRO, zoom=1.1, x=0.5, y=0.35, label="TOKYO · 27 SEPTEMBER 1945"),
   pic(10, HIROHITO, zoom=1.15, x=0.5, y=0.3, name="HIROHITO", role="EMPEROR OF JAPAN, 1926-1989"),
   film(11, "tk_dock", 466, 4)]},
]

def insert(k, at, text, shots, n=1):
    """A sentence added after the first draft (check: words, Dec 15): shift chapter k's shots and beats from sentence
    `at` on by n, put the sentence in and add its shots."""
    c = C[k]
    for sh in c["shots"]:
        sh["s"] += n if sh["s"] >= at else 0
    for b in c.get("beats") or []:
        b["after"] += n if b["after"] >= at else 0
    c["sentences"][at - 1:at - 1] = text if isinstance(text, list) else [text]
    c["shots"] = sorted(c["shots"] + shots, key=lambda x: x["s"])


insert(1, 4, "Yet Yamamoto had opposed war against the United States.", [film(4, "tk_asia", 18, 3)])
insert(2, 4, "His son Susumu is killed in battle aboard the destroyer Kishinami five months later.",
       [film(4, "z_aslito", 252, 3)])
insert(5, 4, "He says that he waits for the righteous judgment of history.", [film(4, "tk_hosp", 42, 3)])
insert(6, 7, "Two of its justices dissent.", [film(7, "tk_yama", 395, 3)])
insert(7, 7, "Tojo has already said that it is natural he should bear entire responsibility for the war.",
       [film(7, "tk_tojo", 280, 4)])
insert(7, 10, "The reading of the judgment runs from 4 to 12 November 1948.", [film(10, "tk_webb", 480, 4)])
insert(9, 9, "Yet some of his ashes were stolen from the crematorium, and are buried today at Mount Sangane.",
       [film(9, "tk_dock", 486, 4)])
insert(10, 5, "His grandson, Shinzo Abe, will later serve as prime minister too.", [film(5, "tk_surr", 360, 3)])

FILMS = {
 "tk_webb": {"url": IA + "ADC-7423/ADC-7423.mp4", "mono": True,
             "credit": "War Crimes Trials (Final Session), Tokyo, 12 November 1948: US Army Signal Corps / NARA ADC-7423 (public domain, via Internet Archive)"},
 "tk_dock": {"url": IA + "ADC-7319/ADC-7319.mp4", "mono": True,
             "credit": "War Crimes Trials (Final Session), Tokyo, 8-11 November 1948: US Army Signal Corps / NARA ADC-7319 (public domain, via Internet Archive)"},
 "tk_tojo": {"url": IA + "ADC-6911/ADC-6911.mp4", "mono": True,
             "credit": "Tojo Defense, Tokyo War Crimes Trial, 7 January 1948: US Army Signal Corps / NARA ADC-6911 (public domain, via Internet Archive)"},
 "tk_hosp": {"url": IA + "111-adc-9891/111-adc-9891.mp4", "mono": True,
             "credit": "Ex-Premier Hideki Tojo, 98th Evacuation Hospital, 12 September 1945: US Army Signal Corps / NARA 111-ADC-9891 (public domain, via Internet Archive)"},
 "tk_yama": {"url": IA + "ARC-39095/ARC-39095.mp4", "mono": True,
             "credit": "United News, December 1945 (the Yamashita verdict): Office of War Information / NARA 39095 (public domain, via Internet Archive)"},
 "tk_surr": {"url": IA + "ARC-39079/ARC-39079.mp4", "mono": True,
             "credit": "United News, 'Japanese Sign Final Surrender!', September 1945: Office of War Information / NARA 39079 (public domain, via Internet Archive)"},
 "tk_asia": {"url": IA + "NPC-10127/428-npc-10127%20The%20Great%20Asia%20War%2001-1953.mp4", "mono": True,
             "credit": "'The Great Asia War', captured Japanese film: Naval Photographic Center / NARA 428-NPC-10127 (public domain, via Internet Archive)"},
 "z_aslito": {"url": IA + "NPC-4451/NPC-4451.mov", "mono": True, "crop": "996:560:142:0",
              "credit": "Aslito airfield, Saipan, 1944: Naval Photographic Center film 4451, US National Archives (public domain, via Internet Archive)"},
 "iwo": {"url": IA + "NPC-8708/NPC-8708.mov",
         "credit": "USS Indianapolis (CA-35), Iwo Jima, 1945: Naval Photographic Center film 8708, US National Archives (public domain, via Internet Archive)"},
 "flak": {"url": IA + "NPC-11755/NPC-11755.mov", "mono": True, "crop": "1200:675:40:20",
          "credit": "Kamikaze attacks off Okinawa, 1945: Naval Photographic Center film 11755, US National Archives (public domain, via Internet Archive)"},
 "hit": {"url": IA + "NPC-11705/NPC-11705.mov", "mono": True, "crop": "1200:675:40:20",
         "credit": "Kamikaze attacks, 1945: Naval Photographic Center film 11705, US National Archives (public domain, via Internet Archive)"},
 "fall": {"url": IA + "NPC-7818/NPC-7818.mov", "mono": True, "crop": "996:560:142:0",
          "credit": "Japanese aircraft shot down, 1944-45: Naval Photographic Center film 7818, US National Archives (public domain, via Internet Archive)"},
 "kam": {"url": IA + "NPC-11213/NPC-11213.mov",
         "credit": "Operation Ten-Go, April 1945: Naval Photographic Center film 11213, US National Archives (public domain, via Internet Archive)"},
 "surr": {"url": IA + "gov.archives.arc.39075/gov.archives.arc.39075.mpeg", "mono": True, "crop": "720:360:0:60",
          "credit": "Japan Surrenders (1945): Universal Newsreel / NARA 208-UN-168 (public domain, via Internet Archive)"},
 "japan": {"url": IA + "NPC-4266/NPC-4266.mp4", "mono": True, "crop": "496:279:72:0",
           "credit": "Japan before the war: Naval Photographic Center film 4266, US National Archives (public domain, via Internet Archive)"},
 "tr_ruins": {"url": IA + "NPC-14671/NPC-14671.mp4", "mono": True,
              "credit": "Tokyo, September 1945: Naval Photographic Center film 14671, US National Archives (public domain, via Internet Archive)"},
}

STORY = {
 "priority": 10, "format": "story", "voice": "andrii", "intro_beats": True,
 "topic": "International Military Tribunal for the Far East",
 "sources": ["International Military Tribunal for the Far East", "Hideki Tojo", "Isoroku Yamamoto", "Operation Vengeance",
             "Chūichi Nagumo", "Tadamichi Kuribayashi", "Mitsuru Ushijima", "Korechika Anami", "Matome Ugaki",
             "Takijirō Ōnishi", "Hirohito surrender broadcast", "Surrender of Japan", "Fumimaro Konoe",
             "Tomoyuki Yamashita", "Masaharu Homma", "Shūmei Ōkawa", "Yōsuke Matsuoka", "Osami Nagano",
             "William Webb (judge)", "Radhabinod Pal", "Shigenori Tōgō", "Mamoru Shigemitsu", "Kōki Hirota",
             "Iwane Matsui", "Sugamo Prison", "Nobusuke Kishi", "Hirohito", "Yoshijirō Umezu"],
 "title": "How Every Major Japanese Leader Died",
 "question": "Which of these fates surprised you most, and who do you think escaped justice?",
 "summary": ("From Yamamoto shot down over Bougainville in 1943 to Nagumo, Kuribayashi and Ushijima on the islands, the "
             "last day of the war, Tojo's failed pistol shot, Konoe's poison, Yamashita and Homma in Manila, the Tokyo "
             "Trial, the seven men hanged at Sugamo and the ones who walked free: how every major Japanese leader of "
             "World War II died, told with US Army film, United News newsreels and the recordings of Sir William Webb, "
             "General MacArthur and the Yamashita verdict."),
 "tags": ["Japanese leaders", "how they died", "Tokyo trial", "Hideki Tojo", "Yamamoto", "Yamashita", "Homma",
          "Kuribayashi", "Hirohito", "Sugamo Prison", "Konoe", "Kishi", "WW2 history", "WW2 documentary", "world war 2"],
 "pronounce": {"Tojo": "Toe-joe", "Yamamoto": "Ya-ma-mo-to", "Isoroku": "Ee-so-ro-koo", "Bougainville": "Boo-gan-veel",
               "Ugaki": "Oo-ga-kee", "Matome": "Ma-to-meh", "Musashi": "Moo-sa-shee", "Nagumo": "Na-goo-mo",
               "Chuichi": "Choo-ee-chee", "Saipan": "Sigh-pan", "Kuribayashi": "Koo-ree-ba-ya-shee",
               "Tadamichi": "Ta-da-mee-chee", "Iwo Jima": "Ee-wo Jee-ma", "Ushijima": "Oo-shee-jee-ma",
               "Mitsuru": "Mee-tsoo-roo", "Anami": "A-na-mee", "Korechika": "Ko-reh-chee-ka", "Onishi": "O-nee-shee",
               "Takijiro": "Ta-kee-jee-ro", "kamikaze": "ka-mee-ka-zee", "Shigemitsu": "Shee-geh-mee-tsoo",
               "Mamoru": "Ma-mo-roo", "Umezu": "Oo-meh-zoo", "Yoshijiro": "Yo-shee-jee-ro", "Sugamo": "Soo-ga-mo",
               "Konoe": "Ko-no-eh", "Fumimaro": "Foo-mee-ma-ro", "Yamashita": "Ya-ma-shee-ta",
               "Tomoyuki": "To-mo-yoo-kee", "Malaya": "Ma-lay-a", "Baños": "Ban-yos", "Homma": "Hom-ma",
               "Masaharu": "Ma-sa-ha-roo", "Bataan": "Ba-tan", "musketry": "mus-ke-tree", "Shumei": "Shoo-meh",
               "Okawa": "O-ka-wa", "Yosuke": "Yo-soo-keh", "Matsuoka": "Ma-tsoo-o-ka", "Osami": "O-sa-mee",
               "Nagano": "Na-ga-no", "Radhabinod": "Ra-dha-bee-nod", "Pal": "Pahl", "Shigenori": "Shee-geh-no-ree",
               "Togo": "To-go", "Koki": "Ko-kee", "Hirota": "Hee-ro-ta", "Iwane": "Ee-wa-neh", "Matsui": "Ma-tsoo-ee",
               "banzai": "ban-zai", "Nanjing": "Nan-jing", "Kenji": "Ken-jee", "Doihara": "Doy-ha-ra",
               "Seishiro": "Say-shee-ro", "Itagaki": "Ee-ta-ga-kee", "Heitaro": "Hay-ta-ro", "Kimura": "Kee-moo-ra",
               "Akira": "A-kee-ra", "Muto": "Moo-to", "Yokohama": "Yo-ko-ha-ma", "Nobusuke": "No-boo-soo-keh",
               "Kishi": "Kee-shee", "Susumu": "Soo-soo-moo", "Kishinami": "Kee-shee-na-mee", "Sangane": "San-ga-neh", "Shinzo": "Shin-zo", "Hirohito": "Hee-ro-hee-to", "Okinawa": "O-kee-na-wa"},
 "films": FILMS,
 "period_audio": {
  "webb": {"file": "Webb Tokyo Tribunal 12 November 1948.mp3",
           "url": "https://archive.org/details/ADC-7423",
           "speaker": "Sir William Webb", "date": "12 NOVEMBER 1948",
           "credit": "Sir William Webb, President of the International Military Tribunal for the Far East, reads the judgment, Tokyo, 12 November 1948: US Army Signal Corps / NARA ADC-7423 (public domain, via Internet Archive)",
           "text": "The accused will be removed from the dock and then returned singly for sentence, in the order in which their names appear in the title of the indictment.",
           "excerpt": "250-500 s of the reel's sound, loudness normalised"},
  "emperor": {"file": "Imperial Rescript on the Termination of the War.ogg",
              "url": "https://upload.wikimedia.org/wikipedia/commons/4/42/Imperial_Rescript_on_the_Termination_of_the_War.ogg",
              "speaker": "Emperor Hirohito", "date": "15 AUGUST 1945",
              "credit": "Emperor Hirohito, Imperial Rescript on the Termination of the War, radio broadcast of 15 August 1945 (public domain, Wikimedia Commons)",
              "text": "Enduring the unendurable and suffering what is insufferable."},
  "mac": {"file": "MacArthur USS Missouri 2 September 1945.mp3",
          "url": "https://archive.org/details/TheSurrenderOfJapan09-01-1945",
          "speaker": "General Douglas MacArthur", "date": "2 SEPTEMBER 1945",
          "credit": "General Douglas MacArthur at the surrender ceremony aboard USS Missouri, 2 September 1945: radio pool recording, NARA 2363637 (public domain, via Internet Archive)",
          "text": "...that from this solemn occasion a better world shall emerge out of the blood and carnage of the past.",
          "excerpt": "280-400 s of the recording, loudness normalised"},
  "rey": {"file": "Reynolds Yamashita sentence December 1945.mp3",
          "url": "https://archive.org/details/ARC-39095",
          "speaker": "Maj. Gen. Russel B. Reynolds", "date": "DECEMBER 1945",
          "credit": "Maj. Gen. Russel B. Reynolds pronounces the verdict on General Yamashita, Manila, December 1945: United News, Office of War Information / NARA 39095 (public domain, via Internet Archive)",
          "text": "...the commission finds you guilty as charged and sentences you to death by hanging.",
          "excerpt": "500-560 s of the newsreel's sound, loudness normalised"}},
 "pre": [{"dur": 2.8, "film": "tk_webb", "from": 30, "to": 32.8, "stamp": ["12 NOVEMBER", "1948"], "sfx": "low_rumble"}],
 "tone": [YAMA, NAGUMO, KURI, USHI, ANAMI, ONISHI, KONOE, TOJO, HIROTA, MATSUI, DOIHARA, ITAGAKI, YAMASHITA, HOMMA,
          TOGO, KISHI, HIROHITO],
 "whole": [LAST, TOGO, DOIHARA, KISHI_FREE],
 "trims": {YAMASHITA_TRIAL: [0.0, 0.0, 0.0, 0.06], TOJO_SENT: [0.0, 0.0, 0.0, 0.06],
           HIROTA_SENT: [0.0, 0.0, 0.0, 0.06], HOMMA_SENT: [0.03, 0.03, 0.03, 0.03], ANAMI: [0.0, 0.0, 0.0, 0.08]},
 "thumb": {"file": TOJO},
 "cover": {"layout": "split", "file": TOJO, "file2": YAMA, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.3,
           "x2": 0.5, "y2": 0.3, "plates": "TOJO|YAMAMOTO", "words": "HOW THEY DIED", "words_pos": "bottom",
           "text": ["HOW THEY DIED"], "key": ["DIED"], "note": "the fate of every major Japanese leader of WW2",
           "variants": [
            {"layout": "nickname", "file": TOJO, "grade": "tone", "x": 0.5, "y": 0.35, "sub": "THE BULLET THAT",
             "key": "MISSED", "words": "HIDEKI TOJO · 1945"},
            {"layout": "split", "file": YAMASHITA, "file2": HIROHITO, "grade": "tone", "grade2": "tone", "x": 0.5,
             "y": 0.3, "x2": 0.5, "y2": 0.3, "plates": "YAMASHITA|HIROHITO", "words": "HOW THEY DIED", "key": "",
             "sub": "", "words_pos": "bottom"}]},
 "promos": [
  {"id": "japanleaders_tojo", "chapter": 5,
   "sentences": ["American soldiers surround the house of Japan's wartime prime minister.",
                 "Hideki Tojo fires a pistol into his own chest.",
                 "But the bullet has one problem: it misses his heart."],
   "shots": [film(1, "tk_hosp", 474, 4), pic(2, TOJO, zoom=1.3, x=0.5, y=0.28), film(3, "tk_hosp", 12, 3)],
   "top": "TOJO'S LAST|ESCAPE", "key": ["TOJO'S"],
   "cta": {"kind": "redacted", "line": "THE BULLET", "hidden": "MISSED"}, "end": "WHAT HAPPENED NEXT?",
   "name": "Tojo Tried to Escape the Trial. The Bullet Missed."},
  {"id": "japanleaders_kishi", "chapter": 10,
   "sentences": ["He co-signed Japan's declaration of war in 1941.",
                 "He sat in Sugamo Prison while Tojo was hanged.",
                 "Nine years later, Nobusuke Kishi becomes: Prime Minister of Japan."],
   "shots": [pic(1, KISHI, zoom=1.2, x=0.5, y=0.3), pic(2, SUGAMO, zoom=1.2), pic(3, KISHI_FREE, zoom=1.0)],
   "top": "FROM PRISON|TO POWER", "key": ["POWER"],
   "cta": {"kind": "number", "big": "1957", "line": "FROM PRISON TO WHAT?"}, "end": "HOW DID HE DO IT?",
   "name": "He Signed Japan's Declaration of War. Then He Became Prime Minister."}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "japanleaders.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
