# Finding (provisional, literature check 2026-10-31; see LITERATURE.md)

In the Beard 2005 and Wu 2007 (ANT-patched) cardiac mitochondria models, the flux control coefficient of the adenine nucleotide translocase on state-3 O2 consumption is 0.86 (Beard) and 0.43 (Wu; 0.37 after our refit) at ADP 1.3 mM, ATP 0, O2 26 uM, while isolated rat-heart mitochondria measured under inhibitor titration give 0.04 +/- 0.02 for the ANT (Rossignol 2000 Table 1) and 0.26, 0.19, 0.13, 0.12 for complex I, III, IV and ATP synthase, against model values of 0.006-0.04 for complex I and about 0 for ATP synthase. The same models place the threshold of respiratory inhibition at 90-99% for complexes I, III, IV and ATP synthase where Rossignol 1999 measured 64-86% in heart. In the papers I could read, this clamped-ADP control distribution is not reported or corrected for these models; Bazil, Beard and Vinnakota 2016 report control profiles for an ATPase-driven cardiac model without stating an ANT value in the text I extracted. This is a provisional claim limited by the search in LITERATURE.md (Wu 2007 full text and Bazil 2016 Figure 4 not read), and it was found with exploratory scoring, not a pre-registered test.

# Newton restore run (2026-11-02), UNCALIBRATED

Wu 2007 scores 3/6 on the reality check, so everything here describes the model, not patients. Driving the Complex I-deficient model toward the healthy control with the existing levers (PDH up, leak up, succinate) stalls: about 5.2 healthy SD from control at 10% residual Complex I, 1.6 at 30%, 0.6 at 50%. NADH is the binding constraint: succinate restores O2 use but pushes NADH further from control (about +8 SD at 10 mM), and no available lever lowers it. Numbers: `runs/newton-complex_I_deficiency-wu2007.json`.

# Phosphate carrier: structural gap (2026-11-04), UNCALIBRATED, reference-only [WITHDRAWN]

**WITHDRAWN 2026-11-11 pending re-verification.** The claim below rested on the Tepp 2011 Pi-carrier value (0.20) as a clean comparison. Dr. Beard reads that value as 0.064. A re-read of the thesis scan (Table 2, column 1) still shows 0.20 +/- 0.06 (see `predictions/attempts.md`), but the disagreement is unresolved and Tepp preps (RCR >= 6) fall below the lab's RCR >= 10 admission rule, so the Tepp items are reference-only. Treat the Pi-carrier structural gap as NOT established. The computed Pi-carrier control values from `scripts/control_table.py` are model outputs and stand; only the comparison to a measured value is withdrawn. The table rows for the Pi carrier below are retained as unscored candidates, not as findings.

Tepp 2011 (BBA 1807:1549, abstract and a secondary summary only; species and fuel unconfirmed, so reference-only) reports in ADP-stimulated isolated heart mitochondria a Pi-carrier control of 0.20, larger than the ANT at 0.11. Control of state-3 O2 flux by the Pi carrier, same conditions as the reality check (ADP 1.3 mM, ATP 0, Pi 10 mM, O2 26 uM, +-1% step; `scripts/control_table.py`, `predictions/model_selection/control_table.json`):

| Engine | Pi carrier | ANT |
|---|---|---|
| Beard 2005 | 0.0105 (x_Pi1; x_Pi2 0.000) | 0.859 |
| Wu 2007 published | 0.0011 (X_PiHt) | 0.444 |
| Wu 2007 refit | 0.0041 (X_PiHt) | 0.372 |
| Collins 2016 | not computed (Octave engine not re-run) | |

All three computed engines give the Pi carrier about zero control, 20 to 200 times below 0.20, and rank it below the ANT, the opposite of the reference. Flagged as a structural gap; not refit to it, no parameter changed. Related: in Wu 2007 the passive adenylate permeability `p_A` carries 0.056 of the control (published) and 0.181 (refit), a flux with no activity parameter, which the Gate 1 reality check never varies. Summation over all rate parameters including `p_A`, `p_PI`, `p_TI` is 1.0000 for both Wu versions and 0.9997 for Beard; over the `X_*` parameters alone it is 0.948 (published) and 0.828 (refit), which is why the earlier `summation_ok` flag was False.

# Candidate structural fixes for the Pi carrier and the passive adenylate leak p_A (2026-11-06). NOT implemented, UNCALIBRATED.

**Pi-carrier rows withdrawn 2026-11-11 (see the note above); the `p_A` row does not depend on a Tepp comparison for its control numbers but its measured target does.**

Evidence this addresses: Pi-carrier control 0.001-0.011 in all engines against 0.20 measured (Tepp 2011 Table 2, male Wistar rat heart, isolated mitochondria, 2 mM ADP, 3 mM Pi, glutamate + malate, 25 C; now `clean` in `verifier/data/heldout.yaml`). The Pi condition is not the cause: re-running the Wu model at Tepp's conditions (Pi 3 mM, ADP 2 mM, 5 mM glutamate + 2 mM malate; `scripts/pi_condition_check.py`) gives 0.0007 (published) and 0.0033 (refit) for X_PiHt. And `p_A` carries 0.056 (published) and 0.181 (refit) of the control. From the state names (`_i` = intermembrane space, `_c` = cytosol) `p_A` is the passive adenylate exchange between intermembrane space and cytosol, i.e. the outer membrane; that reading is inferred, not checked in the CellML text.

| Target | Candidate mechanism | Literature basis | What it would change | How to test it without fitting to it |
|---|---|---|---|---|
| Pi carrier | Replace the Pi/H+ rate law by saturable electroneutral Pi/H+ symport (equivalently Pi/OH- exchange) with Km and Vmax set from isolated-mitochondria or reconstituted data, so the carrier is not far above the ATP synthase flux | Palmieri F (2013) Mol Aspects Med 34:465 (SLC25 family; Pi carrier SLC25A3) | Moves control onto the carrier by lowering its capacity relative to ATP synthase | Control of Pi carrier on state-3 O2 flux must land near 0.20 (Tepp 2011) without changing the held-out Rossignol items |
| Pi carrier, ATP synthase, ANT | Treat ATP synthase, Pi carrier and ANT as one coupled unit (the ATP synthasome) so control is shared, not assigned to separate steps | Chen C, Ko Y, Delannoy M, Ludtke SJ, Chiu W, Pedersen PL (2004) J Biol Chem 279:31761 | Explains small control on each of the three separately with the sum carried by the unit | Sum of the three coefficients against Tepp's 0.01 + 0.11 + 0.20 = 0.32 |
| p_A | For isolated-mitochondria comparisons set outer-membrane adenylate permeability to a non-limiting value; model restricted VDAC only for in-cell runs | Tepp 2011 (isolated mitochondria lose the outer-membrane diffusion restriction seen in permeabilized cardiomyocytes); Rostovtseva TK et al. (2008) PNAS 105:18746 (tubulin blocks VDAC and regulates respiration) | Removes the 0.06-0.18 control that `p_A` holds in an isolated-mitochondria model | `p_A` control goes to about 0; check that the freed control does not appear as a large ANT coefficient (measured ANT 0.04 Rossignol, 0.11 Tepp) |

All three need a pre-registered split and an `attempts.md` entry before any is built, and none may be fit to the Tepp or Rossignol items.


# Scope note (2026-11-10)

The finding above is specific to the Beard-family models (Beard 2005, Wu 2007 ANT-patched). Korzeniewski & Mazat 1996 and Heiske et al. 2017 report that their models reproduce experimental threshold curves (abstracts read, `LITERATURE.md`), so a missing threshold effect is not a general feature of OXPHOS models. Both were tuned to control or threshold data, and neither has been run here (`MODELS.md`), so this narrows the claim without saying anything yet about how they would score on our held-out items.
