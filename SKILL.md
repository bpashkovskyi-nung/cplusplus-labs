---
name: cplusplus-practicum-docx-qa
description: >
  Mandatory post-build quality assurance for the C++ laboratory practicum DOCX.
  Run this skill every time the practicum is created, rebuilt, edited, reformatted,
  or claimed to be ready. It audits structure, all 10 laboratories, exactly 20
  variants per laboratory, C++ examples, numerical examples, DOCX/OOXML formatting,
  tables, TOC, A4 layout, language, artifacts, and full visual rendering.
---

# C++ Practicum DOCX QA

## Purpose

This skill is the mandatory final quality gate for the C++ laboratory practicum.

It is not a writing prompt and not a new rewrite task.

Its job is to answer one question:

> **Can this exact DOCX be given to first-year students as a finished teaching manual?**

The agent must run this skill after every meaningful change to the practicum DOCX and before saying that the document is finished, ready, final, approved, exported, or successfully rebuilt.

The audit must inspect the **actual generated DOCX**, not only the Markdown/QMD sources.

---

# 1. Mandatory invocation rule

Run this QA whenever the current task:

- creates the practicum DOCX;
- updates the practicum DOCX;
- edits any laboratory used by the practicum;
- changes Quarto/Pandoc/DOCX generation;
- changes the reference DOCX/template;
- changes styles, code blocks, tables, equations, page layout, TOC, headers, or footers;
- changes individual variants;
- repairs a previously reported defect;
- asks whether the practicum is ready;
- asks for final review;
- asks to regenerate/export/rebuild the manual.

Do not skip QA because:
- the change is “small”;
- only one laboratory changed;
- the source file looks correct;
- the build command succeeded;
- a previous version already passed;
- the document was checked earlier.

Every newly generated DOCX must be checked again.

---

# 2. Project invariants

These are non-negotiable.

## 2.1. Course structure

The manual contains exactly 10 laboratory works:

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

After the laboratories:

- Додаток А. Встановлення та перевірка середовища розробки
- Додаток Б. Системи числення

## 2.2. Variant count

**Every laboratory must contain exactly 20 individual variants.**

Never accept 15 variants.

Ignore any old source, prompt, note, or template that says 15 variants.

The valid numbering inside each laboratory is:

`1, 2, 3, ..., 20`

No duplicates.
No omissions.
No variant 0.
No variant 21.

Appendices do not have individual variants.

## 2.3. Language

The student-facing manual is Ukrainian.

There must be **no Russian-language student text**.

English is allowed where technically appropriate:
- C++ keywords and identifiers;
- library names;
- compiler/tool names;
- filenames;
- commands;
- literal program output when the task intentionally specifies English output.

Do not allow random mixed-language prose when a normal Ukrainian term exists.

---

# 3. Source priority

When source cross-checking is required, use this order:

1. current task requirements;
2. project-level rules;
3. agreed practicum structure;
4. authoritative source of the specific laboratory;
5. current DOCX;
6. older generated manuals.

Typical project files may include:

- `PROGRAMMING_PRACTICUM_PROJECT_SOURCE_FULL.md`
- `01_practicum_structure_proposal.md`
- separate laboratory `.qmd`, `.md`, or `.docx` files
- Quarto project files
- previous combined manual versions

If a condition is truncated in the DOCX, **do not reconstruct it from intuition**.

Find it in an authoritative source.

If the source cannot be found, mark the condition as **UNVERIFIED / BLOCKER**.

Never silently invent missing categories, thresholds, operators, examples, or outputs.

---

# 4. Target document discovery

Prefer:

`cplusplus_practicum_manual.docx`

If that exact file is absent:

1. find candidate practicum DOCX files;
2. prefer the file produced by the current task;
3. otherwise prefer the newest explicit final/manual output;
4. record the exact path audited.

Never audit an older DOCX by accident while declaring a newer one ready.

The QA report must name the exact audited file.

---

# 5. Audit modes

## Mode A — post-build QA

Use when the agent has just created or modified the manual.

If a defect is found and the current task permits editing:

1. record the defect;
2. fix the source/generation pipeline;
3. rebuild;
4. rerun the entire QA from the beginning.

Do not only recheck the page that failed.

## Mode B — audit-only

Use when the user asks only for review/checking.

Do not modify the manual unless explicitly asked.

Produce the full QA report with evidence.

---

# 6. Severity levels

Use exactly these severities.

## BLOCKER

The document must not be distributed.

Examples:
- missing or incomplete variant;
- wrong number of variants;
- broken C++ example;
- code rendered as literal `\n` sequences;
- empty TOC;
- major table truncation;
- raw Markdown/LaTeX in student-facing output;
- missing laboratory;
- wrong verified answer;
- ambiguous task that permits materially different solutions.

## MAJOR

Serious pedagogical or publishing defect.

Examples:
- table header does not repeat;
- duplicated section;
- poor terminology;
- malformed equation;
- wrong page format;
- missing output block;
- inconsistent lab structure.

## MINOR

Polish issue that does not prevent correct use.

Examples:
- awkward page break;
- excessive whitespace;
- footer on title page;
- minor typographic inconsistency.

A document is **READY** only if:

- BLOCKER count = 0
- MAJOR count = 0

MINOR findings may remain only if the final response explicitly lists them and the current task does not require complete polishing.

For the standard post-build workflow, prefer fixing MINOR issues too.

---

# 7. Mandatory full audit workflow

Run all stages.

Do not stop after finding the first failure.

---

# STAGE 1 — File integrity

Check:

- DOCX exists;
- file is readable;
- ZIP/OOXML package is not corrupt;
- `word/document.xml` exists;
- relationships resolve sufficiently for normal opening;
- document can be opened/rendered.

If the DOCX is corrupt:

**BLOCKER — stop all readiness claims**, but still report what could be checked.

---

# STAGE 2 — Required book structure

Verify the actual DOCX contains:

- title page;
- title `Програмування мовою C++`;
- subtitle/descriptor for the laboratory practicum;
- `Зміст`;
- `Передмова`;
- `Як працювати з посібником`;
- exactly 10 laboratory headings;
- exactly 2 appendix headings.

Each laboratory must have a visible heading:

`Лабораторна робота №N`

and its correct title.

Check that no laboratory starts directly with `Мета роботи` without its own heading.

Check order 1 → 10.

Check that appendices follow laboratory 10.

Any missing, duplicated, or reordered laboratory is a BLOCKER.

---

# STAGE 3 — TOC

The TOC must be real and populated.

Check both:

## Structural check

The DOCX contains a valid TOC field or a deliberately materialized static TOC.

For a Word field, inspect `w:instrText` for `TOC`.

## Visual check

The rendered document shows entries under `Зміст`.

At minimum the TOC must visibly include:

- Передмова
- Як працювати з посібником
- Лабораторні №1–10
- Додаток А
- Додаток Б

A heading `Зміст` followed by a blank page is a BLOCKER.

If the TOC field exists but renders blank, it still fails.

---

# STAGE 4 — Page format and sections

Check OOXML section settings.

The main document must use A4:

- width ≈ 210 mm
- height ≈ 297 mm

In Word twips this is approximately:

- 11906 × 16838

Allow small implementation tolerances.

If the whole manual is US Letter, mark MAJOR.

If a landscape section is intentionally used for a wide table, that section is allowed if:
- it is local;
- page orientation returns to portrait afterward;
- the table is more readable;
- the content is not clipped.

Check:
- sensible margins;
- page numbering;
- title page does not show an unnecessary visible page number/footer if avoidable;
- no source filename in headers/footers.

---

# STAGE 5 — Laboratory local structure

For each laboratory 1–10, verify the expected student-facing structure is present and coherent.

Typical sections:

1. Мета роботи
2. Очікувані результати
3. Що потрібно знати перед початком
4. Теоретичні відомості
5. Приклади
6. Типові помилки
7. Міні-вправи
8. Лабораторне завдання
9. Індивідуальні варіанти
10. Тестування програми
11. Підготовка до захисту
12. Контрольні запитання
13. Самоперевірка
14. Що подати

Minor editorial variation is allowed.

However, fail if:
- major required pedagogical section is missing without reason;
- there are duplicate near-identical sections;
- numbering unexpectedly continues from another laboratory;
- student-facing audit/meta sections appear.

---

# STAGE 6 — Exactly 20 variants in every lab

This is mandatory.

For each laboratory:

1. locate the individual variant section;
2. extract all variant numbers;
3. confirm exactly 20 entries;
4. confirm exact set `{1..20}`;
5. confirm no duplicate number;
6. confirm every row/item contains a non-empty task;
7. confirm no content is visibly truncated.

Produce an internal matrix:

| Lab | Count | Missing | Duplicate | Truncated | Status |
|---|---:|---|---|---|---|

All ten rows must PASS.

Do not judge success by counting table rows alone.

A row with only a fragment is not a valid variant.

---

# STAGE 7 — Truncation heuristics for variants

For every variant, automatically flag suspicious content.

Examples of suspicious endings:

- `якщо`
- `якщо ... < 0` when more categories are required
- trailing `&&`
- trailing `||`
- trailing comparison operator
- unmatched `(`
- unmatched backtick
- unmatched quote
- sentence ending immediately after a partial formula
- empty expected-output cell
- missing category in a multi-category task
- row abruptly ending where source has additional text

Also flag:
- text cut at page/table boundary;
- malformed Unicode replacement characters;
- broken logical expression.

Every suspicious row must be manually/source cross-checked.

---

# STAGE 8 — Laboratory-specific invariant checks

## Lab 1

Must stay within:
- `.cpp`
- `main`
- `std::cout`
- text literals
- braces
- semicolon
- `return`
- `\n`
- compile/run workflow

Main variants: 20.

Do not require variables, input, conditions, loops, arrays, strings as type, references, pointers, files, or own functions.

## Lab 2

Core:
- variables;
- `int`;
- `double`;
- `std::cin`;
- arithmetic;
- integer division;
- `%`;
- `const`;
- `static_cast<double>`.

All 20 numerical table results must be recalculated.

## Lab 3

Every variant must define a **complete classification task**.

If the lab specifies four mutually exclusive categories, every variant must actually provide all categories or otherwise fully define four outcomes.

Pay special attention to any row that contains only the `invalid` rule.

All 20 must be source-verified if the current/previous DOCX showed truncation.

## Lab 4

Core:
- `for`;
- boundaries;
- count;
- sum;
- `while`;
- `do...while`;
- simple `break` / `continue`.

Every predicate in 1–20 must be complete.

If explanatory text references divisibility by both 3 and 5, the corresponding predicate must actually express the intended complete logic.

## Lab 5

Core:
- functions;
- parameters;
- arguments;
- value passing;
- `return`;
- local scope;
- prototypes;
- decomposition.

For every “verified” example, recompute the result.

Pay special attention to digit predicates.

Do not trust a printed result only because it is labelled verified.

## Lab 6

Core:
- fixed 1D array;
- zero-based index;
- `0 <= i < SIZE`;
- count/sum/min/max/index.

Every predicate must be complete.

Conditions “inside” / “outside” an interval must have both boundaries when required.

## Lab 7

Core:
- fixed rectangular 2D array;
- row/column indices;
- nested loops;
- global + row/column aggregation.

Check all 20 table rows for full global and row/column tasks.

## Lab 8

Core:
- `std::string`;
- `char`;
- `std::getline`;
- indexed traversal;
- ASCII limitation;
- two predicate functions;
- copy + replacement.

Exactly 20 group pairs.

Check group A/B cells are non-empty.

## Lab 9

Core:
- value;
- reference;
- `const T&`;
- address;
- pointer;
- dereference;
- `nullptr`;
- one scalar dynamic object via `new/delete`.

The assignment must be **operationally unambiguous**.

For each variant a student must know:
1. which value is changed by the reference operation;
2. which value is read by the `const T&` function;
3. which object's address is passed to the pointer operation;
4. the exact operation applied through the pointer;
5. when the dynamic object's initial value is computed;
6. whether formulas use values before or after earlier mutations;
7. the order of all operations.

If two materially different solutions both satisfy the wording, mark BLOCKER.

## Lab 10

Core:
- `<fstream>`;
- `std::ifstream`;
- `std::ofstream`;
- file open checks;
- `while (input >> value)`;
- count/sum/average;
- empty file;
- `output.txt`.

Exactly 20 predicates.

Recalculate the shared checked example for all 20 variants.

---

# STAGE 9 — Student-facing internal/meta garbage

Search the actual DOCX text.

The following must not appear as student-facing content:

- `Dependency audit`
- `Overload audit`
- `Pace audit`
- `Parity audit`
- `Variants parity audit`
- `Scope audit`
- `Final scope`
- `20-variant feasibility audit`
- `Acceptance criteria`
- `Quality gates`
- `Source of truth`
- `Codex`
- references to prompt engineering
- internal workflow instructions
- internal QA reports

If found in the book body: MAJOR or BLOCKER depending on extent.

---

# STAGE 10 — Raw Markdown / Quarto / LaTeX artifacts

Search the actual DOCX text and rendered pages.

Student-facing DOCX must not show:

- triple backtick fences;
- `{.cpp}`;
- `:::`;
- `::: {.warning}`;
- `::: {.important}`;
- `::: {.tip}`;
- `::: {.note}`;
- raw inline backticks around code;
- raw `**bold**`;
- raw `- [ ]`;
- raw `\[` / `\]`;
- raw Markdown heading markers;
- raw Quarto syntax.

Inline code must be rendered as formatted text, not surrounded by visible backticks.

Checkboxes should render as:
- `☐`
or native Word checkboxes.

Equations must be rendered normally.

Any widespread raw formatting artifact is BLOCKER.

---

# STAGE 11 — Literal `\n` audit

Search all visible document text for literal backslash-n.

Classify every hit.

## Allowed

Inside actual C++ string/character literals:

```cpp
std::cout << "Hello\n";
std::cout << '\n';
```

## Not allowed

As a replacement for real line breaks:

```text
#include <iostream>\n\nint main()
```

or:

```text
Count: 3\nSum: 12
```

or in prose.

If code blocks use literal `\n` to encode layout, mark BLOCKER.

Do not “fix” this with a blind global replacement.

---

# STAGE 12 — Code block structure

Inspect the actual DOCX.

Every substantial code example must:

- use a monospaced style/font;
- preserve indentation;
- use real line breaks;
- be visually separated from prose;
- not contain Markdown fences;
- not contain `{.cpp}`;
- be copyable as text.

The code must not be stored as one giant paragraph with escaped line separators.

Input/output examples must also use real line breaks.

---

# STAGE 13 — C++ compile gate

Extract all **complete, intentionally correct** C++ examples.

Compile with:

```text
g++ -std=c++17 -Wall -Wextra -pedantic
```

or equivalent Clang flags.

Do not compile:
- intentionally wrong examples;
- fragments that are explicitly only partial snippets;
- pseudocode.

For every full example verify:
- includes are sufficient;
- syntax is valid;
- no accidental smart quotes;
- no hidden encoding corruption;
- no C-style casts when not intended;
- `std::` usage is correct;
- no non-standard VLA;
- no unintended undefined behavior;
- no premature construct from a future lab.

Record:
- full examples found;
- compiled successfully;
- failed;
- warnings requiring correction.

Any supposedly correct full example that does not compile is BLOCKER.

---

# STAGE 14 — Intentionally incorrect examples

Incorrect examples are allowed only when:

- clearly labelled as intentionally wrong;
- the error is pedagogically relevant;
- the text explains what is wrong;
- a corrected version or clear correction follows;
- the student cannot reasonably mistake it for recommended code.

If an incorrect example is presented as normal working code: BLOCKER.

---

# STAGE 15 — Numerical verification

Programmatically recalculate any table or section that claims checked/verified numerical outputs.

Mandatory targets:

- Lab 2 control values;
- Lab 5 digit-analysis examples;
- Lab 10 shared file example;
- Appendix B conversions.

Also recalculate any other explicit “verified” table found.

Do not trust generated arithmetic.

If a published “verified” value is wrong: BLOCKER.

---

# STAGE 16 — Technical accuracy checks

Search for or manually inspect risky statements.

The manual must not state:

- “масив — це вказівник”;
- `char` is always an ASCII character;
- out-of-bounds access always crashes;
- `ptr = nullptr` frees allocated memory;
- a pointer can safely be dereferenced after `delete`;
- `while (!input.eof())` is the correct standard read loop;
- VLA is standard local C++;
- integer division magically becomes real because result variable is `double`.

Check related explanations in the appropriate labs.

---

# STAGE 17 — Terminology audit

Student prose should prefer:

- вхідні дані / введення instead of random `input`;
- результат / виведення instead of random `output`;
- область видимості instead of `scope`;
- посилання for reference;
- вказівник for pointer;
- розіменування for dereference;
- вихідний код for source code;
- запуск for run;
- компіляція / збирання depending context.

Allowed exceptions:
- literal program outputs;
- filenames;
- toolchain names;
- command-line terms;
- first introduction of an English technical term in parentheses.

Flag systematic uncontrolled code-switching as MAJOR.

---

# STAGE 18 — Russian-language audit

Search all student-facing prose for Russian text.

No Russian-language paragraphs, headings, instructions, comments, or task statements are permitted.

Do not falsely flag:
- English;
- C++ code;
- Ukrainian words that share spelling with Russian.

Any actual Russian student-facing text is MAJOR.

---

# STAGE 19 — Duplicate content audit

Detect exact and near-duplicate adjacent headings/paragraphs.

Specifically check:

- duplicate appendix headings;
- repeated `Тестування` sections;
- repeated instructions after variant tables;
- repeated submission requirements;
- duplicate laboratory heading;
- duplicate appendix introduction.

A visible duplicate that makes the book look mechanically assembled is MAJOR.

---

# STAGE 20 — Tables

Inspect all tables structurally and visually.

For tables spanning pages:

- header row repeats;
- column labels remain visible;
- row does not split unnecessarily;
- no content is clipped;
- no formula is truncated;
- no row ends mid-condition;
- table fits page margins.

Inspect OOXML for:
- header row repetition (`tblHeader`) where appropriate;
- row split prevention (`cantSplit`) where appropriate.

If a 5-column table is unreadable on A4:
- landscape section is allowed;
- or a different student-readable layout may be used.

Do not reduce font until the task becomes difficult to read.

---

# STAGE 21 — Equations and number-system appendix

Appendix B must not show raw LaTeX delimiters.

Check:

- positional-value formula renders correctly;
- binary → decimal arithmetic is correct;
- decimal → binary conversion is correct;
- hex → decimal conversion is correct;
- binary ↔ hex grouping is correct;
- table 0–15 is correct;
- `0b` and `0x` examples are correct.

No raw `\[` or `\]`.

No broken superscript/subscript artifacts.

---

# STAGE 22 — TOC/headings correspondence

Compare TOC entries to actual headings.

Check:
- all 10 labs appear;
- no duplicate appendix entries;
- page numbers correspond after final render;
- no internal editorial headings appear in TOC;
- TOC does not contain source filenames.

---

# STAGE 23 — Headers and footers

Check visually:

- title page is clean;
- page numbering is sensible;
- no accidental footer on title if the design intends a clean title page;
- no broken header text;
- no filename/path;
- no isolated bullet or separator.

Footer/header defects are usually MINOR unless they obscure content.

---

# STAGE 24 — Visual rendering

This stage is mandatory.

A successful DOCX build is not sufficient.

Render the DOCX to PDF with an available reliable renderer.

Then inspect **all pages**.

Recommended method:

1. render PDF;
2. create page images or contact sheets;
3. visually scan every page;
4. open suspicious pages individually at larger scale.

Do not rely only on extracted text.

Visual QA must catch:

- empty TOC;
- raw Markdown;
- literal `\n`;
- code collapsed into one line;
- clipped tables;
- missing repeated table headers;
- odd page breaks;
- duplicate headings;
- formulas shown as raw LaTeX;
- very dense unreadable tables;
- huge blank areas;
- orphan headings;
- footer/title problems;
- text outside page bounds.

Record total rendered pages.

---

# STAGE 25 — Final cross-check after repairs

If any file was changed after QA began:

1. rebuild the DOCX;
2. throw away the previous QA result;
3. rerun all mandatory stages on the new file;
4. rerender visually.

Never mark a repaired document READY using the QA report from the pre-repair version.

---

# 8. Mandatory QA report

Create:

`practicum_docx_qa_report.md`

Do not include it in the student-facing book.

Recommended structure:

```markdown
# Practicum DOCX QA Report

Audited file: ...
Audit date: ...
Rendered pages: ...

## Final status
READY / NOT READY

## Gate summary

| Gate | Status | Notes |
|---|---|---|
| Q1 File integrity | PASS/FAIL | ... |
...

## Variant matrix

| Lab | Variants | Complete | Source-checked | Status |
|---|---:|---:|---:|---|
| 1 | 20 | 20 | ... | PASS |
...

## C++ compile audit
- full examples detected:
- compiled:
- failed:
- warnings requiring fixes:

## Numerical audit
...

## Visual QA
...

## Findings

### BLOCKER
1. ...

### MAJOR
1. ...

### MINOR
1. ...
```

Optionally also create machine-readable:

`practicum_docx_qa.json`

if useful for automation.

---

# 9. QA gates

Use these final gates.

## Q1 — File integrity
DOCX opens and renders.

## Q2 — Structure
Title, preface, how-to-use, 10 labs, 2 appendices.

## Q3 — TOC
TOC exists and visibly contains entries.

## Q4 — A4/layout
Main document is A4 and readable.

## Q5 — 20 variants
Every lab has exactly 20 variants.

## Q6 — Variant completeness
All 200 variants are complete and non-truncated.

## Q7 — Source integrity
Previously damaged/suspicious variants are source-verified.

## Q8 — Markdown cleanliness
No raw Markdown/Quarto artifacts.

## Q9 — `\n` cleanliness
No literal layout `\n` artifacts.

## Q10 — Code rendering
Code uses real lines and indentation.

## Q11 — C++ compile
All complete correct examples compile under C++17.

## Q12 — Numerical correctness
Checked numerical examples are correct.

## Q13 — Technical accuracy
No known conceptual falsehoods.

## Q14 — Lab 9 determinism
Reference/pointer/dynamic task is unambiguous.

## Q15 — Tables
No clipped/truncated table content; headers repeat.

## Q16 — Language
Ukrainian student-facing prose; no Russian.

## Q17 — Duplicates
No obvious duplicate sections/headings.

## Q18 — Appendices
Both appendices render correctly and stay in scope.

## Q19 — Visual QA
Every rendered page inspected.

## Q20 — Final rebuild integrity
No edits occurred after the audited build.

---

# 10. Readiness rule

The agent may say:

> `DOCX готовий`

or equivalent only when:

- Q1–Q20 are PASS;
- BLOCKER = 0;
- MAJOR = 0;
- the QA was run against the exact final DOCX;
- the visual render was produced after the final rebuild.

If any mandatory gate fails, the final status must be:

> **NOT READY**

Do not soften this to:
- “mostly ready”;
- “ready except...”;
- “should be fine”;
- “build succeeded”.

A failed required gate means not ready.

---

# 11. Automatic repair loop for generation tasks

When this skill is invoked as part of a task that is already allowed to modify the book:

```text
build
→ audit
→ fix
→ rebuild
→ full re-audit
→ repeat until Q1–Q20 PASS
```

Do not ask for confirmation for obvious technical repairs such as:
- restoring formatting;
- fixing raw Markdown rendering;
- restoring source-backed truncated text;
- correcting a verified arithmetic error;
- repeating a table header;
- changing Letter to A4;
- removing an accidental duplicate;
- making code multiline.

If a repair requires a real pedagogical decision that is not supported by source material, do not invent it.

Report the ambiguity as a blocker.

---

# 12. Minimal final response after successful QA

When all gates pass, report concisely:

- audited DOCX path/name;
- Q1–Q20 PASS;
- 10 laboratories confirmed;
- 20 variants in every laboratory confirmed;
- number of full C++ examples compiled;
- number of numerical examples/tables checked;
- rendered page count;
- visual QA completed;
- final status: READY.

Do not dump the full internal audit unless requested.

---

# 13. Minimal final response when QA fails

Report:

- final status: NOT READY;
- number of BLOCKER / MAJOR / MINOR findings;
- the most important concrete failures;
- path to `practicum_docx_qa_report.md`.

Do not claim completion.

---

# 14. Principle

The source files can look perfect while the DOCX is broken.

Therefore:

> **The generated DOCX is the artifact under test.**

Always inspect what the student will actually open.
