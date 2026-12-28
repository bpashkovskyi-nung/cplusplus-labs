# MULTIGATE × MULTICHAPTER REVIEW
# Повний багаторівневий аудит підручника «Програмування мовою C++: Лабораторний практикум»

## 0. Призначення

Цей документ задає ОБОВ’ЯЗКОВУ процедуру повного рев’ю підручника.

Це НЕ коротка перевірка.
Це НЕ перевірка «на око».
Це НЕ перевірка лише першої та останньої глави.
Це НЕ перевірка лише структури DOCX.
Це НЕ перевірка лише C++ коду.

Потрібно провести **мультигейт × мультичаптер аудит**:

- глобальні гейти книги;
- окремий набір гейтів для КОЖНОЇ з 10 лабораторних;
- окремий набір гейтів для додатків;
- окремий технічний аудит DOCX;
- окремий C++ compile audit;
- окремий аудит 200 індивідуальних варіантів;
- окремий numerical audit;
- повний visual QA після рендерингу.

Головне правило:

> ЖОДНА глава не може отримати PASS на основі загального враження від книги.

Кожна лабораторна проходить власні гейти незалежно.

---

# 1. Артефакт під перевіркою

Основний артефакт:

`cplusplus_practicum_manual.docx`

Перевіряти саме ФІНАЛЬНИЙ DOCX, який відкриє студент.

Не вважати `.qmd`, `.md`, Quarto source або проміжний PDF достатньою підставою для PASS.

Після кожного виправлення:
1. перебудувати DOCX;
2. заново відрендерити;
3. повторити перевірку саме нового DOCX.

---

# 2. Джерела істини

Для звірки змісту використовувати:

1. поточні вимоги задачі;
2. `PROGRAMMING_PRACTICUM_PROJECT_SOURCE_FULL.md`;
3. `01_practicum_structure_proposal.md`;
4. авторитетні джерела конкретних лабораторних;
5. поточний DOCX;
6. старі згенеровані версії лише як допоміжне джерело.

Якщо умова в DOCX обрізана або неоднозначна:

- НЕ вгадувати;
- НЕ «дописувати логічно»;
- знайти оригінал;
- якщо оригінал не знайдено — BLOCKER.

---

# 3. Незмінні інваріанти книги

Книга повинна містити рівно 10 лабораторних:

1. Середовище та перша програма
2. Змінні та лінійні обчислення
3. Логіка та розгалуження
4. Цикли
5. Функції та декомпозиція
6. Одновимірні масиви
7. Двовимірні масиви
8. Символи та рядки
9. Посилання, вказівники та базова динамічна пам’ять
10. Текстові файли

Після них:

- Додаток А. Встановлення та перевірка середовища розробки
- Додаток Б. Системи числення

У КОЖНІЙ лабораторній:
- рівно 20 варіантів;
- нумерація 1–20;
- без пропусків;
- без дублів;
- без обрізаних умов;
- без прихованого «15 варіантів».

Жодного російськомовного студентського тексту.

---

# 4. Статуси

Кожен гейт отримує один статус:

- PASS
- FAIL
- BLOCKED
- NOT APPLICABLE

Не використовувати:
- «майже pass»;
- «скоріше pass»;
- «в цілому нормально»;
- «acceptable»;
- «minor concern but pass».

Якщо критерій не виконано — FAIL.

Якщо критерій неможливо перевірити через відсутність джерела або пошкодження артефакту — BLOCKED.

---

# 5. Рівні серйозності

## BLOCKER

Книгу не можна видавати студентам.

Приклади:
- неповний варіант;
- неправильний verified result;
- код не компілюється;
- код у DOCX збережений як `\n`;
- порожній зміст;
- зламані таблиці;
- неоднозначне основне завдання;
- відсутня лабораторна;
- неправильна кількість варіантів.

## MAJOR

Серйозна педагогічна або видавнича проблема.

## MINOR

Полірування, яке не заважає виконати роботу.

Фінальний статус READY дозволений лише якщо:

- BLOCKER = 0
- MAJOR = 0

---

# 6. Глобальні гейти книги

Перед chapter-by-chapter review пройти глобальні гейти.

## BOOK-G1 — File integrity

Перевірити:
- DOCX відкривається;
- OOXML не пошкоджений;
- документ рендериться;
- немає fatal Word repair.

## BOOK-G2 — Book skeleton

Є:
- титул;
- зміст;
- передмова;
- «Як працювати з посібником»;
- 10 лабораторних;
- 2 додатки.

## BOOK-G3 — TOC

Зміст реально заповнений.

Не достатньо заголовка «Зміст».

## BOOK-G4 — A4

Основний документ A4.

## BOOK-G5 — Page navigation

- лабораторні починаються з нових сторінок;
- заголовки не зависають самі внизу;
- нумерація сторінок коректна;
- титул не має випадкового службового footer.

## BOOK-G6 — No internal garbage

Немає:
- audit;
- parity;
- scope;
- Codex;
- prompt;
- source of truth;
- internal workflow;
- acceptance report.

## BOOK-G7 — No raw markup

Немає видимих:
- backticks;
- `**`;
- `- [ ]`;
- code fences;
- `{.cpp}`;
- `:::`;
- `\[` / `\]`.

## BOOK-G8 — No layout `\n`

Буквальний `\n` дозволено тільки всередині C++ string/char literal.

## BOOK-G9 — Ukrainian student language

Основний студентський текст українською.

Російський текст — FAIL.

## BOOK-G10 — Overall visual consistency

Заголовки, код, таблиці, input/output, callout, checkbox, формули оформлені системно.

---

# 7. Chapter review protocol

Для КОЖНОЇ лабораторної виконати ОДНАКОВИЙ базовий набір гейтів.

Не можна пропустити жодну лабораторну.

Для кожної лабораторної створити секцію:

```markdown
## Лабораторна №N — <назва>

### CH-G1 Structure
PASS/FAIL
Evidence: ...

### CH-G2 Scope
...

...
```

---

# 8. Базові chapter gates

## CH-G1 — Chapter identity

Перевірити:
- правильний номер;
- правильна назва;
- початок з нової сторінки;
- немає дубльованого заголовка.

## CH-G2 — Intro quality

Є короткий вступ:
- навіщо потрібна тема;
- чого бракує після попередньої лабораторної;
- яку нову ідею вводимо.

Не перетворено на службову метаінформацію.

## CH-G3 — Goal

«Мета роботи» відповідає реальній головній темі лабораторної.

## CH-G4 — Learning outcomes

5–9 нормальних результатів.

Не використовує майбутні теми як обов’язкові навички.

## CH-G5 — Prerequisites

Передумови:
- реальні;
- не містять майбутніх тем;
- не суперечать порядку курсу.

## CH-G6 — Theory scope

Теорія:
- достатня для виконання завдання;
- без енциклопедичного перевантаження;
- без нової великої теми поза scope.

## CH-G7 — Concept introduction order

Кожна синтаксична конструкція:
- пояснена до першого суттєвого використання;
- або її використання очевидне й явно позначене як повторення.

Особливо перевіряти:
- `+=`
- `/=`
- `++`
- `--`
- `static_cast`
- `std::getline`
- references
- pointers
- `new/delete`
- file streams.

## CH-G8 — Examples

Приклади:
- від простого до складнішого;
- не містять майбутніх тем;
- важливий приклад має зрозумілий результат;
- код читається.

## CH-G9 — Code correctness

Усі повні правильні приклади компілюються.

## CH-G10 — Wrong-code pedagogy

Навмисно неправильний код:
- явно позначений;
- пояснений;
- не видається за робочий;
- має корекцію.

## CH-G11 — Typical errors

Розділ помилок:
- релевантний темі;
- не містить технічної брехні;
- не дублює весь теоретичний розділ.

## CH-G12 — Mini exercises

5–8 коротких вправ:
- перевіряють саме тему;
- не потребують наступних лабораторних.

## CH-G13 — Main assignment clarity

Основне завдання:
- однозначне;
- має повний контракт;
- студент розуміє input;
- студент знає required output;
- студент знає required constructs;
- студент знає forbidden constructs.

Якщо два різні алгоритмічні рішення суперечливо трактують умову — FAIL.

## CH-G14 — Scope discipline

Основне завдання не вимагає:
- майбутньої теми;
- прихованої domain knowledge;
- складнішого алгоритмічного класу.

## CH-G15 — Exactly 20 variants

Рівно 20.

## CH-G16 — Variant completeness

Кожен із 20 повний.

## CH-G17 — Variant parity

Варіанти:
- одного алгоритмічного класу;
- приблизно однакової складності;
- без варіанта, який випадково в 2–3 рази складніший.

Не вставляти цей audit у книгу.

## CH-G18 — Variant source integrity

Усі підозрілі/раніше пошкоджені варіанти звірені з джерелом.

## CH-G19 — Testing section

Тести:
- типовий;
- граничний;
- альтернативний;
- specific to lab.

## CH-G20 — Defense preparation

Перевіряє розуміння, а не пам’ять.

## CH-G21 — Control questions

8–12 питань:
- по темі;
- без майбутніх конструкцій;
- без дублювання одного питання різними словами.

## CH-G22 — Self-check

6–10 осмислених пунктів.

## CH-G23 — Submission requirements

Не суперечать загальним правилам книги.

## CH-G24 — No duplication

Немає:
- повторного «Тестування»;
- повторної умови;
- повторного абзацу;
- дубльованої назви.

## CH-G25 — Visual chapter quality

На реальних сторінках:
- код не злипся;
- таблиці не обрізані;
- headers repeat;
- текст не виходить за поля;
- немає сирого Markdown.

---

# 9. Лабораторна №1 — спеціальні гейти

## L1-G1 — Scope purity

Дозволено:
- `.cpp`
- `main`
- `std::cout`
- literals
- braces
- semicolon
- `return`
- `\n`
- compile/run workflow

Не повинно бути обов’язкового:
- змінних;
- `std::cin`;
- арифметики;
- умов;
- циклів;
- масивів;
- `std::string` як типу;
- references;
- pointers;
- файлів;
- власних функцій.

## L1-G2 — First-program code

Мінімальна програма:
- коректна;
- багаторядкова;
- копіюється;
- компілюється.

## L1-G3 — Five-line variants

Усі 20 варіантів:
- рівно 5 рядків;
- без прихованої потреби у змінних;
- мають чітку одну зміну після першого запуску.

---

# 10. Лабораторна №2 — спеціальні гейти

## L2-G1 — Arithmetic scope

Є:
- `int`
- `double`
- `std::cin`
- арифметика
- integer division
- `%`
- `const`
- `static_cast<double>`

Немає умов/циклів/масивів.

## L2-G2 — Division explanation

Чітко пояснено:
- `5 / 2 == 2`;
- `double x = 5 / 2` не повертає 2.5;
- cast має відбутися до ділення.

## L2-G3 — 20 numeric results

Автоматично перерахувати всі 20 контрольних результатів.

Будь-яка помилка — BLOCKER.

---

# 11. Лабораторна №3 — спеціальні гейти

## L3-G1 — Four-category completeness

Кожен варіант повинен мати повну класифікацію.

Не приймати рядок, який містить лише:
- `invalid якщо ...`

і втрачає решту категорій.

## L3-G2 — Mutual exclusivity

Категорії не перекриваються.

## L3-G3 — Coverage

Немає «дірки» у множині можливих значень, якщо останній `else` має покривати решту.

## L3-G4 — Boundary audit

Для кожного варіанта вручну/програмно сформувати мінімальний набір boundary values.

## L3-G5 — Source-verify damaged rows

Особливо звірити:
1–7, 10, 12, 14, 16–19,
якщо вони були пошкоджені в попередній версії.

---

# 12. Лабораторна №4 — спеціальні гейти

## L4-G1 — Loop progression

Порядок:
1. `for`
2. межі
3. count/sum
4. `while`
5. `do...while`
6. коротко `break/continue`

## L4-G2 — Off-by-one

Приклади меж коректні.

## L4-G3 — Termination

Жоден правильний `while` не має очевидного нескінченного стану.

## L4-G4 — Predicate completeness

Усі 20 предикатів повні.

Особливо source-check 18–20, якщо раніше були обрізані.

## L4-G5 — Variant 18 consistency

Якщо текст каже, що число не рахується двічі при подільності на 3 і 5, сама умова варіанта має логічно відповідати цьому поясненню.

---

# 13. Лабораторна №5 — спеціальні гейти

## L5-G1 — Function-first pedagogy

Головна тема — функції, а не цифри.

## L5-G2 — Exact decomposition

Основний каркас:
- `characteristic`
- `qualifies`
- `countQualifying`

## L5-G3 — Value passing

Не використовувати references/pointers.

## L5-G4 — Numerical audit all 20

Автоматично перевірити ВСІ 20 verified examples.

Особливо перевірити варіант 14.

## L5-G5 — Digit semantics

Перевірити tricky cases:
- число з нулем;
- однозначне число;
- перша цифра;
- остання цифра;
- цифра 0 як кратна 3.

---

# 14. Лабораторна №6 — спеціальні гейти

## L6-G1 — Array model

Не говорити «масив — це вказівник».

## L6-G2 — Boundaries

Чітко:
- first = 0;
- last = `SIZE - 1`;
- loop uses `i < SIZE`.

## L6-G3 — Fixed array only

Немає:
- VLA;
- `std::vector`;
- dynamic arrays;
- pointers.

## L6-G4 — Predicate completeness

Усі 20 умов повні.

Особливо source-check варіант 15.

---

# 15. Лабораторна №7 — спеціальні гейти

## L7-G1 — Rectangular arrays

Приклади не обмежуються квадратними матрицями.

## L7-G2 — ROWS/COLS discipline

Межі відповідають правильному виміру.

## L7-G3 — Nested loop logic

row/col не переплутані.

## L7-G4 — Aggregator placement

Global / row / column агрегатори ініціалізуються в правильному місці.

## L7-G5 — 20 row/column contracts

Усі 20 мають:
- розмір;
- global characteristic;
- row/column characteristic.

---

# 16. Лабораторна №8 — спеціальні гейти

## L8-G1 — `char` vs `std::string`

Коректне пояснення.

## L8-G2 — `getline`

Пояснено:
- рядок із пробілами;
- interaction з `std::cin >>`.

## L8-G3 — ASCII limitation

Не стверджувати:
- `char` = Unicode character;
- ASCII logic universally handles Ukrainian text.

## L8-G4 — Two predicates

Основне завдання справді вимагає дві predicate functions.

## L8-G5 — 20 group pairs

Групи A/B для 1–20 повні.

---

# 17. Лабораторна №9 — спеціальні гейти

## L9-G1 — Concept order

Порядок:
1. value
2. by-value
3. reference
4. `const T&`
5. address
6. pointer
7. dereference
8. `nullptr`
9. `new`
10. `delete`

## L9-G2 — No advanced pointer topics

Немає:
- `new[]`
- `delete[]`
- pointer-to-pointer
- complex pointer arithmetic
- smart pointers
- callbacks
- function pointers
- move/rvalue refs.

## L9-G3 — Contract determinism

Для КОЖНОГО варіанта однозначно зрозуміло:

1. яку змінну змінює reference-функція;
2. що читає `const T&`;
3. адресу чого передають pointer-функції;
4. що саме pointer-функція робить;
5. коли створюється dynamic object;
6. які значення використовуються у його формулі;
7. порядок операцій.

Будь-яка неоднозначність — BLOCKER.

## L9-G4 — `delete` correctness

Кожному `new` рівно один `delete`.

## L9-G5 — `nullptr` semantics

Не стверджувати, що `ptr = nullptr` звільняє пам’ять.

---

# 18. Лабораторна №10 — спеціальні гейти

## L10-G1 — File stream core

Є:
- `<fstream>`;
- `ifstream`;
- `ofstream`;
- open check;
- read loop;
- write result.

## L10-G2 — Correct read loop

Вчить:

`while (input >> value)`

а `while (!input.eof())` лише як помилку.

## L10-G3 — Empty-file handling

`count == 0` не призводить до ділення на нуль.

## L10-G4 — 20 predicates

Усі повні.

## L10-G5 — Shared numerical example

Автоматично перерахувати результати 1–20.

Будь-яка помилка — BLOCKER.

---

# 19. Додаток А — гейти

## APP-A-G1 — Tool neutrality

Не прив’язаний до одного IDE.

## APP-A-G2 — Commands

Команди:
- оформлені окремо;
- не мають буквальних `\n`;
- технічно коректні.

## APP-A-G3 — Test program

Тестовий C++ код:
- багаторядковий;
- компілюється;
- C++17.

## APP-A-G4 — Platforms

Windows/Linux/macOS секції не містять очевидних суперечностей.

---

# 20. Додаток Б — гейти

## APP-B-G1 — Formula rendering

Немає raw LaTeX.

## APP-B-G2 — Conversions

Перевірити:
- binary → decimal;
- decimal → binary;
- hex → decimal;
- binary ↔ hex.

## APP-B-G3 — Table 0–15

Вся таблиця коректна.

## APP-B-G4 — C++ literals

`10`, `0b1010`, `0xA` дають 10.

## APP-B-G5 — Scope

Не додає:
- two’s complement;
- IEEE 754;
- masks;
- shifts;
- octal;
як окремі теми.

---

# 21. Variant matrix

Створити обов’язкову таблицю:

| Lab | Variant count | Complete | Source verified | Numeric checked | Status |
|---|---:|---:|---:|---:|---|
| 1 | 20 | 20 | ... | N/A | PASS |
| 2 | 20 | 20 | ... | 20 | PASS |
| 3 | 20 | 20 | 20 | ... | PASS |
| 4 | 20 | 20 | 20 | ... | PASS |
| 5 | 20 | 20 | ... | 20 | PASS |
| 6 | 20 | 20 | ... | ... | PASS |
| 7 | 20 | 20 | ... | ... | PASS |
| 8 | 20 | 20 | ... | ... | PASS |
| 9 | 20 | 20 | ... | ... | PASS |
| 10 | 20 | 20 | ... | 20 | PASS |

Неможна написати «20 variants confirmed» без цієї таблиці.

---

# 22. C++ compile matrix

Створити:

| Chapter | Full correct examples | Compiled | Failed | Warnings | Status |
|---|---:|---:|---:|---:|---|
| Lab 1 | ... | ... | ... | ... | ... |
...
| Appendix A | ... | ... | ... | ... | ... |
| Appendix B | ... | ... | ... | ... | ... |

Всі full correct examples мають компілюватися:

```text
g++ -std=c++17 -Wall -Wextra -pedantic
```

---

# 23. Numerical audit matrix

Створити:

| Chapter | Cases checked | Errors found | Status |
|---|---:|---:|---|
| Lab 2 | 20 | ... | ... |
| Lab 5 | 20 | ... | ... |
| Lab 10 | 20 | ... | ... |
| Appendix B | ... | ... | ... |

Якщо хоч один published verified result неправильний — BLOCKER.

---

# 24. Visual QA matrix

Після PDF render для ВСІХ сторінок створити:

| Page range | Checked | Issues |
|---|---|---|
| Title + TOC | YES | ... |
| Preface | YES | ... |
| Lab 1 | YES | ... |
...
| Appendix B | YES | ... |

Не приймати:
- «sampled pages»;
- «spot check»;
- «checked representative pages».

Потрібен **full-page scan**.

---

# 25. DOCX-specific technical gates

## DOCX-G1 — A4

PASS/FAIL.

## DOCX-G2 — TOC field

PASS/FAIL.

## DOCX-G3 — Code paragraph structure

Код не giant one-line paragraph.

## DOCX-G4 — Table headers

Repeat header rows там, де таблиця переноситься.

## DOCX-G5 — Row splitting

Немає безглуздого розриву одного варіанта.

## DOCX-G6 — Fonts

Код моноширинний.

## DOCX-G7 — Inline code

Без видимих backticks.

## DOCX-G8 — Equations

Без raw LaTeX.

## DOCX-G9 — Footer/header

Без службових артефактів.

## DOCX-G10 — Encoding

Немає:
- `￾`
- `�`
- mojibake.

---

# 26. Full-text forbidden-pattern scan

Автоматично шукати:

```text
::: {
{.cpp}
Parity audit
Variants parity audit
Scope audit
Dependency audit
Overload audit
Pace audit
Final scope
20-variant feasibility audit
Acceptance criteria
Source of truth
Codex
prompt
￾
�
```

Окремо шукати:
- raw backticks;
- `**`;
- `- [ ]`;
- `\[` / `\]`;
- literal layout `\n`.

---

# 27. Chapter-to-chapter dependency audit

Перевірити послідовність:

Lab 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10.

Для кожної пари:

- чи не використовує Lab N конструкцію, яка пояснюється лише в Lab N+1;
- чи prerequisite реально вже введений;
- чи завдання не просить майбутню тему.

Сформувати таблицю:

| From | To | Dependency valid | Issue |
|---|---|---|---|
| 1 | 2 | PASS | |
...
| 9 | 10 | PASS | |

---

# 28. Duplicate-content audit

Автоматично знайти:
- exact duplicate paragraphs;
- near-duplicate adjacent paragraphs;
- duplicate headings;
- repeated `Тестування`;
- repeated submission instructions;
- duplicate appendix titles.

Потім вручну класифікувати:
- intentional repetition;
- accidental duplication.

Accidental visible duplication = MAJOR.

---

# 29. Student simulation gate

Для КОЖНОЇ лабораторної провести коротку симуляцію:

> Я студент першого курсу. Чи можу я, прочитавши тільки цю лабораторну і попередні, зрозуміти:
> - що треба зробити;
> - які дані вводити;
> - що має вивести програма;
> - які конструкції дозволені;
> - що саме робити у своєму варіанті;
> - як перевірити результат?

Якщо відповідь «ні» хоча б на один пункт — CH-G13 FAIL.

---

# 30. Variant simulation gate

Не достатньо лише перевірити номер варіанта.

Для кожної лабораторної взяти:
- варіант 1;
- варіант 10;
- варіант 20;
- усі раніше пошкоджені варіанти.

Для кожного сформулювати в одному реченні:

> «Студент має ...»

Якщо це неможливо без припущень — BLOCKER.

---

# 31. Final multigate dashboard

Наприкінці створити:

## Book gates

| Gate | Status |
|---|---|
| BOOK-G1 | PASS |
...
| BOOK-G10 | PASS |

## Chapter gates summary

| Lab | Base gates passed | Special gates passed | Status |
|---|---:|---:|---|
| 1 | 25/25 | 3/3 | PASS |
...
| 10 | 25/25 | 5/5 | PASS |

## Appendices

| Appendix | Gates | Status |
|---|---:|---|
| A | 4/4 | PASS |
| B | 5/5 | PASS |

## Technical gates

| Group | Status |
|---|---|
| DOCX | PASS |
| C++ compile | PASS |
| Numerical | PASS |
| Variants | PASS |
| Visual | PASS |
| Language | PASS |

---

# 32. Final readiness rule

Фінальний статус:

# READY

дозволено ТІЛЬКИ якщо:

- BOOK-G1...BOOK-G10 = PASS;
- усі CH-G1...CH-G25 для всіх 10 лабораторних = PASS;
- усі спеціальні гейти лабораторних = PASS;
- усі appendix gates = PASS;
- усі DOCX gates = PASS;
- variant matrix = PASS;
- compile matrix = PASS;
- numerical matrix = PASS;
- visual QA = PASS;
- BLOCKER = 0;
- MAJOR = 0.

Інакше:

# NOT READY

---

# 33. Заборона поверхневого рев’ю

ЗАБОРОНЕНО робити фінальний висновок на основі:

- лише перших 5 сторінок;
- лише текстового extraction;
- лише visual scan;
- лише source files;
- лише `docx` XML;
- лише того, що build завершився без error;
- лише кількості variant rows;
- лише кількох C++ прикладів;
- лише загальної структури.

Потрібен комбінований evidence-based review.

---

# 34. Repair loop

Якщо агент має право редагувати книгу:

```text
BUILD
→ GLOBAL GATES
→ CHAPTER 1 REVIEW
→ CHAPTER 2 REVIEW
→ ...
→ CHAPTER 10 REVIEW
→ APPENDIX REVIEW
→ VARIANT AUDIT
→ C++ COMPILE AUDIT
→ NUMERICAL AUDIT
→ DOCX AUDIT
→ FULL VISUAL QA
→ FIX
→ REBUILD
→ FULL REVIEW AGAIN
```

Після будь-якого fix попередній READY status анулюється.

---

# 35. QA report artifact

Створювати:

`MULTIGATE_MULTICHAPTER_REVIEW_REPORT.md`

Структура:

```markdown
# Multi-Gate Multi-Chapter Review Report

Audited artifact: ...
Build hash/time: ...
Rendered pages: ...

# Final status
READY / NOT READY

# Executive summary
...

# Book gates
...

# Chapter 1
...

# Chapter 2
...

...

# Chapter 10
...

# Appendix A
...

# Appendix B
...

# Variant matrix
...

# C++ compile matrix
...

# Numerical audit
...

# DOCX technical audit
...

# Visual QA
...

# BLOCKERS
...

# MAJOR
...

# MINOR
...
```

Не включати цей report у студентську книгу.

---

# 36. Мінімальний final response агента

Якщо READY:

```text
Перевірено фінальний DOCX.
10 лабораторних: PASS.
20 варіантів у кожній: PASS.
Усі chapter gates: PASS.
C++ compile audit: PASS.
Numerical audit: PASS.
DOCX technical gates: PASS.
Full visual QA: PASS.
Final status: READY.
```

Якщо NOT READY:

```text
Final status: NOT READY.
BLOCKER: X.
MAJOR: Y.
MINOR: Z.

Ключові проблеми:
1. ...
2. ...
3. ...

Повний звіт: MULTIGATE_MULTICHAPTER_REVIEW_REPORT.md
```

Не писати «готово» або «все виправлено», якщо хоч один mandatory gate FAIL.

---

# 37. Головний принцип

Книга вважається перевіреною тільки тоді, коли перевірено:

- книгу як ціле;
- кожну лабораторну окремо;
- кожне основне завдання;
- всі 200 варіантів;
- усі повні C++ приклади;
- усі verified numerical examples;
- структуру DOCX;
- усі сторінки після рендерингу.

Не довіряти генератору.

Довіряти тільки пройденим гейтам і evidence.
