# Графік створення відео ww2-long (Андрій, 6.12.2026: «напиши графік для створення відео і питримуйся його»)

Час — Лондон. Слоти виходу: **21:00** (= 16:00 Нью-Йорк, той самий день) і **02:00** (= 21:00 Нью-Йорк попереднього дня).
У workflow: `release_date` = день за Нью-Йорком, `publish_ny` 16:00 або 21:00.

## Щоденний розпорядок виробництва (з 24.12.2026)

Задача **`ww2-long-autopilot`**: 07:00, 13:00 і 19:00 Лондон щодня (якщо ПК був вимкнений — одразу після запуску застосунку).

| Крок | Що робиться |
|---|---|
| 1 | `autopilot.py status`: запас у днях, порожні слоти, чи пора 15-денний перегляд. Черга повна → запуск закінчується за хвилину |
| 2 | Найближчий порожній слот, до якого ≥ 3 год: сценарій → check → озвучка й рендер → перевірка → черга YouTube |
| 3 | Наступний слот… до **4 днів** уперед. Запас **ніколи не менше 3 днів** (6 відео) — тоді вимкнений ПК не зриває вихід |
| 4 | Раз на 15 днів: перегляд результатів → `performance.md`, нові ваги форматів, нові теми сюди |

Правила: одне відео рендериться за раз (замок `work/autopilot.lock`); VoiceStudio спільний із Sixth Star. Коли Андрій грає,
рендер чекає. Відео, що не пройшло перевірку, не виходить. Пропущений слот не зсуває інші.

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
| пт 18.12 21:00 | How Every Major Allied Leader Died | F5 | Рузвельт, Черчилль, Сталін, Паттон, Айк, Макартур | ❌ не вийшло 18.12: рендер обірвався, коли закрився застосунок → перенесено на 24.12 |
| сб 19.12 02:00 | The ENTIRE History of the Me 262 | F1 | — | ❌ пропущено (задача стояла на дозволі) → нижче |
| сб 19.12 21:00 | What Happened to the Enola Gay Crew | F5 | atomic — наш сильний | ❌ пропущено (задача стояла на дозволі) → нижче |
| нд 20.12 02:00 | The ENTIRE History of the Red Army in WW2 | F1 | — | ❌ пропущено (задача стояла на дозволі) → нижче |
| нд 20.12 21:00 | What Happened to the People in Hitler's Bunker | F5 | кінець Рейху — 1,47x у ніші | ❌ пропущено (задача стояла на дозволі) → нижче |
| пн 21.12 02:00 | The Winter War Explained in N Minutes | F1 | — | ❌ пропущено (задача стояла на дозволі) → нижче |
| пн 21.12 21:00 | How Every Major Italian Fascist Died | F5 | Муссоліні, Чано, Граціані | ❌ пропущено (задача стояла на дозволі) → нижче |
| вт 22.12 02:00 | The Man Who Was Never Found (Glenn Miller) | F3 | зник 15.12.1944 | ❌ пропущено (задача стояла на дозволі) → нижче |
| вт 22.12 21:00 | How Every Top Luftwaffe Ace Died | F5 | — | ❌ пропущено (задача стояла на дозволі) → нижче |
| ср 23.12 02:00 | The Last Hours of Prince of Wales and Repulse | F2 | — | ❌ пропущено (задача стояла на дозволі) → нижче |

## План 24.12–1.01 (Андрій, 24.12: «пиши щодня, запас мінімум 3 дні, раз на 15 днів — перегляд і адаптація»)

Підстава — [performance.md](performance.md): **How Every Major Nazi Leader Died = 8 386 переглядів** проти медіани каналу ~37;
далі Kamikaze 372, Tiger 351, B-29 198, B-17 193. Тому: кожен другий слот — **долі нацистської верхівки** (F5/F4), між ними —
**танки й літаки** (F1). Морські катастрофи й «одна особа: підзаголовок» — не більше 1 на два тижні.
Порожні слоти показує `python tools/autopilot.py status`; тема береться звідси зверху вниз (не з дати, а першу «план»).

| Орієнтовний вихід (Лондон) | Тема | Формат | Чому | Стан |
|---|---|---|---|---|
| чт 24.12 21:00 | How Every Major Allied Leader Died | F5 | готовий сценарій | ✅ o-Eyi9mr9zs + тизери bdK6fs7aws8 (21:30), pBqyA9yF7bQ (00:00) |
| пт 25.12 02:00 | What Happened to the People in Hitler's Bunker | F4 | та сама аудиторія, що й хіт | ✅ kgaalg78fbQ + тизери uVI6QAhDd38 (02:30), n1_A9kHCGk8 (05:00) |
| пт 25.12 21:00 | The ENTIRE History of the King Tiger | F1 | наш Tiger 351 (№3) | ✅ w1-UleSdRMU + тизери lXJBkpa4ZC8 (21:30), 3zw8Lyuj6-Q (00:00) |
| сб 26.12 02:00 | What Happened to the Wives of Nazi Leaders | F4 | у ніші 2,3 млн | ✅ PG3q2xUozlw + тизери HPec4kJGgsI (02:30), Qq5bYfsqV1c (05:00) |
| сб 26.12 21:00 | The ENTIRE History of the P-51 Mustang | F1 | після B-29 і B-17; став замість Me 262 (немає промови прямо по темі; питання до Андрія) | ✅ obJkd2TSJEw + тизери 7_sQsJ413dI (21:30), LYXXMQYYJtE (00:00) |
| нд 27.12 02:00 | How Every Feared SS Commander Died | F5 | у ніші 491 тис. | ✅ Vyy1d_f1TP8 + тизери 2TEXLtJpujI (02:30), kaMwXuCVyVw (05:00) |
| нд 27.12 21:00 | What Happened to the Children of Nazi Leaders | F4 | у ніші 2,5 млн; лише публічні факти зі статей | ✅ SRtSyivqtzU + тизери C-ZG0QyMgPE (21:30), ufaGZEwJXmA (00:00) |
| пн 28.12 02:00 | The ENTIRE History of the Stuka | F1 | техніка (щоб не було трьох нацистських тем поспіль) | ✅ V-XOL1ke1to + тизери dFJ9v0r-zw4 (02:30), 0FqbnmCj8bE (05:00) |
| пн 28.12 21:00 | How Every Defendant at Nuremberg Ended | F5 | суд + долі; плівка ADC вже є | ✅ YhYFYQtrKhA + тизери vWUhbtnox4c (21:30), VdH1l_yT0As (00:00) |
| вт 29.12 02:00 | How Every Major Fascist Leader Died | F5 | у ніші 371 тис. (Муссоліні, Чано, Антонеску…) | ✅ V8ym6leeP9E + тизери CHk1o9chf_o (02:30), W7Rrg_B2eE4 (05:00) |
| вт 29.12 21:00 | The ENTIRE History of the Red Army in WW2 | F1 | ціла армія | план |
| ср 30.12 02:00 | What Happened to the Enola Gay Crew | F4 | B-29 — наш сильний | план |
| ср 30.12 21:00 | The ENTIRE History of the T-34 | F1 | танки | план |
| чт 31.12 02:00 | How Every Top Luftwaffe Ace Died | F5 | техніка + долі | план |
| чт 31.12 21:00 | The Winter War Explained in N Minutes | F1 | ціла війна | план |
