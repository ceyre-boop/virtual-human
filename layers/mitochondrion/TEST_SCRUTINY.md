# Scrutiny of the Gate 1 titration test: results (run 3, 2026-11-23; final numbers 2026-11-24)

The numbers below are from the rerun at 03:02 on 2026-11-24: run 3's code, rules, designs and seed, with the Collins
ATP synthase and ANT curves added once their cold re-solve finished (the plan's "rerun after the cold re-solve").

Plan `TEST_SCRUTINY_PLAN.md`: committed e4ddbaf before any result. Deviation 1 was logged in aade0f0 before run 2.
Deviation 2, after an independent review, was logged in 902e758 before run 3.

Everything here is **model-vs-model on synthetic curves**. No measured data was read or scored, and no model parameter
changed.
- Main script: `scripts/test_scrutiny.py` -> `predictions/test_scrutiny/results.json`. Runs 1-2 are superseded; run 1 is
  kept as `results_run1_window_1e-3.json`.
- Exploratory, outside the plan: `scripts/test_scrutiny_explore.py` -> `explore.json`.
- The vectorised fitter reproduces the protocol fitter exactly, on single rows and on 50-row batches, for both RMSE and
  Kd (maximum difference 0.0).

**Curves used in run 3:**
- beard2005 and wu2007: all five steps. Their tails are now solved down to 1e-10 where the solves succeed.
- New Beard-lab model: complex I, complex IV, ATP synthase and ANT.
- collins2016: complex IV, ATP synthase and ANT (the last two cold-only since 2026-11-23).

**Held out**, because they are flagged for multistability (protocol rule 4):
- New Beard-lab model, complex III (see section 3). Its cold-only grid timed out at 0.6 and 0.5, twice.
- Collins complex I: 5 cold levels timed out twice (0.7, 0.5, 0.14, 0.1, 0.07).
- Collins complex III: bistable (warm vs cold up to 0.74), and 6 cold levels timed out twice.

## 1. Three numerical problems in our own harness, found and fixed before any data
1. **Kd window (found in run 1).** The search only went down to 1e-3 x the median dose. A correct, strongly thresholded
   model therefore failed its own noise-free curve (RMSE up to 0.62).
   - Fix (amendment 7): the window now reaches down to the top dose x the curve's own floor.
2. **Unfinished tails (found by the review).** Five Python curves were still falling at the lowest solved level, 1e-6.
   For example, beard2005 complex I was at 0.356 and wu2007 ATP synthase at 0.501. Held flat below 1e-6, these curves
   could never reach their own plateau, and that alone produced several of run 2's "separations".
   - Fix (amendment 9): an optional tail down to 1e-10.
   - ATP synthase now plateaus at the leak level (beard2005 0.115, wu2007 0.361).
   - Complex I is still falling at 1e-10 in both models (0.088 and 0.108).
3. **Unprobed cliff (found by the review).** See section 3.
   - Fix (amendment 9): complex III gets levels 0.013 and 0.011, plus a fourth check level at 0.012.

## 2. With Kd free, the test cannot see reserve capacity
Suppose respiration depends hyperbolically on a step's activity: J(a) = a(1 + c)/(a + c). Under the one-site law
a = 1/(1 + I/Kd), the dose curve is then exactly J(I) = 1/(1 + I/Kd'), with Kd' = Kd(1 + c)/c. Any reserve (any value of
c) is absorbed into Kd.

So the protocol sentence "a model with 90% threshold cannot be rescued by choosing Kd" is false for such steps. It has
been corrected in the protocol.

On our curves (noise-free, both dose designs):

| Step (inhibitor) | a_half: activity where respiration halves (B05 / W07 / BLm / C16) | Null "all control" passes, L / G | Pairs: separable / one-way / not, L; G |
|---|---|---|---|
| Complex I (rotenone) | 1.1e-5 / 6.8e-3 / 0.090 / flagged | 3 of 3 / 1 of 3 | 0/0/3; **2**/0/1 |
| Complex III (antimycin) | 2.7e-3 / 0.096 / flagged / flagged | 2 of 2 / 1 of 2 | 0/0/1; 0/0/1 |
| Complex IV (cyanide) | 5.8e-3 / 0.017 / 0.40 / 0.41 | **4 of 4 / 4 of 4** | 0/0/6; 0/2/4 |
| ATP synthase (oligomycin) | 7.1e-5 / 9.7e-7 / 0.065 / 0.048 | 3 of 4 / 3 of 4 | 0/3/3; 0/3/3 |
| ANT (CAT) | 0.43 / 0.15 / 0.049 / 0.019 | 3 of 4 / 4 of 4 | 0/3/3; 0/2/4 |
| **All** | | **28 of 34 curves** | **2 / 13 / 29 of 44 pairs** |

**Example.** In beard2005, respiration halves only when complex IV is cut to 0.58% of its activity, about a 170-fold
reserve. Yet the "all control" curve fits its cyanide titration within RMSE 0.016-0.023.

Reserves this large come from the models themselves. Before respiration halves:
- complex I in beard2005 must fall about 90,000-fold;
- ATP synthase in wu2007 must fall about a million-fold.

**What the current test can still do.** These calls have a noise-free RMSE above 0.10, with at most 6% of the
sigma = 0.05 replicates passing:
- **Rotenone, log-spaced doses only:** tells the new Beard-lab model from beard2005 and wu2007 (RMSE 0.12-0.20). With
  linear doses, no pair separates.
- **Oligomycin (both designs) and CAT (linear doses):** one-way only. wu2007 fails curves made by beard2005, the new
  Beard-lab model or Collins (0.11-0.21), but the reverse passes. With log-spaced CAT doses, wu2007 fails only against the
  new Beard-lab model and Collins. The difference is wu2007's high leak floor (0.36, against 0.12 and 0.05), so these
  calls test leak, not reserve.
- **Collins and the new Beard-lab model** cannot be told apart on any step both have (complex IV, ATP synthase, ANT:
  RMSE 0.001-0.016).

**Fragile calls,** within 0.005 of the pass mark:
- CAT, wu2007 truth: new Beard-lab model 0.0994 and the null 0.1022 (linear doses); the null 0.0960 (log-spaced).
- Cyanide, wu2007 truth: new Beard-lab model 0.0984 and Collins 0.1010 (log-spaced).
- Oligomycin, wu2007 truth: new Beard-lab model 0.0965 and Collins 0.0971 (log-spaced).

One cyanide call (wu2007 truth, beard2005 candidate, log-spaced doses) puts the top dose below the candidate's floor. It
is flagged.

## 3. The new Beard-lab model looks bistable under complex III inhibition
Solves at the new levels, J/J(1), warm-started (descending) and cold-started:

| a (complex III left) | warm | cold | cold still moving over its last 300 s |
|---|---|---|---|
| 0.013 | 0.646 | 0.065 | 1.6% |
| 0.012 | 0.058 | 0.057 | 1.5% |
| 0.011 | 0.050 | 0.050 | 1.4% |

Between 1.4% and 1.2% of complex III activity, the model switches between a high-respiration state and a
low-respiration state. At 1.3%, which state it reaches depends on where it starts.

Consequences:
- Rule 4 flags the step (difference 0.58, limit 0.001), so it must be solved from cold starts only. That re-solve ran
  overnight; 0.6 and 0.5 timed out twice, so the step stays CANNOT_VERIFY and out of the analysis.
- The antimycin separations reported in run 2 rested on the warm branch of this fold.
- Collins complex III, its predecessor, shows the same kind of jump: across the full cold-only grid, warm and cold differ
  by up to 0.74 (for example warm 0.75 against cold 0.016 at a = 0.05).

The cold solves are not fully settled when the driver stops, so "bistable" is the likely reading, not yet a proven one.

## 4. What would restore the test (exploratory, outside the plan)
| Data available (noise-free, all steps, both designs) | Pairs (of 44): separable / one-way / not | Null "all control" passes (of 34) |
|---|---|---|
| Respiration vs dose only, Kd free (current protocol) | 2 / 13 / 29 | 28 |
| + binding-site concentration known (tight binding, E/K 10; 100) | 4 / 22 / 18; 4 / 23 / 17 | 29; 26 |
| **+ the target's own activity measured at each dose, same prep (paired)** | **34 / 4 / 6** | **6** |

Paired curves plot respiration against the measured fraction of enzyme activity left, the classic threshold-plot design.
They remove the free Kd, and with it the absorption.

The 6 null passes that remain are real. Complex IV in the new Beard-lab model and in Collins is close to proportional
(a_half 0.40-0.41), and so is ANT in beard2005.

This is written into the protocol as **proposed amendment 8, not active**. It assumes that the activity assay, run in
disrupted mitochondria, stands for activity in the coupled prep (`CAPACITY_FACTS.md` caveat (d)). That is a question
for Dr. Beard.

## 5. Plan rules D2-D4 (run 3: none fires)
- **D2, pass mark 0.10: kept.** The true model passes 100% of replicates at sigma 0.02 and 0.05, and 67-74% at
  sigma 0.10. The mark is too strict only if point noise approaches 10% of the uninhibited rate.
- **D3, binding law: kept, with an open risk.**
  - At E/K = 10, the true model's worst RMSE on a tight-binding step is 0.074 (CAT, linear doses). Cyanide, which is
    outside the rule, reaches 0.092.
  - At E/K = 100, on every step at least one model fails its own curve in at least one design (up to 0.19).
  - We did not look up whether E/K is that high for CAT or antimycin in a typical prep.
  - Fitting E as well (Morrison law) recovers the true model exactly, but the current test's 2 separable pairs drop
    to 0.
- **D4, residual rate: harmless.** An inhibitor-insensitive rate of 2-5% gives a true-model RMSE of at most 0.026.

## Limits
- Synthetic only: 11-point designs (linear or log-spaced), a noise-free control point, default conditions.
- Three steps are missing because cold solves timed out twice: new Beard-lab model complex III, Collins complex I and III.
- Complex I tails in beard2005 and wu2007 are still falling at 1e-10.
- Section 4 was not pre-registered.
