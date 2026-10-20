# Predictions

Rule: each prediction is committed here **before** the model is compared to data. Outcome is appended afterwards.
Tier-1 tolerances in `validation/experiments/*.yaml` were committed under the same rule.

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

Committed: pending (hash recorded in the next commit).
