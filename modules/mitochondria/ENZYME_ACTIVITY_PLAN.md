# Plan: measured maximal enzyme activities as constraints on X_C1, X_C3, X_C4, X_F1 (committed 2026-11-06, BEFORE any constraint is used)

Gate 1 context: Wu 2007 refit fails (`FIT_RESULTS.md`); `IDENTIFIABILITY.md` shows X_C1, X_C3, X_C4, X_F1 are not pinned by the fit data. This plan asks whether directly measured activities can pin them. Nothing here changes `FIT_PLAN.md` unless the decision rule at the bottom is met.

## Sources found (Europe PMC full-text screen of 88 open-access candidates, 2026-11-06)
Only one open-access paper reports Complex I, III, IV, V and citrate synthase together in isolated rat heart mitochondria:
- **Int J Mol Sci 2021, 22:11744 (PMC8583836), "Functional State of Rat Heart Mitochondria in Experimental Hyperthyroidism", Table 4, control group (CR), n = 15-20.** Adult male Wistar rats, 210-230 g, 3-3.5 months; total heart mitochondria (subsarcolemmal + interfibrillar) by protease isolation; activities in osmotically disrupted, freeze-thawed mitochondria, spectrophotometric, nmol/min per mg mitochondrial protein (Lowry); Complex V = ATP hydrolysis (PK/LDH-coupled), 30 C; temperatures of the other assays not stated in the text read. Values (mean +- SEM): CS 1386 +- 28; Complex I 376 +- 13; Complex III 2481 +- 141; Complex IV 2616 +- 234; Complex V 3068 +- 105.
- Not used: PMC13621241 (myocardial tissue, not isolated mitochondria, stress model); PMC11979947 (TCA-enzyme Vmax only, no complexes; compiled from earlier literature); Rossignol 1999/2000 enzyme activities (same preparations as the held-out thresholds and control coefficients, which stay untouched).
- One source means no between-laboratory spread can be estimated from data; the systematic error below is an assumption.

## Use in the fit
1. Constraints enter the FIT set only for X_C1, X_C3, X_C4, X_F1. Rossignol 1999/2000 and the Tepp 2011 items stay held-out and untouched.
2. Unit handling: the model has no protein or citrate-synthase term, so absolute conversion (nmol/min/mg to mol/s per L mitochondria) needs a protein-per-volume assumption I will not make. Instead every measured activity A_i is related to the model by an unknown common scale s: ln(X_i * Cap_i) = ln A_i - ln s + eps_i, where Cap_i is the model's capacity of step i at its nominal value. s is a free nuisance parameter. Citrate synthase (no model counterpart) cancels in this form and is not used as a constraint; it only documents that the preparation is comparable across groups.
3. Error model, fixed now: eps_i independent, N(0, sigma_i^2), sigma_i^2 = (SEM_i/mean_i)^2 + sigma_c^2 with sigma_c = ln 1.5 = 0.405 (assay-to-model mismatch: disrupted vs coupled mitochondria, assay temperature, Complex V as ATP hydrolysis). Sensitivity runs at sigma_c = 0.2 and 0.7 are reported, not used for the decision.
4. Identifiability re-run: the Jacobian rows (e_i - e_s)/sigma_i are added to the existing 45-point Fisher matrix (`predictions/model_selection/wu2007_fisher.json`, published and refit points). Profile SD of ln(p), classes as in `IDENTIFIABILITY.md` (pinned <= 0.25).

## Decision rule (fixed now)
- Run the FIT_PLAN refit with the activity rows appended (dated amendment to FIT_PLAN.md, committed before fitting) ONLY IF X_C1, X_C3, X_C4 and X_F1 are all `pinned` at the refit point under the primary sigma_c = 0.405.
- Otherwise report which became pinned and stop; no refit, no tuning.
- Every attempt is logged in `predictions/attempts.md`; a refit, if run, is scored once on the locked held-out data.
