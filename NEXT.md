# Next session

One job per session, and it ends at its stated scope (`CLAUDE.md`). Extra ideas get written down
here, not built.

## The next job: build C2 against the locked spec

**Read [`validation/cases/C2_LOCKED.md`](validation/cases/C2_LOCKED.md) first, and do not edit it.**
It was locked on 2026-12-11, before any load-bearing coupling existed, and it holds the boundary
definition (exactly what crosses, in which direction, in which units) and the five pass criteria
C2.1 to C2.5. Changing a criterion after seeing a number is the one thing that would make the whole
exercise worthless; if a criterion genuinely has to move, it moves in its own commit with a
`disclosure:` field saying which number was seen.

The order of work, which is the order the spec's preconditions impose:

1. **IKATP** — the ATP-sensitive K⁺ current, absent from ORd 2011. Published equations and published
   parameters, from a cited paper, converted not hand-typed, checksummed in
   `data/PROVENANCE.md`. Its own commit. Without it, criterion **C2.4** cannot be scored, and
   without C2.4 the coupling is still inert.
2. **ATP/ADP dependence of the Na/K pump and SERCA** — ORd runs both at a fixed rate. Its own
   commit, its own citation.
3. **Cytosolic pH** — the mitochondrion makes and consumes protons; the cell has no pH, so the `pH`
   port handed down is a constant 7.1.
4. **Admit the datasets C2.3 and C2.4 need, before scoring anything.** Cytosolic ATP/ADP/Pi for
   resting human or mammalian ventricle, and the action-potential shortening published for metabolic
   inhibition — both from tables, not figures, both admitted under
   [`data/README.md`](data/README.md) and recorded in `data/PROVENANCE.md` **before** the model is
   run against them. Admitting either after seeing the model's answer voids its criterion.
5. **Settle Beard's 0.0 M cytosolic ATP boundary condition** (see the spec's open-problem section).
   As it stands the cell is handed 0.0 mM ATP, so C2.3 fails trivially until this is resolved with a
   citation.
6. **Score, then fill in the `result` and `measured` fields in a second commit**, per the convention
   in `validation/cases/LOCKED.md`. Failures stay on the scoreboard with their numbers.

Budget note: a full cardiomyocyte gate run is 26 steady states, 20-30 minutes cold on two workers
(`WORKERS = 2`, the machine overheats above that), then seconds once `cache/steady/` is warm.

## Ideas parked, deliberately not built

* **Gate C1d — CiPA's IKr-dynamic ORd.** No longer just an idea: the spec is **locked** in
  [`validation/cases/C1d_LOCKED.md`](validation/cases/C1d_LOCKED.md) (`5081e61`, 2026-12-12), with
  the go/no-go done — every input is machine-readable and GPL-3.0 at FDA/CiPA commit `539ff80`.
  Build it against that spec and do not edit it. The decision it records: CiPA's model is a
  **different model** (FDA's README calls it "the optimized IKr-dynamic ORd model (Dutta et al.
  2017)"), so it is ported as one, never grafted into our ORd 2011. Note criterion **C1d.4**, the
  negative control — the same converted model with pore block substituted must *fail* the
  separation, or the result belongs to Dutta's rescaled conductances rather than to binding
  kinetics. A separate job from C2, and a bigger one than it looks: a C port, not a CellML import.
* **Gate T1 (tissue) — promoted, and the reason is new.** Three of C1's sixteen gates score one
  isolated myocyte against data recorded in multicellular **tissue preparations**:
  `t1_biomarkers_passini668` (PASS), `t1_biomarkers_passini278` (FAIL) and `t2_iks_block` (FAIL).
  Until T1 exists, none of the three means what it claims — including the PASS. See
  `modules/cardiomyocyte/DIAGNOSIS_near_misses.md`. This is worth more than a fourth cell-level drug
  gate, and it is the one thing that would turn two undecidable failures into real results.
* **Britton's and ORd's supplementary files.** `t1_biomarkers_passini278` has 13 bounds that were
  transcribed once and never re-verified, because Britton's Table S2 is in a supplement with no
  retrievable file URL; ORd's stimulus and its Figure 8 IKs number are likewise supplement-only.
  Nothing was bypassed to try. If a machine-readable route appears, it firms up two diagnoses.
* **A measured human resting potential under IK1 block (Ba²⁺), from a table.** The one thing that
  would let `t2_ik1_block` be scored against data rather than against expectation. See
  `modules/cardiomyocyte/DIAGNOSIS_ik1.md` — the ORd paper does not contain it, and its Figures 6B
  and 8A are graphs with no table, so they are not admissible.
* **A LICENSE for this repo.** There still is none, deliberately: it is the owner's decision, not an
  implementation detail. Until one exists, nobody else has permission to reuse this code
  (`ATTRIBUTION.md`).
* **Hand the cell's own `ki` down to the mitochondrion** instead of the fixed 0.15 M, or write down
  why not. Small, and named in the C2 spec.

## The caveat that outranks everything above

Gate 1 of the **mitochondrion** layer is **blocked, not passed.** No dataset meeting its admission
rule (isolated mitochondria, RCR ≥ 10) has been obtained, so every mitochondrial number in this
repo is stamped `UNCALIBRATED`, and `modules/mitochondria/TEST_SCRUTINY.md` adds that with the
binding constant free, the test separates only 2 of 44 model pairs. Wanted papers are listed in
`modules/mitochondria/PAPERS_NEEDED.md`; Dr. Beard was followed up with and nothing admissible has
arrived. **Do not describe the mitochondrion model as validated.** A PASSing C2 would mean a
calibrated-nowhere mitochondrion correctly wired into a graded heart cell, and nothing more.
