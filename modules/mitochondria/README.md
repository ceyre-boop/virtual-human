# Mitochondrion

Kinetic (ODE) model of one mitochondrion, graded PASS/FAIL against published experiments.
Source: Beard DA (2005) PLoS Comput Biol 1(4):e36 with the corrected Table 1
([Beard 2006, e8](https://doi.org/10.1371/journal.pcbi.0020008)).

## What is modeled
Complexes I, III, IV, F1F0 ATP synthase, ANT, phosphate/H+ cotransport, K+/H+ exchange, proton leak,
adenylate kinase, matrix/IMS/buffer adenine nucleotide and Mg2+ binding. 19 states. Phosphate-controlled
complex III (the paper's 16-parameter version).

- **Model import, not hand-typed:** `model/beard_2005.cellml` is the Physiome Model Repository file
  (workspace `beard_2005`), converted CellML 1.0 -> 2.0 -> Python by libCellML (`scripts/generate_model.py`).
- **Corrected parameters:** all adjustable parameters in the CellML were checked against the corrected
  "with phosphate control" column of the 2006 correction (x_C1, x_C3, x_C4, x_F1, x_ANT, x_KH, x_Hle, r, k_Pi1-4, k_PiH). They match; `tests/test_parameters.py` asserts it.
- **Ports** (`Mitochondrion`): in = cytosolic ADP, ATP, Pi, pH (H+), K+, O2; out = ATP export flux (ANT),
  O2 consumption (J_C4/2), membrane potential, matrix NADH. Extra read-only probes (NADH fraction, cyt c
  reduced fraction, matrix pH, F1 flux) exist because experiments report them.
- `Mitochondrion.set_activity("x_C4", 50)` scales an enzyme activity (partial inhibition, used for the P3 titrations).
- O2 is a clamped input (the CellML sets dO2/dt = 0). Mg2+ is fixed at 5 mM and AMP at 0, as in the paper's buffer.

## What is NOT modeled yet
TCA cycle (substrate supply is a phenomenological dehydrogenase flux; next layer is the 2007 Wu/Beard model), Ca2+, ROS, mtDNA, mitochondrial dynamics, kinetics (the model is parameterized on steady state only). Nothing here says anything about endosymbiosis.

## Scoreboard
Regenerate with `uv run python scripts/scoreboard.py`; tests with `uv run pytest`.

- **Tier 1** = the Bose et al. (2003) rat cardiac mitochondria data the parameters were fit to (paper Figs 4-5; the paper counts nine curves, we test ten panel series).
- **Tier 2** = held-out low-O2 data (paper Fig 6). The paper plots only model curves there, so Tier 2 tests the numbers the paper quotes for the experiments.

<!-- SCOREBOARD:START -->
| Tier | Experiment | Source | Points passed | Skipped | Result | Plot |
|---|---|---|---|---|---|---|
| 1 | `t1_fig4a_nadh_adp0` | Fig 4A (dashed, circles) | code 3/3, data 3/3 | 6 of 9 | PASS | ![](model/gates/plots/t1_fig4a_nadh_adp0.png) |
| 1 | `t1_fig4a_nadh_adp1.3` | Fig 4A (solid, triangles) | code 2/2, data 2/2 | 4 of 6 | PASS | ![](model/gates/plots/t1_fig4a_nadh_adp1.3.png) |
| 1 | `t1_fig4b_mvo2_adp0` | Fig 4B (dashed, circles) | code 6/6, data n/a | 1 of 7 | PASS | ![](model/gates/plots/t1_fig4b_mvo2_adp0.png) |
| 1 | `t1_fig4b_mvo2_adp1.3` | Fig 4B (solid, triangles) | code 4/4, data 3/3 | 2 of 6 | PASS | ![](model/gates/plots/t1_fig4b_mvo2_adp1.3.png) |
| 1 | `t1_fig4c_cytc_adp0` | Fig 4C (dashed, circles) | code 1/1, data 1/1 | 1 of 2 | PASS | ![](model/gates/plots/t1_fig4c_cytc_adp0.png) |
| 1 | `t1_fig4c_cytc_adp1.3` | Fig 4C (solid, triangles) | code 1/1, data 1/1 | 1 of 2 | PASS | ![](model/gates/plots/t1_fig4c_cytc_adp1.3.png) |
| 1 | `t1_fig4d_ph_adp0` | Fig 4D (dashed, circles) | code 1/1, data 1/1 | 1 of 2 | PASS | ![](model/gates/plots/t1_fig4d_ph_adp0.png) |
| 1 | `t1_fig4d_ph_adp1.3` | Fig 4D (solid, triangles) | code n/a, data n/a | 1 of 1 | no testable points | ![](model/gates/plots/t1_fig4d_ph_adp1.3.png) |
| 1 | `t1_fig5_dpsi_adp0` | Fig 5 (dashed, circles) | code 6/7, data 6/7 | 3 of 10 | **FAIL** | ![](model/gates/plots/t1_fig5_dpsi_adp0.png) |
| 1 | `t1_fig5_dpsi_adp1.3` | Fig 5 (solid, triangles) | code 5/5, data 5/5 | 3 of 8 | PASS | ![](model/gates/plots/t1_fig5_dpsi_adp1.3.png) |
| 2 | `tier2_cytc_reduced_rat_liver` | Fig 6 right; data Wilson et al. 1988 Figs 4B/5A (isolated rat liver) | 1/1 within ±0.025 | 0 | PASS | ![](model/gates/plots/tier2_cytc_reduced_rat_liver.png) |
| 2 | `tier2_p50_mvo2_rat_heart` | Fig 6 left; data Gnaiger 2001 Fig 7A, Gnaiger & Kuznetsov 2002 Fig 2A (isolated rat heart) | 1/1 within ±0.07 | 0 | PASS | ![](model/gates/plots/tier2_p50_mvo2_rat_heart.png) |
<!-- SCOREBOARD:END -->

## Prediction scoreboard
| ID | What | Result |
|---|---|---|
| P1 | State-3 P/O 2.3 ± 0.2 (Hinkle 2005: ~2.5 NADH-linked) | Plausible, low end (2.25) |
| S1 | NADH rises when O2 falls | Sanity check passed (not a prediction) |
| P3 | Complex I / IV thresholds, rat heart state 3 (committed `5fdfa5e`) | **Complex IV: FAIL** (predicted 99%, measured 39–80%). **Complex I: not scored** (no heart number retrievable) |

| P0 | Phase 0 gate (prediction committed and scored) | **Met for Complex IV only**: scored FAIL; Complex I still unscored (retried 2026-10-24, no numeric rat-heart value reachable) |

| M1 | Model selection (`MODEL_SELECTION.md`): Wu 2007 vs Beard 2005; Wu's source CellML has a J_ANT exponent defect, patched | Wu patched: Complex IV T10 99.4 -> 87%, two-line still 99%; control still ANT-led (0.43). Collins/Bazil not run (sandbox) |
| F1 | Wu 2007 refit, held-out P50 (`FIT_PLAN.md`, `FIT_RESULTS.md`) | **FAIL**: fit not accepted (RMS z 5.2, 3 params at bounds); P50 1.23 vs 0.35 uM |

Model finding behind P3: C I and C IV have almost no flux control in this model (90% inhibition leaves ≥ 99% of state-3 flux). Details and hypotheses in `PREDICTIONS.md`.

## Sanity screen (formerly 'reality check'; not a gate)
Six reagent rows in state 3 (`model/gates/reality_check.py`, test `tests/test_reality_check.py`, results `predictions/reality_check.json`, regenerate with `uv run python scripts/reality_check.py`). Each of complex I, III, IV, ATP synthase and the ANT is cut to 5% and respiration must fall > 50%; proton leak x20 must raise it > 20%. **The thresholds (a 50% fall, a 20% rise, the 5% activity and x20 leak steps) are ours, chosen as plain reagent-direction checks; they are not measured data and a 6/6 here is not evidence of accuracy.** Gate 1 is the raw-curve titration test in `TITRATION_PROTOCOL.md` (respiration vs inhibitor, preps with RCR >= 10); this screen only catches models that get a reagent's direction badly wrong. The code gate that stamps outputs UNCALIBRATED now reads the Gate 1 titration verdict (`predictions/titration_scores.json`), not this screen.

| Model | Score | Complex I / III / IV / F1F0 / ANT inhibition for a 10% fall in state-3 respiration |
|---|---|---|
| Beard 2005 | **2/6** | 99.2 / 92.2 / 97.0 / never / 11.5 % |
| Wu 2007 (ANT patched) | **3/6** | 85.5 / 45.6 / 69.7 / never / 22.6 % |
| Beard-lab carboxylate/TCA/OXPHOS model (code at commit `de0d991`, Octave, zero tuning; see `predictions/beardlab/`) | **3/6** | C I, C IV, F1F0 pass; C III (-10.7%), ANT (-49.3%) and leak x20 (+4.7%) fail |
| Collins 2016 (Beard lab, MATLAB via Octave) | **3/6** | not run (about 25 min per model); see `scripts/collins/README.md` |

Measured Complex IV thresholds in rat heart are 39-80% (see `PREDICTIONS.md` P3), so both models carry too much excess capacity there; other complexes have no retrievable measured value here. Conditions: O2 26 uM, pyruvate 5 mM + malate 2 mM for Wu, no parameter tuned.

## `mito solve <disease>` (disease-to-compound path, thin)
`bin/mito solve complex_I_deficiency --research` (about 25 s; without `--research` it refuses any model whose reality gates are not all green). Engine (`model/engine/`, Wu 2007 patched by default, `--engine beard2005`) -> 1000 virtual patients and 1000 healthy (`population/`, `diseases/*.yaml`) -> search over `interventions/*.yaml` only, never the broken parameter (`solver/`) -> compounds from ChEMBL and DGIdb with evidence (`matcher/`, cached) -> one HTML report in `runs/` (`report/`). A fitted emulator (`model/engine/cache/`, rebuild with `uv run python -m model.engine.emulator wu2007`, held-out error 4-7% of the design SD, about 5-10% of the healthy spread) makes the search fast; the top profiles are re-checked on the real ODE model.

Every output is stamped **UNCALIBRATED** until the engine passes Gate 1 (titration test). Result on the current model: 77.6% of Complex I deficiency patients already sit inside the healthy range (healthy: 97.6%), no combination reaches the 95% target, the best (0.2 mM succinate + 10% more PDH) gains 1 point. The succinate / Complex II bypass is found (positive control: weak pass), but the model has too much excess capacity for the disease to show. Healthy variation (CV 15%), disease severity and every intervention bound are assumptions, not measured values.

## Disease pipeline
Plan and gates: `ROADMAP.md`. Phase 1 (disease catalog, `catalog/mito_disease_genes.csv`, rebuilt by `uv run python scripts/build_catalog.py`): of the 413 genes in the Schlieben & Prokisch 2020 lists, 107 (26%) map to a parameter the model already has, 17 (4%) need the Wu 2007 port, 250 (61%) need a new module, 39 (9%) are out of scope. Details and module ranking: `catalog/COVERAGE.md`.

## Honest caveats
- **Tier 1 data is now digitized programmatically** (`tools/digitize.py`) from the native rasters of Beard's Figs 4-5, which replot Bose et al. 2003. Bose 2003 itself is paywalled and the original MATLAB is not public (details: `model/gates/data/README.md`). Every value carries a digitization error; tolerances come from it:
  - *code-matches-paper*: |model - digitized paper curve| <= 3 sigma_curve.
  - *vs-data*: |model - data| <= |paper curve - data| + 3 sigma_data, i.e. the model must be at least as close to the data as the paper's own model, within digitization error.
  - Rules and tolerances were committed (`af34c56`) before the model was compared. No parameter was changed.
- **Coverage is partial**: 23 of 53 points were skipped (paper curve not traceable at that x, or a marker the detector could not isolate). Nothing was filled in by eye. Points at Pi ~ 0 are mostly skipped, so the documented misfit there (paper: model cannot match dPsi as Pi -> 0 at 1.3 mM ADP) is no longer tested at all; the old xfail is gone.
- **First-run result on the new data**: 1 failing series, `t1_fig5_dpsi_adp0` (Pi 0.215 mM: model 177.2 mV vs paper curve 178.0, tol 0.62; vs data 180.6, tol 3.13). Steep region (~30 mV/mM): 0.8 mV is ~1.5 px horizontally, so likely digitization/rounding, but it is recorded as a finding (strict xfail), not tuned away.
- **Two apparent 4B failures were my scaling error**: I normalized the paper's MVO2 curve by the data anchor instead of the curve's own value there. Fixed in `d049e4b` after seeing the failure; tolerance rule unchanged.
- **Retracted earlier claim**: the first Tier 1 set had an `fig4b_mvo2_adp0` "data" series (flat 0.125). The source has no resting-state MVO2 data (Fig 4 caption); I had read those values off the model curve. That series is now a curve-only check.
- MVO2 is compared **normalized** to the ADP 1.3 mM marker at the largest detected Pi (anchor, excluded from pass/fail), since the paper's units need a conversion we lack.
- Tier 2 Pi was not stated in the paper text; 10 mM assumed. Tier 2 cyt c passes largely because the model reproduces the paper's own 14% (band 0.14-0.19 has it at the edge); weak evidence against data.
- P3 comparison: the measured thresholds come from a 2023 conference abstract (numbers only, no methods) and a secondary quote of Rossignol 1999 (80%, unverified); the full papers were not accessible. Predictions: see `PREDICTIONS.md`. P1 (P/O 2.25) is rated "plausible, low end"; the NADH-vs-O2 check (S1) is a sanity check, not a prediction.
