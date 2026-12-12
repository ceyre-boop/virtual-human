# Gate C1d — LOCKED SPECIFICATION

**Status: specification only. Nothing has been built against it and nothing is scored.**
No `result:` or `measured:` field appears below, by the convention in
[`LOCKED.md`](LOCKED.md): criteria are committed first, and a second commit fills in what was
measured. Locked 2026-12-12.

Read [`../C1_RESULTS.md`](../C1_RESULTS.md) first. This gate exists because of two specific
failures recorded there.

---

## 1. Why this gate exists

Two of C1's five failures are one failure:

| C1 gate | Measured | Rule | Verdict |
|---|---|---|---|
| `t2_cipa_separation` | sotalol (CiPA risk 2) +36.4 ms **below** ranolazine (risk 0) +40.5 ms | high-risk minimum must exceed low-risk maximum | FAIL |
| `t2_verapamil_paradox` | +32.8 ms at 1× Cmax, with 23% IKr block | < 10 ms | FAIL |

Both come from the same missing physics. A Hill pore block says a drug removes a fixed fraction
of a conductance at a given concentration and nothing else. It has no representation of **how
fast** a drug binds and unbinds hERG, or **which conformation of the channel** it binds — and
that difference is much of what separates sotalol from ranolazine. The C1 gate file said so in
its `note:` field before either gate was scored, so neither failure is a surprise.

This gate asks the obvious next question: **does state-dependent hERG binding do what pore block
could not?** It is the question CiPA itself answered yes to, which is why CiPA's in-silico model
uses dynamic binding and the qNet metric rather than ΔAPD90.

**A pass here does not flip either C1 gate.** Both stay FAIL on the scoreboard with their
original numbers, forever. "Pore block failed, dynamic binding succeeded" is the result; a
scoreboard whose failures quietly disappear when a later model does better measures nothing.
This is restated as a scored criterion in C1d.5 so it cannot be forgotten.

---

## 2. The thing being tested is a DIFFERENT MODEL, not a new drug model

This has to be settled before any code, because it decides what the gate can claim.

CiPA's in-silico model is **not** O'Hara-Rudy 2011 with a better drug term bolted on. FDA's own
README for the simulation code says it uses "the optimized IKr-dynamic ORd model (Dutta *et al.*
2017)" — ORd 2011 with its conductances rescaled by Dutta 2017 **and** its IKr replaced by an
11-state Markov model. Two of its ionic currents are therefore not the ones C1 graded.

Two routes exist, and this spec picks one:

* **(a) Port CiPA's published model as a new model.** Convert
  `AP_simulation/models/newordherg_qNet.c` — ORd-with-dynamic-hERG plus the qNet integrator,
  already written and published by FDA — and grade it as its own thing. **This is the chosen
  route.**
* **(b) Graft the Li 2017 hERG Markov model into this repo's ORd 2011 IKr.** *Rejected.* It
  would produce a model nobody has published and nobody has validated: ORd 2011's original
  conductances with Li 2017's hERG. Any result would be unattributable — a pass could not be
  credited to Li 2017, and a failure could not be blamed on it. It also breaks this repo's rule
  that equations come from a published model file.

Consequence to state plainly, since it limits every claim below: **C1d grades the CiPA model, not
this repo's cardiomyocyte.** It cannot show that *our* cell ranks drugs correctly. It can show
that a published model with dynamic binding ranks them where a published model with pore block
did not, which is the scientific question. If a later gate wants our own ORd 2011 cell to rank
drugs, that is a different gate and needs route (b) with its own disclosure.

---

## 3. What crosses in: the published inputs

All from `github.com/FDA/CiPA` at commit `539ff80d6616895de5d943e7bfb77b346d195db4` — the same
commit two files are already fetched from (`modules/cardiomyocyte/scripts/fetch_sources.py`).
Licence: **GPL-3.0**, stated plainly in the repository's `LICENSE`, so these are **fetched at run
time against a recorded md5, never committed**, exactly like the two CiPA CSVs. Each file gets a
row in [`../../data/PROVENANCE.md`](../../data/PROVENANCE.md) with URL, md5 and fetch date before
it is used, and `tests/test_provenance_matches_manifest.py` keeps that record honest.

| File | Size | What it is |
|---|---|---|
| `AP_simulation/models/newordherg_qNet.c` | 21,590 B | the IKr-dynamic ORd model with the qNet integrator, C |
| `AP_simulation/models/newordherg_pars.txt` | 611 B | its parameters |
| `AP_simulation/models/newordherg_states_CL2000.txt` | 605 B | its steady-state initial conditions at CL = 2000 ms |
| `hERG_fitting/models/hergmod.c` | 6,081 B | the isolated 11-state hERG Markov model, C |
| `hERG_fitting/models/hergmod_pars.txt` | 551 B | 45 gating rate constants (A/B/q triplets) |
| `hERG_fitting/models/hergmod_states.txt` | 69 B | its 11 states |
| `hERG_fitting/results/<drug>/pars.txt` | ~60 B × 12 | the fitted per-drug binding parameters |
| `hERG_fitting/results/<drug>/boot_pars.csv` | ~90 KB × 12 | bootstrap samples, for uncertainty |
| `AP_simulation/data/CiPA_training_drugs.csv` | 223 B | Cmax and risk category — **already fetched** |
| `Hill_fitting/data/Li2017_IC50.csv` | — | IC50/Hill for the non-hERG currents — **already fetched** |

Nothing above is a figure and nothing needs digitizing. **The go/no-go question — "can the Li
2017 model be obtained machine-readable, or would it mean typing a Markov model out of a PDF?" —
is answered: GO.** Every equation and every fitted constant is published as source code and plain
text.

The binding model's shape, from `hergmod_states.txt`: states `IC1 IC2 C1 C2 O IO IObound Obound
Cbound D V`. Three of the eleven are drug-bound (`IObound`, `Obound`, `Cbound`) — the drug binds
the open, inactivated-open and closed states separately, with its own kinetics. That is the
physics pore block does not have. Per drug, five fitted parameters: `Kmax`, `Ku`, `n`, `halfmax`,
`Vhalf` (dofetilide, for example: `Kmax 35.1`, `Ku 1.816e-05`, `n 1.08`, `halfmax 216.6`,
`Vhalf -1`).

---

## 4. The metric

qNet, net charge carried over one beat. CiPA's integrand, copied from
`AP_simulation/models/newordherg_qNet.c` rather than from memory:

```c
// integrate currents (qNet)
ydot[49] = INaL+ICaL+Ito+IKr+IKs+IK1;
```

Units mC/µF. Cycle length **2000 ms** — the value CiPA's own initial-state file is named for
(`newordherg_states_CL2000.txt`) and the one C1's two CiPA gates already use.

This repo's `QNET_CURRENTS` was corrected to that list on 2026-12-12; it had omitted `Ito` and
added `INaCa_i`, `INaCa_ss` and `INaK` while citing CiPA. No gate scored `qnet`, so no PASS/FAIL
moved, and `tests/test_qnet_matches_cipa.py` now pins it to the C source. The `qnet` values stored
in `modules/cardiomyocyte/gates/results.json` predate the fix and are the old definition.

**Dose protocol is a precondition, not a criterion** — see §6.1. Dutta 2017 scores qNet over
multiples of Cmax; the exact multiples and whether they are averaged must be read out of the
paper and committed before any drug is scored, because choosing them afterwards would be choosing
the answer.

---

## 5. Pass criteria

All five written before any C1d code exists. Tiers have the meaning given in
[`../README.md`](../README.md).

### C1d.0 — conversion fidelity (Tier 0)

The converted model must be the published model:

* its state count and state names match `newordherg_qNet.c` exactly;
* paced drug-free at CL = 2000 ms to steady state, every state converges to the values committed
  in `newordherg_states_CL2000.txt` within **0.1%**, or within a tolerance read from the source
  and recorded before scoring if the source states one;
* the conversion is done by a tool, not by hand, and the tool and its version are recorded.

A failure here stops the gate. There is no point grading a model that is not the one published.

### C1d.1 — the control action potential (Tier 1)

Drug-free APD90 at CL = 2000 ms must match what Dutta 2017 (Front Physiol 2017;8:616) reports for
this optimized model, within a tolerance **admitted from a table before scoring**.

If no table in that paper gives the number — only a figure — then C1d.1 is scored
**SKIPPED, not PASS**, counted as skipped on the scoreboard, and `data/README.md`'s rule applies:
no digitizing a graph by eye. Record which it turned out to be.

### C1d.2 — the comparison pore block lost (Tier 2)

Rank all 12 CiPA training drugs by qNet under the admitted dose protocol. **Every CiPA category 2
(high-risk) drug must have a lower qNet than every CiPA category 0 (low-risk) drug.** Four against
four: quinidine, bepridil, dofetilide, sotalol against diltiazem, mexiletine, ranolazine,
verapamil.

This is deliberately the same shape of test as `t2_cipa_separation`, which pore block failed, with
qNet in place of ΔAPD90 and dynamic binding in place of pore block.

The four **category 1 (intermediate-risk)** drugs — chlorpromazine, cisapride, terfenadine,
ondansetron — are **reported with their qNet values but carry no pass/fail bound.** Writing a
bound for them would mean inventing a threshold this project has no source for, and CiPA's own
separation of intermediate from the other two categories is the weakest part of the method. Their
positions are a reported observation, not a graded criterion.

### C1d.3 — verapamil, again (Tier 2)

Verapamil is CiPA category 0 and blocks hERG substantially at 1× Cmax (IC50 288 nM against a free
therapeutic Cmax of 81 nM). Its qNet must place it **outside the four lowest-qNet drugs** — that
is, dynamic binding must not call it high-risk. Paired with `t2_verapamil_paradox`, which pore
block failed by 22.8 ms.

### C1d.4 — the mechanism must be what did the work

**This is the criterion that makes the gate mean anything.** The CiPA model differs from ORd 2011
in two ways at once: Dutta's rescaled conductances *and* dynamic hERG binding. A pass on C1d.2
alone cannot tell those apart.

So: score the same 12 drugs on the **same converted CiPA model** with **Hill pore block on IKr**
substituted for dynamic binding, every other current blocked identically. That variant must
**fail** the C1d.2 separation.

* If it fails and dynamic binding passes, the separation is attributable to binding kinetics. That
  is the finding.
* If the pore-block variant *also* passes, then the rescaled conductances did the work, the claim
  about binding kinetics is unsupported, and **C1d is recorded as FAIL on this criterion even if
  C1d.2 passed.** The honest conclusion would then be that C1's two failures are at least partly
  about ORd 2011's conductances, not about pore block, and that is a far more interesting result
  than a pass.

### C1d.5 — no silent retraction

The C1 scoreboard must still show all 16 gates with 11 PASS and 5 FAIL, with their original
measured numbers, after C1d is scored. C1d is an additional row. Any commit that changes a
recorded C1 result in the same breath as adding C1d fails this criterion, whatever the numbers say.

---

## 6. Preconditions — things that must be settled first, which are not criteria

1. **The dose protocol.** Which multiples of Cmax qNet is evaluated at, and whether they are
   averaged. Read from Dutta 2017, committed before any drug is scored.
2. **The solver.** `newordherg_qNet.c` is written for R's `deSolve`. Converting C to Python is not
   the CellML → libCellML route used for ORd 2011, so the conversion method and its fidelity
   evidence (C1d.0) are new ground. Decide the route before starting: a C-to-Python conversion,
   or compiling the C and calling it. Either is acceptable; hand-transcribing the equations is not.
3. **Uncertainty.** The `boot_pars.csv` files hold bootstrap samples, and CiPA's published method
   propagates them. This spec grades the **optimal-fit (fixed-input)** parameters only. Scoring
   the bootstrap distribution is a later gate, not this one; say so rather than quietly using the
   point estimate and calling it CiPA's method.
4. **Cost.** 12 drugs × several doses × a steady state at CL = 2000 ms, plus the whole thing again
   for the pore-block variant in C1d.4. At CL = 2000 ms a steady state is roughly twice the cost of
   the CL = 1000 ms ones, and the machine limit of **2 parallel solver workers** stands. Estimate
   the run time and state it before starting, per `CLAUDE.md`.

---

## 7. What would make this gate meaningless

Written down now, while nothing is invested in the answer:

* Scoring C1d and then editing, softening, or removing a C1 gate in the same work.
* Choosing the dose multiples, or the qNet threshold, after seeing where the drugs fall.
* Skipping C1d.4, which is the only criterion that attributes the result to binding kinetics
  rather than to Dutta's rescaling.
* Calling C1d a pass when C1d.0 failed — grading a model that is not the published one.
* Digitizing a qNet or APD figure by eye to supply the C1d.1 number.
* Describing a pass as this repo's cardiomyocyte ranking drugs correctly. It is CiPA's model doing
  that, per §2.
* Describing any of this as predicting whether a drug is safe in a person. It is a ranking of 12
  drugs whose risk categories were already known and published before the model ran.
