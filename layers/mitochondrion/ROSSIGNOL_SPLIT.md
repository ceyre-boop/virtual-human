# Rossignol round: fit vs held-out split

Committed BEFORE any value is read from Rossignol 2000 (Biochem J 347:45-53, PMC1220929) or Rossignol 1999 (J Biol Chem 274:33426-33432).

- **Fit data:** none. The Wu 2007 refit was frozen and scored in `FIT_RESULTS.md` (`fec24dd` plan). No Rossignol value is used to fit anything.
- **Held-out (rat heart first):** every Rossignol rat-heart threshold curve (Complex I, III, IV, and any other complex titrated in heart mitochondria). Scored once per model, no tuning after seeing them.
- **Contaminated:** Complex IV threshold (already used to choose between Beard 2005 and Wu 2007). Stays marked contaminated; reported, not counted toward PASS.
- **Reference only:** other tissues (skeletal muscle, liver, brain, kidney) from the 1999 paper; not scored against the heart models.
- **Digitization:** plot digitizer, error stored with each value.

## Amendment (before any model is scored on these values)
Values read from the published tables, not digitized (digitization error: none; SEM stored in `verifier/data/heldout.yaml`). Rat heart, 1999 Table II thresholds and 2000 Table 1 control coefficients. The 1999 threshold = intersection of two regression lines, the same definition as `two_line` in `scripts/threshold_prediction.py`.

Scoring rule, fixed now: a model item passes if threshold within 10 points of the measured mean, or control coefficient within 0.10 of the measured mean. Complex IV threshold is reported only. **Held-out PASS = every clean item passes** (thresholds: Complex I, III, ATP synthase, ANT; control coefficients: Complex I, III, IV, ATP synthase, ANT). Models are scored as they stand: Beard 2005, Wu 2007 patched (published), Wu 2007 patched (frozen fit). Phosphate and pyruvate carriers are not separately modelled, so they are not scored. Titration conditions: the model's state-3 reality-check conditions (O2 26 uM; Wu also 200 uM). Collins 2016 (Octave) is not re-run for this.
