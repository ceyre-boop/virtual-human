# NEXT

## Done 2026-11-13
- Rossignol 1999 / 2000 read: heart RCR 5.1 +/- 1.2 < 10, both rejected. Still no admitted curve.
- All four engines run the titration test (mapping in MODELS.md). Stamp reads the Gate 1 verdict.
- Harness: exact disk cache + parallel solves; a cached rerun of the full test takes ~1 s.

## Gate 1 status
| Engine | Verdict | Steps runnable |
|---|---|---|
| beard2005 | CANNOT_VERIFY | C1 C3 C4 F1 ANT |
| wu2007 | CANNOT_VERIFY | C1 C3 C4 F1 ANT |
| collins2016 | CANNOT_VERIFY | F1 ANT (C1 C3 C4 grid holes) |
| new Beard-lab model | CANNOT_VERIFY | C1 C4 F1 ANT (C3 grid hole) |

## Single next step
Find an admissible (RCR >= 10) raw heart titration curve: ask Dr. Beard for the lab's own isolated-heart inhibitor titrations, or get the paywalled Doussiere 1984 / Moreno-Sanchez 1991 / Gellerich PDFs into ~/Downloads.
