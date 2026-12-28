# MULTIGATE × MULTICHAPTER REVIEW REPORT

## Artifact under test

- **DOCX:** `cplusplus_practicum_manual_FINAL.docx`
- **Rendered pages:** 64
- **Review mode:** full multi-gate × multi-chapter audit
- **Final status:** **NOT READY**

This report evaluates the actual generated DOCX, not only its source files.

---

# 1. Executive summary

The current version is substantially better than earlier builds:

- A4 is correctly configured.
- The title page is clean.
- All 10 laboratory chapters exist and are in the correct order.
- Both appendices exist.
- Code blocks now use real line breaks instead of layout-encoded `\n`.
- Large variant tables have repeating header rows.
- Each laboratory table has 20 numbered rows.
- Lab 2 numerical table is correct.
- Lab 5 numerical examples are now correct, including variant 14.
- Lab 10 shared numerical example is correct for all 20 variants.
- Raw Markdown/Quarto artifacts are gone.
- The book no longer exposes internal audit/Codex/prompt sections.

However, the document still contains **distribution-blocking defects**:

1. Lab 1 lost the literal `\n` token from explanatory/assignment/defense prose.
2. Lab 3 still has 14 incomplete individual variants.
3. Lab 4 variant 18 is internally inconsistent with its own explanation and cannot be source-verified from the bundled combined sources.
4. Lab 6 variant 15 is incomplete.
5. Lab 9 still contains an ambiguous variant contract and an inconsistent reference-operation case.
6. Appendix B contains C++ that compiles with warnings but does not do what the book claims.
7. Source integrity for the damaged Lab 3/4/6 rows cannot be established from the currently bundled combined sources because those sources contain the same damage.

There are also multiple MAJOR editorial/technical defects:
- no native Word TOC field/page-numbered TOC;
- duplicated testing sections in Labs 4, 5, and 7;
- duplicate instruction after the Lab 9 table;
- unsupported 100-point grading scale;
- compound assignment operators are used before being properly introduced;
- Appendix B positional formula is still displayed as TeX-like `d_2b^2` text;
- Appendix A contains an incorrect escaped newline;
- inconsistent Ukrainian/English terminology.

---

# 2. Severity summary

## BLOCKER

1. **Lab 1 — missing `\n` token in student-facing prose**
2. **Lab 3 — 14 incomplete variants**
3. **Lab 4 — variant 18 inconsistent / source unresolved**
4. **Lab 6 — variant 15 incomplete**
5. **Lab 9 — assignment determinism/parity defect**
6. **Appendix B — claimed C++ output is false**
7. **Damaged-variant source integrity is unresolved**

## MAJOR

1. No native Word TOC field / no page-numbered textbook TOC.
2. Lab 4 duplicate testing section.
3. Lab 5 duplicate testing section.
4. Lab 7 duplicate testing section.
5. Lab 9 duplicate post-table instruction.
6. Compound assignment operators are not properly introduced before first use.
7. Appendix A uses `"\\n"` and prints a literal backslash-n.
8. Appendix B positional formula is not properly typeset.
9. Unsupported 100-point grading scale appears without authority in project sources.
10. Mixed Ukrainian/English service terminology remains in student prose.

## MINOR

1. Blank page 21.
2. Blank page 59.
3. Static TOC entries omit page numbers.
4. Some pages have avoidable large white areas.
5. Some English example output labels remain where Ukrainian labels could be used.

---

# 3. Global book gates

| Gate | Status | Evidence |
|---|---|---|
| BOOK-G1 — File integrity | PASS | DOCX opens, OOXML is readable, LibreOffice render succeeds. |
| BOOK-G2 — Book skeleton | PASS | Title, TOC page, preface, usage section, Labs 1–10, Appendices A–B present. |
| BOOK-G3 — TOC populated | PASS WITH ISSUE | Page 2 contains entries, but it is a static bullet list without page numbers. Native TOC fails under DOCX-G2. |
| BOOK-G4 — A4 | PASS | Section audit: 8.27 × 11.69 in (A4). |
| BOOK-G5 — Page navigation | PASS WITH MINOR | Labs begin on new pages; title page has no footer. Blank pages 21 and 59 remain. |
| BOOK-G6 — No internal garbage | PASS | No Codex/prompt/audit/parity/scope sections in final book. |
| BOOK-G7 — No raw markup | PASS | No backticks, Markdown fences, `**`, Quarto callouts, or raw `\[...\]`. |
| BOOK-G8 — No layout `\n` | PASS | Real code line breaks are used. Double-escaped `\\n` remains only in appendices as a code defect, not layout encoding. |
| BOOK-G9 — Ukrainian student language | PASS WITH MAJOR TERMINOLOGY ISSUE | No Russian student prose found; extensive code-switching remains. |
| BOOK-G10 — Overall visual consistency | FAIL | Static TOC, duplicate sections, raw-style equation, blank pages, and appendix code defects remain visible. |

**Book result: NOT READY**

---

# 4. DOCX technical gates

## Structural audit

- Sections: **1**
- Orientation: **portrait**
- Page size: **A4**
- Margins: approximately L 0.85", R 0.85", T 0.80", B 0.75"
- `Different First Page`: **true**
- Tables: **12**
- All 12 tables have repeating header rows.
- Variant tables contain 21 rows each: 1 header + 20 variants.
- Most non-header table rows have `cantSplit`.

## Field audit

Fields found:
- `PAGE`: 1
- `TOC`: **0**

Therefore the current page-2 contents list is not a native Word TOC field.

| Gate | Status | Evidence |
|---|---|---|
| DOCX-G1 — A4 | PASS | A4 section confirmed. |
| DOCX-G2 — TOC field | FAIL | No `TOC` field exists; only `PAGE`. |
| DOCX-G3 — Code paragraph structure | PASS | Code is stored with real line breaks, not one escaped line. |
| DOCX-G4 — Table headers | PASS | All tables mark header rows as repeating. |
| DOCX-G5 — Row splitting | PASS | Variant rows use `cantSplit`; no major table-row split defect found. |
| DOCX-G6 — Fonts | PASS | Code is predominantly Consolas. |
| DOCX-G7 — Inline code | PASS | No visible Markdown backticks remain. |
| DOCX-G8 — Equations | FAIL | Appendix B still displays `d_2b^2 + d_1b^1 + d_0b^0` instead of a properly typeset equation. |
| DOCX-G9 — Footer/header | PASS WITH MINOR | Title page clean; footer/page number present from page 2. |
| DOCX-G10 — Encoding | PASS | No actual U+FFFE/U+FFFD found in DOCX XML/text; file-search artifacts are not present in the actual OOXML text. |

**DOCX technical result: FAIL**

---

# 5. Variant matrix

| Lab | Variant rows | Semantically complete | Source integrity | Numerical checked | Status |
|---|---:|---:|---|---:|---|
| 1 | 20 | 20 | PASS | N/A | PASS |
| 2 | 20 | 20 | PASS | 20/20 | PASS |
| 3 | 20 | **6** | **BLOCKED** | N/A | **FAIL** |
| 4 | 20 | **19** | **BLOCKED for v18** | N/A | **FAIL** |
| 5 | 20 | 20 | PASS | 20/20 | PASS |
| 6 | 20 | **19** | **BLOCKED for v15** | N/A | **FAIL** |
| 7 | 20 | 20 | PASS | N/A | PASS |
| 8 | 20 | 20 | PASS | N/A | PASS |
| 9 | 20 | 20 text-complete; contract not fully deterministic | FAIL/BLOCKED | N/A | **FAIL** |
| 10 | 20 | 20 | PASS | 20/20 | PASS |

**All 200 variant numbers exist, but the 200-variant semantic gate fails.**

---

# 6. C++ compile audit

## Full correct examples detected

| Chapter | Full examples |
|---|---:|
| Lab 1 | 2 |
| Lab 2 | 2 |
| Lab 3 | 0 |
| Lab 4 | 1 |
| Lab 5 | 1 |
| Lab 6 | 1 |
| Lab 7 | 1 |
| Lab 8 | 1 |
| Lab 9 | 0 |
| Lab 10 | 1 |
| Appendix A | 1 |
| Appendix B | 1 |
| **Total** | **12** |

Compilation command:

```text
g++ -std=c++17 -Wall -Wextra -pedantic
```

Results:

- 12/12 produced an executable.
- 11/12 compiled without warnings.
- Appendix B produced **3 `-Wmultichar` warnings**.

### Appendix A runtime

Current source:

```cpp
std::cout << "C++ environment is ready.\\n";
```

Actual output:

```text
C++ environment is ready.\n
```

It prints a literal backslash + `n`.

### Appendix B runtime

Current source:

```cpp
std::cout << 10 << '\\n';
std::cout << 0b1010 << '\\n';
std::cout << 0xA << '\\n';
```

Compiler warnings:

```text
warning: multi-character character constant [-Wmultichar]
```

Actual output is not three lines containing `10`; it is a concatenation involving the integer value of the multi-character literal.

The book explicitly claims that these statements print three lines `10`, therefore this is a factual/programming error.

**C++ compile/correctness gate: FAIL**

---

# 7. Numerical audit

## Lab 2

Input:
- `a = 2`
- `b = 3`
- `c = 4`

All 20 table rows were recomputed.

**Result: 20/20 correct.**

## Lab 5

Input:
- `123456`
- `555`
- `10`

All 20 digit-analysis variants were independently recomputed.

Current expected results:

```text
1, 1, 2, 0, 2, 0, 2, 1, 1, 1,
1, 0, 1, 1, 2, 1, 0, 1, 1, 1
```

All current values match.

Important: variant 14 is now correctly `→ 1`.

**Result: 20/20 correct.**

## Lab 10

Input file:

```text
-30 0 1 3 10 21 50 101 105 -101
```

All 20 predicates were recomputed using C++ remainder semantics.

All 20 count/sum/average triples match the book.

**Result: 20/20 correct.**

## Appendix B

Verified:
- `101101₂ = 45₁₀`
- `26₁₀ = 11010₂`
- `2F₁₆ = 47₁₀`
- `11010110₂ = D6₁₆`
- decimal/binary/hex table 0–15 is correct

But the C++ literals demonstration is semantically false because of `'\\n'`.

**Numerical/conversion content: PASS**
**Published C++ output claim: FAIL**

---

# 8. Chapter-to-chapter dependency audit

| From | To | Status | Issue |
|---|---|---|---|
| 1 → 2 | PASS | Variables/arithmetic introduced after first program. |
| 2 → 3 | PASS | Boolean logic builds on values and arithmetic. |
| 3 → 4 | FAIL | Lab 4 uses `+=`, `++`, `--` without a clear prior introduction/equivalence explanation. |
| 4 → 5 | FAIL | Lab 5 uses `/=` in digit processing although `/=` was not explicitly introduced. |
| 5 → 6 | PASS | Functions precede arrays; arrays do not require future topics. |
| 6 → 7 | PASS | 2D arrays build on 1D arrays and loops. |
| 7 → 8 | PASS | Strings build on indexing, loops, functions. |
| 8 → 9 | PASS | References/pointers follow functions and containers. |
| 9 → 10 | PASS | Files do not require future topics. |

---

# 9. Laboratory №1 — Середовище та перша програма

## Base gates

| Gate | Status | Evidence |
|---|---|---|
| CH-G1 Chapter identity | PASS | Correct heading/title, new page. |
| CH-G2 Intro quality | PASS | Clear motivation and next-step framing. |
| CH-G3 Goal | PASS | Matches first-program workflow. |
| CH-G4 Learning outcomes | PASS | 6 appropriate outcomes. |
| CH-G5 Prerequisites | PASS | No prior programming required. |
| CH-G6 Theory scope | PASS | Editor/compiler/main/output only. |
| CH-G7 Concept introduction order | **FAIL** | Literal `\n` has been deleted from explanatory prose. |
| CH-G8 Examples | PASS | Two usable examples. |
| CH-G9 Code correctness | PASS | 2/2 full examples compile. |
| CH-G10 Wrong-code pedagogy | PASS | Missing semicolon example clearly marked and corrected. |
| CH-G11 Typical errors | PASS | Relevant and technically reasonable. |
| CH-G12 Mini exercises | PASS | 6 exercises. |
| CH-G13 Main assignment clarity | **FAIL** | Requirement says “хоча б один раз [blank] у текстовому літералі”. The required construct is missing. |
| CH-G14 Scope discipline | PASS | No future topics required. |
| CH-G15 Exactly 20 variants | PASS | 20 rows. |
| CH-G16 Variant completeness | PASS | All 20 variants complete. |
| CH-G17 Variant parity | PASS | Same five-line output pattern. |
| CH-G18 Source integrity | PASS | No damaged variant rows found. |
| CH-G19 Testing | PASS | Initial, changed, and syntax-error recovery covered. |
| CH-G20 Defense preparation | **FAIL** | The list of things to explain contains a blank where `\n` should be. |
| CH-G21 Control questions | PASS | 10 questions. |
| CH-G22 Self-check | PASS | 6 items. |
| CH-G23 Submission | PASS | Coherent with lab. |
| CH-G24 No duplication | PASS | No duplicate section. |
| CH-G25 Visual quality | PASS | Code and table render clearly. |

## Special gates

| Gate | Status |
|---|---|
| L1-G1 Scope purity | PASS |
| L1-G2 First-program code | PASS |
| L1-G3 Five-line variants | PASS |

## BLOCKER detail

Three separate places lost `\n`:

1. explanation after the minimal program;
2. main assignment requirement;
3. defense-preparation list.

This is not a styling nit: the student-facing requirement is incomplete.

**Lab 1 status: FAIL**

---

# 10. Laboratory №2 — Змінні та лінійні обчислення

All major pedagogical and variant gates pass.

| Gate group | Status |
|---|---|
| CH-G1…CH-G25 | **25/25 PASS** |
| L2-G1 Arithmetic scope | PASS |
| L2-G2 Division explanation | PASS |
| L2-G3 20 numerical results | PASS |

Full examples: **2/2 compile cleanly**.

Numerical variants: **20/20 correct**.

**Lab 2 status: PASS**

---

# 11. Laboratory №3 — Логіка та розгалуження

## Critical variant failure

The main task requires one of four mutually exclusive categories.

Current complete variants:
- 8
- 9
- 11
- 13
- 15
- 20

Current incomplete variants:
- **1–7**
- **10**
- **12**
- **14**
- **16–19**

Typical current row:

```text
score, attempts: invalid якщо score < 0
```

The remaining three categories are absent.

The bundled combined source documents contain the same truncation, so the authoritative original cannot be reconstructed from the currently available combined sources.

## Base gate summary

| Gate | Status |
|---|---|
| CH-G1…CH-G15 except code-full-example N/A | PASS |
| CH-G16 Variant completeness | **FAIL** |
| CH-G17 Variant parity | **BLOCKED** |
| CH-G18 Variant source integrity | **BLOCKED** |
| CH-G19…CH-G24 | PASS |
| CH-G25 Visual chapter quality | **FAIL** |

## Special gates

| Gate | Status |
|---|---|
| L3-G1 Four-category completeness | **FAIL** |
| L3-G2 Mutual exclusivity | **BLOCKED** |
| L3-G3 Coverage | **BLOCKED** |
| L3-G4 Boundary audit | **BLOCKED** |
| L3-G5 Source-verify damaged rows | **BLOCKED** |

**Lab 3 status: BLOCKER / FAIL**

---

# 12. Laboratory №4 — Цикли

## Good

- Theory progression is generally good.
- Correct `for`, `while`, and `do...while` examples.
- Full sum example compiles.
- Range validation assignment is understandable.

## Failures

### Compound assignment not introduced clearly

The lab uses:
- `sum += i`
- `++count`
- `++i`
- `--i`

but does not explicitly explain their equivalence to longer forms.

### Variant 18 inconsistency

Current table:

```text
18: value % 3 == 0
```

But immediately below:

> “Варіант 18 рахує число лише один раз, навіть якщо воно ділиться і на 3, і на 5...”

The predicate and the explanation cannot both describe the same intended variant.

The bundled old source also contains damage at variants 18–20, so source integrity for variant 18 is unresolved.

### Duplicate testing

There is both:
- `Тестування`
- `10. Тестування програми`

with substantially overlapping content.

## Base gates

Failures:
- CH-G7
- CH-G16
- CH-G17
- CH-G18 BLOCKED
- CH-G24

Special:
- L4-G1 PASS
- L4-G2 PASS
- L4-G3 PASS
- L4-G4 FAIL
- L4-G5 FAIL

**Lab 4 status: FAIL**

---

# 13. Laboratory №5 — Функції та декомпозиція

## Good

- Function-first framing is preserved.
- Exact decomposition into `characteristic`, `qualifies`, `countQualifying`.
- No references/pointers required.
- All 20 variants are complete.
- All 20 numerical examples are correct.
- Full example compiles.

## Failures

### `/=` appears without explicit introduction

Example:

```cpp
number /= 10;
```

The course never clearly explains compound division assignment before this point.

### Duplicate testing

There is:
- `Тестування`
- `10. Тестування програми`

with overlapping requirements.

### Terminology

The phrase `релевантний edge case` should be normalized to Ukrainian.

## Gate result

- CH-G7: FAIL
- CH-G24: FAIL
- all other base gates: PASS
- L5-G1…L5-G5: PASS

**Lab 5 status: FAIL (MAJOR editorial/pedagogical, no variant blocker)**

---

# 14. Laboratory №6 — Одновимірні масиви

## BLOCKER

Variant 15 is incomplete:

```text
Елементи поза [-5, 5]: value < -5
```

The second half of the outside-interval predicate is missing.

The combined bundled sources contain the same damaged row, therefore exact source recovery is currently blocked.

## Gate result

- CH-G15: PASS (20 rows exist)
- CH-G16: FAIL
- CH-G17: BLOCKED
- CH-G18: BLOCKED
- CH-G25: FAIL
- L6-G1: PASS
- L6-G2: PASS
- L6-G3: PASS
- L6-G4: FAIL

**Lab 6 status: BLOCKER / FAIL**

---

# 15. Laboratory №7 — Двовимірні масиви

## Good

- Rectangular arrays are used.
- ROWS/COLS semantics are correct.
- Nested loop examples are good.
- All 20 variant contracts are complete.
- Table renders cleanly with repeated headers.
- Full example compiles.

## Failure

Duplicate testing:
- `Тестування`
- `10. Тестування програми`

## Gate result

- CH-G24: FAIL
- all other base gates: PASS
- L7-G1…L7-G5: PASS

**Lab 7 status: FAIL (MAJOR duplicate only)**

---

# 16. Laboratory №8 — Символи та рядки

The chapter is currently one of the strongest chapters.

Verified:
- `char` vs `std::string` explanation is sound.
- `getline` is introduced.
- ASCII limitation is explicit and technically cautious.
- Empty-string behavior is covered.
- Two predicate functions are required.
- 20 group pairs are complete.
- Full example compiles.
- No duplicate test section found.
- Table renders correctly.

| Gate group | Status |
|---|---|
| CH-G1…CH-G25 | **25/25 PASS** |
| L8-G1…L8-G5 | **5/5 PASS** |

**Lab 8 status: PASS**

---

# 17. Laboratory №9 — Посилання, вказівники та базова динамічна пам’ять

## Improvements that now work

The new order paragraph clarifies that:
1. values are read;
2. reference operation happens first;
3. `const T&` function is called;
4. pointer operation uses the first variable unless specified otherwise;
5. dynamic-object formula is computed after those operations;
6. `delete` and `nullptr` follow.

This repairs much of the earlier ambiguity.

## Remaining blocker

### Variant 17 — ambiguous `const T&` target

Current row:

```text
int a,b,c
reference: a = a+2*b-c
const T&: повернути 1 для від’ємного аргументу, інакше 0
```

The variant does not identify whether the function receives `b` or `c`.

The general wording says “другого або третього” and “значення, зазначеного у варіанті”, but this variant does not specify it.

A student cannot determine the intended target without guessing.

### Variant 3 — reference parity conflict

Current row:

```text
int p,q,r
reference operation: обміняти p і q
```

The general contract says the reference function changes the first value, while this variant necessarily changes two values and requires a different reference-function signature from most other variants.

This does not make the task impossible, but it violates the promised same-class/parity structure and needs explicit clarification.

### Duplicate post-table instruction

Two consecutive paragraphs repeat almost the same instruction about:
- reference result,
- `const T&` result,
- pointer result,
- dynamic object,
- 3–5 tests,
- memory scheme.

## Gate result

- CH-G13: FAIL
- CH-G17: FAIL
- CH-G18: BLOCKED/FAIL
- CH-G24: FAIL
- L9-G1: PASS
- L9-G2: PASS
- L9-G3: FAIL
- L9-G4: PASS
- L9-G5: PASS

**Lab 9 status: BLOCKER / FAIL**

---

# 18. Laboratory №10 — Текстові файли

Verified:
- correct `while (input >> value)` model;
- `!eof()` presented only as an error;
- empty-file handling is correct;
- 20 predicates are complete;
- all shared numerical results are correct;
- full example compiles;
- no dynamic-memory requirement;
- file-open checks are explained.

| Gate group | Status |
|---|---|
| CH-G1…CH-G25 | **25/25 PASS** |
| L10-G1…L10-G5 | **5/5 PASS** |

**Lab 10 status: PASS**

---

# 19. Appendix A — Environment setup

| Gate | Status | Evidence |
|---|---|---|
| APP-A-G1 Tool neutrality | PASS | Multiple IDE/toolchain approaches. |
| APP-A-G2 Commands | PASS | Commands are structurally readable. |
| APP-A-G3 Test program | **FAIL** | Uses `"\\n"` and prints literal `\n`. |
| APP-A-G4 Platforms | PASS | Windows/Linux/macOS sections present. |

Current line:

```cpp
std::cout << "C++ environment is ready.\\n";
```

Required line:

```cpp
std::cout << "C++ environment is ready.\n";
```

**Appendix A status: FAIL**

---

# 20. Appendix B — Number systems

| Gate | Status | Evidence |
|---|---|---|
| APP-B-G1 Formula rendering | **FAIL** | `d_2b^2 + d_1b^1 + d_0b^0` is displayed as TeX-like text. |
| APP-B-G2 Conversions | PASS | Main conversion examples are correct. |
| APP-B-G3 Table 0–15 | PASS | Correct. |
| APP-B-G4 C++ literals | **FAIL** | Uses `'\\n'`, generates warnings and wrong output. |
| APP-B-G5 Scope | PASS | Does not expand into advanced number representation topics. |

Current code:

```cpp
std::cout << 10 << '\\n';
std::cout << 0b1010 << '\\n';
std::cout << 0xA << '\\n';
```

Correct form:

```cpp
std::cout << 10 << '\n';
std::cout << 0b1010 << '\n';
std::cout << 0xA << '\n';
```

**Appendix B status: BLOCKER / FAIL**

---

# 21. Unsupported grading section

Page 4 contains a fixed 100-point scheme:

```text
Код і відповідність умові — 40;
тести — 20;
пояснення і звіт — 15;
захист — 15;
організація подання — 10.
```

The project source provides principles for reports and defense but does not establish this specific grading scale.

Therefore this is an unsupported administrative invention unless another authoritative course document exists.

Required resolution:
- either cite/confirm the authoritative grading source;
- or remove the invented scale and use a neutral statement that grading is defined by the instructor/course syllabus.

**Severity: MAJOR**

---

# 22. Terminology audit

Examples of avoidable mixed terminology:

- `input`
- `output`
- `Reference-операція`
- `Pointer-операція`
- `pointer-функція`
- `scalar-об’єкт`
- `dynamic object`
- `edge case`
- `toolchain`

Recommended student-facing Ukrainian:
- вхідні дані / введення
- результат / виведення
- операція через посилання
- операція через вказівник
- функція з параметром-вказівником
- скалярний об’єкт
- динамічний об’єкт
- граничний випадок
- набір інструментів

English C++ tokens, identifiers, compiler names, file names and literal outputs remain unchanged.

**Severity: MAJOR editorial**

---

# 23. Duplicate-content audit

Confirmed accidental duplicates:

## Lab 4
- `Тестування`
- `10. Тестування програми`

## Lab 5
- `Тестування`
- `10. Тестування програми`

## Lab 7
- `Тестування`
- `10. Тестування програми`

## Lab 9
Two consecutive post-table paragraphs repeat the same submission/testing instruction.

**Severity: MAJOR**

---

# 24. Visual QA

All **64 rendered pages** were inspected via contact sheets, with suspicious pages opened separately.

## Visual findings

### PASS
- A4 proportions
- no text beyond page boundaries
- no overlapping objects
- code blocks use real lines
- variant table headers repeat
- title page is clean
- most tables are readable

### FAIL / issues
- page 2 is a static contents list without page numbers
- page 21 is blank
- page 59 is blank
- Lab 3 table visibly contains incomplete rows
- Lab 6 variant 15 visibly stops mid-condition
- Lab 4 variant 18 explanation contradicts table
- duplicate testing sections make Labs 4/5/7 look mechanically assembled
- Lab 9 duplicate instruction is visible
- Appendix B equation is poorly typeset
- Appendix A/B visibly contain double escaped backslashes in C++ examples

**Full visual QA gate: FAIL**

---

# 25. Student simulation

## Labs that a student can execute without guessing

- Lab 2
- Lab 5 (except duplicate testing / `/=` introduction issue)
- Lab 7 (except duplicate testing)
- Lab 8
- Lab 10
- most of Lab 1

## Labs that fail the “student can know exactly what to do” simulation

### Lab 1
The assignment omits the required token after “хоча б один раз”.

### Lab 3
14 variants do not state all four categories.

### Lab 4
Variant 18 does not match its explanatory paragraph.

### Lab 6
Variant 15 lacks the full predicate.

### Lab 9
Variant 17 does not specify the object passed to the `const T&` function.

---

# 26. Final multigate dashboard

## Book gates

| Gate | Status |
|---|---|
| BOOK-G1 | PASS |
| BOOK-G2 | PASS |
| BOOK-G3 | PASS WITH ISSUE |
| BOOK-G4 | PASS |
| BOOK-G5 | PASS WITH MINOR |
| BOOK-G6 | PASS |
| BOOK-G7 | PASS |
| BOOK-G8 | PASS |
| BOOK-G9 | PASS WITH MAJOR TERMINOLOGY ISSUE |
| BOOK-G10 | **FAIL** |

## Chapter summary

| Lab | Base result | Special result | Final |
|---|---|---|---|
| 1 | 22/25 PASS | 3/3 PASS | **FAIL** |
| 2 | 25/25 PASS | 3/3 PASS | **PASS** |
| 3 | Multiple FAIL/BLOCKED | 0/5 PASS | **FAIL** |
| 4 | Multiple FAIL/BLOCKED | 3/5 PASS | **FAIL** |
| 5 | 23/25 PASS | 5/5 PASS | **FAIL** |
| 6 | Multiple FAIL/BLOCKED | 3/4 PASS | **FAIL** |
| 7 | 24/25 PASS | 5/5 PASS | **FAIL** |
| 8 | 25/25 PASS | 5/5 PASS | **PASS** |
| 9 | Multiple FAIL/BLOCKED | 4/5 PASS | **FAIL** |
| 10 | 25/25 PASS | 5/5 PASS | **PASS** |

## Appendices

| Appendix | Result |
|---|---|
| A | **FAIL** |
| B | **FAIL** |

## Technical groups

| Group | Status |
|---|---|
| DOCX | **FAIL** |
| 200 variants | **FAIL** |
| C++ compile/correctness | **FAIL** |
| Numerical tables | PASS |
| Dependency progression | **FAIL** |
| Duplicate-content audit | **FAIL** |
| Visual QA | **FAIL** |

---

# 27. Final status

# NOT READY

The document must not be declared finished or distributed to students until the blocker and major findings are repaired, rebuilt, and the entire gate suite is rerun on the new DOCX.

The next repair pass must be **targeted remediation**, not another full rewrite.
