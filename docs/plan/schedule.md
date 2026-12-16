# Графік створення відео ww2-long (Андрій, 6.12.2026: «напиши графік для створення відео і питримуйся його»)

Час — Лондон. Слоти виходу: **21:00** (= 16:00 Нью-Йорк, той самий день) і **02:00** (= 21:00 Нью-Йорк попереднього дня).
У workflow: `release_date` = день за Нью-Йорком, `publish_ny` 16:00 або 21:00.

## Щоденний розпорядок виробництва

| Час (Лондон) | Що робиться | Хто |
|---|---|---|
| 06:30 | Запуск 1: відео на **21:00 сьогодні** — тема з таблиці нижче, дослідження, сценарій, check, мозаїка | бот (задача `ww2-long-storywriter-daily`) |
| ~08:30 | Озвучка (VoiceStudio, ~40 хв) + рендер (~10 хв) | бот |
| **до 10:00** | Перевірка (довжина, мозаїка, обкладинка, тизери), коміт голосу, `long.yml` → у черзі YouTube | бот |
| 10:00–14:00 | Відео на **02:00 наступної ночі**: те саме, у черзі **до 14:00** | бот |
| 15:30 | Запуск 2: страховка — що не встигло зранку; потім дослідження фільмів/промов для завтрашніх тем | бот |
| **18:00** | КРАЙНІЙ строк: обидва відео ночі в черзі YouTube. Не встигло → слот пропускається, наступна тема не зсувається | бот |
| 20:30–21:00 | 30 хв активності (лайки, коментарі в ніші) за пакетом `work/engage/` | Андрій |
| 21:00 | Відео виходить; 21:30 і 00:00 — тизери; 5 хв відповідей | Андрій |
| пн 06:30 | Перед відео: оновлення досліджень і цього графіка на тиждень (частина A) | бот |

Правила: одне відео рендериться за раз; VoiceStudio спільний із Sixth Star, тому лише один запит одночасно. Слот із
позначкою «⏳ пишеться» не чіпає інша сесія. Відео, що не пройшло перевірку, не виходить: краще пропустити слот.

## План тем на тиждень 6–13.12 (з docs/plan/topics.md: правило ротації, річниці)

| Вихід (Лондон) | Тема | Формат | Річниця / чому | Стан |
|---|---|---|---|---|
| нд 6.12 21:00 | What Happened to Tokyo Rose After the War? | F4 | — | ✅ у черзі YouTube: hLKhzvbSLB0, тизери WdEr56nLwM4 (21:30), -s0tA-DuuaE (00:00) |
| пн 7.12 02:00 | The ENTIRE History of the V-2 Rocket | F1 | — | ✅ у черзі YouTube: BJXTdWDKlAo, тизери beWRcHE6e1Y (02:30), 9rtTUTANjxc (05:00) |
| пн 7.12 21:00 | The ENTIRE History of the Doolittle Raid | F1 | 7.12 — 85 років Перл-Гарбору | ✅ у черзі YouTube: VqM2HuYaCvQ, тизери 791K0FsNF9I (21:30), DiaJ06Oqaak (00:00) |
| вт 8.12 02:00 | The Strange Death of General Patton | F3 | аварія 9.12.1945 | ✅ у черзі YouTube: LxcNQF40N_c, тизери -xVkkmczatk (02:30), fkSXgUF3fbE (05:00) |
| вт 8.12 21:00 | The ENTIRE History of the B-17 Flying Fortress | F1 | B-29 — наш найкращий | ✅ у черзі YouTube: zrL2SU4KJXs, тизери -qgTsM7IKxw (21:30), cjYyWz1VaD4 (00:00) |
| ср 9.12 02:00 | How Every Major Nazi Leader Died | F5 | тест формату | ✅ у черзі YouTube: M3BSEzeAnAw, тизери PX4158eH5mM (02:30), 6SQ4dmd_Xjs (05:00) |
| ср 9.12 21:00 | The ENTIRE History of the Mitsubishi Zero | F1 | тиждень Перл-Гарбору | ✅ у черзі YouTube: RcorYWEFRYs, тизери NUNqlag_u1g (21:30), wqQMUqSuZbQ (00:00) |
| чт 10.12 – вт 15.12 | (Prince of Wales, Red Army, Onoda, Me 262, Peiper, Winter War, Glenn Miller, Bulge) | | | ❌ пропущено: щоденна задача 7–11.12 щоразу зупинялась через ~49 хв (чекала дозволу), 15.12 06:30 — «sign_in_required»; теми перенесено нижче |

Заміна теми: немає вільної архівної плівки або промови → наступна тема з того самого формату в topics.md
(записати сюди, чому).

## План 16–23.12 (Андрій, 15.12: «How Every Major Nazi Leader Died набирає хороші перегляди, роби більше подібних»)

Nazi leaders (F5) — 925 переглядів за 6 днів, медіана каналу ~35. Тому F5 («How Every … Died» / долі багатьох людей,
розділена обкладинка двох облич, голос суду / вироку доби) — кожен другий слот. Між ними — F1 і річниці. Правило
ротації (не 3 однакові поспіль) тримається.

| Вихід (Лондон) | Тема | Формат | Чому | Стан |
|---|---|---|---|---|
| ср 16.12 21:00 | How Every Major Japanese Leader Died | F5 | двійник Nazi leaders; вирок Токійського трибуналу | ✅ JFehZI0jKfQ |
| чт 17.12 02:00 | The ENTIRE History of the Battle of the Bulge | F1 | 16.12.1944 — початок (82 роки) | ✅ dl81o6yJZuM |
| чт 17.12 21:00 | How Every Major Nazi General Died | F5 | у ніші 3,3 млн (12,6x) | ✅ у черзі YouTube: ECM4oCT610I, тизери XMJ8Be6uKb4 (21:30), CgforZWsATE (00:00) |
| пт 18.12 02:00 | What Happened to Joachim Peiper | F4 | Мальмеді 17.12.1944 | ✅ SMnf5XiAhRQ + тизери 48bb7FYTc0c, rjVe_761blE |
| пт 18.12 21:00 | How Every Major Allied Leader Died | F5 | Рузвельт, Черчилль, Сталін, Паттон, Айк, Макартур | 🎙️ рендер |
| сб 19.12 02:00 | The ENTIRE History of the Me 262 | F1 | — | план |
| сб 19.12 21:00 | What Happened to the Enola Gay Crew | F5 | atomic — наш сильний | план |
| нд 20.12 02:00 | The ENTIRE History of the Red Army in WW2 | F1 | — | план |
| нд 20.12 21:00 | What Happened to the People in Hitler's Bunker | F5 | кінець Рейху — 1,47x у ніші | план |
| пн 21.12 02:00 | The Winter War Explained in N Minutes | F1 | — | план |
| пн 21.12 21:00 | How Every Major Italian Fascist Died | F5 | Муссоліні, Чано, Граціані | план |
| вт 22.12 02:00 | The Man Who Was Never Found (Glenn Miller) | F3 | зник 15.12.1944 | план |
| вт 22.12 21:00 | How Every Top Luftwaffe Ace Died | F5 | — | план |
| ср 23.12 02:00 | The Last Hours of Prince of Wales and Repulse | F2 | — | план |
