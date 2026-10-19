# Predictions

Rule: each prediction is committed here **before** the model is compared to data. Outcome is appended afterwards.
Tier-1 tolerances in `validation/experiments/*.yaml` were committed under the same rule.

| ID | Prediction (written before looking) | Test | Experimental reference | Committed (date, hash) | Outcome |
|----|-------------------------------------|------|------------------------|------------------------|---------|
| P1 | State-3 P/O (ATP exported per O atom, J_ANT / (2·JO2)) at ADP 1.3 mM, ATP 0, Pi 10 mM, O2 26 µM is **2.3 ± 0.2** (below the 2.5 ceiling because of proton leak). | pass if value within 2.2–2.8 (reference range) | ~2.5 for NADH-linked substrates: Hinkle (2005) BBA 1706:1–11 *(citation from memory; verify before relying on it)* | 2026-10-19, 1ff8242 | **Confirmed** (2.25, in range but at its low edge) |
| P2 | Lowering O2 from 26 µM to 0.5 µM in state 3 (ADP 1 mM) raises NADH/NADtot by **≥ 0.10**. Direction-only, qualitative. | pass if increase ≥ 0.10 | Hypoxia raises NAD(P)H signal in isolated mitochondria (qualitative; no specific citation yet) | 2026-10-19, 1ff8242 | **Confirmed** (+0.18: 0.354 -> 0.533) |
