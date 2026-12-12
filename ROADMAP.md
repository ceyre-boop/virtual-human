# Roadmap — layers and gates

One layer at a time. Each gate says what is tested, against which data, and the pass rule, and
all three are written before the layer is built. A gate that fails stays failed on the scoreboard
until it is passed; nothing is tuned to clear it.

## The ladder

| Gate | Layer | What is tested | Against which data | Pass rule | Status |
|---|---|---|---|---|---|
| **M0** | mitochondrion, ported | Moving the code into this repo and behind the core contract changed no number | The engine outputs the old `Mitochondria-` harness produced, captured before any wrapper existed | Every wrapped engine reproduces its recorded phenotype exactly, under the engine's own protocol | **PASS** 2026-12-10 |
| **C1** | cardiomyocyte (O'Hara-Rudy 2011) | Reproduces its own published action potentials, then re-derives known drug effects | ORd 2011's own reported values; human AP biomarker ranges from Britton 2017 (Front Physiol 8:278) and Passini 2017 (8:668, whose ranges come from the same Britton data) **recorded in tissue preparations, not isolated cells**; the CiPA 12-drug IC50 table | The 16 locked gates in `modules/cardiomyocyte/gates/gates.yaml` | **11 PASS, 5 FAIL** 2026-12-10 |
| **C1d** | cardiomyocyte, dynamic hERG binding | Whether state-dependent IKr binding fixes what pore block cannot: ranking the CiPA drugs by torsade risk | The CiPA 12 training drugs again, plus the dynamic hERG rate constants published in Li Z et al., Circ Arrhythm Electrophysiol 2017;10:e004628 | **Locked 2026-12-12 in [`validation/cases/C1d_LOCKED.md`](validation/cases/C1d_LOCKED.md)** (`5081e61`), before anything is built. Five criteria: conversion fidelity against FDA's own state file; the 4 high-risk vs 4 low-risk qNet separation; verapamil out of the four lowest; **a negative control in which the same model with pore block substituted must FAIL**, or the result belongs to Dutta's rescaling rather than to binding kinetics; and no silent retraction of C1's 11/5 | not started; spec locked. Decided there: CiPA's is a **different model** (FDA's README: "the optimized IKr-dynamic ORd model (Dutta et al. 2017)"), so it gets ported as one, not grafted into our ORd 2011 |
| **C2** | mitochondrion inside the heart cell | The coupling is real, and the null case is exact | The cell's own outputs, with and without the mitochondrion attached | A coupling that should change nothing changes nothing, bit for bit; then ATP supply actually constrains the cell | coupling built and null-tested; **not yet load-bearing** |
| **C3** | environment: oxygen, fuel, calcium | Ischemia, measured | Human or human-tissue ischemia data, admitted under `data/README.md` | Written when C2 is green | not started |
| **T1** | tissue | Conduction and re-entry in a sheet of these cells — **and the honest version of three C1 gates** | Published human conduction velocities and re-entry thresholds; the Britton/ORd tissue-preparation AP data that three C1 gates currently score a single cell against | Written when C3 is green | not started. **Priority raised 2026-12-12:** `t1_biomarkers_passini668` (PASS), `t1_biomarkers_passini278` (FAIL) and `t2_iks_block` (FAIL) all compare one isolated myocyte with multicellular tissue measurements, so none of the three means what it claims until this layer exists |
| **O1** | whole heart | Chamber mechanics and the ECG | Published human ECG and pressure-volume data | Written when T1 is green | not started |
| **B1** | whole body, via HumMod | Circulation, kidney and endocrine coupling | HumMod's own published validation set (~5,000 variables) | Written when O1 is green | not started |
| later | other cell types, then pathogens, then DNA variants as parameter changes | — | — | — | not started |

Rough calendar, unchanged from the plan: M0 months 0-1, C1 months 1-3, C2-C3 months 3-6, T1
through B1 months 6-12, the last row year 2 and beyond.

**DNA comes after the normal cell, not before.** A variant matters only through what it changes
in a working cell: an enzyme that runs slower, or less of it. That is already the shape of the
Complex I deficiency work — a scale factor on a published activity, applied through
`set_activity`, never an edit to a published value. A variant layer built before the cell works
would have nothing to act on.

## Where things actually stand

**M0 passed.** Both Python engines reproduce their recorded numbers (`tests/
test_engine_reproduction.py`), the mitochondrion layer's own suite is 82 passed / 2 skipped /
4 xfailed, and the scoreboard it produces is identical to the one the standalone repo produced.
Two things did not port, both now recorded as tests rather than prose:

* **`collins2016` is Octave-only** and refuses to produce a phenotype, so it was never wrapped.
  Its reality-check results stay where they were, in the layer's notes.
* **The new Beard-lab model** is Octave too, and its Complex III is bistable near 1.3% activity,
  so it is not scoreable on all five steps. Unchanged by the port.

**C1 is a mixed result, and the mix is the interesting part.** 11 of 16 gates pass, including
every Tier 0 gate and 7 of 8 Tier 1 gates: the model reproduces its own published APD90 to 1.8%
(268.0 ms against 273), its dV/dt max, the right rate dependence over five cycle lengths, the
right ordering of the three cell types, and it produces an early afterdepolarization under 85%
IKr block at slow pacing and not without it. The five failures, summarised here and written up in
full in [`validation/C1_RESULTS.md`](validation/C1_RESULTS.md):

| Gate | Why it failed | What it means |
|---|---|---|
| `t1_biomarkers_passini278` | Peak voltage 40.015 mV against that table's upper bound of 39.6 mV | **Diagnosed 2026-12-12: not decidable at this layer** (`modules/cardiomyocyte/DIAGNOSIS_near_misses.md`). The table is Britton's, not Passini's (citation fixed in `830382e`, criteria untouched), and its 62 recordings are *tissue preparations*, not isolated cells — so a single cell, unloaded by neighbours, is expected to overshoot. Britton themselves report baseline ORd at 45.6 mV against their own 39.6 ceiling. Peak voltage also spans 36.7–46.5 mV across stimuli that all fire normally, and Britton's stimulus is unpublished, so the 0.415 mV miss is 4% of the spread from an unreported parameter. Needs **T1**. Reported, not tuned. |
| `t2_iks_block` | 90% IKs block prolonged APD90 by 15.302 ms against a `< 15 ms` rule | **Diagnosed 2026-12-12: not decidable as written** (same document). ORd's bound is prose about its Figure 8 — the simulated value is printed nowhere, so there is no number to compare against, only an inequality to one significant figure. ORd's sentence is about *tissue* preparations, but it also says "and simulations", which weakens that excuse; and the 90% block fraction was ours, not ORd's. Reading the figure by eye is forbidden, so it stays unresolved. epi +11.003, M +25.473; the gate scores endo and stays endo. |
| `t2_ik1_block` | The AP prolonged as expected, but the resting potential went to **-89.1 mV, more negative** than the control's -88.0 | **Diagnosed 2026-12-11: model property, not a protocol bug** (`modules/cardiomyocyte/DIAGNOSIS_ik1.md`). ORd rests ~0.17 mV negative of E_K, pumped there by the electrogenic Na/K pump, so IK1 is an *inward* current at rest and removing it hyperpolarizes. Same sign in a quiescent unpaced cell; E_K moves 0.002 mV. Matters for C3, which adds IKATP and lives or dies on resting potential. |
| `t2_cipa_separation` | Sotalol (high risk) ranks below ranolazine (low risk) | **The expected failure.** Hill pore block cannot rank torsade risk. This is the finding that made CiPA adopt a state-dependent IKr binding model and qNet instead. Locked with that note in the gate file, before scoring. The fix is gate **C1d** above. |
| `t2_verapamil_paradox` | Verapamil prolonged APD90 by 32.8 ms where the rule allowed 10 | Same cause: pore block gets verapamil's hERG block right (23%) and its clinical safety wrong. |

All five are now diagnosed. Two are the same known limitation of the drug model, specified and
locked as gate **C1d**; one is a property of the published model (`t2_ik1_block`); and two are
**gates that cannot be decided at the single-cell layer at all**, because they score one isolated
myocyte against measurements made in multicellular tissue. None of them is a reason to change a
published parameter.

That last point is the one worth carrying forward, and it cuts against the 11/16 above. **Three**
gates rest on tissue data, and the third is a PASS: `t1_biomarkers_passini668`. Passini 8:668's own
Methods say its ranges come from the same Britton recordings, so the two biomarker gates are a wide
and a narrow reading of one data set rather than two independent checks, and the PASS is weakened by
exactly the fact that makes the FAIL uninformative. 11 of 16 is a count of gates, not a measure of
agreement. Raising **T1** from "later" to the thing that makes these three gates mean anything is
the real consequence.

## What C2 and C3 need, concretely

The coupling exists and passes its null test: attach the mitochondrion, change nothing, and every
one of the heart cell's outputs comes back bit-identical, under control conditions and under 70%
IKr block. The membrane potential it reports, 176 mV, matches Beard's published value, and its
ATP export works out to 2.56 mM/s of cytosol, a heart-like turnover.

It is **not load-bearing**: nothing in the heart cell yet depends on the ATP arriving, because the
published ORd equations have no ATP dependence. The honest version is that C2 is half built.
Making it load-bearing means three specific things, each a published mechanism with a citation,
none of them a free parameter:

1. **IKATP** — the ATP-sensitive potassium current, absent from ORd 2011. This is what opens when
   ATP falls and shortens the action potential in ischemia.
2. **ATP and ADP dependence of the two pumps**, the Na/K pump and SERCA. ORd runs them at a fixed
   rate; in a cell that can run out of fuel they cannot be fixed.
3. **Cytosolic pH.** The mitochondrion already produces and consumes protons; the heart cell has
   no pH at all.

Each is a separate commit, and each must leave every Tier 0 and Tier 1 gate passing under normal
conditions before any ischemia result is scored.

Also open before C3: Beard's cytosolic ATP boundary condition is 0.0 molar, which is his state-3
experimental condition and not a cytosolic ATP concentration (human ventricle is roughly 6-8 mM).
It is deliberately left at the published value, flagged in `coupling.py`, because nothing depends
on it yet and an uncited number must not quietly enter the model. It has to be settled when
item 2 is built.

## The caveat that matters most

The mitochondrion layer **has never been tested against raw inhibitor-titration data**, because
no dataset meeting its admission rule (isolated mitochondria, RCR >= 10) has been obtained. Its
Gate 1 is blocked, not passed, and every mitochondrial result is stamped `UNCALIBRATED`. Worse,
its own test scrutiny found that with the binding constant left free, that test separates only
2 of 44 model pairs, so even with data in hand it would discriminate weakly. See
`modules/mitochondria/TEST_SCRUTINY.md` and `NEXT.md`.

M0 proves the port was clean. It does not move the mitochondrion model one step closer to being
right about a mitochondrion.
