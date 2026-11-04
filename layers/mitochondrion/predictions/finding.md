# Finding (provisional, literature check 2026-10-31; see LITERATURE.md)

In the Beard 2005 and Wu 2007 (ANT-patched) cardiac mitochondria models, the flux control coefficient of the adenine nucleotide translocase on state-3 O2 consumption is 0.86 (Beard) and 0.43 (Wu; 0.37 after our refit) at ADP 1.3 mM, ATP 0, O2 26 uM, while isolated rat-heart mitochondria measured under inhibitor titration give 0.04 +/- 0.02 for the ANT (Rossignol 2000 Table 1) and 0.26, 0.19, 0.13, 0.12 for complex I, III, IV and ATP synthase, against model values of 0.006-0.04 for complex I and about 0 for ATP synthase. The same models place the threshold of respiratory inhibition at 90-99% for complexes I, III, IV and ATP synthase where Rossignol 1999 measured 64-86% in heart. In the papers I could read, this clamped-ADP control distribution is not reported or corrected for these models; Bazil, Beard and Vinnakota 2016 report control profiles for an ATPase-driven cardiac model without stating an ANT value in the text I extracted. This is a provisional claim limited by the search in LITERATURE.md (Wu 2007 full text and Bazil 2016 Figure 4 not read), and it was found with exploratory scoring, not a pre-registered test.

# Newton restore run (2026-11-02), UNCALIBRATED

Wu 2007 scores 3/6 on the reality check, so everything here describes the model, not patients. Driving the Complex I-deficient model toward the healthy control with the existing levers (PDH up, leak up, succinate) stalls: about 5.2 healthy SD from control at 10% residual Complex I, 1.6 at 30%, 0.6 at 50%. NADH is the binding constraint: succinate restores O2 use but pushes NADH further from control (about +8 SD at 10 mM), and no available lever lowers it. Numbers: `runs/newton-complex_I_deficiency-wu2007.json`.

# Phosphate carrier: structural gap (2026-11-04), UNCALIBRATED, reference-only

Tepp 2011 (BBA 1807:1549, abstract and a secondary summary only; species and fuel unconfirmed, so reference-only) reports in ADP-stimulated isolated heart mitochondria a Pi-carrier control of 0.20, larger than the ANT at 0.11. Control of state-3 O2 flux by the Pi carrier, same conditions as the reality check (ADP 1.3 mM, ATP 0, Pi 10 mM, O2 26 uM, +-1% step; `scripts/control_table.py`, `predictions/model_selection/control_table.json`):

| Engine | Pi carrier | ANT |
|---|---|---|
| Beard 2005 | 0.0105 (x_Pi1; x_Pi2 0.000) | 0.859 |
| Wu 2007 published | 0.0011 (X_PiHt) | 0.444 |
| Wu 2007 refit | 0.0041 (X_PiHt) | 0.372 |
| Collins 2016 | not computed (Octave engine not re-run) | |

All three computed engines give the Pi carrier about zero control, 20 to 200 times below 0.20, and rank it below the ANT, the opposite of the reference. Flagged as a structural gap; not refit to it, no parameter changed. Related: in Wu 2007 the passive adenylate permeability `p_A` carries 0.056 of the control (published) and 0.181 (refit), a flux with no activity parameter, which the Gate 1 reality check never varies. Summation over all rate parameters including `p_A`, `p_PI`, `p_TI` is 1.0000 for both Wu versions and 0.9997 for Beard; over the `X_*` parameters alone it is 0.948 (published) and 0.828 (refit), which is why the earlier `summation_ok` flag was False.
