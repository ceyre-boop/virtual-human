# Predictions

Rule: each prediction is committed here **before** the model is compared to data. Outcome is appended afterwards.
Tier-1 tolerances in `validation/experiments/*.yaml` were committed under the same rule.

| ID | Prediction (written before looking) | Test | Experimental reference | Committed (date, hash) | Outcome |
|----|-------------------------------------|------|------------------------|------------------------|---------|
| P1 | State-3 P/O (ATP exported per O atom, J_ANT / (2·JO2)) at ADP 1.3 mM, ATP 0, Pi 10 mM, O2 26 µM is **2.3 ± 0.2** (below the 2.5 ceiling because of proton leak). | pass if value within 2.2–2.8 (reference range) | Hinkle PC (2005) Biochim Biophys Acta 1706:1–11, PMID 15620362. Values as supplied by the project owner (not re-read from the paper): ~2.5 NADH-linked, ~1.5 succinate; 2.3 possible if H+/ATP = 10/3 | 2026-10-19, 1ff8242 | **Plausible, low end** (2.25: inside the prediction's own 2.1–2.5 band and the 2.2–2.8 test band, but below the ~2.5 reference and near the 2.3 that 10/3 H+/ATP would give; one-sided check, not a strong confirmation) |
| S1 | *(sanity check, not a prediction)* Lowering O2 from 26 µM to 0.5 µM in state 3 (ADP 1 mM) raises NADH/NADtot by **≥ 0.10**. Direction-only; the sign follows from the model's mass balance, so it checks the code behaves sanely rather than testing new biology. | pass if increase ≥ 0.10 | none (qualitative expectation) | 2026-10-19, 1ff8242 | **Sanity check passed** (+0.18: 0.354 -> 0.533) |
