# Model selection: which mitochondrion model do we keep?

Protocol committed BEFORE any candidate other than Beard 2005 was run. Results are appended below the line `## Results` after the commit that adds this file.

Why: in Beard 2005 state 3 (ADP 1.3 mM) the flux control coefficients are ANT 0.87, proton leak 0.10, Complex I 0.005, Complex III 0.011, Complex IV 0.002, F1F0 0.000 (sum 1.00; script output in the session, reproduced by `scripts/flux_control.py` once added). Measured heart mitochondria spread control across the respiratory chain. The P0 threshold test failed for Complex IV for this reason.

## Candidates
| ID | Model | Code | Status |
|---|---|---|---|
| A | Beard 2005 (current repo model, 19 states) | CellML -> Python, in repo | scored for P0 already (`PREDICTIONS.md`) |
| B | Wu, Yang, Vinnakota, Beard 2007, J Biol Chem 282:24525 (TCA cycle + Complex II + OXPHOS, 60 states) | CellML from the Biosimulations OMEX of Physiome exposure 357bde34..., converted by libcellml like model A | to be scored |
| C | Beard-lab 2016 cardiac models: Bazil, Beard, Vinnakota 2016 Biophys J 110:962 (MATLAB, IMAG model 0402) and Collins et al. (`beards-lab/mitochondrial-carb-tca-oxphos`, MATLAB, MIT) | MATLAB only | scored only if it runs unmodified in GNU Octave. No hand port in this round. Otherwise recorded "code exists, not scored" |
| - | Vinnakota et al. 2016 Biophys J 110:972 (feedback regulation / time hierarchy) | no model file found in PMC, Physiome or beards-lab | not scoreable |

## Zero-tuning rule
No parameter of any candidate is changed. Only experimental conditions are set (below). Any change to a candidate's own constants disqualifies the result from this table.

## Conditions (same for all candidates; mismatches are listed, not hidden)
- State 3, cytosol clamped (cytosolic states have zero derivative): ADP 1.3 mM, Pi 10 mM, pH 7.1, K+ 150 mM, Mg2+ 5 mM, O2 200 uM.
- ATP: 0 for A (as in the committed P0 run); 10 uM for B because its thermodynamics need a nonzero ATP. This is a mismatch and is stated in the results.
- Substrate: A has a phenomenological dehydrogenase flux (no substrate). B: pyruvate 5 mM + malate 2 mM (primary); glutamate 10 mM + malate 2 mM (sensitivity). Measured studies used different substrates; the exact substrates of the P0 reference data are not known (the 2023 abstract does not say), so the substrate choice is a recorded mismatch.
- Output flux J_O2 = J_C4 / 2 (as in A).

## Measurements
1. **Flux control table.** For each activity parameter x_i: C_i = d ln J_O2 / d ln x_i by central difference at 99% / 101%. Summation theorem check: |sum C_i - 1| <= 0.05, otherwise the model is flagged as not at steady state or mis-clamped.
2. **Threshold curves.** Titrate each of the Complex I and Complex IV activities 100% -> 0% on the P0 grid (5% steps plus the 4, 3, 2, 1, 0.5% tail). Thresholds T10 and TBRK use the same definitions and code as `scripts/threshold_prediction.py`.
3. **P0 score.** Same criterion as committed in `PREDICTIONS.md`: the predicted threshold is within 10 percentage points of the measured value. Measured Complex IV: 58 +/- 7 (adult LCR), 39 +/- 4 (old LCR), 65 +/- 7% (old HCR) from Spagnolo et al. 2023; Rossignol 1999 about 80% (secondary, unverified). Score against the nearest measurement, as in P0. Complex I has no retrievable measured value and stays unscored; its predicted threshold is reported.
4. **Control-distribution check (coarse, fixed now).** Rossignol et al. 2000 (Biochem J 347:45), rat mitochondria, identical conditions: heart and muscle are controlled "essentially at the level of the respiratory chain", liver/kidney/brain mainly at phosphorylation (ATP synthase and phosphate carrier). The numeric coefficients are not retrievable (full text blocked). Pass if the respiratory-chain share (C_C1 + C_C3 + C_C4) exceeds the phosphorylation share (C_F1 + C_ANT + C_Pi carrier). This is a weak qualitative test; numeric coefficients should replace it if the table is obtained.

## Selection rule (fixed now)
Keep the candidate that (a) passes the control-distribution check and the summation check, (b) has the smallest Complex IV threshold gap to the nearest measurement, and (c) is open and reproducible from the repo. If two are close (gap difference < 5 points), prefer the one with the TCA cycle and Complex II, because the Complex I disease work needs succinate entry through Complex II. A model chosen here still has to pass the Tier 1 / Tier 2 discipline against its own paper before it is adopted (ROADMAP P3).

## Results
(appended after scoring)
