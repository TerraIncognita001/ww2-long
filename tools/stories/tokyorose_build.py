"""Tokyo Rose / Iva Toguri, Dec 4 (Andrii, Dec 4: 'роби всі відео на власний вибір'; docs/plan/topics.md: format F4
'What Happened to X After the War', genre 3; Sat 5.12 02:00 London): a hand story in the NEW FORMAT (CLAUDE.md, Nov 23):
voice No. 3, Iva Toguri's OWN voice (US Army Signal Corps film ADC-5331, 20 Sept 1945, a re-creation of her broadcast
for the Army cameras: 'I left America in July of 1941 to visit a sick aunt...') as the speech after sentence 1; one open
question (how does an American who never used the name go to prison for it? answered in 'The Trial' + 'The Witnesses').
Facts: the Wikipedia articles of STORY['sources'] (whole, sources/*.txt). Research: work/tokyorose/research.md.
Films: US Army ADC-5331 (her at the microphone), US Navy NPC-14669 (sailors talk to her, 9 Sept 1945), US Army
111-ADC-9898 (Oct 1945), US Navy NPC-14671 (Tokyo ruins, Sept 1945), 'Voice of Truth' (US Treasury 1945, staged GIs at
a radio), plus films already used in atomic / b29 / pearl_harbor.
Run: python tools/stories/tokyorose_build.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IA = "https://archive.org/download/"
WO = "(public domain, via Internet Archive)"


def films_from(story, *keys):
    d = json.loads((ROOT / "stories" / "long" / f"{story}.json").read_text(encoding="utf-8"))
    return {k: d["films"][k] for k in keys}


INTERVIEW = 'Correspondents interview "Tokyo Rose" Iva Toguri, American-born Japanese HD-SN-99-02967.jpg'
INTERVIEW2 = 'Correspondents interview "Tokyo Rose." Iva Toguri, American-born Japanese. - NARA - 520994.tif'
MUG = "Iva Ikuko Toguri D'Aquino 04.jpg"
COAT = "Iva Ikuko Toguri D'Aquino 01.jpg"
FBI = "FBI file of Iva Ikuko Toguri D'Aquino.jpg"
CAMPBELL = "Letter from Alexander M. Campbell, Assistant Attorney General, to Frank J. Hennessy, U.S. Attorney for the Northern... - NARA - 296668.jpg"
COLLINS_L = "Letter from Wayne Collins, attorney for the defense, to Tom DeWolfe, Special Assistant to the Attorney General, et al. - NARA - 296670.jpg"
COUSENS = "CaptainCharlesCousensInUniform.jpg"
WINCHELL = "Walter Winchell circa 1932.jpg"
FORD = "Official portrait of President Gerald R. Ford (February 25, 1976).jpg"
NHK = "Tokyo hoso kaikan.jpeg"
SUGAMO = "Sugamo-Prison-Tokyo-1949.png"
SUGAMO2 = "Sugamo Prison.JPG"

T_SRC = "IVA TOGURI · RE-CREATED FOR U.S. ARMY CAMERAS, TOKYO, 20 SEPTEMBER 1945"


def film(s, key, x, n=4, **k):
    return {"s": s, "film": key, "from": x, "to": x + n, **k}


def pic(s, f, **k):
    return {"s": s, "file": f, **k}


def quote(after, text, name, role, *shots):
    return {"after": after, "quote": {"text": text, "name": name, "role": role},
            "shots": [{"dur": d, "film": f, "from": x, "to": x + d} if not str(f).lower().endswith((".jpg", ".jpeg", ".tif", ".png"))
                      else {"dur": d, "file": f} for d, f, x in shots]}


C = [
 {"title": "", "mode": "people", "sentences": [
  "In September 1945, in Tokyo, American sailors crowd around a young woman they believe is Tokyo Rose.",
  "For the Allied troops of the Pacific, Tokyo Rose is the voice of Japanese propaganda radio.",
  "But this woman is Iva Toguri, an American born in Los Angeles, and she never once called herself Tokyo Rose.",
  "Four years later, she is convicted of treason. So how does an American go to prison for a name she never used?",
  "And it all begins with a trip to visit a sick aunt."],
  "shots": [
   film(1, "tr_14669", 36, 3, stamp=["TOKYO"]),
   film(1, "tr_14669", 64, 3),
   film(2, "tr_truth", 40, 3),
   film(2, "tr_truth", 60, 2.5),
   film(3, "tr_9898", 12, 4, name="IVA TOGURI", role="BORN IN LOS ANGELES, 4 JULY 1916"),
   pic(4, MUG, zoom=1.0, note="TREASON"),
   film(4, "tr_5331", 560, 3),
   film(5, "tr_truth", 10.5, 4)],
  "beats": [{"after": 1, "audio": {"src": "toguri", "from": 138.5, "to": 147.6}, "source": T_SRC, "shots": [
   {"dur": 4.6, "film": "tr_5331", "from": 352, "to": 356.6, "source": T_SRC},
   {"dur": 4.5, "film": "tr_5331", "from": 600, "to": 604.5, "source": T_SRC}]}]},

 {"title": "Stranded", "mode": "people", "stamp": ["LOS ANGELES"], "sentences": [
  "But on 5 July 1941, Iva Toguri sails from Los Angeles for Japan.",
  "She is the daughter of Japanese immigrants, a former Girl Scout, raised as a Christian.",
  "Her father, Jun Toguri, came to America in 1899, and her mother, Fumi, in 1913.",
  "She has a degree in zoology from the University of California, and she wants to be a doctor.",
  "She goes to visit family, and to care for an ailing aunt.",
  "She has no passport, only a Certificate of Identification from the State Department.",
  "In August, she applies for a passport, because she wants to go home.",
  "Then comes Pearl Harbor.",
  "In 1942, the State Department refuses to certify her citizenship, and she is stranded.",
  "She cannot read Japanese, and she speaks it, as one account puts it, spottily.",
  "Her parents in America are sent to internment camps in Arizona.",
  "The Japanese government presses her to renounce her American citizenship.",
  "She refuses.",
  "So she is declared an enemy alien, and refused a war ration card.",
  "She is harassed by her neighbours, and by the authorities.",
  "To live, she works as a typist at a Japanese news agency, and then at Radio Tokyo."],
  "shots": [
   film(1, "tr_truth", 12, 4),
   pic(2, COAT, zoom=1.0, x=0.5, y=0.3),
   film(3, "tr_truth", 20, 4),
   film(4, "tr_14669", 140, 4),
   film(5, "tr_ruins", 104, 4),
   pic(6, FBI, card=True),
   film(7, "tr_14669", 412, 4),
   film(8, "japan", 207, 3),
   film(8, "japan", 264, 3),
   film(9, "tr_14669", 440, 4),
   film(10, "tr_9898", 44, 4),
   film(11, "tr_truth", 92, 3),
   film(12, "japan", 444, 4),
   film(13, "tr_9898", 56, 3),
   film(14, "tr_ruins", 144, 4),
   film(15, "tr_ruins", 248, 4),
   pic(16, NHK, zoom=1.1, x=0.5, y=0.5, note="RADIO TOKYO"),
   film(16, "tr_5331", 20, 3)]},

 {"title": "The Zero Hour", "mode": "people", "stamp": ["NOVEMBER 1943"], "sentences": [
  "But in November 1943, Radio Tokyo chooses her to host part of a propaganda show, The Zero Hour.",
  "Its producer is a prisoner of war, the Australian Major Charles Cousens, captured at the fall of Singapore.",
  "He and an American captain, Wallace Ince, are forced to work on Japanese radio.",
  "She already knows them: she has risked her life smuggling food into their prison camp.",
  "She refuses to broadcast anything against America.",
  "Cousens and Ince promise that their scripts will never make her say it.",
  "They keep their word, and together they try to make a farce of the show.",
  "She plays American music, performs in comedy sketches, and speaks on air for two or three minutes.",
  "She calls her listeners my fellow orphans, and herself Ann, for Announcer, and later Orphan Annie, after the comic strip.",
  "She earns 150 yen a month, about seven dollars, and uses some of it to feed prisoners.",
  "She hosts about 340 broadcasts.",
  "And at no time does she call herself Tokyo Rose.",
  "That name is already in use by the summer of 1943, months before her first show.",
  "It is what the troops call every woman on Japanese propaganda radio.",
  "And one soldier will remember: lots of us thought she was on our side all along.",
  "In April 1945, she marries Felipe D'Aquino, a Portuguese citizen she met at the station.",
  "The Zero Hour is a seventy-five-minute show of skits, news reports and popular American music, made to demoralise Allied troops.",
  "But Japanese propaganda officials have little feel for its nuance and double meanings.",
  "In Sydney, the manager of Cousens' old radio station hears his voice on Japanese radio.",
  "In a study made in 1968, most of the men who heard the show knew it was propaganda, and fewer than one in ten felt demoralised."],
  "shots": [
   film(1, "tr_5331", 8, 4),
   pic(2, COUSENS, zoom=1.0, x=0.5, y=0.35, name="CHARLES COUSENS", role="AUSTRALIAN MAJOR, PRISONER OF WAR"),
   film(3, "tr_5331", 272, 4),
   film(4, "tr_ruins", 320, 4),
   film(5, "tr_5331", 340, 4),
   film(6, "tr_5331", 284, 4),
   film(7, "tr_5331", 100, 4),
   film(8, "tr_5331", 372, 4),
   film(9, "tr_5331", 420, 4),
   film(10, "tr_5331", 448, 4, note="150 YEN A MONTH"),
   film(11, "tr_5331", 140, 4),
   film(12, "tr_5331", 480, 4),
   film(13, "tr_truth", 76, 4),
   film(14, "tr_truth", 100, 4),
   film(15, "tr_truth", 140, 4),
   film(16, "tr_14669", 508, 4),
   film(17, "tr_5331", 40, 4),
   film(18, "tr_5331", 310, 4),
   pic(19, COUSENS, zoom=1.3, x=0.5, y=0.3),
   film(20, "tr_truth", 172, 4)],
  "beats": [quote(19, "If it is Cousens, he is clearly letting us know that he is being compelled to say these things.",
         "HAROLD HORNER", "MANAGER, RADIO 2GB, SYDNEY", (4.5, "tr_5331", 276), (4.5, "tr_5331", 316)),
            {"after": 9, "audio": {"src": "toguri", "from": 7.5, "to": 13.0},
             "source": "IVA TOGURI · 'ORPHAN ANN OF RADIO TOKYO' · RE-CREATED FOR U.S. ARMY CAMERAS, 1945",
             "shots": [{"dur": 5.5, "film": "tr_5331", "from": 396, "to": 401.5}]}]},

 {"title": "The Interview", "mode": "people", "stamp": ["1945"], "sentences": [
  "But in 1945, after Japan's surrender, two American reporters come looking for Tokyo Rose.",
  "Harry Brundidge of Cosmopolitan magazine and Clark Lee of the International News Service offer two thousand dollars for an exclusive interview.",
  "In occupied Japan, that is a year's wages.",
  "She needs the money, and she still wants to go home, so she says yes.",
  "Instead, she is arrested.",
  "Brundidge never pays, and tries to sell his transcript of the interview as her confession.",
  "She spends a year in prison.",
  "Neither the FBI nor General MacArthur's staff finds any evidence that she helped Japan.",
  "The prisoners of war who wrote her scripts say she did nothing wrong.",
  "Justice Department officials agree that her broadcasts were innocuous, and she is released.",
  "She asks to return to America, to have her child born on American soil.",
  "But the radio star Walter Winchell and the American Legion lobby relentlessly for a trial.",
  "Her baby is born in Japan, and dies shortly after.",
  "Then the U.S. military arrests her again.",
  "On 25 September 1948, she is brought to San Francisco to stand trial.",
  "Behind it is an FBI investigation of some five years.",
  "It interviews hundreds of veterans of the South Pacific, and turns up recordings of her broadcasts."],
  "shots": [
   film(1, "surr", 60, 4),
   pic(2, INTERVIEW, zoom=1.2, x=0.45, y=0.45),
   film(3, "tr_ruins", 268, 4),
   film(4, "tr_14669", 160, 4),
   pic(5, MUG, zoom=1.15, x=0.5, y=0.4),
   pic(6, INTERVIEW2, zoom=1.4, x=0.4, y=0.55),
   pic(7, SUGAMO2, zoom=1.0),
   pic(8, SUGAMO, zoom=1.1),
   film(9, "tr_5331", 300, 4),
   film(10, "tr_14669", 480, 4),
   film(11, "tr_9898", 24, 4),
   pic(12, WINCHELL, zoom=1.1, x=0.5, y=0.5, name="WALTER WINCHELL", role="COLUMNIST AND RADIO HOST"),
   film(13, "tr_ruins", 230, 4),
   pic(14, COAT, zoom=1.25, x=0.5, y=0.35),
   film(15, "tr_truth", 16, 4),
   pic(16, FBI, zoom=1.5, x=0.5, y=0.3),
   film(17, "tr_truth", 116, 4)]},

 {"title": "The Trial", "mode": "people", "stamp": ["SAN FRANCISCO"], "sentences": [
  "But on 5 July 1949, in San Francisco, the United States puts her on trial for treason.",
  "The charge is adhering to, and giving aid and comfort to, the Imperial Government of Japan.",
  "The indictment lists eight overt acts of treason.",
  "Even that indictment was hard to get.",
  "The prosecutor, Tom DeWolfe, complains that he had to make a fourth of July speech to the grand jury to obtain it.",
  "Then a government witness, Hiromu Yagi, admits that his grand jury testimony was perjured.",
  "Neither he nor the reporter Brundidge testifies at the trial, and Brundidge is never prosecuted.",
  "The grand jurors had been skeptical of the government's case from the start.",
  "Her lawyer is Wayne Collins, a champion of Japanese-American rights.",
  "One defence witness is Charles Cousens, who was himself acquitted of treason in Australia.",
  "It is the costliest and longest trial in American history at the time.",
  "On 29 September 1949, the jury finds her guilty, on just one count.",
  "A single act, on a day nobody can name.",
  "Her lawyer, Wayne Collins, has three words for the verdict.",
  "She is fined ten thousand dollars, given ten years in prison, and stripped of her citizenship.",
  "In the press, the San Francisco Chronicle calls Tokyo Rose the Mata Hari of radio.",
  "And Iva Toguri becomes the seventh person in U.S. history to be convicted of treason."],
  "shots": [
   pic(1, CAMPBELL, card=True),
   pic(2, FBI, zoom=1.3, x=0.5, y=0.4),
   film(3, "tr_14669", 520, 4, note="8 OVERT ACTS"),
   pic(4, COLLINS_L, card=True),
   film(5, "tr_14669", 300, 4),
   film(6, "tr_14669", 340, 4),
   film(7, "tr_5331", 600, 4),
   film(8, "tr_14669", 100, 4),
   film(9, "tr_14669", 548, 4, name="WAYNE COLLINS", role="HER DEFENCE LAWYER"),
   pic(10, COUSENS, zoom=1.2, x=0.5, y=0.4),
   film(11, "tr_14669", 452, 4),
   film(12, "tr_9898", 32, 4, stamp=["GUILTY"]),
   film(13, "tr_5331", 620, 4),
   film(14, "tr_5331", 576, 3),
   film(15, "tr_9898", 64, 4, note="10 YEARS"),
   pic(16, INTERVIEW2, zoom=1.0),
   film(17, "tr_5331", 612, 4)],
  "beats": [
   quote(12, "That on a day during October, 1944, the exact date being to the Grand Jurors unknown, said defendant, at Tokyo, Japan, in a broadcasting studio of The Broadcasting Corporation of Japan, did speak into a microphone concerning the loss of ships.",
         "COUNT VI", "THE ONE COUNT OF EIGHT SHE WAS FOUND GUILTY OF", (5, "tr_5331", 360), (5, "tr_5331", 430), (4, "tr_5331", 470)),
   quote(14, "Guilty without evidence", "WAYNE COLLINS", "HER LAWYER, ON THE VERDICT", (4, "tr_9898", 8))]},

 {"title": "Alderson", "mode": "people", "stamp": ["WEST VIRGINIA"], "sentences": [
  "But the verdict is not the end: she is sent to the Federal Reformatory for Women at Alderson, West Virginia.",
  "She serves six years and two months.",
  "On 28 January 1956, she is paroled, and moves to Chicago.",
  "She works in her family's Japanese marketplace.",
  "Her husband Felipe is repeatedly denied admission into the United States.",
  "In 1980, she reluctantly divorces him.",
  "Meanwhile, in 1946, an American studio had made a film called Tokyo Rose, a heavily fictionalized villain who looked like her.",
  "For years, that is the Tokyo Rose most Americans remember.",
  "Charles Cousens, the prisoner who wrote her scripts, is back at his Sydney radio station by 1947.",
  "And the family store in Chicago stays open for 65 years, until 2013."],
  "shots": [
   pic(1, SUGAMO, zoom=1.4, x=0.6, y=0.5),
   film(2, "tr_14669", 424, 4, note="6 YEARS"),
   film(3, "tr_truth", 200, 4),
   film(4, "tr_14669", 560, 4),
   film(5, "tr_14669", 192, 4),
   film(6, "tr_5331", 630, 4),
   film(7, "tr_truth", 212, 4),
   film(8, "tr_truth", 128, 4),
   pic(9, COUSENS, zoom=1.0),
   film(10, "tr_ruins", 336, 4)]},

 {"title": "The Witnesses", "mode": "people", "stamp": ["CHICAGO"], "sentences": [
  "But in 1976, a Chicago Tribune reporter, Ron Yates, tracks down the two key witnesses of her trial.",
  "Kenkichi Oki and George Mitsushio gave the most damaging testimony against her.",
  "Now they say they lied.",
  "They say the FBI and the U.S. occupation police coached them for over two months on what to say on the stand.",
  "And that they were threatened with treason trials themselves if they did not cooperate.",
  "Then Morley Safer tells the story on 60 Minutes, years after Bill Kurtis first told it on CBS in 1969.",
  "Both houses of the California legislature vote unanimously to support a pardon.",
  "So do the Japanese American Citizens League, and Senator S. I. Hayakawa.",
  "On 19 January 1977, his last full day in office, President Gerald Ford grants her a full and unconditional pardon.",
  "It restores her American citizenship.",
  "It is the first full and unconditional presidential pardon ever granted in a treason conviction.",
  "The pardon is based on the witnesses' confessions, and on the earlier problems with the indictment, the trial and the conviction."],
  "shots": [
   film(1, "tr_14669", 0, 4),
   film(2, "tr_14669", 228, 4),
   film(3, "tr_14669", 252, 3),
   pic(4, INTERVIEW, zoom=1.6, x=0.35, y=0.55, note="2 MONTHS"),
   film(5, "tr_14669", 380, 4),
   film(6, "tr_9898", 40, 4),
   film(7, "tr_14669", 260, 4),
   film(8, "tr_truth", 116, 4),
   pic(9, FORD, zoom=1.15, x=0.5, y=0.35, name="GERALD R. FORD", role="PRESIDENT OF THE UNITED STATES"),
   film(10, "tr_9898", 20, 4),
   pic(11, FORD, zoom=1.0),
   pic(12, CAMPBELL, zoom=1.4, x=0.5, y=0.35)]},

 {"title": "Orphan Ann", "mode": "people", "stamp": ["2006"], "sentences": [
  "But the last word belongs to the veterans: in January 2006, the World War II Veterans Committee gives her its citizenship award.",
  "One biographer says it was the most memorable day of her life.",
  "On 26 September 2006, she dies in Chicago, at the age of 90.",
  "The FBI now calls Tokyo Rose mythical.",
  "She is buried at Montrose Cemetery, in Chicago.",
  "There was never one Tokyo Rose on the radio.",
  "There was only an American who would not give up her citizenship, and lost it for a sentence nobody could date."],
  "shots": [
   film(1, "tr_14669", 516, 4),
   film(2, "tr_9898", 48, 4),
   film(3, "tr_5331", 608, 4),
   film(4, "tr_truth", 204, 3),
   film(5, "tr_14669", 566, 3),
   film(6, "tr_5331", 12, 4),
   film(7, "tr_5331", 552, 4)],
  "beats": [
   quote(1, "her indomitable spirit, love of country, and the example of courage she has given her fellow Americans",
         "WORLD WAR II VETERANS COMMITTEE", "CITIZENSHIP AWARD, 15 JANUARY 2006", (4.5, "tr_14669", 536), (4, "tr_9898", 28))]},
]

FILMS = {
 "tr_5331": {"url": IA + "ADC-5331/111-ADC-5331%20Tokyo%20Rose%20Tokyo%20Japan%2009-20-1945.mp4", "mono": True,
             "credit": "'Tokyo Rose', Tokyo, 20 September 1945 (re-created broadcast): US Army Signal Corps / NARA 111-ADC-5331 " + WO},
 "tr_14669": {"url": IA + "NPC-14669/428-npc-14669%20Interviews%20Of%20Tokyo%20Rose%2009-09-1945.mp4", "mono": True,
              "credit": "Interviews of Tokyo Rose, 9 September 1945: US Navy / NARA 428-NPC-14669 " + WO},
 "tr_9898": {"url": IA + "111-adc-9898/111-adc-9898.mp4", "mono": True,
             "credit": "'Tokyo Rose', 23 October 1945: US Army / NARA 111-ADC-9898 " + WO},
 "tr_ruins": {"url": IA + "NPC-14671/NPC-14671.mp4", "mono": True,
              "credit": "Ruins in Tokyo, September 1945: US Navy / NARA 428-NPC-14671 " + WO},
 "tr_truth": {"url": IA + "VoiceOfTruth1945/Voice%20of%20Truth%201945.mp4", "mono": True,
              "credit": "Voice of Truth (1945): US Treasury Department / NARA " + WO},
}
FILMS.update(films_from("atomic", "surr"))
FILMS.update(films_from("pearl_harbor", "japan"))

STORY = {
 "priority": 10,
 "format": "story",
 "voice": "andrii",
 "intro_beats": True,
 "topic": "Iva Toguri D'Aquino",
 "sources": ["Iva Toguri D'Aquino", "Tokyo Rose", "Charles Cousens", "Wayne M. Collins"],
 "title": "What Happened to Tokyo Rose After the War? The Trial of Iva Toguri",
 "question": "Should Iva Toguri ever have been tried for treason, or was she the scapegoat for a name the GIs invented?",
 "summary": ("Iva Toguri, an American born in Los Angeles, was stranded in Japan by Pearl Harbor, refused to give up her "
             "citizenship and ended up as 'Orphan Annie' on Radio Tokyo's Zero Hour, a show run by prisoners of war. "
             "After the war she was hunted as 'Tokyo Rose', a name she never used, held for a year, released, arrested "
             "again and convicted of treason in 1949 on one count. Years later the key witnesses said they had been "
             "coached and threatened, and President Ford pardoned her in 1977."),
 "tags": ["Tokyo Rose", "Iva Toguri", "Iva Toguri D'Aquino", "Zero Hour", "Radio Tokyo", "Orphan Annie",
          "treason trial", "Charles Cousens", "Walter Winchell", "Gerald Ford pardon", "Pacific War", "propaganda",
          "WW2 documentary", "World War 2", "history"],
 "pronounce": {"Toguri": "To-goo-ree", "Iva": "Eye-va", "D'Aquino": "Da-kee-no", "Cousens": "Cuz-ens",
               "Brundidge": "Brun-dij", "Yagi": "Ya-gee", "Hiromu": "Hee-ro-moo", "Kenkichi": "Ken-kee-chee",
               "Oki": "Oh-kee", "Mitsushio": "Mit-soo-shee-oh", "Hayakawa": "Ha-ya-ka-wa", "Alderson": "All-der-son",
               "DeWolfe": "De-Wolf", "Sugamo": "Soo-ga-mo", "Winchell": "Win-chel", "Felipe": "Fe-lee-pay",
               "Mercantile": "Mer-can-tile", "yen": "yen"},
 "films": FILMS,
 "period_audio": {
  "toguri": {"file": "Toguri Radio Tokyo recreation 1945.mp3",
             "url": "https://archive.org/details/ADC-5331",
             "speaker": "Iva Toguri", "date": "20 SEPTEMBER 1945",
             "credit": "Iva Toguri re-creating her broadcast for US Army cameras, Tokyo, 20 September 1945: US Army Signal Corps / NARA 111-ADC-5331 (public domain, via Internet Archive)",
             "text": "I left America in July of 1941 to visit a sick aunt, my mother's only living sister here in Japan.",
             "excerpt": "10-170 s of the film's sound"}},
 "pre": [{"dur": 2.8, "film": "tr_14669", "from": 32.0, "to": 34.8, "stamp": ["SEPTEMBER", "1945"], "sfx": "ov/crowd_cheer"}],
 "tone": [COUSENS, WINCHELL, MUG, COAT],
 "whole": [CAMPBELL, COLLINS_L, FBI],
 "thumb": {"file": MUG},
 "cover": {"layout": "nickname", "file": MUG, "file2": INTERVIEW, "grade": "tone", "grade2": "tone", "x": 0.5, "y": 0.42,
           "zoom": 1.0, "sub": "AMERICAN-BORN, SHE WAS", "key": "“TOKYO|ROSE”", "words": "IVA TOGURI · GUILTY 1949",
           "text": ["TOKYO ROSE", "GUILTY 1949"], "note": "an American convicted for a name she never used",
           "variants": [
            {"layout": "split", "file": INTERVIEW, "file2": MUG, "grade": "tone", "grade2": "mono", "x": 0.38, "y": 0.45,
             "x2": 0.5, "y2": 0.36, "zoom2": 1.12, "plates": "SEPTEMBER 1945|MARCH 1946", "words": "TRAITOR?",
             "key": "", "sub": ""},
            {"layout": "name", "file": INTERVIEW, "grade": "tone", "x": 0.3, "y": 0.45, "flip": True,
             "words": "TOKYO ROSE", "years": "GUILTY 1949 · PARDONED 1977", "key": "", "sub": ""}]},
 "promos": [
  {"id": "tokyorose_name", "chapter": 2,
   "sentences": ["The troops call the woman on Japanese radio Tokyo Rose.",
                 "But the woman America puts on trial never once used that name.",
                 "She called herself something else: Orphan Annie."],
   "shots": [film(1, "tr_truth", 40, 4), film(2, "tr_5331", 352, 4), film(3, "tr_9898", 12, 5)],
   "top": "SHE WAS NEVER|TOKYO ROSE", "key": ["TOKYO", "ROSE"],
   "cta": {"kind": "redacted", "line": "SHE CALLED HERSELF", "hidden": "ORPHAN ANNIE"}, "end": "WHO WAS SHE?",
   "name": "Tokyo Rose Never Existed. This American Went to Prison for Her."},
  {"id": "tokyorose_witnesses", "chapter": 6,
   "sentences": ["Two witnesses help send an American woman to prison for treason.",
                 "Years later, a reporter finds them.",
                 "And they tell him the truth: the FBI coached them for two months."],
   "shots": [film(1, "tr_9898", 32, 4), film(2, "tr_14669", 228, 4), film(3, "tr_14669", 380, 5)],
   "top": "THE WITNESSES|AGAINST TOKYO ROSE", "key": ["TOKYO", "ROSE"],
   "cta": {"kind": "number", "big": "1977", "line": "A PRESIDENT'S PARDON. WHY?"}, "end": "WHAT DID THEY SAY?",
   "name": "The Witnesses Against Tokyo Rose Lied. Here Is Why."}],
 "chapters": C,
}

out = ROOT / "stories" / "long" / "tokyorose.json"
out.write_bytes((json.dumps(STORY, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
words = sum(len(s.split()) for c in C for s in c["sentences"])
print(out, "| chapters", len(C), "| sentences", sum(len(c["sentences"]) for c in C), "| words", words)
