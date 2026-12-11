# Gate C2 — locked specification

**Status: specification only. No coupling code written against it, and nothing scored.** This file
is committed before the load-bearing coupling exists, which is the whole point of it. It carries no
`result` and no `measured` field, per the rule at the bottom of
[`LOCKED.md`](LOCKED.md); a second commit fills those in after scoring, in a later session.

Locked 2026-12-11. Layer: `cardiomyocyte` + `mitochondria`. Tier: mixed — criteria 1 and 2 are
Tier 0 (nothing changed that should not change), criteria 3 to 5 are Tier 2 (data neither model was
fitted to).

## What C2 is

The mitochondrion layer inside the heart cell, such that **ATP supply actually constrains the
cell**. What exists today is the wiring without the constraint: `CoupledMyocyte` in
`modules/cardiomyocyte/src/human/cardiomyocyte/coupling.py` attaches the mitochondrion, solves it
at the cytosolic conditions, converts its fluxes into the cell's units and hands them to the cell's
ports — and the cell ignores them, because **the published O'Hara-Rudy 2011 equations contain no
ATP, ADP or Pi dependence**. The coupling is inert by construction and `tests/test_coupling.py`
asserts that it is. C2 is passed when the coupling is no longer inert and every one of the criteria
below holds.

## The boundary: exactly what crosses, in which direction, in which units

Nothing else crosses. The cell does not reach into the mitochondrion and the mitochondrion does not
reach into the cell; they meet only at their `Ports`.

### Upward — mitochondrion to cell (`Energetics`, in the cell's units)

| Variable | Field | Unit | Per | Notes |
|---|---|---|---|---|
| cytosolic ATP | `atp_mM` | mM | litre cytosol | today a passthrough of the mitochondrion's boundary condition; see the open problem below |
| cytosolic ADP | `adp_mM` | mM | litre cytosol | |
| cytosolic Pi | `pi_mM` | mM | litre cytosol | |
| ATP export (ANT flux) | `atp_export_mM_per_ms` | mM·ms⁻¹ | litre cytosol | converted from the mitochondrion's mol·s⁻¹·(L mito)⁻¹ |
| O₂ consumption | `o2_consumption_mM_per_ms` | mM·ms⁻¹ | litre cytosol | the respiration rate criterion 5 is scored on |
| mitochondrial membrane potential | `membrane_potential_mV` | mV | — | reported, not consumed by the cell; it is the mitochondrion's own state, included because it is the single best indicator that the mitochondrion is solving sanely (Beard's published value is 176 mV) |

### Downward — cell to mitochondrion (`NORMOXIC_CYTOSOL`, in the mitochondrion's units)

| Variable | Key | Unit | Per | Notes |
|---|---|---|---|---|
| cytosolic ATP | `ATP` | M | litre cytosol | published value 0.0 — see the open problem |
| cytosolic ADP | `ADP` | M | litre cytosol | 1e-4 |
| cytosolic Pi | `Pi` | M | litre cytosol | 1e-2 |
| cytosolic pH | `pH` | pH units | — | 7.1, fixed; the cell has no pH of its own yet (precondition 3) |
| cytosolic K⁺ | `K` | M | litre cytosol | 0.15, fixed; **note the cell's own `ki` is a state variable near 144.7 mM and is not yet the thing handed down. Reconciling the two is part of building C2** |
| O₂ | `O2` | M | litre cytosol | 2.6e-5 normoxic (Beard 2005); this is the handle C3 (ischemia) will turn |

### Not crossing, and deliberately so

**Ca²⁺ does not cross the boundary in C2.** The cell has a full Ca²⁺ system (`cai`, `cass`, `cajsr`,
`cansr`) and mitochondrial Ca²⁺ uptake through the uniporter is real physiology, but the
mitochondrion layer's published model has no Ca²⁺-sensitive dehydrogenase activation and no
uniporter, so there is nothing to connect it to. Adding one would mean adding equations that are
not in the published model, which this repo does not do. **NADH does not cross either**: it is
internal to the mitochondrion in Beard 2005 and the cell has no NADH. Both are named here so that a
later session cannot quietly add them and call it C2; adding either is a new gate with its own
locked spec and its own citation.

### Unit conversion, written out

mol·s⁻¹·(L mito)⁻¹ → mM·ms⁻¹·(L cytosol)⁻¹ is

    flux x 1e3 mM/M x 1e-3 s/ms x (V_mito / V_cytosol)

and the two powers of ten cancel, so the conversion is a bare multiplication by the volume ratio.
`MITO_VOLUME_FRACTION = 0.34` of cell volume (Barth AS et al., J Mol Cell Cardiol 2009; Vendelin M
et al., Am J Physiol Cell Physiol 2005: both ~0.3-0.36 for human/mammalian ventricle), and ORd
takes the cytosol as 0.68 of cell volume, so the ratio used is 0.34/(1 − 0.34). **Any change to
that ratio, or to its source, invalidates a C2 score and requires a rescore.** Time base:
mitochondrion seconds, cell milliseconds. Concentration base: mitochondrion molar, cell millimolar.

## Pass criteria

All five must hold. C2 is PASS only if all five pass; any one failing makes C2 FAIL, and the
failure stays on the scoreboard with its numbers.

**C2.1 — the null case stays exact.** With the coupling in its inert configuration (no
ATP-dependent term active), attaching the mitochondrion changes every cardiomyocyte output
bit-for-bit, under control conditions and under 70% IKr block. This is the test that exists today
(`test_attaching_a_mitochondrion_changes_nothing`, `test_the_null_test_also_holds_under_a_drug`) and it must
keep passing after the ATP dependence is added, with the dependence switched off. It is the only
thing that distinguishes "the coupling is doing work" from "the coupling broke something".

**C2.2 — no regression in C1.** Every C1 Tier 0 and Tier 1 gate that passes uncoupled
(`t0_exposure_agreement`, `t0_state_count`, `t1_biomarkers_passini668`, `t1_apd90_paper_value`,
`t1_dvdt_max`, `t1_rate_dependence`, `t1_celltype_order` — 7 of the 8 that pass; see
[`../C1_RESULTS.md`](../C1_RESULTS.md)) still passes with the mitochondrion attached and the ATP
dependence **active**, at normoxia, CL = 1000 ms, endo. Tolerance: each gate's own locked criterion,
unchanged — not a new, looser one. In addition, APD90 at CL = 1000 ms endo must stay within **2%**
of the uncoupled 268.0 ms, because a coupling that moves the normoxic action potential has broken
the model rather than extended it. The five C1 gates that currently fail are **not** part of this
criterion and C2 does not get credit for changing them; if the coupling changes any of them, the new
number is reported as a result either way.

**C2.3 — the energy state is physiological at rest.** At 1 Hz pacing, normoxia, steady state, the
coupled cell's cytosolic ATP, ADP and Pi, and the ATP/ADP ratio, all sit inside a **cited** human or
mammalian ventricular range. *The number is not written here, and that is deliberate*: no dataset
giving it has yet been admitted under [`../../data/README.md`](../../data/README.md). The criterion
is therefore: a source giving cytosolic ATP, ADP and Pi (or ATP/ADP and total adenine nucleotide)
for resting human or mammalian ventricular myocardium, from a table and not a figure, is **admitted
and committed to `data/PROVENANCE.md` before C2 is scored**, and the model's values fall inside the
range that source gives. Admitting a source after seeing the model's numbers voids this criterion;
if that happens, it is recorded as such and C2.3 is scored FAIL.

**C2.4 — ATP supply constrains the cell, demonstrably.** With respiration suppressed — the
mitochondrion's O₂ dropped, or a complex inhibited through `set_activity`, with the degree stated
at scoring time — the coupled cell's action potential must **shorten**, via the ATP-sensitive
potassium current (precondition 1), in the direction and over roughly the magnitude published for
metabolic inhibition in ventricular myocytes, against a cited source admitted beforehand on the
same terms as C2.3. A coupling that cannot do this is still inert, whatever else it does. This is
the criterion that makes C2 load-bearing; C2.1, C2.2 and C2.3 can all pass on an inert coupling and
mean nothing on their own.

**C2.5 — demand raises respiration, in the right direction.** Increasing the pacing rate (compare
CL = 1000 ms with CL = 400 ms, both at steady state, both normoxic) must **increase** steady-state
O₂ consumption, because faster pacing costs more Na/K pump and SERCA ATP per second. Scored as a
direction, not a magnitude: O₂ consumption at CL 400 strictly greater than at CL 1000, and the ratio
reported. A magnitude criterion is deliberately not locked here, because the pump ATP stoichiometry
needed to predict the size of the increase arrives with precondition 2 and no admitted human dataset
for rate-dependent myocardial O₂ consumption is in hand; when one is admitted, this criterion gets a
second, tighter version in its own commit, and this one stays in the history.

## Preconditions — not criteria, but C2 cannot be scored until they exist

Each is a published mechanism with a citation, and each is its own commit. From `ROADMAP.md`:

1. **IKATP**, the ATP-sensitive potassium current, absent from ORd 2011. This is what opens when
   ATP falls and shortens the action potential. C2.4 cannot be scored without it.
2. **ATP and ADP dependence of the Na/K pump and SERCA.** ORd runs both at a fixed rate. In a cell
   that can run out of fuel they cannot be fixed, and C2.5's magnitude depends on their
   stoichiometry.
3. **Cytosolic pH.** The mitochondrion already produces and consumes protons; the heart cell has no
   pH at all, so the `pH` port handed down is a constant 7.1 rather than a cell variable.

None of the three may be introduced as a free parameter fitted to make a criterion above pass. Each
arrives as published equations with published parameter values, by the same rule as every other
equation in this repo.

## Open problem that must be settled before C2.3 is scored

**Beard's cytosolic ATP boundary condition is 0.0 M.** In Beard 2005 that is the state-3 (maximal
respiration) experimental boundary condition, *not* a measurement of cytosolic ATP, which in human
ventricle is of order 6-8 mM. `NORMOXIC_CYTOSOL["ATP"] = 0.0` is deliberately left at the published
value and flagged in `coupling.py`, because nothing yet depends on it and an uncited number must not
quietly enter the model. `Energetics.atp_mM` is currently a passthrough of it, so **the ATP the cell
is handed today is 0.0 mM, and C2.3 would fail trivially on that alone.** Settling it means a cited
cytosolic ATP/ADP/Pi set arriving with precondition 2, at which point `atp_mM` stops being a
passthrough. Whichever way it is settled, the resolution is recorded in `coupling.py` and in this
file's scoring commit.

A second, smaller one: the K⁺ handed down is a fixed 0.15 M while the cell's own `ki` is a state
variable near 144.7 mM. They are consistent by luck, not by construction. C2 must either hand the
cell's `ki` down or say in writing why it does not.

## What would make this gate meaningless

Recorded here, before scoring, because these are the ways a gate like this gets quietly wrecked:

* widening any tolerance above after seeing a number — if it happens, the gate carries a
  `disclosure:` saying which number and what was seen;
* admitting the C2.3 or C2.4 dataset after seeing the model's answer;
* scoring C2 PASS on C2.1, C2.2, C2.3 and C2.5 while C2.4 is unscored, i.e. calling an inert
  coupling load-bearing. If C2.4 cannot be scored, **C2 is blocked, not passed** — the same status
  the mitochondrion layer's own Gate 1 has, and for the same kind of reason;
* letting a C1 gate that currently passes fail under coupling and treating it as acceptable
  collateral.

## And the thing that overrides all of it

Gate 1 of the mitochondrion layer is **blocked, not passed**: no dataset meeting its admission rule
(isolated mitochondria, RCR ≥ 10) has been obtained, so every mitochondrial number in this repo is
stamped `UNCALIBRATED`, and the layer's own `TEST_SCRUTINY.md` adds that with the binding constant
free, its test separates only 2 of 44 model pairs. **A layer that fails its gates blocks the layer
above it.** So even a fully PASSing C2 means only that a calibrated-nowhere mitochondrion has been
correctly wired into a graded heart cell. C2 must not be described as validating the mitochondrion
model, and a C2 PASS does not unblock mitochondrion Gate 1.
