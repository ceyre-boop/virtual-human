# virtual-human

A human body model built one layer at a time, where every layer has to earn its place by reproducing
measurements it was never fitted to.

The method is the point. Each layer is a published, machine-readable model, imported rather than
hand-typed, wrapped in the same [module contract](CONTRACT.md), and graded PASS/FAIL against published
experimental data. A layer is proved by **re-deriving effects medicine already knows how to treat** —
if the model cannot reproduce a drug response that is already established in humans, it has no business
making a new claim. We say re-derive, never cure.

Detailed where it matters, coarse everywhere else. Nothing is modeled to every molecule.

## Layout

| Directory | What is in it |
|---|---|
| [`core/`](core) | The module contract every layer implements, units, the solver wrapper, coupling |
| [`modules/mitochondria`](modules/mitochondria) | Beard DA, PLoS Comput Biol 2005;1(4):e36, corrected parameters. Ported with its full 71-commit history |
| [`modules/cardiomyocyte`](modules/cardiomyocyte) | O'Hara T, Virag L, Varro A, Rudy Y, PLoS Comput Biol 2011;7(5):e1002061 |
| [`validation/`](validation) | Re-derivation cases: a known intervention, the measured outcome, the source, locked before any run |
| [`data/`](data) | The admission rule every dataset has to pass, and where each admitted dataset lives |
| [`ATTRIBUTION.md`](ATTRIBUTION.md) | Every vendored model and dataset, with the licence terms each source actually states |
| [`tests/`](tests) | The contract's own tests, and gate M0: the port changed no number |

| Gate | Layer | Status |
|---|---|---|
| M0 | mitochondrion ported behind the contract | **PASS** |
| C1 | cardiomyocyte against published human data and the CiPA drug set | **11 PASS, 5 FAIL** |
| C2 | mitochondrion inside the heart cell | coupling built, null-tested, not yet load-bearing |

Full ladder and every failure explained: [ROADMAP.md](ROADMAP.md).

The heart cell model here is the one regulators use. The FDA's CiPA initiative uses an O'Hara-Rudy
variant to judge whether a new drug is likely to cause dangerous heart rhythms, which is why its drug
data make a fair held-out test.

## Running it

Each layer is a self-contained [uv](https://docs.astral.sh/uv/) project.

```sh
uv run pytest                                      # the contract, and gate M0
cd modules/cardiomyocyte && uv run pytest          # tests
cd modules/cardiomyocyte && uv run python scripts/run_gates.py    # score the gates, write the scoreboard
cd modules/mitochondria  && uv run pytest
python3 scripts/run_all.py                         # both layers, tests then gates
```

Some third-party source files are not committed, because their licence terms do not clearly permit
redistribution; they are downloaded against recorded MD5s on first run, so the first run of the
cardiomyocyte layer needs a network. [`ATTRIBUTION.md`](ATTRIBUTION.md) says which and why.

Paced steady states are cached under each layer's `cache/` (not committed): the first full gate run
takes roughly an hour on a laptop, later runs are seconds.

## Licence

This project's own work — `core/`, each layer's wrapper code, scripts, tests, gate criteria and
documentation — is under the [MIT License](LICENSE).

That grant covers nothing this project does not own. Three CellML files committed here
(`beard_2005.cellml` and the two Wu 2007 files) are **CC BY 3.0 Unported** and stay that way, so
reusing them carries CC BY's attribution and indicate-changes conditions.
[`ATTRIBUTION.md`](ATTRIBUTION.md) records the terms each source actually states, checked on the
date given rather than assumed.

## Scoreboard

Per-layer scoreboards, with every number and every failure, are in each layer's README:

- [mitochondrion scoreboard](modules/mitochondria/README.md#scoreboard)
- [cardiomyocyte scoreboard](modules/cardiomyocyte/README.md#scoreboard)

## Plan

See [ROADMAP.md](ROADMAP.md). Short version: heart cell now, then low-oxygen/fuel/calcium conditions
against measured ischemia data, then tissue, then whole heart, then a whole-body model. DNA comes after
the normal cell, not before: a variant matters only through what it changes in the cell, so it is
applied as a change to a normal cell's numbers.
