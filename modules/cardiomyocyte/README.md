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

**And no tissue — which limits three of the gates below, including one that passes.**
`t1_biomarkers_passini668` (PASS), `t1_biomarkers_passini278` (FAIL) and `t2_iks_block` (FAIL) all
score this single isolated myocyte against human data recorded in *multicellular tissue
preparations* — Britton 2017's Methods say so outright ("Small tissue preparations, rather than
isolated cells, were used"), and Passini 8:668's ranges come from the same recordings. Human
ventricular AP data is nearly all tissue data, because isolated undiseased human myocytes are close
to unobtainable; ORd itself was validated that way. A cell in tissue is electrically loaded by its
neighbours and peaks lower, so a near-miss against these bounds is uninformative in either
direction. **The PASS is weakened by the same fact as the two FAILs.** Diagnosed in
`DIAGNOSIS_near_misses.md`; the fix is gate T1 (tissue), not a different number here.

## Scoreboard

Regenerate with `uv run python scripts/run_gates.py`; tests with `uv run pytest`.

The O'Hara-Rudy CellML files and the CiPA CSVs are **not committed** — their licence terms do not
clearly permit redistribution, so `uv run python scripts/fetch_sources.py` downloads them and
verifies the MD5s recorded in `PROVENANCE.md`. `conftest.py` does this automatically for the tests
and `scripts/run_gates.py`, so the usual commands need no extra step; the first run needs a network.
`ATTRIBUTION.md` at the repo root has the detail.
Criteria are in `gates/gates.yaml`, committed before they were scored. Tier 0 = the published file
became working code unaltered. Tier 1 = reproduces its own paper's fits and validation. Tier 2 =
re-derives drug effects it was never fitted to.

<!-- SCOREBOARD:START -->
| Tier | Gate | What | Result | Numbers |
|---|---|---|---|---|
| 0 | `t0_exposure_agreement` | Two independent Physiome Model Repository exposures of ORd 2011 give the same equations | PASS | 41 states and 93 constants agree between exposures e/71 and e/639; e/639 adds only ['stimStart'] |
| 0 | `t0_state_count` | libCellML analyses the file as a 41-state ODE system | PASS | STATE_COUNT = 41 |
| 1 | `t1_biomarkers_passini668` | All seven human ventricular AP biomarkers inside the published admissible ranges | PASS (7/7) | apd40 191.1, apd50 208.2, apd90 268.0, triangulation 76.9, dvdt_max 256.3, v_peak 40.0, v_rest -88.0 |
| 1 | `t1_biomarkers_passini278` | The same cell against a second, narrower published range from 62 human ventricular recordings | **FAIL** (6/7) | v_peak 40.0, v_rest -88.0, apd90 268.0, apd40 191.1, apd50 208.2, triangulation 76.9, time_to_peak 4.7 -- OUTSIDE: v_peak 40.0 outside [7.3, 39.6] |
| 1 | `t1_apd90_paper_value` | Reproduce the APD90 the paper reports for this model at CL = 1000 ms | PASS | APD90 268.0 ms vs paper's model value 273 ms (-1.8%) |
| 1 | `t1_dvdt_max` | Maximum upstroke velocity inside the experimental range the paper validated against | PASS | dV/dt max 256.3 mV/ms, experimental 234 +/- 28 (206-262), paper's model value 254 |
| 1 | `t1_rate_dependence` | APD90 shortens as pacing gets faster, across the physiological range | PASS (4/4 increasing) | CL 400 -> 219.1 ms, CL 600 -> 241.0 ms, CL 800 -> 256.8 ms, CL 1000 -> 268.0 ms, CL 2000 -> 289.0 ms |
| 1 | `t1_celltype_order` | Transmural heterogeneity in the published direction | PASS | M 327.9 ms, endo 268.0 ms, epi 227.4 ms (want M > endo > epi) |
| 2 | `t2_ikr_block` | 70% IKr block (E-4031 1 uM) prolongs APD90, and is the most severe of the six blockers | PASS | 70% IKr block: APD90 474.2 ms vs control 268.0 ms (+206.2 ms); largest absolute change of the five blockers: IKr (+206.2 ms) |
| 2 | `t2_iks_block` | 90% IKs block (HMR-1556 1 uM) prolongs APD90 only very modestly | **FAIL** | 90% IKs block: APD90 283.3 ms vs control 268.0 ms (+15.3 ms) |
| 2 | `t2_ical_block` | 90% ICaL block (nisoldipine 1 uM) shortens APD90 | PASS | 90% ICaL block: APD90 201.3 ms vs control 268.0 ms (-66.7 ms) |
| 2 | `t2_ik1_block` | 90% IK1 block (BaCl2 100 uM) prolongs APD90 and depolarizes the resting potential | **FAIL** | 90% IK1 block: APD90 306.7 ms vs control 268.0 ms (+38.7 ms); resting potential -89.1 mV vs -88.0 mV |
| 2 | `t2_inal_block` | 90% late INa block (mexiletine 10 uM) shortens APD90 substantially | PASS | 90% INaL block: APD90 248.1 ms vs control 268.0 ms (-19.9 ms) |
| 2 | `t2_ead_dofetilide` | Slow pacing plus 85% IKr block produces an early afterdepolarization; slow pacing alone does not | PASS | CL 4000 ms control: EAD False, APD90 305.3 ms; with 85% IKr block: EAD True, APD90 1363.5 ms, repolarized True |
| 2 | `t2_cipa_separation` | Simple pore block of the measured channels separates high-risk from low-risk drugs | **FAIL** (high-risk min +36.4 ms vs low-risk max +40.5 ms) | dAPD90 vs control 289.0 ms at CL 2000 ms, 1x Cmax, ranked: quinidine (risk 2) +287.9; bepridil (risk 2) +98.2; dofetilide (risk 2) +68.7; cisapride (risk 1) +60.6; terfenadine (risk 1) +51.2; ranolazine (risk 0) +40.5; sotalol (risk 2) +36.4; verapamil (risk 0) +32.8; ondansetron (risk 1) +21.3; mexiletine (risk 0) +15.5; chlorpromazine (risk 1) +11.5; diltiazem (risk 0) -34.9 |
| 2 | `t2_verapamil_paradox` | Verapamil blocks hERG at therapeutic concentration yet is clinically low risk, because it blocks ICaL at the same time. The layer must reproduce the clinical outcome, not the hERG signal. | **FAIL** | at 1x Cmax (81 nM): IKr block 23%, ICaL block 27%, APD90 change +32.8 ms |
<!-- SCOREBOARD:END -->
