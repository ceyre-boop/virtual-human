# NEXT

## FIRST TASK next session (in order)
1. **Papers check:** look in `~/Downloads/mito-papers/` (list in `PAPERS_NEEDED.md`); screen, commit the admitted list, then score. Empty on 2026-11-23.
2. **Beard follow-up: on hold (Colin, 2026-11-23).** First exhaust in-house work on what we have (test scrutiny, analysis, iterations), then one email with findings and a specific ask. Send only with Colin's OK.
3. **Cold re-solves: done 2026-11-24 03:02.** Collins F1 and ANT now usable (cold-only). Still CANNOT_VERIFY after a retry, all from 1800 s cold timeouts: Collins C1 (5 levels), Collins C3 (6 levels, bistable), new Beard-lab model C3 (0.6, 0.5; bistable). Raising the cold timeout would be a numerics amendment; not done.
4. **Then the one email to Dr. Beard** (Colin's OK before sending; a Gmail draft reply is in the thread since 2026-11-23, NOT sent; refresh its numbers if the queue changes them): what the test can and cannot separate (`TEST_SCRUTINY.md`), the complex III fold in his new model, and specific asks: paired curves (respiration + the target's own activity per dose, RCR >= 10), rotenone with log-spaced doses first; his view on proposed amendment 8 and on tight-binding E/K for CAT and antimycin.

## Done 2026-11-23 (test scrutiny, `TEST_SCRUTINY.md`)
- Kd search window could fail a correct thresholded model: fixed (protocol amendment 7).
- Independent review found numerical limits behind some run-2 separations (tails, complex III cliff, capped K); fixed (amendment 9), run 3 redone.
- Run 3 (final numbers 2026-11-24, Collins F1/ANT added): with Kd free, hyperbolic reserve is absorbed into Kd; 2 of 44 model pairs separate (rotenone, log-spaced doses); "all control" passes 28 of 34 curves. Paired curves would separate 34 of 44 (proposed amendment 8, NOT active). Collins and the new Beard-lab model are indistinguishable on every shared step.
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
| new Beard-lab model | C1, C4, F1, ANT (C3 flagged: fold near 1.3%; cold-only grid has 2 timeouts) |
| collins2016 | C4, F1, ANT (C1 and C3: cold timeouts, C3 bistable) |

## Single next step
Find an admissible (RCR >= 10) raw heart titration curve: ask Dr. Beard for the lab's own isolated-heart inhibitor titrations, or get the paywalled Doussiere 1984 / Moreno-Sanchez 1991 / Gellerich PDFs into ~/Downloads/mito-papers/.
