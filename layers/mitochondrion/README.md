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
- O2 is a clamped input (the CellML sets dO2/dt = 0). Mg2+ is fixed at 5 mM and AMP at 0, as in the paper's buffer.

## What is NOT modeled yet
TCA cycle (substrate supply is a phenomenological dehydrogenase flux; next layer is the 2007 Wu/Beard model), Ca2+, ROS, mtDNA, mitochondrial dynamics, kinetics (the model is parameterized on steady state only). Nothing here says anything about endosymbiosis.

## Scoreboard
Regenerate with `uv run python scripts/scoreboard.py`; tests with `uv run pytest`.

- **Tier 1** = the Bose et al. (2003) rat cardiac mitochondria data the parameters were fit to (paper Figs 4-5; the paper counts nine curves, we test ten panel series).
- **Tier 2** = held-out low-O2 data (paper Fig 6). The paper plots only model curves there, so Tier 2 tests the numbers the paper quotes for the experiments.

<!-- SCOREBOARD:START -->
| Tier | Experiment | Source | Tol | Worst err | Result | Plot |
|---|---|---|---|---|---|---|
| 1 | `fig4a_nadh_adp0` | Fig 4A (dashed/circles) | ±0.08 | 0.0243 | **PASS** | ![](validation/plots/fig4a_nadh_adp0.png) |
| 1 | `fig4a_nadh_adp1.3` | Fig 4A (solid/triangles) | ±0.08 | 0.0267 | **PASS** | ![](validation/plots/fig4a_nadh_adp1.3.png) |
| 1 | `fig4b_mvo2_adp0` | Fig 4B (dashed) | ±0.1 | 0.0249 | **PASS** | ![](validation/plots/fig4b_mvo2_adp0.png) |
| 1 | `fig4b_mvo2_adp1.3` | Fig 4B (solid/triangles) | ±0.1 | 0.0455 | **PASS** | ![](validation/plots/fig4b_mvo2_adp1.3.png) |
| 1 | `fig4c_cytc_adp0` | Fig 4C (dashed/circles) | ±0.03 | 0.0156 | **PASS** | ![](validation/plots/fig4c_cytc_adp0.png) |
| 1 | `fig4c_cytc_adp1.3` | Fig 4C (solid/triangles) | ±0.03 | 0.0106 | **PASS** | ![](validation/plots/fig4c_cytc_adp1.3.png) |
| 1 | `fig4d_ph_adp0` | Fig 4D (dashed/circles) | ±0.06 | 0.034 | **PASS** | ![](validation/plots/fig4d_ph_adp0.png) |
| 1 | `fig4d_ph_adp1.3` | Fig 4D (solid/triangles) | ±0.06 | 0.0107 | **PASS** | ![](validation/plots/fig4d_ph_adp1.3.png) |
| 1 | `fig5_dpsi_adp0` | Fig 5 (dashed/circles) | ±10 | 7.64 | **PASS** | ![](validation/plots/fig5_dpsi_adp0.png) |
| 1 | `fig5_dpsi_adp1.3` | Fig 5 (solid/triangles) | ±10 | 24.8 | **XFAIL (documented in paper)** | ![](validation/plots/fig5_dpsi_adp1.3.png) |
| 2 | `tier2_cytc_reduced_rat_liver` | Fig 6 right; data Wilson et al. 1988 Figs 4B/5A (isolated rat liver) | ±0.025 | 0.0158 | **PASS** | ![](validation/plots/tier2_cytc_reduced_rat_liver.png) |
| 2 | `tier2_p50_mvo2_rat_heart` | Fig 6 left; data Gnaiger 2001 Fig 7A, Gnaiger & Kuznetsov 2002 Fig 2A (isolated rat heart) | ±0.07 | 0.00941 | **PASS** | ![](validation/plots/tier2_p50_mvo2_rat_heart.png) |
<!-- SCOREBOARD:END -->

## Honest caveats
- Tier 1 "data" points were **digitized by eye** from the paper's raster figures (about ±1 gridline). Tolerances were committed before the first comparison (commit `1ff8242`) and cover that plus the paper's stated misfit. They are not tight. A tighter test needs the original Bose data.
- MVO2 is compared **normalized** to the model/data value at ADP 1.3 mM, Pi 10 mM, since the paper's units (per mol cyt a) need a conversion we do not have.
- Tier 2 Pi was not stated in the paper text; 10 mM assumed. Tier 2 cyt c at 50 uM O2: the paper quotes 14% for its model, we get 14.9%; P50 is 0.36 uM here vs 0.373 quoted. Small differences, source unknown (assumed Pi, our P50 reference level of 26 uM).
- `fig5_dpsi_adp1.3` is a strict xfail: the paper itself says the model fails as Pi -> 0 at 1.3 mM ADP. Only the Pi = 0 point misses (24.8 mV). That note was refined after the first run; the tolerance was not.
- Tier 2 cyt c passes largely because the model reproduces the paper's own 14% (pass band 0.14-0.19 has the paper's value at its edge); it is weak evidence against data.
- P1's executable check (band 2.2-2.8, the reference range) differs from the prediction's own band (2.1-2.5) and `tests/test_predictions.py` was written after the comparison. The result (2.25) is inside both bands.
- Predictions: see `PREDICTIONS.md`. P1 (P/O 2.25) is rated "plausible, low end"; the NADH-vs-O2 check (S1) is a sanity check, not a prediction.
