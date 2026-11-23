# NEXT

## FIRST TASK next session (in order)
1. **Papers check:** look in `~/Downloads/mito-papers/` (list in `PAPERS_NEEDED.md`); screen, commit the admitted list, then score. Empty on 2026-11-23.
2. **Beard follow-up: on hold (Colin, 2026-11-23).** First exhaust in-house work on what we have (test scrutiny, analysis, iterations), then one email with findings and a specific ask. Send only with Colin's OK.
3. **Cold re-solves (queued, 2 workers; run unattended by `scripts/titration/after_scrutiny_queue.sh`):** Collins C1, C3, F1, ANT (started 13:27; paused 13:44-16:00 for run 3, two in-flight solves lost as timeouts), then the new Beard-lab model C3 cold-only (its cliff cold solves took 15-45 min each, so this is many hours), then a retry of every cold hole. Afterwards: `scripts/titration/multistability.py`, `scripts/titration_test.py`, `scripts/test_scrutiny.py`, `scripts/test_scrutiny_explore.py`; fold the new curves into `TEST_SCRUTINY.md` and MODELS.md.
4. **Then the one email to Dr. Beard** (Colin's OK before sending; a Gmail draft reply is in the thread since 2026-11-23, NOT sent; refresh its numbers if the queue changes them): what the test can and cannot separate (`TEST_SCRUTINY.md`), the complex III fold in his new model, and specific asks: paired curves (respiration + the target's own activity per dose, RCR >= 10), rotenone with log-spaced doses first; his view on proposed amendment 8 and on tight-binding E/K for CAT and antimycin.

## Done 2026-11-23 (test scrutiny, `TEST_SCRUTINY.md`)
- Kd search window could fail a correct thresholded model: fixed (protocol amendment 7).
- Independent review found numerical limits behind some run-2 separations (tails, complex III cliff, capped K); fixed (amendment 9), run 3 redone.
- Run 3: with Kd free, hyperbolic reserve is absorbed into Kd; 2 of 32 model pairs separate (rotenone, log-spaced doses); "all control" passes 24 of 30 curves. Paired curves would separate 26 of 32 (proposed amendment 8, NOT active).
- New Beard-lab model complex III: fold between 1.4% and 1.2% activity (warm 0.646 vs cold 0.065 at 1.3%); flagged.
- Pass mark 0.10 kept; binding law kept (risk at E/K = 100); residual rate harmless.

## Done 2026-11-23
- Complex IV levels 0.85 / 0.65 / 0.55 added for step C4 only (`curve_grid.STEP_LEVELS`; other steps keep `LEVELS`, so their grids stay valid). Octave warm chains, 2 workers, six solves of 14-20 s. Python C4 grids filled the same levels.
- C4 accuracy check: new Beard-lab model 1.03e-3 -> 1.86e-4, Collins 2.5e-3 -> 1.80e-4 (limit 1e-3; error at 0.6 now ~1e-4, max now at 0.03). Python C4 unchanged (6.4e-4, 2.7e-4). Nothing scored: 0 admitted curves.

## Gate 1 status (no data admitted, so every engine CANNOT_VERIFY)
| Engine | Steps ready to score |
|---|---|
| beard2005 | all 5 |
| wu2007 | all 5 |
| new Beard-lab model | C1, C4, F1, ANT (C3 flagged: fold near 1.3%, cold-only re-solve queued) |
| collins2016 | C4 only (C1 C3 F1 ANT flagged, cold re-solve running) |

## Single next step
Find an admissible (RCR >= 10) raw heart titration curve: ask Dr. Beard for the lab's own isolated-heart inhibitor titrations, or get the paywalled Doussiere 1984 / Moreno-Sanchez 1991 / Gellerich PDFs into ~/Downloads/mito-papers/.
