# FIT_RESULTS: refit of Wu 2007 (ANT-patched), per FIT_PLAN.md

Plan committed at `fec24dd` before any fitting. Fit run 2026-10-27 with `scripts/wu_fit.py`; held-out scoring with `scripts/wu_heldout.py`; raw output in `predictions/model_selection/wu2007_fit.json` and `wu2007_heldout_{fitted,published}.json`.

## Verdict: fit NOT accepted; model NOT validated on held-out data

### Fit (45 points, 5 free parameters)
| Start | Result RMS z | Notes |
|---|---|---|
| published values | **5.25** | multipliers X_Hle 0.83, X_C4 1.22, **X_ANT 5.0 (bound)**, **X_mdh 0.2 (bound)**, **X_C3 5.0 (bound)** |
| random 1 | 21.5 | stuck, same three at bounds |
| random 2 | 5.25 | same optimum |
| random 3 | 5.25 | same optimum |

Acceptance rule was RMS z <= 3.0 and no parameter at a bound: **failed on both**. Three independent starts converge to the same bound-limited optimum, so this is the model's structural limit under these bounds, not an optimiser failure. Baseline (published) was 11.17 point-RMS.
Worst remaining misfits: state-3 NADH fraction (+0.13, z 12.8) and state-3 dPsi (**+28 mV**, unchanged from baseline). Everything the fit improved was in the other datasets.

### Held-out
| Item | Criterion | Published | Fitted | Result |
|---|---|---|---|---|
| H2 P50, rat heart (Gnaiger, clean) | 0.35 +/- 0.07 uM | 0.756 | **1.226** | **FAIL** (fit made it worse) |
| H1 Complex IV threshold, 200 uM O2 (contaminated) | both T10 and two-line within 10 of nearest measurement | T10 87.8 (gap 7.8), two-line 98.8 (gap 18.8) | T10 78.4 (gap 1.6), two-line 97.8 (gap 17.8) | **FAIL** (T10 passes, two-line fails) |
| H1 at 26 uM | same | 71.0 / 94.7 | 58.7 / 94.3 | **FAIL** (same pattern) |
| H3 liver cyt c reduced (reported only) | 0.15-0.18 | 0.064 | 0.034 | miss (different tissue) |
| Summation theorem | 1 +/- 0.05 | 0.948 | 0.828 | published borderline fail, fitted **fail** |
| Chain share > phosphorylation share | | 0.219 vs 0.445 | 0.218 vs 0.377 | **FAIL** |

Complex I thresholds (unscored): fitted T10 63.1 / 75.7 (200 / 26 uM), two-line 94.3 / 94.5.

### What this means
- The Wu 2007 model, with the ANT exponent repaired, is a large step above Beard 2005 for the T10 threshold (99.4 -> 78-88%) and has a TCA cycle and Complex II. It still does not reproduce state-3 dPsi in the Bose data, still puts the largest control on the ANT (0.37-0.44), and fails the clean held-out P50.
- Refitting five identifiable parameters cannot fix it. Complex I and F1F0 could not be identified from these data, and the fit pushed three others to their bounds.
- The two-line breakpoint stays at 94-99% in every variant (published, patched, fitted): the sharp cliff near total inhibition is a structural property of the model, not of its parameters.
- No claim of biological accuracy follows. Disease simulations on this model would rest on its published Complex I constant and on a state-3 potential 28 mV too high.

### Which model now
Neither candidate is acceptable on its own. Beard 2005 passes every Tier 1 / Tier 2 steady-state test it was fitted to, including the clean P50 (0.35 uM, README scoreboard), but puts 87% of state-3 control on the ANT and fails the blind Complex IV threshold. Wu 2007 (patched) has a more plausible control spread and a better threshold, but misses the fit data (dPsi +28 mV) and fails the clean P50 (0.76 published, 1.23 fitted vs 0.35). The steady-state data in hand cannot tell the two control structures apart; what would is measured flux control coefficients (Rossignol 2000, numbers not retrievable here) or a second source model (Collins/Bazil MATLAB, blocked).

### Process notes
- `scripts/wu_heldout.py` crashed once after computing (numpy bool not JSON-serialisable), before saving or printing anything. The serialisation was fixed and the scorer rerun with no other change; the numbers above come from that rerun.
- Candidate C (Collins, Beard-lab MATLAB) still unscored: the sandbox blocked executing third-party code.
- The P0 thresholds were already used for model selection, so H1 is contaminated; H2 is the clean test and it fails.

## Gate 1 re-score (2026-10-29)
- The refit and the held-out scoring above were run once, per `FIT_PLAN.md`, in the earlier session. They were not repeated; held-out data stay scored once.
- No Rossignol re-score exists: the Rossignol 1999/2000 tables have not been supplied, so Complex I stays unscored.
- Six-row reality check on the fitted parameter set (`predictions/model_selection/wu2007_fitted_reality_check.json`): **2/6** (published, patched: 3/6). Complex I -35.0, Complex III -48.6, Complex IV -44.4, ATP synthase -0.1 all fail; ANT -72.1 and leak +190.5 agree.
- **Gate 1: FAIL.** No model is at 6/6 (Beard 2/6, Wu 3/6 published, Wu 2/6 fitted, Collins 3/6).
- `FIT_PLAN.md` was not edited in substance. A bulk path rename in `ee207bf` changed `validation/` to `model/gates/` in it; the plan's text is otherwise as committed at `fec24dd`.

## Rossignol round (2026-10-30): rat-heart thresholds and control coefficients
Split and pass rule committed first (`ad0686c`, `e98fec9`). Values read from published tables, not digitized. Scorer: `scripts/rossignol_score.py`, output `predictions/model_selection/rossignol_heart_scores.json`, run once, no tuning. The refit was not repeated (`FIT_PLAN.md` unchanged).

Clean items counted: 9 (thresholds Complex I, III, ATP synthase, ANT; control coefficients Complex I, III, IV, ATP synthase, ANT). Complex IV threshold stays contaminated, reported only.

| Model (O2 26 uM) | Items passed | Held-out |
|---|---|---|
| Beard 2005 | 0 / 9 | FAIL |
| Wu 2007 patched, published | 3 / 9 (C3 threshold, C3 and C4 control) | FAIL |
| Wu 2007 patched, fitted | 1 / 9 (C4 control) | FAIL |
At 200 uM O2 both Wu sets pass 2 / 9. Collins 2016 not re-run (Octave; already 3/6 on the reality check).

Every model has thresholds of 90-99% where the measured heart values are 64-86%, and puts almost no control on Complex I (0.006-0.04 vs 0.26 measured) and ATP synthase (0 vs 0.12). Beard puts 0.86 on the ANT, Wu 0.37-0.43, measured 0.04.

**Gate 1: FAIL.** Reality check best 3/6; held-out best 3/9. Rows still failing on the reality check: Complex I, III, IV and ATP synthase.

## Manual loop, round 2 (2026-10-31)
- **Refit reproduced:** `scripts/wu_fit.py` re-run exactly per `FIT_PLAN.md` (unchanged). Same optimum (rms_z 5.247, multipliers 0.832 / 1.224 / 5.0 / 0.2 / 5.0, X_ANT, X_mdh, X_C3 at bounds); only timings differ. Fit **not accepted**, as before.
- **Fresh clean held-out data: none obtained.** Two sources with heart control coefficients were found but only abstracts could be read (full texts behind CAPTCHAs, not bypassed): Tepp 2011 (control on ATP flux, species/substrate not readable) and Moreno-Sanchez 1991 (heart and kidney values not separated). Both locked as `reference_only` before scoring (`verifier/data/heldout.yaml`); they cannot make a model pass.
- **Scored once** (`scripts/round2_score.py`, `predictions/model_selection/round2_scores.json`), reference only. ANT control: Tepp 0.11 vs model 0.97 / 0.62 / 0.43 (Beard / Wu / Wu fitted); Complex I: 0.19 vs 0.005 / 0.025 / 0.044. Same pattern as Rossignol: models over-weight the ANT and give complex I and ATP synthase no control. Moreno-Sanchez's 0.37 ANT is matched by Wu but the value is not attributed to heart.
- **Candidates tried: 5** (`predictions/attempts.md`).
- **Gate 1: FAIL.** Reality check best 3/6; held-out best 3/9 (Rossignol); no clean fresh data to add.
