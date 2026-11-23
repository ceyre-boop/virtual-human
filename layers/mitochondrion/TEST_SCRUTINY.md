# Scrutiny of the Gate 1 titration test: results (2026-11-23)

> **Superseded, being redone (run 3).** An independent review found that some separations below come from numerical limits (unfinished curve tails at 1e-6, an unprobed complex III cliff, a capped K in the exploration). See `TEST_SCRUTINY_PLAN.md`, Deviation 2. Section 2's algebra and the fitter fix (section 1) stand; the counts will change.

Plan: `TEST_SCRUTINY_PLAN.md` (committed e4ddbaf before any result, deviation logged aade0f0 before run 2).
Everything is **model-vs-model on synthetic curves**: no measured data read or scored, no model parameter changed.
Script `scripts/test_scrutiny.py` (results `predictions/test_scrutiny/results.json`; run 1 kept as
`results_run1_window_1e-3.json`). Exploratory, outside the plan: `scripts/test_scrutiny_explore.py` (`explore.json`).
Curves: beard2005, wu2007, new Beard-lab model on all 5 steps; collins2016 on complex IV only (its other four warm
grids lack five levels and are flagged; they come back after the cold re-solve, and this analysis is rerun then).

## 1. Our fitter could fail a correct model (fixed: protocol amendment 7)
Run 1 fired D2, D3 and D4 at once. The single cause: the Kd search ran only down to 1e-3 x the median dose. Models whose
respiration only falls below about 1e-3 of activity have their true Kd below that window, so the **true model failed its
own noise-free curve** (beard2005 complex I 0.36, ATP synthase 0.62; wu2007 ATP synthase 0.37). Kd is not a model claim,
so the window must not decide a verdict. Amendment 7 widens it to max dose x 1e-6 (the lowest solved activity).
Run 2 (same rules, seed and designs): no rule fires.

## 2. With Kd free, the test cannot see reserve capacity on most steps (the big one)
If respiration depends hyperbolically on a step's activity, J(a) = a(1 + c)/(a + c), then under the one-site law
a = 1/(1 + I/Kd) the dose curve is J(I) = 1/(1 + I/Kd') with Kd' = Kd(1 + c)/c: **an exact hyperbola again**. Any
reserve (any c) is absorbed into Kd. So the protocol's sentence "a model with 90% threshold cannot be rescued by choosing
Kd" is false for such steps (corrected in the protocol). Measured on our curves, with the null candidate
"proportional" (m = a, the step holds all the control):

| Step (inhibitor) | Activity at half-drop: B05 / W07 / BLm (C16) | Null "all control" passes (noise-free, L / G) | Pairs separable / one-way / not (L; G) |
|---|---|---|---|
| Complex I (rotenone) | 1.5e-4 / 0.014 / 0.091 | 1 of 3 / 1 of 3 | 0/2/1; **2/1/0** |
| Complex III (antimycin) | 3.4e-3 / 0.11 / 0.013 | 2 of 3 / 1 of 3 | **2/0/1; 2/0/1** |
| Complex IV (cyanide) | 6.4e-3 / 0.020 / 0.40 (0.41) | **4 of 4 / 4 of 4** | **0/0/6; 0/1/5** |
| ATP synthase (oligomycin) | 1.2e-4 / 1.3e-5 / 0.077 | **3 of 3 / 3 of 3** | 0/2/1; 0/2/1 |
| ANT (CAT) | 0.50 / 0.37 / 0.054 | 2 of 3 / 3 of 3 | 0/2/1; 0/1/2 |

Example: in beard2005, respiration halves only at 0.64% of complex IV activity (about 150-fold reserve), yet the
"all control" curve fits its cyanide titration within RMSE 0.016-0.023. **A cyanide titration cannot separate any of the
four models**, and oligomycin and CAT titrations cannot rule out "this step holds all the control" for any model.
What the current test can do (robust at noise sigma = 0.05, cross pass rate 0-6%): tell the new Beard-lab model from
beard2005 and wu2007 on **rotenone** (log-spaced doses) and **antimycin**; catch wu2007 on oligomycin and CAT when the
truth looks like beard2005 or the new Beard-lab model.

## 3. What would restore the test (exploratory, outside the plan)
| Data available (noise-free, all steps and both designs) | Model pairs (of 36): separable / one-way / not | Null "all control" passes (of 32 curves) |
|---|---|---|
| Respiration vs dose only, Kd free (current protocol) | 6 / 11 / 19 | 24 |
| + binding-site concentration known (tight binding, E/K 10; 100) | 9 / 17 / 10; 9 / 16 / 11 | 21; 18 |
| **+ the target's own activity measured at each dose, same prep (paired)** | **31 / 2 / 3** | **6** (complex IV of the new Beard-lab model and Collins, whose curves really are near proportional; ANT of beard2005) |

Paired curves (the classic threshold-plot design: respiration against the measured fraction of enzyme activity left)
remove the free Kd, and with it the absorption. Written into the protocol as **proposed amendment 8, not active**: it
depends on whether activity assays in disrupted mitochondria stand in for activity in the coupled prep
(`CAPACITY_FACTS.md` caveat (d)), which is a question for Dr. Beard.

## 4. Pass mark, binding law, residual rate (plan rules D2-D4, run 2)
- **D2 pass mark 0.10: kept.** True model passes 100% at sigma 0.02 and 0.05, about 70% at sigma 0.10 (too strict only if
  point noise reaches ~10% of the uninhibited rate). Noise erodes separation: e.g. complex I, new Beard-lab truth, wu2007
  passes 3% (G) to 41% (L) of noisy replicates.
- **D3 binding law: not triggered** (true model's worst RMSE at E/K = 10: 0.092, complex IV linear design). At E/K = 100
  the protocol law fails a correct model on every step (0.11-0.19). Whether E/K ~ 100 is real for CAT or antimycin was not
  looked up: open risk, a question for Dr. Beard. Fitting E as well (Morrison) recovers the true model exactly but
  separates slightly fewer pairs.
- **D4 residual rate: harmless** (inhibitor-insensitive rate 2-5% gives self RMSE <= 0.026).

## Limits
Synthetic only; designs are 11 points, linear or log-spaced, control point noise-free; four engines, default conditions;
Collins non-C4 steps pending. Exploratory section 3 was not pre-registered.
