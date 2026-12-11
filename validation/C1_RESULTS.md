# Gate C1 — results as scored

The O'Hara-Rudy 2011 human ventricular cardiomyocyte, wrapped behind the contract in
`modules/cardiomyocyte`, against 16 criteria that were committed in `468b0a3` **before** any of
them was run (`validation/cases/LOCKED.md` is the lock record).

**11 PASS, 5 FAIL.** No published parameter was altered to move any of these numbers, and no
criterion was edited after seeing a result. The failures stay on the scoreboard with their numbers,
which is the point of scoring this way: a model you are allowed to adjust until it passes has not
been tested.

Generated from `modules/cardiomyocyte/gates/results.json`, which `scripts/run_gates.py` writes.
Every number below is copied from that file, not retyped from anywhere else. Reproduce with
`cd modules/cardiomyocyte && uv run python scripts/run_gates.py` (26 steady states, roughly
20-30 minutes cold on two workers, seconds once `cache/steady/` is warm).

## All 16, as scored

| gate | tier | result | what it asked | what happened |
|---|---|---|---|---|
| `t0_exposure_agreement` | Tier 0 | PASS | Two independent Physiome Model Repository exposures of ORd 2011 give the same equations | 41 states and 93 constants agree between exposures e/71 and e/639; e/639 adds only ['stimStart'] |
| `t0_state_count` | Tier 0 | PASS | libCellML analyses the file as a 41-state ODE system | STATE_COUNT = 41 |
| `t1_biomarkers_passini668` | Tier 1 | PASS (7/7) | All seven human ventricular AP biomarkers inside the published admissible ranges | apd40 191.1, apd50 208.2, apd90 268.0, triangulation 76.9, dvdt_max 256.3, v_peak 40.0, v_rest -88.0 |
| `t1_biomarkers_passini278` | Tier 1 | **FAIL** (6/7) | The same cell against a second, narrower published range from 62 human ventricular recordings | v_peak 40.0, v_rest -88.0, apd90 268.0, apd40 191.1, apd50 208.2, triangulation 76.9, time_to_peak 4.7 -- OUTSIDE: v_peak 40.0 outside [7.3, 39.6] |
| `t1_apd90_paper_value` | Tier 1 | PASS | Reproduce the APD90 the paper reports for this model at CL = 1000 ms | APD90 268.0 ms vs paper's model value 273 ms (-1.8%) |
| `t1_dvdt_max` | Tier 1 | PASS | Maximum upstroke velocity inside the experimental range the paper validated against | dV/dt max 256.3 mV/ms, experimental 234 +/- 28 (206-262), paper's model value 254 |
| `t1_rate_dependence` | Tier 1 | PASS (4/4 increasing) | APD90 shortens as pacing gets faster, across the physiological range | CL 400 -> 219.1 ms, CL 600 -> 241.0 ms, CL 800 -> 256.8 ms, CL 1000 -> 268.0 ms, CL 2000 -> 289.0 ms |
| `t1_celltype_order` | Tier 1 | PASS | Transmural heterogeneity in the published direction | M 327.9 ms, endo 268.0 ms, epi 227.4 ms (want M > endo > epi) |
| `t2_ikr_block` | Tier 2 | PASS | 70% IKr block (E-4031 1 uM) prolongs APD90, and is the most severe of the six blockers | 70% IKr block: APD90 474.2 ms vs control 268.0 ms (+206.2 ms); largest absolute change of the five blockers: IKr (+206.2 ms) |
| `t2_iks_block` | Tier 2 | **FAIL** | 90% IKs block (HMR-1556 1 uM) prolongs APD90 only very modestly | 90% IKs block: APD90 283.3 ms vs control 268.0 ms (+15.3 ms) |
| `t2_ical_block` | Tier 2 | PASS | 90% ICaL block (nisoldipine 1 uM) shortens APD90 | 90% ICaL block: APD90 201.3 ms vs control 268.0 ms (-66.7 ms) |
| `t2_ik1_block` | Tier 2 | **FAIL** | 90% IK1 block (BaCl2 100 uM) prolongs APD90 and depolarizes the resting potential | 90% IK1 block: APD90 306.7 ms vs control 268.0 ms (+38.7 ms); resting potential -89.1 mV vs -88.0 mV |
| `t2_inal_block` | Tier 2 | PASS | 90% late INa block (mexiletine 10 uM) shortens APD90 substantially | 90% INaL block: APD90 248.1 ms vs control 268.0 ms (-19.9 ms) |
| `t2_ead_dofetilide` | Tier 2 | PASS | Slow pacing plus 85% IKr block produces an early afterdepolarization; slow pacing alone does not | CL 4000 ms control: EAD False, APD90 305.3 ms; with 85% IKr block: EAD True, APD90 1363.5 ms, repolarized True |
| `t2_cipa_separation` | Tier 2 | **FAIL** (high-risk min +36.4 ms vs low-risk max +40.5 ms) | Simple pore block of the measured channels separates high-risk from low-risk drugs | dAPD90 vs control 289.0 ms at CL 2000 ms, 1x Cmax, ranked: quinidine (risk 2) +287.9; bepridil (risk 2) +98.2; dofetilide (risk 2) +68.7; cisapride (risk 1) +60.6; terfenadine (risk 1) +51.2; ranolazine (risk 0) +40.5; sotalol (risk 2) +36.4; verapamil (risk 0) +32.8; ondansetron (risk 1) +21.3; mexiletine (risk 0) +15.5; chlorpromazine (risk 1) +11.5; diltiazem (risk 0) -34.9 |
| `t2_verapamil_paradox` | Tier 2 | **FAIL** | Verapamil blocks hERG at therapeutic concentration yet is clinically low risk, because it blocks ICaL at the same time. The layer must reproduce the clinical outcome, not the hERG signal. | at 1x Cmax (81 nM): IKr block 23%, ICaL block 27%, APD90 change +32.8 ms |

## The five failures, in plain language

### 1. `t1_biomarkers_passini278` — peak voltage 0.4 mV outside a range we chose

The same action potential that passes all seven biomarker ranges from Passini 2017 (Front Physiol
8:668, Table S1) fails one of seven against the *narrower* ranges in Passini 2017 (Front Physiol
8:278, Table S2, n = 62 human recordings): peak voltage is **+40.0 mV against an upper bound of
+39.6 mV**. Six of seven are inside.

In plain language: the model's action potential overshoots by four tenths of a millivolt more than
the narrower of two published human calibration ranges allows. Nothing physiological turns on
0.4 mV of overshoot. It is a failure because we committed to both ranges before looking, and the
narrower one says no. We chose to score against two independent ranges rather than one, knowing a
model can sit inside one and outside the other, and this is what that looks like. The useful fact
is not "the model is wrong" but "published human calibration ranges for peak voltage disagree with
each other by more than this model's distance from either".

### 2. `t2_iks_block` — "very modestly" missed by 0.3 ms

ORd's Discussion says selective IKs block prolongs APD *"only very modestly under basal conditions
... <15 milliseconds in experiments and simulations at CL = 1000 ms"*. We turned that into a
criterion of **< 15 ms** and measured **+15.3 ms**.

In plain language: the model does exactly what the paper describes — IKs block barely matters
without beta-adrenergic stimulation — and misses the threshold by 0.3 ms, about 2% of it. The
criterion took a "<15" from prose and treated it as a hard bound, which is a choice we made, and
the result is 0.3 ms the wrong side of it. Relaxing it now, having seen +15.3, would be exactly the
move `CLAUDE.md` forbids. It stays a failure.

### 3. `t2_ik1_block` — right about APD, wrong about the resting potential, and diagnosed

APD90 lengthens as asked (**+38.7 ms**). The resting potential moves to **−89.1 mV from −88.0 mV**,
i.e. *hyper*polarizes, where the criterion demanded depolarization.

Diagnosed in full in [`../modules/cardiomyocyte/DIAGNOSIS_ik1.md`](../modules/cardiomyocyte/DIAGNOSIS_ik1.md).
**Verdict: model property, not a protocol bug.** In short: the block scales exactly one of 93
constants and it is the right one; the same sign appears in a quiescent, unpaced cell rested for
60 s, so pacing does not cause it; E_K moves by 0.002 mV, so a shifted ionic steady state does not
cause it either. The cause is that ORd's resting potential sits about 0.17 mV *negative* of E_K,
pumped there by the electrogenic Na/K pump, so at rest IK1 carries **inward** current — removing it
hyperpolarizes. A real myocyte rests positive of E_K, where the same block depolarizes.

That diagnosis also turned up a disclosure about the gate itself: the "Discussion on IK1 and
resting voltage" cited in the locked source is a passage about IK1 *increasing* with extracellular
K⁺ accumulation, not about IK1 block. The paper says nothing about IK1 block and resting potential,
and reports the IK1-block APD effect only as a graph (Figure 8A). So the resting-potential half of
this criterion rested on general expectation rather than on an admitted number. That is recorded,
not fixed: the gate stays FAIL, and closing it honestly needs a measured human resting potential
under Ba²⁺ block, in a table, admitted before scoring.

Anything built above this layer that depends on the *sign* of a resting-potential change under IK1
block — hyperkalaemia, KCNJ2 / Andersen-Tawil variants, ischaemic K⁺ accumulation — inherits this
limitation and must not trust it.

### 4. `t2_cipa_separation` — simple pore block cannot rank torsade risk

With the measured IC50s and Hill coefficients applied as pore block to each channel, and APD90
change at 1× free therapeutic Cmax used as the risk signal, the 12 CiPA training drugs do **not**
separate by risk category. The lowest high-risk drug, **sotalol at +36.4 ms**, sits below the
highest low-risk drug, **ranolazine at +40.5 ms**. Diltiazem (low risk) *shortens* APD by 34.9 ms.

In plain language: the ordering is right at the extremes and wrong in the middle. Quinidine
(+287.9 ms), bepridil (+98.2) and dofetilide (+68.7) — all high risk — come out on top, and
mexiletine (+15.5) and chlorpromazine (+11.5) come out low. But sotalol, a high-risk drug whose
clinical danger is real, produces less APD prolongation at its therapeutic concentration than
ranolazine, which is safe. There is no threshold you can draw that puts the three risk categories
in order.

This is a known limitation of the approach, not a surprise, and it is the reason CiPA itself does
not use simple pore block. The missing physics is **state-dependent (dynamic) hERG binding**: drugs
differ in how fast they bind and unbind the channel and in which conformation they trap it, and
that difference is much of what separates sotalol from ranolazine. Li 2017's dynamic hERG model is
the published answer, and it is now listed in `ROADMAP.md` as a later gate. Until that exists, this
layer should not be used to rank drugs by torsade risk, and the scoreboard says so.

### 5. `t2_verapamil_paradox` — the same gap, as a single named case

Verapamil blocks hERG substantially at therapeutic concentration (hERG IC50 288 nM against a free
Cmax of 81 nM) and is nevertheless CiPA category 0, clinically low risk, because it blocks ICaL at
the same time. The gate asked the model to reproduce the clinical outcome rather than the hERG
signal: APD90 change **< 10 ms** at 1× Cmax. Measured: **23% IKr block, 27% ICaL block, +32.8 ms**.

In plain language: the model gets the mechanism qualitatively right — ICaL block does offset the
hERG block, which is why verapamil comes out at +32.8 ms rather than up with quinidine — but the
offset is nowhere near complete, so it still looks like a drug that prolongs APD by a third of a
beat. Simple pore block overstates verapamil's effective hERG block because verapamil's binding is
strongly state-dependent. Same missing physics as failure 4, isolated as a single case because it
is the clearest example of why the CiPA risk ranking needs it.

## Two of the five are near-misses against thresholds we chose, and they still count

`t1_biomarkers_passini278` (0.4 mV) and `t2_iks_block` (0.3 ms) are failures against bounds this
project wrote down, not against measurements that contradict the model. It would be easy, and
wrong, to call them passes "within tolerance". They are counted as failures for one reason: the
tolerance was fixed before the number was seen, and a tolerance that moves once you have seen the
number measures nothing at all. If either bound is ever changed, the change gets its own commit, a
`disclosure:` field on the gate, and a rescore — and the old number stays in the history.

The three real failures are `t2_ik1_block` (a model property, diagnosed, with the gate's own
citation disclosed as not supporting its criterion) and `t2_cipa_separation` /
`t2_verapamil_paradox` (one missing published mechanism, dynamic hERG binding, showing up twice).

## What this does and does not license

The layer may be used for: action potential morphology and duration at 1 Hz and across the
physiological rate range, transmural cell-type differences, the qualitative direction and rough
magnitude of single-channel block for IKr, ICaL and late INa, and EAD susceptibility under slow
pacing plus heavy IKr block (`t2_ead_dofetilide`, which passes: no EAD at CL 4000 ms alone, an EAD
with 85% IKr block added).

It may **not** be used for: ranking drugs by proarrhythmic risk, anything keyed to the sign of a
resting-potential change under IK1 block, or anything requiring peak voltage accurate to better
than about a millivolt.

**And nothing above this layer is load-bearing yet.** C2, the mitochondrion coupled into this cell,
is built and null-tested but not load-bearing (`validation/cases/C2_LOCKED.md` is the spec it must
meet). Gate 1 of the mitochondrion layer is **blocked, not passed** — no dataset meeting its
admission rule has been obtained — so every mitochondrial number in this repo is stamped
`UNCALIBRATED`. The mitochondrion model is not validated, and this document is not evidence that it is.
