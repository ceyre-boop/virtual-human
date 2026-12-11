# Module contract

Every layer in this repository is a module with the same surface. The layer above it never reaches
inside. This is what makes it possible to put a mitochondrion inside a heart cell, and later a heart
cell inside a tissue, without rewriting either.

## The surface

A module is a Python class with:

| Member | Meaning |
|---|---|
| `Ports` (frozen dataclass) | everything the surrounding compartment imposes on the module. Nothing else gets in. |
| `Outputs` (frozen dataclass) | everything the module reports, including the probes experiments actually measure. |
| `step(ports, dt) -> Outputs` | advance the module by `dt` under those port conditions. |
| `steady_state(ports, ...) -> Outputs` | advance until the module has settled, and say how long that took. |
| `set_activity(parameter, percent)` | scale one published parameter to a percentage of its value. This is the single hook for partial inhibition by a drug **and** for a loss-of-function genetic variant. They are the same operation on the model. |

The cardiomyocyte layer adds `set_block(current, fraction)`, which is `set_activity` in the units
pharmacology uses (fraction blocked rather than percent remaining).

## Rules every layer follows

1. **Imported, not hand-typed.** The equations come from a published machine-readable model file
   (CellML from the Physiome Model Repository), converted to code by a tool
   (`scripts/generate_model.py`). The source file is vendored with its URL, date and checksum in
   `PROVENANCE.md`. A hand-typed equation is a silent typo waiting to happen.
2. **No parameter is altered to make a test pass.** Drug block and variants are scale factors applied
   on top of published parameters, never edits to them.
3. **Units at the port.** Each `Ports`/`Outputs` field states its unit in a comment. The
   mitochondrion works in molar and seconds; the cardiomyocyte in millimolar and milliseconds. The
   conversion lives in the coupling code, in one place, with a test.
4. **A coupling that should change nothing must change nothing.** When a new layer is attached under
   conditions where the published equations have no dependence on it, the host layer's results must be
   unchanged to solver tolerance. There is a test for this (`tests/test_coupling.py`). It is how we
   know a coupling is wired up without being fooled by it.

## Honest tests

A layer is graded, not demonstrated. Grading rules, carried over from the mitochondrion layer:

- **Criteria are committed before they are scored.** The gate file goes into a commit, then the gates
  run. Where that was not true, the gate says so in a `disclosure:` field.
- **Tiers.** Tier 0 = the published file became working code unaltered. Tier 1 = the layer reproduces
  the fits and validation its own source paper published. Tier 2 = the layer re-derives things it was
  never fitted to, on data it has never seen.
- **A failure is a result.** Failures stay on the scoreboard with their numbers. Nothing is tuned to
  remove one. If a layer fails, the layer above it does not get built.
- **Never "cure".** We say the model re-derives, reproduces or predicts. A model has never cured
  anyone.
- **Say what was skipped.** If a published figure has no numeric values anywhere, the gate tests the
  published shape or claim and records that the point-by-point comparison is not available.
