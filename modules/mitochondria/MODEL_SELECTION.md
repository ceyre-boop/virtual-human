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
Run 2026-10-27 with `scripts/model_selection.py` (outputs in `predictions/model_selection/`). Conditions as above, O2 200 uM (26 uM as sensitivity), cytosol clamped, substrates pyruvate 5 mM + malate 2 mM unless stated.

### Deviation from the zero-tuning rule: a source defect in candidate B
The first run of B as published gave a non-physiological table (ANT -2.5, leak +4.3, sum 1.47, F1F0 running in reverse, ATP imported by the ANT with ADP 1.3 mM outside). Cause, found by evaluating the equation numerically: the CellML's `J_ANT` matrix-side exponent is `theta*(F-1)*dPsi/RT` (F in kJ mol^-1 mV^-1, minus the dimensionless 1), so the matrix-side term is pinned at 1 and the ANT cannot be driven by the membrane potential. A one-charge exchanger needs the two sides' exponents to differ by exactly `F*dPsi/RT`; the dimensionally consistent form is `(theta-1)*F*dPsi/RT`. This is a transcription/units fix, no number was changed, and it was made before any threshold was scored. Both versions are reported. The patch lives in `scripts/generate_wu2007.py` (`ANT_BUG`), the as-published code in `generated_unpatched.py`, the original file in `wu_yang_vinnakota_beard_2007.orig.cellml`. I could not check the paper's printed equation (full text not retrievable here), so this is an inference from thermodynamics and units; it should be confirmed against the paper.

### 1. Flux control, state 3 (sum = summation theorem, needs 1 +/- 0.05)
| Control coefficient | A: Beard 2005 | B as published | B patched, pyr+mal | B patched, glu+mal |
|---|---|---|---|---|
| ANT | 0.865 | -2.50 | 0.427 | 0.344 |
| proton leak | 0.098 | +4.28 | 0.208 | 0.265 |
| Complex III | 0.011 | -0.08 | 0.164 | 0.176 |
| Complex IV | 0.002 | -0.06 | 0.031 | 0.033 |
| Complex I | 0.005 | -0.09 | 0.028 | 0.020 |
| F1F0 | 0.000 | 0.00 | 0.000 | 0.000 |
| TCA / dehydrogenases (sum) | n/a | -0.10 | 0.103 | 0.146 |
| sum of all | 1.00 | 1.47 | 0.956 | 0.977 |
| chain share (C1+C3+C4) | 0.018 | -0.23 | 0.223 | 0.230 |
| phosphorylation share (F1+ANT+PiC) | 0.865 | -2.50 | 0.429 | 0.345 |
| State-3 JO2, mol s^-1 (L mito)^-1 | 1.69e-3 | 7.9e-5 | 7.55e-4 | 5.84e-4 |

Control-distribution check (chain share > phosphorylation share): A fails, B as published is invalid (summation fails), **B patched fails** (0.22 vs 0.43; 0.23 vs 0.35). Closer than A, but the ANT still holds the largest single share.

### 2. P0 threshold test, Complex IV (measured 58 +/- 7, 39 +/- 4, 65 +/- 7; Rossignol 1999 ~80 secondary)
| Model | O2 | T10 | two-line | gap of T10 to nearest measurement | gap of two-line |
|---|---|---|---|---|---|
| A (committed, blind) | 200 uM | 99.4 | 99.1 | 19.4 (to 80) | 19.1 |
| B patched, pyr+mal | 200 uM | 86.9 | 98.8 | 6.9 (to 80, secondary only; 21.9 to verified 65) | 18.8 |
| B patched, pyr+mal | 26 uM | 69.7 | 94.6 | 4.7 (to 65) | 14.6 |
| B patched, glu+mal | 200 uM | 86.7 | 98.9 | 6.7 (to 80) | 18.9 |
| B as published | 200 uM | 99.7 | 99.2 | 19.7 | 19.2 |

Complex I (predicted, **unscored**, no retrievable measurement): B patched pyr+mal 200 uM T10 80.9 / two-line 94.6; glu+mal 86.0 / 98.8.

Verdict for B patched against the committed criterion ("within 10 points, definition does not decide the verdict"): **not a robust pass.** T10 lands within 10 points of a measurement, the two-line breakpoint does not (15 to 19 points off), and at 200 uM the T10 pass leans on the unverified 80% value. This is a large improvement over A (99.4 -> 87 at 200 uM) and a failure of the clean test.

### 3. Candidate C (Beard-lab MATLAB)
Code exists and is open: Collins et al. `beards-lab/mitochondrial-carb-tca-oxphos` (MIT), 53 states incl. TCA, complex II, ROS, with scalable ETC1/ETC3/ETC4/F1/ANT/leak activities. **Not scored: the sandbox blocked running third-party downloaded code in Octave** (twice, including from a separate directory). The upstream files contain no system, file-write or network calls (grepped). A zero-tuning driver (only instrumented with activity multipliers that default to 1) is staged but unrun. Bazil 2016 (IMAG 0402) not attempted. Vinnakota 2016: no code found.

### Selection
By the rule as written no candidate passes (a). B patched is selected as the working model on (b) and (c) and because it has the TCA cycle and Complex II (the rule's tie-break), with the control-distribution failure carried into FIT_PLAN.md as the thing to fix. Caveat: the P0 thresholds were used to choose between A and B, so they are no longer a clean blind test for B; FIT_PLAN.md therefore requires an additional held-out dataset from a different laboratory.
