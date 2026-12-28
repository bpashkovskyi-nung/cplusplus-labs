# TARGETED REMEDIATION AFTER MULTIGATE REVIEW
# Виправлення `cplusplus_practicum_manual_FINAL.docx`

## 0. Режим роботи

ЦЕ НЕ НОВИЙ REWRITE.

НЕ переписувати книгу з нуля.

НЕ міняти:
- 10-лабораторну структуру;
- порядок тем;
- назви лабораторних;
- загальний стиль;
- нормальні теоретичні розділи;
- коректні варіанти;
- перевірені numerical tables.

Поточний каркас книги придатний.

Потрібно виправити **лише конкретні дефекти, знайдені повним MULTIGATE × MULTICHAPTER REVIEW**.

Основний файл:

`cplusplus_practicum_manual_FINAL.docx`

Фінальний результат:

`cplusplus_practicum_manual_FINAL_FIXED.docx`

Після ремонту обов’язково запустити весь multi-gate review заново.

---

# 1. Джерела

Використати:

1. current task requirements;
2. project-level rules;
3. `PROGRAMMING_PRACTICUM_PROJECT_SOURCE_FULL.md`;
4. `01_practicum_structure_proposal.md`;
5. окремі source-файли лабораторних;
6. version-control history / git history / backups;
7. старі DOCX лише як допоміжні джерела.

## ВАЖЛИВО

Для Lab 3, Lab 4 variant 18 і Lab 6 variant 15 поточні combined source-файли теж містять пошкодження.

Тому:

- НЕ вважати combined manual авторитетним джерелом цих рядків;
- шукати окремі lab source files;
- шукати git history;
- шукати попередні commit versions;
- шукати резервні `.qmd`, `.md`, `.docx`;
- не відновлювати умову «за логікою» без source evidence.

Якщо оригінал не знайдено:
- залишити gate BLOCKED;
- не вигадувати;
- не оголошувати документ READY.

---

# 2. P0 BLOCKER — Lab 1: повернути `\n`

У Lab 1 cleanup-процес видалив inline-code token `\n` із трьох студентських фраз.

## 2.1. Пояснення після мінімальної програми

Поточне:

```text
std::cout виводить текст,   переходить на новий рядок
```

Має бути:

```text
std::cout виводить текст, `\n` переходить на новий рядок
```

У DOCX backticks НЕ показувати.

`\n` оформити як native inline code / Consolas.

## 2.2. Основне завдання

Поточне:

```text
... і хоча б один раз   у текстовому літералі.
```

Має бути:

```text
... і хоча б один раз `\n` у текстовому літералі.
```

## 2.3. Підготовка до захисту

Поточне:

```text
роль #include <iostream>, main, std::cout,  , фігурних дужок...
```

Має бути:

```text
роль #include <iostream>, main, std::cout, `\n`, фігурних дужок...
```

## Acceptance

Пошук у тексті Lab 1 має підтвердити три студентські появи `\n`:
- theory;
- assignment;
- defense.

Візуально вони повинні бути одним backslash + `n`, без backticks.

---

# 3. P0 BLOCKER — Lab 3: відновити 14 варіантів

Пошкоджені:

- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 10
- 12
- 14
- 16
- 17
- 18
- 19

Поточні рядки містять лише першу `invalid`-умову.

Основне завдання вимагає **чотири взаємовиключні категорії**.

## Для кожного пошкодженого варіанта відновити

1. обидві вхідні змінні;
2. invalid category;
3. category 2;
4. category 3;
5. final category;
6. точні межі;
7. точний порядок `if / else if / else`;
8. example input → output, якщо він був у source.

## Заборонено

НЕ генерувати нові категорії з голови.

НЕ копіювати одну схему на всі 14 варіантів.

НЕ дописувати лише те, що «здається логічним».

## Source recovery procedure

Search:
- current repo;
- `lab_03*.qmd`;
- `lab_03*.md`;
- `lab_03*.docx`;
- backups;
- git log;
- git show;
- earlier branches/tags;
- generated intermediate files.

Якщо source не знайдено — STOP readiness.

## Acceptance

Для кожного 1–20:
- рівно 4 outcomes;
- complete logic;
- no truncated `якщо`;
- no empty example cell where original has example;
- boundary audit possible;
- student simulation possible.

---

# 4. P0 BLOCKER — Lab 4 variant 18

Поточна таблиця:

```text
18: value % 3 == 0
```

Пояснення:

```text
Варіант 18 рахує число лише один раз, навіть якщо воно ділиться і на 3, і на 5
```

Це внутрішня суперечність.

## Required action

Відновити точний predicate з авторитетного source.

Evidence strongly suggests that the intended condition involved both divisibility by 3 and 5, but **do not silently choose an operator without source confirmation**.

Also source-check variants 19 and 20 because older combined source had malformed formatting around 18–20.

## Acceptance

- table predicate and explanatory paragraph describe exactly the same set;
- variant 18 is not a duplicate of variant 3 unless that is explicitly intended;
- source evidence recorded in internal QA;
- all 20 variants remain same algorithmic class.

---

# 5. P0 BLOCKER — Lab 6 variant 15

Current:

```text
Елементи поза [-5, 5]: value < -5
```

Condition is incomplete.

## Required action

Recover exact full predicate from authoritative source/history.

Do NOT silently insert the obvious-looking second inequality unless source verification succeeds.

## Acceptance

Variant 15 fully defines “outside `[-5, 5]`” and can be implemented without guessing.

---

# 6. P0 BLOCKER — Lab 9 determinism

The ordering paragraph improved the chapter, but two problems remain.

## 6.1. Variant 17 — missing `const T&` target

Current:

```text
int a,b,c
reference: a = a+2*b-c
const T&: повернути 1 для від’ємного аргументу, інакше 0
```

It does not say whether the argument is `b` or `c`.

### Fix

The variant must explicitly name the source variable, for example:

```text
для b: повернути 1, якщо b < 0, інакше 0
```

OR the source-confirmed equivalent.

Do not select `b`/`c` arbitrarily: source-check if possible.

## 6.2. Variant 3 — reference contract conflict

Current:

```text
reference operation: обміняти p і q
```

General assignment says reference function changes the first value.

Swap requires modifying both `p` and `q`.

### Fix options

Use the source-backed intended rule.

Either:
- explicitly state that variant 3 uses two `int&` parameters and that this is the intended exception;
- OR restore a source-backed single-reference operation.

Do not leave the mismatch implicit.

## 6.3. Pointer target

Retain the current clarified rule:

- pointer function receives the address of the first variable unless a variant explicitly says otherwise.

Make sure every row is compatible with that rule.

## 6.4. Dynamic object order

Retain:
- reference operation;
- const-reference call;
- pointer operation;
- only then compute dynamic-object initial value.

## Acceptance

For every variant 1–20, internal QA must be able to write:

```text
reference target(s): ...
const T& target: ...
pointer target: ...
dynamic formula evaluated after: ...
```

No blank target allowed.

---

# 7. P0 BLOCKER — Appendix B C++ code

Current code contains:

```cpp
std::cout << 10 << '\\n';
std::cout << 0b1010 << '\\n';
std::cout << 0xA << '\\n';
```

This is wrong C++ for a newline character.

It produces `-Wmultichar` warnings and does not print three lines `10`.

## Replace with

```cpp
#include <iostream>

int main()
{
    std::cout << 10 << '\n';
    std::cout << 0b1010 << '\n';
    std::cout << 0xA << '\n';
    return 0;
}
```

## Mandatory verification

Compile:

```text
g++ -std=c++17 -Wall -Wextra -pedantic
```

Expected:
- return code 0;
- no warnings.

Run executable.

Expected exact output:

```text
10
10
10
```

---

# 8. P1 MAJOR — Appendix A C++ escape

Current:

```cpp
std::cout << "C++ environment is ready.\\n";
```

This prints literal `\n`.

Replace with:

```cpp
std::cout << "C++ environment is ready.\n";
```

Compile cleanly and run.

Expected output should contain the message followed by a real newline.

---

# 9. P1 MAJOR — Native Word TOC

Current “Зміст” is a static bullet list.

OOXML field audit found:
- PAGE field: yes
- TOC field: no

## Required

Create a real Word TOC field based on Heading styles.

At minimum include:
- Передмова;
- Як працювати з посібником;
- Lab 1–10;
- Appendix A;
- Appendix B.

Prefer Heading 1 only for a concise TOC.

TOC must show page numbers.

Update/materialize fields before final render if needed.

## Acceptance

OOXML contains `TOC` in `w:instrText`.

Rendered page 2 visibly shows entries and page numbers.

---

# 10. P1 MAJOR — Appendix B equation rendering

Current:

```text
d_2b^2 + d_1b^1 + d_0b^0
```

This is still raw TeX-like notation.

## Required

Render as a proper Word equation / OMML or high-quality native formatted equation.

Intended expression:

```text
d₂b² + d₁b¹ + d₀b⁰
```

Prefer real subscript/superscript/equation formatting.

Do not leave underscores/carets.

---

# 11. P1 MAJOR — remove duplicate testing sections

## Lab 4

Merge:
- `Тестування`
- `10. Тестування програми`

into ONE section:

`10. Тестування програми`

Preserve unique requirements from both.

## Lab 5

Same.

## Lab 7

Same.

## Acceptance

Each lab contains exactly one student-facing testing section.

Search headings:
- no unnumbered standalone `Тестування` immediately before `10. Тестування програми`.

---

# 12. P1 MAJOR — remove Lab 9 duplicate paragraph

After the Lab 9 variants table there are two near-identical paragraphs describing:
- reference result;
- `const T&` result;
- pointer result;
- dynamic result;
- 3–5 tests;
- memory scheme.

Keep one clean paragraph.

---

# 13. P1 MAJOR — compound assignment pedagogy

The course currently uses compound operators before properly introducing them.

## Lab 4

Before first substantive use add a concise note:

```text
Запис `sum += value` є скороченням для `sum = sum + value`.
Запис `++i` збільшує `i` на 1, а `--i` зменшує `i` на 1.
```

Do not over-expand.

## Lab 5

Before `/=` use, add:

```text
Запис `number /= 10` є скороченням для `number = number / 10`.
```

Keep focus on functions.

## Acceptance

A first-year student never meets:
- `+=`
- `/=`
- `++`
- `--`

without prior or immediate explanation.

---

# 14. P1 MAJOR — unsupported grading scale

Current page 4 contains a fixed 100-point distribution.

The provided project source does NOT establish that exact scale.

## Required decision

Search authoritative course/institution source.

If authoritative grading exists:
- use it exactly.

If not:
- remove the invented numbers.

Recommended neutral replacement:

```text
Конкретні критерії та шкалу оцінювання визначає викладач відповідно до робочої програми дисципліни.
```

Do not invent another point distribution.

---

# 15. P1 MAJOR — terminology normalization

Normalize student-facing prose.

Preferred:

- `input` → вхідні дані / введення
- `output` → результат / виведення
- `Reference-операція` → операція через посилання
- `Pointer-операція` → операція через вказівник
- `pointer-функція` → функція з параметром-вказівником / функція, що працює через вказівник
- `scalar-об’єкт` → скалярний об’єкт
- `dynamic object` → динамічний об’єкт
- `edge case` → граничний випадок
- `toolchain` → набір інструментів

Keep English where it is actual code/tool syntax:
- `std::cin`
- `std::cout`
- `input.txt`
- `output.txt`
- MinGW-w64
- Visual Studio
- compiler command names
- identifiers in code.

Do not translate code.

---

# 16. P2 MINOR — remove blank pages

Current render has:
- blank page 21;
- blank page 59.

Inspect source page breaks/empty paragraphs.

Remove if not intentionally required by a print-imposition rule.

Do not create new blank pages elsewhere.

---

# 17. Preserve current PASS areas

Do NOT damage these.

## A4

Current A4 setup passes.

Preserve:
- 210 × 297 mm;
- current reasonable margins.

## Table headers

All variant tables currently use repeating header rows.

Preserve `tblHeader`.

## Row splitting

Most variant rows currently use `cantSplit`.

Preserve unless layout requires a deliberate change.

## Code block line breaks

Current normal laboratory code blocks use real line breaks.

Do not regress to literal layout `\n`.

## Numerical data

Do not change:
- Lab 2 20 checked outputs;
- Lab 5 current 20 checked outputs;
- Lab 10 current 20 shared outputs;
unless a fresh calculation finds a real error.

Current audit found them correct.

## Labs 8 and 10

These chapters currently pass all major chapter gates.

Do not rewrite them wholesale.

---

# 18. Full source-integrity search before variant edits

Before editing Lab 3/4/6:

Run a repository-wide search for:

```text
score, attempts
temperature, humidity
balance, purchase
speed, limit
length, width
age, hasCard
level, minutes
score, absences
responseMs, errorPercent
messages, badPercent
total, damaged
distance, charge
attempts, correct
value % 3 == 0
Елементи поза [-5, 5]
```

Search:
- working tree;
- ignored files if accessible;
- backup directories;
- git history;
- old generated sources.

Record internally which source supplied each restored condition.

Do not include the audit trail in the student book.

---

# 19. Mandatory full C++ audit after fixes

Extract every complete correct example.

Compile:

```text
g++ -std=c++17 -Wall -Wextra -pedantic
```

Acceptance:
- every full correct example compiles;
- zero warnings from full correct examples;
- intentionally wrong snippets excluded and clearly labelled.

Then execute examples with explicit output claims:
- Lab 1 samples;
- Lab 2 samples;
- Lab 4 sum sample;
- Lab 5 square sample;
- Appendix A;
- Appendix B.

Compare actual output with book claim.

---

# 20. Mandatory numerical audit after fixes

Recompute:

## Lab 2
20/20.

## Lab 5
20/20.

## Lab 10
20/20 using C++ remainder semantics.

## Appendix B
- 101101₂;
- 26₁₀;
- 2F₁₆;
- D6 conversion;
- 0–15 table;
- C++ literal output.

No “verified” label without a fresh calculation.

---

# 21. Mandatory variant audit after fixes

Create internal matrix:

| Lab | Rows | Complete | Deterministic | Source verified | Status |
|---|---:|---:|---:|---:|---|
| 1 | 20 | 20 | 20 | 20 | PASS |
...
| 10 | 20 | 20 | 20 | 20 | PASS |

Every lab must have:
- 20 rows;
- 20 complete;
- 20 deterministic.

For damaged-source labs, source verification must explicitly resolve the previously broken rows.

---

# 22. Mandatory DOCX audit after fixes

Check:

- A4;
- native TOC field;
- PAGE field;
- headings;
- table header repeat;
- `cantSplit`;
- code font;
- no raw Markdown;
- no raw TeX;
- no accidental `\\n`;
- no U+FFFD/U+FFFE;
- no blank-page regression.

---

# 23. Mandatory visual QA

Render final DOCX to PDF/PNGs.

Inspect ALL pages.

No spot-check-only approval.

Specifically open at 100%:

- title;
- TOC;
- Lab 1 pages containing `\n`;
- Lab 3 full variant table;
- Lab 4 variant 18 and test section;
- Lab 5 test section;
- Lab 6 variant 15;
- Lab 7 test section;
- Lab 9 assignment/table/post-table area;
- Lab 10 shared example;
- Appendix A code;
- Appendix B equation and code.

---

# 24. Repair acceptance gates

The repaired document is READY only when all pass.

## FIX-G1
Lab 1 `\n` restored in all three places.

## FIX-G2
Lab 3 all 20 variants complete and source-backed.

## FIX-G3
Lab 4 variant 18 resolved and source-backed.

## FIX-G4
Lab 6 variant 15 resolved and source-backed.

## FIX-G5
Lab 9 all 20 variants operationally deterministic.

## FIX-G6
Appendix A code prints a real newline.

## FIX-G7
Appendix B code compiles with zero warnings and prints:

```text
10
10
10
```

## FIX-G8
Native Word TOC exists and displays page numbers.

## FIX-G9
Appendix B formula is properly typeset.

## FIX-G10
No duplicate testing sections in Labs 4/5/7.

## FIX-G11
No duplicate Lab 9 post-table instruction.

## FIX-G12
Compound operators are introduced before use.

## FIX-G13
Unsupported grading scale resolved.

## FIX-G14
Terminology normalized.

## FIX-G15
No unintended blank pages.

## FIX-G16
All 10 labs have exactly 20 complete variants.

## FIX-G17
All full correct C++ examples compile with zero warnings.

## FIX-G18
All checked numerical results pass.

## FIX-G19
DOCX technical gates pass.

## FIX-G20
Full 100% visual QA pass.

---

# 25. Required final report

Create:

`POST_FIX_MULTIGATE_REPORT.md`

It must include:

- exact audited DOCX path;
- total pages;
- FIX-G1…FIX-G20;
- variant matrix;
- compile matrix;
- numerical matrix;
- source-integrity resolution for Lab 3/4/6;
- visual QA confirmation.

Do not include this report inside the student manual.

---

# 26. Final rule

Do not say:

```text
READY
```

until:
- every blocker is resolved;
- every major is resolved;
- all FIX-G1…FIX-G20 pass;
- full multigate review has been rerun against the exact rebuilt DOCX.

If any source-backed variant cannot be recovered:

```text
NOT READY — SOURCE BLOCKER
```

Do not invent missing assignment text to force a green dashboard.
