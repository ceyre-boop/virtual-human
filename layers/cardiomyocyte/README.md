# Human ventricular cardiomyocyte

Kinetic (ODE) model of one human ventricular myocyte, graded PASS/FAIL against published experiments
and against drug data it was never fitted to.

Source: O'Hara T, Virag L, Varro A, Rudy Y. "Simulation of the undiseased human cardiac ventricular
action potential: model formulation and experimental validation." PLoS Comput Biol 2011;7(5):e1002061.
This is the model family the FDA's CiPA initiative uses to judge whether a drug is likely to cause
dangerous heart rhythms.

- **Model import, not hand-typed:** `src/human/cardiomyocyte/model/ohara_rudy_2011.cellml` is the
  Physiome Model Repository file (exposure e/71), converted CellML 1.0 -> 2.0 -> Python by libCellML
  (`scripts/generate_model.py`). 41 states. Checked against a second independent exposure of the same
  model (gate `t0_exposure_agreement`). See `PROVENANCE.md` for URLs, dates and checksums.
- **Ports** (`Cardiomyocyte`): in = extracellular Na+, Ca2+, K+ and the pacing cycle length, plus
  cytosolic ATP/ADP/Pi carried from the mitochondrion layer; out = APD30/40/50/90, triangulation,
  resting and peak voltage, maximum upstroke velocity, time to peak, diastolic and systolic [Ca2+]i,
  [Na+]i, [K+]i, qNet, whether the cell repolarized, and whether an early afterdepolarization occurred.
- `set_block("IKr", 0.7)` blocks a current by a fraction; `set_activity("GKr_b", 50)` scales a published
  parameter to a percentage. They are the same operation: a drug and a loss-of-function variant both
  arrive as a scale factor on a published parameter. No parameter is edited.
- **The stimulus is the published one:** the model's own `amp` (-80 uA/uF) for `duration` (0.5 ms), once
  per cycle. Paced to steady state, which takes a few hundred beats because [Na+]i is slow.

## What is NOT modeled

No ATP dependence of any current (the published equations have none — so the mitochondrion coupling is
deliberately inert; see `../../ROADMAP.md`). No IKATP, no pH effects, no beta-adrenergic stimulation, no
mechanics, no tissue coupling, no state-dependent (trapped) drug binding — the gates use simple pore
block, which is the known weak point. No stretch, no ischemia, no remodeling, no mutations yet.

## Scoreboard

Regenerate with `uv run python scripts/run_gates.py`; tests with `uv run pytest`.
Criteria are in `gates/gates.yaml`, committed before they were scored. Tier 0 = the published file
became working code unaltered. Tier 1 = reproduces its own paper's fits and validation. Tier 2 =
re-derives drug effects it was never fitted to.

<!-- SCOREBOARD:START -->
Not yet scored.
<!-- SCOREBOARD:END -->
