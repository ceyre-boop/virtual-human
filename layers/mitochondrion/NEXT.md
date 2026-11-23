# NEXT

## FIRST TASK next session (in order)
1. **Papers check:** look in `~/Downloads/mito-papers/` (list in `PAPERS_NEEDED.md`); screen, commit the admitted list, then score. Empty on 2026-11-23.
2. **Beard follow-up: on hold (Colin, 2026-11-23).** First exhaust in-house work on what we have (test scrutiny, analysis, iterations), then one email with findings and a specific ask. Send only with Colin's OK.
3. **Collins cold re-solve** of C1, C3, F1, ANT, one step at a time: `octave_chain.py collins2016 <step> --cold --jobs 2` (archive the warm file as `_warm.json` first, as `scripts/titration/finish_grids.sh` does). ~40 min per step; state the ETA first.

## Done 2026-11-23
- Complex IV levels 0.85 / 0.65 / 0.55 added for step C4 only (`curve_grid.STEP_LEVELS`; other steps keep `LEVELS`, so their grids stay valid). Octave warm chains, 2 workers, six solves of 14-20 s. Python C4 grids filled the same levels.
- C4 accuracy check: new Beard-lab model 1.03e-3 -> 1.86e-4, Collins 2.5e-3 -> 1.80e-4 (limit 1e-3; error at 0.6 now ~1e-4, max now at 0.03). Python C4 unchanged (6.4e-4, 2.7e-4). Nothing scored: 0 admitted curves.

## Gate 1 status (no data admitted, so every engine CANNOT_VERIFY)
| Engine | Steps ready to score |
|---|---|
| beard2005 | all 5 |
| wu2007 | all 5 |
| new Beard-lab model | all 5 |
| collins2016 | C4 only (C1 C3 F1 ANT flagged, cold re-solve deferred) |

## Single next step
Find an admissible (RCR >= 10) raw heart titration curve: ask Dr. Beard for the lab's own isolated-heart inhibitor titrations, or get the paywalled Doussiere 1984 / Moreno-Sanchez 1991 / Gellerich PDFs into ~/Downloads/mito-papers/.
