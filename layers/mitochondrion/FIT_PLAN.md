# FIT_PLAN: refit of the kept model (Wu et al. 2007, ANT-patched)

Committed BEFORE any fitting. **This file is not edited after the fit starts.** Results go in `FIT_RESULTS.md`, with the commit hash of this file.

Written 2026-10-27, after `MODEL_SELECTION.md` Results (commit `b24470a`).

## Why a refit
Kept model: Wu 2007 with the J_ANT exponent patched (`MODEL_SELECTION.md`). It fails the control-distribution check (chain share 0.22 < phosphorylation share 0.43) and is far from the fit data in state 3 (below). A refit is therefore needed.

## Model and conditions (fixed)
- `Wu2007(patched=True)`, cytosol clamped, substrates pyruvate 5 mM + malate 2 mM. Chosen because glutamate + malate gave a failed steady state at one point in every titration; the substrate used by Bose 2003 is not known (recorded mismatch).
- ADP = 0 and ATP = 0 are set to the model's 1e-9 M floor. Mg 5 mM, pH, K+, Pi, O2 as in each YAML.
- Observables: NADH fraction = NADH_x / NAD_tot; cytochrome c reduced = Cred_i / cytC_tot; matrix pH = -log10(H_x); dPsi; MVO2 = J_C4/2, normalised to its own value at the YAML anchor, as in `model/gates/runner.py`.

## Fit datasets (45 points)
All points with `data` not null and not `is_scale_anchor` in `model/gates/experiments/t1_*.yaml`: digitized Bose et al. 2003 (J Biol Chem 278:39155) isolated rat cardiac mitochondria, replotted in Beard 2005 Figs 4-5, O2 26 uM, ADP 0 and 1.3 mM, Pi titration. NADH 15, MVO2 5, cytochrome c 4, pH 3, dPsi 18. Digitization provenance: `model/gates/data/README.md`.

Zero-tuning baseline on this set (pyr + mal, patched, computed before this plan; `scripts/wu_eval.py`): total RMS z = 10.35. Largest misfits: NADH fraction at ADP 1.3 mM (model 0.45 too high, z 28), dPsi at ADP 1.3 mM (model 27.6 mV too high), MVO2 shape (z 8.7).

## Held-out datasets (never used in the fit, scored once after it)
| ID | Data | Source | Lab / caveat |
|---|---|---|---|
| H1 | State-3 respiration vs Complex IV (and Complex I) activity, threshold | Spagnolo et al. 2023 rat cardiac (58 +/- 7, 39 +/- 4, 65 +/- 7%); Rossignol 1999 (~80%, secondary) | **Not clean**: these values were used to choose between Beard 2005 and Wu 2007 in `MODEL_SELECTION.md`. Scored anyway, flagged as contaminated. Complex I stays unscored (no retrievable value). |
| H2 | P50 for state-3 respiration, isolated rat heart, ADP 1 mM: 0.35 +/- 0.07 uM | Gnaiger 2001 Fig 7A; Gnaiger and Kuznetsov 2002 Fig 2A, quoted in Beard 2005 | **Different laboratory** from Bose/Balaban (fit) and from the threshold studies. Clean. `model/gates/experiments/tier2_p50_mvo2_rat_heart.yaml` |
| H3 | Cytochrome c reduced fraction 0.15-0.18 at 50 uM O2, ADP 0.5 mM, ATP 0.87 mM | Wilson et al. 1988 Figs 4B/5A, rat **liver**, quoted in Beard 2005 | Different lab and tissue. Reported, not part of the verdict. `model/gates/experiments/tier2_cytc_reduced_rat_liver.yaml` |

## Identifiability check (done on the fit data only; `scripts/wu_identifiability.py`, `predictions/model_selection/wu2007_identifiability.json`)
14 candidates, sensitivity of the 45 weighted residuals to ln(parameter) at the published values, column-pivoted QR, keep while the pivot is at least 5% of the first. Order and |R_ii|: X_Hle 43.4, X_C4 14.9, X_ANT 13.3, X_mdh 9.1, X_C3 5.4, then X_isod 0.79, Q_tot 0.44, cytC_tot 0.10, X_sdh 0.07, X_C1 0.02, X_pdh 0.01, X_PiHt 0.01, X_F1 0, X_KH 0.

**Free parameters (5):** X_Hle (proton leak), X_C4, X_ANT, X_mdh, X_C3, each as a multiplier on the published value, log-parametrised. Everything else is fixed at its published value.

**Not identifiable from these data and therefore fixed, which limits what this refit can claim:** Complex I (X_C1), F1F0 (X_F1, near equilibrium), phosphate carrier, K+/H+ exchange, pyruvate dehydrogenase. A Complex I deficiency simulation will rest on the published X_C1, not on a fitted one.

## Bounds
Each multiplier in [0.2, 5] (log-uniform). **There is no literature source for these bounds**: the activity constants are lumped enzyme amount times turnover, no published range is available to me. They are a prior width, not a measurement. Parameters that hit a bound are reported as such.

## Objective
Sum of z^2, z = (model - data) / sqrt(sigma_data^2 + (0.05 data)^2), 45 points; sigma_data is the digitization error in the YAML, the 5% term is an assumed measurement-error floor (digitization error alone is far too small). No regularisation, no weights between datasets.

## Optimiser
`scipy.optimize.least_squares`, trf, log-parameters, bounds above, ftol 1e-6, at most 80 residual evaluations per start. Starts: published values, plus 3 log-uniform random starts (seed 20261027). Lowest cost wins; all starts are reported. Steady states are warm-started from the previous evaluation (a starting guess only).

## Acceptance of the fit
Accepted if total RMS z <= 3.0 and no parameter is at a bound. If it fails, the result is reported as "fit not accepted" and the held-out data are still scored once, for the record, with that parameter set.

## Held-out scoring (once, after the parameter set is frozen)
- **H2 (primary, clean):** model P50 (bisection on O2 for half of the 26 uM state-3 value, ADP 1 mM, ATP floor, Pi 10 mM, same substrates) within 0.07 uM of 0.35 (the YAML's tolerance). Within 0.14 uM is recorded as "near", not a pass.
- **H1:** Complex IV threshold (T10 and two-line, same code as `scripts/threshold_prediction.py`) within 10 points of the nearest measurement, both definitions must pass. Contaminated, see above.
- **H3:** reported only.
- **Control distribution (diagnostic, not fitted):** state-3 summation theorem |sum - 1| <= 0.05 and chain share (C1 + C3 + C4) > phosphorylation share (F1 + ANT + PiC).

**Verdict rule (fixed now):** "Validated on held-out data" requires H2 pass AND H1 (Complex IV) pass. Anything else is reported as the specific failure, and the model is not called validated.

## Known limitations carried in
- Fit data are digitized from figure rasters of a paper that re-plotted the original; the original (Bose 2003) is paywalled.
- Wu 2007 may already have been fitted to related data; whether the Bose set overlaps is unknown to me.
- ATP = 0 is replaced by a 1e-9 M floor; Wu's thermodynamics need nonzero ATP.
- Candidate C (Collins, Beard-lab MATLAB) was not run: the sandbox blocked executing third-party code.
