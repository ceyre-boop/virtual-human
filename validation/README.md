# validation — re-curing what medicine already knows

A validation case is one thing medicine already knows how to do to a human, written down as:

1. **the intervention** — a drug, a nutrient, a gene knocked down, an oxygen level;
2. **the measured outcome** — what happened in people or in human tissue, with numbers;
3. **the source** — the paper, with the table or figure the numbers came from;
4. **the pass rule** — what the model has to produce to count as reproducing it.

All four are written and committed **before the model is run against the case**. That is the
whole point of the directory. A case written after seeing the model's answer proves nothing, and
a tolerance widened after seeing a miss proves less than nothing.

## Why "re-cure", and the one word that is banned

The model has never treated anyone. "Re-cure" is shorthand for *reproduce, from the equations
alone, an effect that medicine established in people*: that blocking IKr prolongs the QT
interval, that succinate bypasses a Complex I block, that verapamil blocks hERG and is still
safe. If a layer can reproduce a shelf of known effects it never saw during fitting, it has
earned a little trust for the effects nobody has measured yet. Nothing here cures anything, and
`CLAUDE.md` forbids the word in any output.

## Files

| File | What it holds |
|---|---|
| `cases/*.yaml` | One case per file, in the schema below. Locked by commit. |
| `cases/LOCKED.md` | The commit each case was locked in, so a later edit is visible. |
| `cases/C2_LOCKED.md` | The Gate C2 specification: what crosses the mitochondrion/heart-cell boundary, and the five criteria it must meet. Locked 2026-12-11, **nothing scored against it yet**. |
| `cases/C1d_LOCKED.md` | The Gate C1d specification: porting CiPA's IKr-dynamic ORd (Dutta 2017) as its own model and scoring qNet risk separation, with a negative control that must fail. Locked 2026-12-12, **nothing scored against it yet**. |
| `C1_RESULTS.md` | Gate C1 as scored: all 16 gates, and the plain-language reason for each of the 5 failures. |

A layer may also keep its own gate file (`modules/cardiomyocyte/gates/gates.yaml` is the first
one). Those are the same idea at layer scope: locked criteria, scored once, failures left
standing. `validation/` is for cases that cross layers, or that are about the body rather than
about one model's own published fits.

## Schema

```yaml
id: short_snake_case
layer: cardiomyocyte            # which layer is being asked
tier: 2                         # 0 conversion fidelity, 1 the model's own published fits,
                                # 2 data the model was never fitted to
intervention: >-
  What is done, in plain words, with the dose and the units.
outcome: >-
  What was measured in people or human tissue, with numbers and units.
source: >-
  Author, journal, year, and the table or figure. A graph with no table is not data: say so.
pass_rule: >-
  The arithmetic that decides PASS or FAIL. One sentence, no room for interpretation.
disclosure: >-
  Optional. Required if any number in pass_rule was chosen after seeing the model's answer.
  Says which number, and what was seen.
```

## Status

Five things are locked. Two are specifications with nothing scored against them:
`cases/C2_LOCKED.md`, the Gate C2 criteria, written before the load-bearing coupling exists, and
`cases/C1d_LOCKED.md`, the Gate C1d criteria, written before the CiPA model is ported. The other three are cases
(see `cases/LOCKED.md`), all for the cardiomyocyte layer, all scored:
`ikr_block_prolongs_apd` PASS, `verapamil_is_safe_despite_herg_block` FAIL,
`cipa_risk_separation` FAIL. The two failures are the known limitation of pore block as a drug
model and are reported as results, not fixed. See `C1_RESULTS.md` for all 16 gates with the reason
for each failure, `modules/cardiomyocyte/README.md` for the layer's own scoreboard, and
`ROADMAP.md` for what the failures mean for the next gate.
