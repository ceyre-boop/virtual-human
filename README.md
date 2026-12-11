# virtual-human

A human body model built one layer at a time, where every layer has to earn its place by reproducing
measurements it was never fitted to.

The method is the point. Each layer is a published, machine-readable model, imported rather than
hand-typed, wrapped in the same [module contract](CONTRACT.md), and graded PASS/FAIL against published
experimental data. A layer is proved by **re-deriving effects medicine already knows how to treat** —
if the model cannot reproduce a drug response that is already established in humans, it has no business
making a new claim. We say re-derive, never cure.

Detailed where it matters, coarse everywhere else. Nothing is modeled to every molecule.

## Layers

| Layer | Source model | Status |
|---|---|---|
| [`layers/mitochondrion`](layers/mitochondrion) | Beard DA, PLoS Comput Biol 2005;1(4):e36, corrected parameters (2006, e8) | Ported with full history. Graded; one Tier 1 FAIL and one prediction FAIL on the board. |
| [`layers/cardiomyocyte`](layers/cardiomyocyte) | O'Hara T, Virag L, Varro A, Rudy Y, PLoS Comput Biol 2011;7(5):e1002061 | Built. Graded against published human data and the CiPA drug set. |

The heart cell model here is the one regulators use. The FDA's CiPA initiative uses an O'Hara-Rudy
variant to judge whether a new drug is likely to cause dangerous heart rhythms, which is why its drug
data make a fair held-out test.

## Running it

Each layer is a self-contained [uv](https://docs.astral.sh/uv/) project.

```sh
cd layers/cardiomyocyte && uv run pytest          # tests
cd layers/cardiomyocyte && uv run python scripts/run_gates.py    # score the gates, write the scoreboard
cd layers/mitochondrion  && uv run pytest
python3 scripts/run_all.py                         # both layers, tests then gates
```

Paced steady states are cached under each layer's `cache/` (not committed): the first full gate run
takes roughly an hour on a laptop, later runs are seconds.

## Scoreboard

Per-layer scoreboards, with every number and every failure, are in each layer's README:

- [mitochondrion scoreboard](layers/mitochondrion/README.md#scoreboard)
- [cardiomyocyte scoreboard](layers/cardiomyocyte/README.md#scoreboard)

## Plan

See [ROADMAP.md](ROADMAP.md). Short version: heart cell now, then low-oxygen/fuel/calcium conditions
against measured ischemia data, then tissue, then whole heart, then a whole-body model. DNA comes after
the normal cell, not before: a variant matters only through what it changes in the cell, so it is
applied as a change to a normal cell's numbers.
