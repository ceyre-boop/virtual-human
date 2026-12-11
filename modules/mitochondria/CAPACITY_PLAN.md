# Capacity plan (from `CAPACITY_FACTS.md` only; no fit run, nothing here is a result)

Written 2026-11-10. It lists what the facts establish, what they leave open, and the options for a pre-registered capacity constraint. It chooses none of them. `ENZYME_ACTIVITY_PLAN.md` (committed 2026-11-06) still stands for what it covers.

## What the facts establish
1. X_C1, X_C3, X_C4, X_F1 are fitted apparent rate constants in near-equilibrium flux laws, not measured maximal activities (Wu 2007: "All enzyme and transporter activities are treated as adjustable parameters"). Maximal flux of a step has to be computed from the rate law at stated concentrations and driving force.
2. The spare capacity of ATP synthase was not measured. The data bound X_F1 only from below ("high enough to maintain the reactions near equilibrium"; sensitivity 0.0018). Vinnakota and Bazil 2016 treat ATP synthase and the Pi carrier as near-equilibrium fluxes whose control is "close to zero" by construction. A near-zero control coefficient there is a designed property of the Beard-family models.
3. The fit mixed rat heart at 28 C (LaNoue) with pig heart at 37 C (Bose) using one set of activities for both, and the authors say this "may account for the systematic underprediction" at 37 C. Nothing in the fit data carries inhibitor-titration or capacity information.
4. The repo CellML values differ from the 2007 Table 3 values (X_C1 3.24e4 vs 2.47e4, X_F1 8.12e3 vs 5.95e3, and so on). The reason is not documented in anything read.
5. Vinnakota 2016 disproves the direct Pi activation of Complex III that the Wu/Beard J_C3 rate law contains (k_PI_1, k_PI_2).
6. A measured rat-heart preparation (PMC8583836) gives complex activities and state-3 respiration together, and per-CS units link to matrix volume through Vinnakota's "1 uL / 0.674 U CS". The arithmetic chain lands the measured state-3 O2 flux (about 0.4-1.3 mmol s-1 L-1) in the same range as the models' J0 (0.8-1.7), and puts assay activities at about 2-7 times state-3 flux, the same 2-7x that Rossignol's thresholds imply and 10-40x below what the models' thresholds imply. That agreement is supportive but rests on unverified assumptions listed in section 4 of the facts file.
7. No per-complex Q10 or Arrhenius energy for mammalian heart was found in open access. Mouse pathway-level Q10s over 25-37 C run 1.4-2.4 (Complex IV capacity 1.77).

## What the facts do not establish
- Whether lowering the capacities of Complexes I, III, IV and ATP synthase by 10-40x is consistent with the Bose steady-state data, because that has not been tested.
- Whether any capacity change can create control on ATP synthase when the model's rate law is near-equilibrium by design.
- The temperature correction for any individual complex.
- The model's own "capacity" at assay conditions (not yet defined).

## Options (not decisions)

**Option A, absolute capacity-to-flux constraints through citrate synthase.** Express each measured activity per U CS, convert to mol s-1 per L matrix water with Vinnakota's factor, and require the model's step capacity (computed from its own equation, section "Required definitions") to match within an error band. This pins the common level that ratios alone could not (`IDENTIFIABILITY.md`).
- Required before use: a written definition of model capacity per step; the matrix-water to mitochondrial-volume factor in the Wu model; CS assay temperature and method in both papers; stoichiometry of each assay; a second independent rat-heart activity set.
- Error model must include (not hide) the 25-37 C gap as an uncertainty range from the mouse pathway Q10s (about 1.5- to 3-fold over 12 C), not as a correction applied equally to all complexes.

**Option B, ratio-only constraints** (what `ENZYME_ACTIVITY_PLAN.md` tested). Pins relative levels at a profile SD of 0.58 and leaves the common level free. Already run; the pre-registered rule was not met. Listed only for completeness.

**Option C, structural first.** Because the ATP synthase and Pi-carrier control is near zero by design, test whether the rate law (not the activity) must change, using the candidate mechanisms already listed in `predictions/finding.md`, before spending effort on activity constraints for those two steps. Facts 2 and 5 are the reasons this option exists.

## Required definitions and checks before any fit (all fact-gathering or code-reading, none a fit)
1. Define "model capacity" per step: the step's flux from its own rate law at assay-like conditions (substrates saturating, no membrane potential, matrix pH fixed), computed from `generated.py`. Write the definition down before computing any number.
2. Reconcile the repo CellML parameters with Table 3 (or document which set the repo uses and why).
3. Read the Wu 2007 and Vinnakota/Bazil supplements (parameter provenance, temperature handling, matrix volume definitions). Needs either a browser download you approve or a copy from you.
4. Obtain the CS assay temperature and method in PMC8583836 and confirm in Vinnakota.
5. Find a second open rat-heart set of complex activities with CS; Moreno-Sanchez 1991 and Doussiere 1984 may be in the same paywalled group already requested.
6. Keep Rossignol 1999/2000 and Tepp 2011 items held-out; activities from PMC8583836 and any second set go in the fit side only.

## Not done
No capacity was computed, no parameter changed, no engine run, no score produced. `FIT_PLAN.md` is untouched. Attempt count in `predictions/attempts.md` is unchanged (5).
