# NEXT

## FIRST TASK next session (in order)
1. **Complex IV level fix, both Octave engines (~3 min, 2 workers):** add 0.85, 0.65, 0.55 to `LEVELS` in `model/engine/curve_grid.py`, run `uv run python scripts/titration/octave_chain.py beardlab C4` and `... collins2016 C4` (warm chains skip existing levels), then rerun `scripts/titration_test.py` and confirm the C4 accuracy checks are <= 1e-3. Note it in MODELS.md and attempts.md, then commit.
2. **Papers check:** look in `~/Downloads/mito-papers/` (list in `PAPERS_NEEDED.md`); screen, commit the admitted list, then score.
3. Beard email: follow up politely only if there's no reply by Mon 2026-11-23.

## Done 2026-11-13
- Rossignol 1999 / 2000 read: heart RCR 5.1 +/- 1.2 < 10, both rejected. No admitted curve.
- Protocol amendment (before any scoring): pre-solved curve per step, held-out accuracy check, warm starts + multistability check, direct reference mode kept.
- Python engines: grid vs direct agree on the synthetic curve (10/10 verdicts, |dRMSE| <= 2.5e-4); grid build 38 s vs 76 min direct; warm rerun < 1 s.
- Octave dense grids done (warm-started, 2-worker cap). All six earlier hung points now solve.

## Gate 1 status (no data admitted, so every engine CANNOT_VERIFY)
| Engine | Steps ready to score |
|---|---|
| beard2005 | all 5 |
| wu2007 | all 5 |
| new Beard-lab model | C1, C3, F1, ANT (C4: accuracy check 1.03e-3 > 1e-3) |
| collins2016 | none (C1 C3 F1 ANT flagged, cold re-solve deferred; C4 accuracy check 2.5e-3) |

## Queued (Octave, run at the 2-worker cap)
1. Add levels 0.85 / 0.65 / 0.55 to complexIV on both Octave engines (warm chain, ~3 min): `octave_chain.py <engine> C4` after adding them to `curve_grid.LEVELS`.
2. Collins cold re-solve of C1, C3, F1, ANT, one step at a time: `octave_chain.py collins2016 <step> --cold --jobs 2` (archive the warm file as `_warm.json` first, as `scripts/titration/finish_grids.sh` does). ~40 min per step.

## Single next step
Find an admissible (RCR >= 10) raw heart titration curve: ask Dr. Beard for the lab's own isolated-heart inhibitor titrations, or get the paywalled Doussiere 1984 / Moreno-Sanchez 1991 / Gellerich PDFs into ~/Downloads.
