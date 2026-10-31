# Held-out round 2: fresh heart data, manual Gate 1 loop

Committed BEFORE searching for or extracting any value.

- **Fit data (only):** Bose et al. 2003 digitized set (45 points), as in `FIT_PLAN.md`. The refit is run on it exactly as written; `FIT_PLAN.md` is not edited.
- **Already spent as held-out (cannot be reused as held-out):** Gnaiger P50, Spagnolo 2023 / Rossignol 1999 Complex IV threshold, Rossignol 1999 Table II heart thresholds and Rossignol 2000 Table 1 heart control coefficients (scored in `FIT_RESULTS.md`).
- **Fresh held-out:** measured flux-control coefficients and inhibitor-titration thresholds in heart mitochondria from OTHER papers (not Rossignol), plus other tissues as reference only. Each value is stored with source, table/figure, condition notes, SEM and digitization error (if any), then locked in `verifier/data/heldout.yaml` before any model is scored on it.
- **Selection rule for what counts:** an item is usable only if the paper reports a number for isolated rat/mammalian heart mitochondria or heart tissue, state 3, with a stated substrate. Anything else is `reference_only`. Decided before reading any candidate paper; no item is dropped after seeing a model's score.
- **Attempts log:** `predictions/attempts.md` counts every candidate fix tried (model variants, patches, fits). The count goes in any write-up.
- **Scoring:** once, after the data are locked, same pass rule as `ROSSIGNOL_SPLIT.md` (threshold within 10 points, control coefficient within 0.10, or the paper's own SEM if larger).
