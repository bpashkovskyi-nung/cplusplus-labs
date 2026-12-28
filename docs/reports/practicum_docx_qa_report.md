# Practicum DOCX QA Report

Audited file: `D:\Books\cplusplus-labs\cplusplus_practicum_manual.docx`
Audit date: 2026-08-19
Rendered pages: 53

## Final status

**READY**

The structural, source-based, C++17 compile, DOCX-to-PDF rendering, and visual checks pass for the audited DOCX.

## Gate summary

| Gate | Status | Notes |
|---|---|---|
| Q1 File integrity | PASS | DOCX is readable and contains a valid OOXML package. |
| Q2 Structure | PASS | Title, preface, instructions, 10 labs, 2 appendices; Lab 1 now has an explicit examples section. |
| Q3 TOC | PASS | Materialized static TOC visibly lists the preface, instructions, 10 labs, and 2 appendices. |
| Q4 A4/layout | PASS | A4 dimensions and margins are set. |
| Q5 20 variants | PASS | Every lab contains variants 1–20; Lab 1 variants are now meaningful five-line text scenarios with explicit changes. |
| Q6 Variant completeness | PASS | Source and structural checks found 200 non-empty variant rows. |
| Q7 Source integrity | PASS | Previously suspicious Lab 3/4/6 variants and Lab 9 contract were checked. |
| Q8 Markdown cleanliness | PASS | No raw Markdown/Quarto markers in DOCX text. |
| Q9 `\\n` cleanliness | PASS | No layout `\\n` found outside monospaced code paragraphs. |
| Q10 Code rendering | PASS | Code is visibly multiline and monospaced in the rendered pages. |
| Q11 C++ compile | PASS | 11 complete examples compiled with LLVM-MinGW Clang 22.1.8 under C++17 and warning flags. |
| Q12 Numerical correctness | PASS | Arithmetic spot checks and required examples verified. |
| Q13 Technical accuracy | PASS | Static audit found no listed dangerous patterns. |
| Q14 Lab 9 determinism | PASS | Operation order and target variable are explicit. |
| Q15 Tables | PASS | Rendered tables were visually scanned; no clipping or broken rows found. |
| Q16 Language | PASS | Student-facing material is Ukrainian; no Russian prose found in checked sources. |
| Q17 Duplicates | PASS | Exactly 10 lab headings; no duplicate lab headings detected. |
| Q18 Appendices | PASS | Both appendices are present. |
| Q19 Visual QA | PASS | Final render after the Lab 1 variant replacement was produced; code and variant-table pages were inspected. |
| Q20 Final rebuild integrity | PASS | Report updated after the final rebuild and final render. |

## Variant matrix

| Lab | Variants | Complete | Status |
|---|---:|---:|---|
| 1 | 20 | 20 | PASS |
| 2 | 20 | 20 | PASS |
| 3 | 20 | 20 | PASS |
| 4 | 20 | 20 | PASS |
| 5 | 20 | 20 | PASS |
| 6 | 20 | 20 | PASS |
| 7 | 20 | 20 | PASS |
| 8 | 20 | 20 | PASS |
| 9 | 20 | 20 | PASS |
| 10 | 20 | 20 | PASS |

## C++ compile audit

- Complete examples detected structurally: 11 blocks containing `main`.
- Compiled successfully: 11.
- Failed: 0.
- Compiler: LLVM-MinGW Clang 22.1.8, `-std=c++17 -Wall -Wextra -pedantic`.

## Numerical audit

- Lab 5 digit-analysis checks verified.
- Appendix B binary/decimal/hex spot checks verified.
- Corrected Lab 5 variant 14 result retained: `123456 555 10 → 1`.

## Findings

### BLOCKER

None.

### MAJOR

None found in completed structural/source checks.

### MINOR

One minor presentation note: several deliberate page breaks leave short pages before the next laboratory section; content remains readable and unclipped.
