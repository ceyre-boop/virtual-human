# Predictions

Rule: each prediction is committed here **before** the model is compared to data. Outcome is appended afterwards.
Tier-1 tolerances in `model/gates/experiments/*.yaml` were committed under the same rule.

| ID | Prediction (written before looking) | Test | Experimental reference | Committed (date, hash) | Outcome |
|----|-------------------------------------|------|------------------------|------------------------|---------|
| P1 | State-3 P/O (ATP exported per O atom, J_ANT / (2·JO2)) at ADP 1.3 mM, ATP 0, Pi 10 mM, O2 26 µM is **2.3 ± 0.2** (below the 2.5 ceiling because of proton leak). | pass if value within 2.2–2.8 (reference range) | Hinkle PC (2005) Biochim Biophys Acta 1706:1–11, PMID 15620362. Values as supplied by the project owner (not re-read from the paper): ~2.5 NADH-linked, ~1.5 succinate; 2.3 possible if H+/ATP = 10/3 | 2026-10-19, 1ff8242 | **Plausible, low end** (2.25: inside the prediction's own 2.1–2.5 band and the 2.2–2.8 test band, but below the ~2.5 reference and near the 2.3 that 10/3 H+/ATP would give; one-sided check, not a strong confirmation) |
| S1 | *(sanity check, not a prediction)* Lowering O2 from 26 µM to 0.5 µM in state 3 (ADP 1 mM) raises NADH/NADtot by **≥ 0.10**. Direction-only; the sign follows from the model's mass balance, so it checks the code behaves sanely rather than testing new biology. | pass if increase ≥ 0.10 | none (qualitative expectation) | 2026-10-19, 1ff8242 | **Sanity check passed** (+0.18: 0.354 -> 0.533) |

## P3 — Complex I / IV threshold effect, state-3 rat heart (blind; written before reading any threshold paper)

**Condition set:** state 3, ADP 1.3 mM (the fit's state 3), ATP 0, Pi 10 mM, pH 7.1, K 150 mM, Mg 5 mM, O2 200 µM (air-saturated). Sensitivity run at 26 µM O2 (the fit's matrix O2). Activity of x_C4 (or x_C1) scaled 100% → 0% in 5% steps plus a fine tail (4, 3, 2, 1, 0.5%, added after the first run showed the cliff sits above 95% inhibition; 0% is JO2 = 0 exactly). No other parameter touched. Script: `scripts/threshold_prediction.py`; curves: `predictions/threshold_*.csv`, `predictions/threshold_curves.png`.

**Predicted thresholds (inhibition of activity, %), committed before any comparison:**

| Case | T10 (JO2 ≥ 10% below control) | TBRK (two-line breakpoint) |
|------|------|------|
| Complex IV, 200 µM O2 (primary) | 99.4 | 99.1 |
| Complex I, 200 µM O2 (primary) | 99.5 | 99.1 |
| Complex IV, 26 µM O2 (sensitivity) | 97.0 | 98.0 |
| Complex I, 26 µM O2 (sensitivity) | 99.2 | 99.1 |

Control JO2 = 1.69 mmol s⁻¹ (L mito)⁻¹ (200 µM). At 90% inhibition of either complex the model keeps ≥ 99% of control flux. These thresholds are extreme, far above the ~60–80% range I would expect for muscle mitochondria from general knowledge (not yet checked against the papers).

**Pre-stated mechanism:** J_C1 and J_C4 are near-equilibrium, thermodynamically driven fluxes (flux ∝ x · force); lowering x raises the driving force, so flux control by C I and C IV is ≈ 0 and state-3 flux is held by the dehydrogenase / F1F0 / ANT side. If the measured thresholds are much lower, that is the first place to look.

**Pass criterion (fixed now):** for each of C I and C IV, the predicted threshold, computed with the *measured study's own threshold definition* applied to my committed curves, lies within 10 percentage points of the measured mean for isolated rat cardiac mitochondria. Otherwise FAIL. Condition mismatches (substrate, temperature, state, O2) are recorded as caveats, not used to change the verdict.

Committed: 2026-10-20, `5fdfa5e`.

### P3 outcome (compared 2026-10-20, no parameter changes)

**Complex IV: FAIL.** Committed prediction 99.4% (T10) / 99.1% (two-line); measured rat cardiac thresholds are far lower under any reading of the definition:

| Source | Complex IV threshold | Note |
|---|---|---|
| Spagnolo, Heyne, Doenst, Schwarzer, Clin Res Cardiol 2023 (DGK abstract, aP973), isolated interfibrillar cardiac mitochondria, HCR/LCR rats | 58 ± 7% (adult LCR), 39 ± 4% (old LCR), 65 ± 7% (old HCR); adult HCR "comparable", no number | Threshold = inhibition above which respiration drops sharply. Abstract gives no substrates, temperature, state, or computation method. |
| Rossignol et al. 1999 JBC 274:33426, rat heart | ~80% | **Secondary**: quoted via the Rossignol 2003 Biochem J review as seen in a search snippet. Full text returned 403; not verified. |

Gap to nearest measurement (80%): 19 points; criterion was ≤ 10. The result does not depend on the threshold definition (T10 and two-line agree within 0.3 points).

**Complex I: NOT SCORED.** No numeric rat-heart Complex I threshold was retrievable. The 2023 abstract says only that it was unaffected by phenotype and age; the Rossignol 1999 full text is behind a 403. I did not guess a value. Needs the 1999 paper (or its tissue table) to score.

**Retry 2026-10-24 (Phase 0 close-out): Complex I still NOT SCORED.** Rossignol 1999 (PMID 10559224) is not in PMC; its Europe PMC abstract gives no per-complex numbers, and PMC full texts of the 2003 review returned a browser check / HTTP 500. No curve or prediction was changed. P0 gate ("prediction committed and scored") is met for Complex IV (FAIL); Complex I scoring needs the 1999 paper's tissue table, which must come from the owner or a library copy.

**Which part of the model could explain the C IV failure** (hypotheses, not tested as fixes):
1. *Near-equilibrium C IV (and C I) kinetics.* J_C4 ∝ x_C4 · (cyt c red / Ctot) · (e^(−(ΔG+2ΔG_H)/2RT)·[cyt c red] − [cyt c ox]·e^(FΔΨ/RT)). Lowering x_C4 lets the force term and the reduced cyt c fraction rise, so flux is almost unchanged until the pool saturates. The model gives C IV essentially zero flux control; real tissue evidently has a larger share.
2. *Cytochrome c pool size.* Table 1 note e: cyt c_tot (2.7 mM) is ten times the cited literature value. **Post-hoc diagnostic (not a prediction, not scored; `scripts/threshold_diagnostic_ctot.py`):** with Ctot = 0.27 mM the C IV threshold moves only from 99.4% to 93.2% (T10) / 99.1% to 97.0% (two-line). So the pool size is a minor contributor; the near-equilibrium structure is the main one.
3. *Rate-limiting step elsewhere.* State-3 flux in the model is held by the dehydrogenase / F1F0 / ANT side (phenomenological dehydrogenase flux), so nothing upstream of it or at C IV controls flux; real preparations with specific substrates may be limited differently.
4. *Steady-state-only parameterization*: the 16 parameters were fit to steady-state data, none sensitive to C I / C IV flux control (Table 1 sensitivities: x_C1 0.033, x_C4 0.33). The fit did not constrain these activities, so their values (and thus the thresholds) are weakly identified.

**Condition mismatches (caveats, not used to change the verdict):** the 2023 abstract does not state substrates, temperature or respiratory state; the animals are HCR/LCR rats, with aged groups; our model is a generic NADH-linked dehydrogenase flux at 1.3 mM ADP, 10 mM Pi, 200 µM O2 and the paper's buffer ions. Measured thresholds are from inhibitor titration against enzyme activity; ours scale x_C4 directly. None of these plausibly closes a 19–60 point gap.
