# Gate 1 titration test (raw measured variables). Protocol committed 2026-11-11, before any scoring.

Why: derived numbers (flux control coefficients, thresholds) hide how each lab computed them from the curve. This test compares a model to the **raw** measurement: respiration rate against inhibitor concentration. Nothing derived is scored.

## Data admission (all must hold, checked and recorded per curve before the curve is used)
1. Isolated mammalian mitochondria, state 3, substrates and temperature stated in the source.
2. The prep's respiratory control ratio is **>= 10** as reported in the source text or tables (Beard-lab cutoff). No RCR reported means the curve is not admitted. Tepp 2011 (RCR >= 6) is reference-only and is excluded.
3. Raw curve points come from a figure or table of the source. Digitisation: read points at the plotted markers only (no smoothing, no interpolation), record x, y, and the axis units, in `verifier/data/titration.yaml`, together with the page, figure and the RCR sentence. That file is committed **before any model is scored**.
4. The curve is not one a model in the comparison was fit to. Each curve carries an `already_scored_for` list as in `heldout.yaml`.

No admitted curves yet means the verdict for every model is **CANNOT_VERIFY**, not PASS or FAIL. The harness below is runnable on model curves alone, but nothing is scored against data until admission is complete.

## Inhibitors and enzyme targets (fixed now)
| Step | Inhibitor | Model activity that it scales |
|---|---|---|
| Complex I | rotenone | complex I Vmax |
| Complex III | antimycin A | complex III Vmax |
| Complex IV | cyanide | complex IV Vmax |
| ANT | carboxyatractyloside (CAT) | ANT Vmax |
| ATP synthase | oligomycin | ATP synthase Vmax |
| Pi carrier | mersalyl | Pi carrier Vmax |
The mapping to each model's parameter names is written once per model in the harness before scoring and not changed after.

## One binding law
Every inhibitor uses the same law, one parameter each:

    a(I) = 1 / (1 + I / Kd)        # single-site, non-competitive, fraction of enzyme activity left

`I` is the inhibitor concentration in the source's own units (nmol per mg protein or uM). `Kd` is in the same units. The model's activity for that step is multiplied by `a(I)` and the steady-state respiration `J(I)` is computed. The law is a simplification (tight-binding inhibitors such as rotenone, antimycin and oligomycin deviate from it at low dose); that is accepted and stated, not tuned away.

## Scoring (shape only)
For each admitted curve with points (I_k, y_k), y normalised to the uninhibited rate y_0 (first point at I = 0, or the source's control):
1. Compute the model curve m(I_k) = J(I_k) / J(0) in the source's conditions (substrate, ADP, Pi, O2 as stated).
2. Fit **only Kd** (one per inhibitor, log-spaced grid of 400 values from 1e-3 to 1e3 of the median nonzero I_k, then 1-D refinement) by minimising the sum of squared differences between m(I_k) and y_k. Kd is the model's only freedom; the model's own parameters stay fixed.
3. Curve score = RMSE of the best fit, in fractions of the uninhibited rate. **A curve passes if RMSE <= 0.10.** Also reported, not scored: the best-fit Kd, the dose giving 50% inhibition of respiration in data and model, and whether the model curve is concave or convex relative to the data (a threshold-shaped curve versus a straight one).
4. A model passes the titration test if it passes every admitted curve. Partial results are reported curve by curve.
Because the model curve's shape is set by its own flux control and not by Kd, a model with 90% threshold cannot be rescued by choosing Kd; that is the point of the test.

## What this does not do
No model parameter is fitted. The Kd per inhibitor is not a model claim. As of 2026-11-11 this test **is** Gate 1. The six-row reality check is demoted to a sanity screen (its thresholds are ours, not data); see README.

## Run order
1. Admit curves and commit `verifier/data/titration.yaml`.
2. Commit the per-model parameter mapping.
3. Run `scripts/titration_test.py` on each model; write `predictions/titration_scores.json`; report.

## Amendment 2026-11-13 (committed before any curve was admitted or scored)
How the model curve m(I) is computed changes; what is scored (shape, Kd only, RMSE <= 0.10) does not.
1. **Pre-solved curve.** The binding law is single-site and non-competitive: it multiplies one activity by a(I) and has no term in substrate, ADP or any concentration (checked for every inhibitor above; none is competitive, so none keeps the direct path). For fixed conditions, J/J(1) is therefore a function of a alone. Each step is solved once per condition set on a fixed grid of activity left (1 down to 1e-6; `model/engine/curve_grid.py`, `LEVELS`) and interpolated by PCHIP in log a. Kd is fitted against that curve.
2. **Accuracy check, every run.** Three held-out levels (0.6, 0.03, 0.003) are solved and never used for interpolation. If any differs from the interpolated curve by more than 0.001 in J/J(1), that step refuses to score (CANNOT_VERIFY). Every level >= 1e-4 must solve; 1e-5 and 1e-6 extend the floor when they solve; a fit that goes below the lowest solved level is flagged.
3. **One curve per condition set.** A curve carrying its own conditions gets its own grid; an engine that cannot be solved at those conditions gives CANNOT_VERIFY.
4. **Warm starts (Octave engines).** Levels are solved in descending order, each starting from the previous level's settled state, with a hard timeout (900 s warm, then a cold retry, 1800 s). Warm results are compared with cold-start solves at the same levels; a difference in J/J(1) above 0.001 flags possible multistability, and that step is solved from cold starts only (`scripts/titration/multistability.py`, `octave_chain.py --cold`). Flags are recorded in MODELS.md.
5. **Reference mode.** `TITRATION_MODE=direct` keeps the original per-Kd direct solve (Python engines). Both modes were run on an invented synthetic curve before this amendment was used: identical verdicts on all 10 curves, |delta RMSE| <= 2.5e-4, Kd within 0.4%.
6. **Per-step extra levels (2026-11-23, before any curve was admitted or scored).** A step may add interpolation levels to `LEVELS` (`curve_grid.STEP_LEVELS`); the check levels and the 0.001 limit do not change. Complex IV gets 0.85, 0.65, 0.55 on every engine, because its curve bends near a = 0.6 and both Octave engines missed the check there.
7. **Kd search window (2026-11-23, before any curve was admitted or scored).** Scoring step 2's grid ran from 1e-3 to 1e3 of the median nonzero dose. The synthetic scrutiny (`TEST_SCRUTINY.md`) showed that this lower end excludes the true Kd of a model whose respiration only falls below about 1e-3 of activity, so a correct model failed its own noise-free curve (RMSE up to 0.62). Kd is not a model claim, so the window must not decide a verdict. The grid now runs from max(I) x the curve's own floor (the top dose reaches the lowest solved activity; revised after review the same day, first version used a global 1e-6) to 1e3 x median nonzero I, at the original density (`titration_test.kd_grid`). Kd stays the only fitted parameter.

9. **Tail and cliff levels (2026-11-23, after an independent review of the synthetic scrutiny, before any data).** Optional tail levels 1e-7, 1e-8, 1e-9, 1e-10 (used while they solve; Python engines only, Octave curves are flat by 1e-5 and stop at 1e-6), because several Python curves were still falling at 1e-6. Complex III gets levels 0.013 and 0.011 and a fourth held-out check level, 0.012, inside the new Beard-lab model's cliff (0.674 -> 0.044 between 0.014 and 0.01); those levels are also solved cold for the new Beard-lab model (rule 4).

**Correction 2026-11-23 (scoring section, last sentence).** "A model with 90% threshold cannot be rescued by choosing Kd" is false whenever respiration depends hyperbolically on the step's activity: under the one-site law the dose curve is then an exact hyperbola and any reserve is absorbed into Kd. On our models (synthetic, noise-free, run 3 of `TEST_SCRUTINY.md`) the test separates 2 of 44 model pairs both ways; a cyanide titration separates none (two one-way calls with log-spaced doses, one below the candidate's floor, one 0.001 over the mark); "this step holds all the control" passes 28 of 34 model curves. Verdicts from this test are read with that limit.

**Proposed amendment 8 (NOT active; 2026-11-23, before any data).** Admit *paired* curves: respiration and the target's own fraction of activity left, measured at each dose in the same prep. Score m(a_k) = J(a_k)/J(1) against y_k with nothing fitted; pass if RMSE <= 0.10. On synthetic curves (noise-free, activity known exactly) this separates 34 of 44 model pairs both ways, against 2 with the current test. Open question before activating: whether an activity assay in disrupted mitochondria stands for activity in the coupled prep (`CAPACITY_FACTS.md` caveat (d)).
