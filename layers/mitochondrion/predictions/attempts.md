# Attempts log: every candidate fix tried (count goes in any write-up)

A candidate = one distinct model structure or parameter set scored against any held-out item. Optimiser starts inside one fit count as one candidate.

| # | Candidate | What changed | Where recorded |
|---|---|---|---|
| 1 | Beard 2005 | none (as published) | MODEL_SELECTION.md, README |
| 2 | Wu 2007 (published CellML) | ported | MODEL_SELECTION.md |
| 3 | Wu 2007 + J_ANT exponent patch | one exponent in the source CellML | MODEL_SELECTION.md |
| 4 | Wu 2007 patched + 5-parameter refit | X_Hle, X_C4, X_ANT, X_mdh, X_C3 multipliers, 4 optimiser starts, FIT_PLAN.md | FIT_RESULTS.md |
| 5 | Collins 2016 | none (Octave, as published) | predictions/collins2016_reality_check.json |

Candidates tried: **5**. Held-out items looked at so far: P50 (clean, spent), Complex IV threshold (contaminated), Rossignol 1999/2000 heart items (9 clean, spent, scored for candidates 1, 3, 4), round 2 items (reference_only).
Reproduction (not a new candidate): the FIT_PLAN refit re-run on 2026-10-31; see FIT_RESULTS.md.


## 2026-11-06 (no new candidate; count stays 5)
- Analysis only, no model change: Tepp 2011 items promoted to clean (full text read), enzyme-activity constraint analysis (ENZYME_ACTIVITY_PLAN.md decision rule NOT MET, so no refit), Pi-carrier condition check (`scripts/pi_condition_check.py`), identifiability and physics tests. Structural fixes for the Pi carrier and `p_A` are listed in `predictions/finding.md`, not implemented.
