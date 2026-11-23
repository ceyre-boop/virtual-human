# NEXT

## FIRST TASK next session (in order)
1. **Papers check:** look in `~/Downloads/mito-papers/` (list in `PAPERS_NEEDED.md`); screen, commit the admitted list, then score. Empty on 2026-11-23.
2. **Beard follow-up: on hold (Colin, 2026-11-23).** First exhaust in-house work on what we have (test scrutiny, analysis, iterations), then one email with findings and a specific ask. Send only with Colin's OK.
3. **Collins cold re-solve** of C1, C3, F1, ANT: started 2026-11-23 13:27 (2 workers, ETA ~2.5 h). When done: rerun `scripts/titration_test.py`, `scripts/test_scrutiny.py`, `scripts/test_scrutiny_explore.py`; add Collins to `TEST_SCRUTINY.md`; compare cold vs archived warm (`*_warm.json`) in MODELS.md.
4. **Then the one email to Dr. Beard** (Colin's OK before sending): what the test can and cannot separate (`TEST_SCRUTINY.md`), and the specific asks: paired curves (respiration + the target's own activity per dose, RCR >= 10), rotenone and antimycin first; his view on proposed amendment 8 and on tight-binding E/K for CAT and antimycin.

## Done 2026-11-23 (test scrutiny, `TEST_SCRUTINY.md`)
- Kd search window could fail a correct thresholded model: fixed (protocol amendment 7).
- With Kd free, hyperbolic reserve is absorbed into Kd: cyanide separates no model pair; "all control" passes 24 of 32 model curves. Paired curves would separate 31 of 36 pairs (proposed amendment 8, NOT active).
- Pass mark 0.10 kept; binding law kept (risk at E/K = 100); residual rate harmless.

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
