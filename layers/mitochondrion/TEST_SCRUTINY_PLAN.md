# Scrutiny of the Gate 1 titration test (plan, committed 2026-11-23 before any result)

Why: before asking Dr. Beard for data, find out whether our own test can do its job. Everything here is
**model-vs-model on synthetic curves**: no measured data is read, admitted or scored, and no model parameter
changes. Script: `scripts/test_scrutiny.py`; results `predictions/test_scrutiny/`; write-up `TEST_SCRUTINY.md`.

## Inputs
- Model curves J(a)/J(1) from the existing grids (`curve_grid.from_points`), default conditions, 4 engines x 5 steps
  (C1 rotenone, C3 antimycin, C4 cyanide, F1 oligomycin, ANT CAT). Collins C1/C3/F1/ANT come from the warm grid that
  is flagged for multistability: used here, labelled **provisional**, rerun after the cold re-solve.
- Null candidate "proportional": m = a (the step holds all the flux control).
- Fitter: the protocol's own Kd-only fit (`scripts/titration_test.best_kd`), vectorised; before use it must match
  `best_kd` on 100 random cases (max |dRMSE| <= 1e-9) or the original is used.

## Synthetic data
- Truth = one engine's curve for that step, Kd* = 1 (only shape matters; Kd is fitted).
- I_max = smallest dose where the truth has made 95% of its total drop (drop to its lowest solved level).
- Designs (11 points incl. the control): **L** linear, I = 0, I_max/10 ... I_max; **G** geometric, I = 0 plus 10
  log-spaced doses from I_max/1000 to I_max.
- Noise: y_0 = 1; other points + N(0, sigma^2), sigma in {0.02, 0.05, 0.10}; 200 replicates; seed 20261123.

## Checks and decision rules (fixed now)
**D1 Can the test tell the models apart?** Cross RMSE for every truth/candidate pair per step and design, noise-free
and noisy. A candidate "passes the truth's data" if RMSE <= 0.10. Pair {A, B} is *separable* on a step if both
directions fail noise-free, *one-way* if one does. Reported, no protocol change. The steps that separate the most
pairs are the ones to ask for data on.

**D2 Is the pass mark (RMSE <= 0.10) right?** Self pass rate (truth fitted with its own curve) per sigma.
Rule: the mark is too strict if self pass < 95% at sigma = 0.05 for any engine, step or design; then an amendment
is needed. Cross pass rates at each sigma are reported (how noise erodes D1). No change otherwise.

**D3 Does the one binding law fail a correct model?** Truth data from the tight-binding (Morrison) law,
a = 1 - [(E + I + K) - sqrt((E + I + K)^2 - 4 E I)] / (2 E), E = binding-site concentration, at E/K* = 1, 10, 100
(order-of-magnitude range for these inhibitors; site densities not looked up, which is why the range is wide).
Fitted (a) with the protocol law (Kd only) and (b) with Morrison, Kd and E both fitted (E = 0 recovers the protocol law).
Rule: triggered if, for any engine, the true model fitted with the protocol law to noise-free Morrison data at
E/K* = 10 has RMSE > 0.10 on a tight-binding step (C1, C3, F1, ANT) in either design. If triggered, the amendment is:
those inhibitors use the Morrison law with Kd and E fitted; cyanide keeps the protocol law unless it triggers at
E/K* = 1. D1 is recomputed under the Morrison fit and its discrimination cost reported.

**D4 Residual respiration.** Data often keep an inhibitor-insensitive rate. Truth y' = b + (1 - b) y, b = 0.02, 0.05,
fitted with the truth's own curve, noise-free. Reported; flagged if self RMSE > 0.10.

## Not done here
No search for new data, no use of Tepp/Rossignol values, no model change, no Gate 2 work.

## Deviation 2026-11-23 (after run 1, before run 2)
Run 1 (`predictions/test_scrutiny/results_run1_window_1e-3.json`) fired D2, D3 and D4. Every firing case is a curve whose
correct Kd lies below the protocol's Kd search window (1e-3 x median dose): those models only lose respiration below
about 1e-3 of activity, so the true model failed its own **noise-free** curve (beard2005 C1 0.36, F1 0.62; wu2007 F1 0.37).
That is one fitter artifact, not noise, binding law or residual rate, so the triggers are not acted on as written.
Fix: protocol amendment item 7 (window down to max dose x 1e-6). Run 2 uses the same rules, data, seed and designs
with the widened window; its decisions are the ones applied. The Morrison grid's K range follows the same window.
