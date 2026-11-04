# Held-out round 2: fresh heart data, manual Gate 1 loop

Committed BEFORE searching for or extracting any value.

- **Fit data (only):** Bose et al. 2003 digitized set (45 points), as in `FIT_PLAN.md`. The refit is run on it exactly as written; `FIT_PLAN.md` is not edited.
- **Already spent as held-out (cannot be reused as held-out):** Gnaiger P50, Spagnolo 2023 / Rossignol 1999 Complex IV threshold, Rossignol 1999 Table II heart thresholds and Rossignol 2000 Table 1 heart control coefficients (scored in `FIT_RESULTS.md`).
- **Fresh held-out:** measured flux-control coefficients and inhibitor-titration thresholds in heart mitochondria from OTHER papers (not Rossignol), plus other tissues as reference only. Each value is stored with source, table/figure, condition notes, SEM and digitization error (if any), then locked in `verifier/data/heldout.yaml` before any model is scored on it.
- **Selection rule for what counts:** an item is usable only if the paper reports a number for isolated rat/mammalian heart mitochondria or heart tissue, state 3, with a stated substrate. Anything else is `reference_only`. Decided before reading any candidate paper; no item is dropped after seeing a model's score.
- **Attempts log:** `predictions/attempts.md` counts every candidate fix tried (model variants, patches, fits). The count goes in any write-up.
- **Scoring:** once, after the data are locked, same pass rule as `ROSSIGNOL_SPLIT.md` (threshold within 10 points, control coefficient within 0.10, or the paper's own SEM if larger).

## PMC8750792 (Zhang et al. 2022, Cells 11:131; rat heart and kidney outer-medulla mitochondria) — checked 2026-11-04

Read in full before any scoring. Species (adult male Sprague-Dawley rat), tissue (ventricle; kidney outer medulla), substrates (PM, GM, AM, PCM, SUC+ROT) and state-3 conditions are all stated, but the paper reports state 2/3/4 O2 rates, RCR, P/O ratio and Ca2+ dose-responses. It contains **no flux control coefficients and no inhibitor titrations**, so there is nothing to score against the reality check or the held-out thresholds. Status: no item locked, none clean. Not a source for Gate 1 until a quantity the models can be scored on is chosen in advance (for example P/O of 2.75 for NADH-linked substrates, reported by the paper), which would need its own pre-registered split.
