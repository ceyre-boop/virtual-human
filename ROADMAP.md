# Roadmap

One validated layer at a time. A layer that fails its gates blocks the layer above it.

| When | Layer | How it is proved |
|---|---|---|
| Months 0-1 | Repo, module contract, mitochondrion ported | Reproduces all of its own published fits (its existing scoreboard, unchanged by the port) |
| Months 1-3 | Human heart cell (O'Hara-Rudy 2011) with the mitochondrion inside | Re-derives known drug effects. Regulators already use this model to judge whether drugs cause dangerous heart rhythms |
| Months 3-6 | Low-oxygen, fuel and calcium environment | Matches measured ischemia (blocked blood flow) data |
| Months 6-12 | Heart tissue, then whole heart, then a whole-body model (HumMod, ~5,000 variables, already exists) | Re-derives known heart-failure drug responses |
| Year 2+ | Other cell types, then pathogens | One validated layer at a time |

## Where things actually stand

Months 0-1 and the first half of months 1-3 are done and on the board:

- The mitochondrion layer is in with its 71 commits of history, and its scoreboard reproduces
  byte-identically from its new location.
- The cardiomyocyte layer runs, is graded, and its results are in
  [`layers/cardiomyocyte/README.md`](layers/cardiomyocyte/README.md).
- The two layers are coupled under the contract, with a test that the coupling changes nothing it
  should not.

## The honest caveat on the mitochondrion layer

The mitochondrion layer has never been checked against raw inhibitor-titration data, because no
admissible data set (isolated mitochondria, RCR >= 10) has been obtained. Its own test scrutiny found
that with the binding constant free, the test separates only 2 of 44 model pairs. That is a known,
documented hole, not a hidden one — see `layers/mitochondrion/TEST_SCRUTINY.md` and `NEXT.md`.

## Months 3-6, concretely

The coupling between the two layers is currently inert by design: the published O'Hara-Rudy equations
have no ATP dependence, so attaching a mitochondrion must not change any result. Making it live means
adding, from cited publications only:

1. An ATP-sensitive potassium current (IKATP), which is what actually shortens the action potential in
   ischemia.
2. ATP/ADP dependence of the Na+/K+ pump and of SERCA.
3. Cytosolic pH and its effect on the currents that are pH sensitive.

Each one is a published equation with a citation, added as a separate commit, and each must leave every
Tier 0 and Tier 1 gate passing under normal conditions before any ischemia test is scored.

## DNA

After the normal cell, not before. A variant matters only through what it changes in the cell — a
slower enzyme, or less of one — so it enters as a change to the normal cell's numbers, through
`set_activity`. The mitochondrion layer's complex I deficiency work is already exactly that.
