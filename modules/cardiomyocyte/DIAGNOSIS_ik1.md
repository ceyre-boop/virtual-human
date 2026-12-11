# Diagnosis: gate `t2_ik1_block`

**Verdict: model property.** The gate stays **FAIL** on the scoreboard with its numbers. No model
parameter was changed, no protocol was changed, and no gate criterion was edited.

Diagnosed 2026-12-11. Reproduce with `uv run python scripts/diagnose_ik1.py` — that script changes
nothing and prints every number below.

## What the gate asked, and what happened

`gates/gates.yaml` → `t2_ik1_block`:

* **what:** 90% IK1 block (BaCl2 100 uM) prolongs APD90 and depolarizes the resting potential
* **criterion:** `apd90` longer than control, **and** `v_rest` depolarized (less negative) than control
* **source as locked:** "ORd 2011, Methods and Figure 8A, N = 5 hearts; Discussion on IK1 and resting voltage"

Scored at CL = 1000 ms, endo:

| | control | 90% IK1 block | delta |
|---|---|---|---|
| APD90 | 268.014 ms | 306.712 ms | **+38.698 ms** — criterion met |
| `v_rest` (paced, pre-stimulus) | −88.002 mV | −89.117 mV | **−1.114 mV** — criterion not met, wrong sign |
| beats to steady state | 425 | 433 | |

The APD half passes. The resting-potential half fails, and fails in the opposite direction to the
one the criterion demanded.

## 1. Does the block scale the right conductance?

Yes, and only that one. `BLOCK_TARGETS["IK1"] = "GK1_b"`, the inward-rectifier conductance.

```
GK1_b: 0.1908 -> 0.019080   (x0.100000)
constants that moved: 1 of 93
```

One of 93 published constants moves, it is the IK1 conductance, and it moves by exactly the
requested factor. This is not a mis-targeted block.

## 2. Is it an artefact of the paced protocol?

No. The number the gate scores, `v_rest`, is read as the voltage entering the next stimulus of a
paced steady state (`cardiomyocyte.py:240`) — strictly that is a *diastolic* potential, not a
resting potential, and that was the first suspicion. So the measurement was repeated properly: the
stimulus was switched off (`amp = 0`, an override of the protocol, not an edit to a published
parameter) and each cell was left quiescent for 60 s from its own paced steady state.

| | control | 90% IK1 block | delta |
|---|---|---|---|
| v after 1 s quiescence | −88.020 mV | −89.396 mV | −1.376 mV |
| v after 10 s | −88.009 mV | −89.228 mV | −1.219 mV |
| v after 60 s | −88.056 mV | −88.876 mV | **−0.820 mV** |

The true, quiescent resting potential is also **more negative** with IK1 blocked. Repeating it with
both cells started from the *identical* (control) ionic state gives −0.829 mV, the same answer. The
sign does not come from the pacing protocol. It is smaller when unpaced (−0.8 mV instead of
−1.1 mV), so the paced protocol exaggerates the effect, but it does not create it.

## 3. Is it a shifted ionic steady state (a moved E_K)?

No. This was the second suspicion — block IK1, lose K⁺ efflux, let 400+ beats resettle `[K+]i`,
and E_K moves. It does not:

| | control | 90% IK1 block | delta |
|---|---|---|---|
| `[K+]i` | 144.6677 mM | 144.6761 mM | +0.0084 mM |
| `[Na+]i` | 7.2560 mM | 7.2470 mM | −0.0090 mM |
| `[K+]o` | 5.4000 mM | 5.4000 mM | fixed port |
| E_K = (RT/F)·ln([K+]o/[K+]i) | −87.831 mV | −87.833 mV | **−0.002 mV** |

E_K is unmoved to two decimal places. `[K+]o` is a fixed port in this model — ORd's own Discussion
says its simulations represent "an isolated myocyte in a large bath" with `[K+]o` constant — so
there is no extracellular K⁺ accumulation to depolarize anything.

## 4. Why the model does this

Because in ORd the resting potential sits **below** E_K, so at rest IK1 carries *inward* current,
and removing it hyperpolarizes. Membrane currents at the quiescent resting potential (µA/µF,
outward positive):

| current | control | 90% IK1 block |
|---|---|---|
| INaK | **+0.09571** | +0.09469 |
| IK1 | **−0.03045** | −0.02444 |
| INaCa_i | −0.02032 | −0.02037 |
| ICab | −0.01954 | −0.01978 |
| INab | −0.01730 | −0.01749 |
| IKr | −0.00061 | −0.00468 |
| sum | +0.00010 | +0.00100 |

The electrogenic Na/K pump (3 Na⁺ out for 2 K⁺ in) is by far the largest resting current and it is
outward, +0.096 µA/µF. It pumps the cell to −88.00 mV, which is 0.17 mV *negative* of E_K
(−87.83 mV). Sitting negative of E_K means the K⁺ driving force is inward, so IK1 — the dominant
resting K⁺ conductance — supplies **inward** current (−0.030 µA/µF), and is one of the inward
currents balancing the pump. Remove 90% of it and the remaining inward currents cannot hold the
balance; the net outward current roughly doubles (+0.0001 → +0.0010 µA/µF) and the cell settles
further from E_K, i.e. more negative, until the smaller residual conductance restores balance.

So the direction is not a bug anywhere in this layer. It is the arithmetic of a cell whose resting
potential is set by an electrogenic pump against a large inward-rectifier conductance, with V
negative of E_K. In a real myocyte, resting potential sits *positive* of E_K (held there by inward
background Na⁺ leak), and then reducing the clamping K⁺ conductance moves V further positive —
depolarization. ORd puts the resting potential on the other side of E_K, and the sign of the
IK1-block effect follows.

## 5. What the ORd paper actually says — and a disclosure about this gate

The paper was read in full at
https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1002061 (PMC is
reCAPTCHA-blocked and was not used). What it contains:

* **The 90% block and the dose are confirmed.** Methods, "Tissue Preparation": `BaCl2 100` (µM) in
  the tissue experiments, and *"90% IKs, ICaL, IK1, RyR, and late INa"* in simulation.
* **N = 5 hearts for IK1** — by position in the Figure 8A caption, *"N = 140, 5, 5, 5, 5, 4, and 4
  hearts"*, panels ordered control, IKr, IKs, ICaL, IK1, RyR, late INa. The caption does not spell
  out "IK1: N = 5"; this is read from the order.
* **No APD90 number for IK1 block anywhere in the text.** The result appears only as a graph in
  Figure 8A. The text's only statement is the generic one covering all blockers, that simulations
  fell within the experimental error bars.
* **Nothing at all about what IK1 block does to the resting potential.** Not stated.
* **No mV value for the model's or the experiment's resting potential in the text.** The comparison
  is graphical only (Figure 6B, "N = 32 from 32 hearts"), with Methods noting *"Resting voltage was
  measured immediately prior to each paced beat"* — which, for what it is worth, is exactly how
  this layer measures `v_rest`.
* **No report of any effect of IK1 block on `[K+]i` or `[Na+]i`.**

**Disclosure, recorded and not acted on.** The gate's locked source line cites a "Discussion on IK1
and resting voltage". The sentence it refers to says that increasing IK1 *"depolarizes resting
voltage and reduces excitability"* — but that passage is about IK1 **rising** because of
extracellular K⁺ accumulation, not about IK1 being **blocked**, and it is in the context of rate
dependence. It does not support the criterion that was locked. The resting-potential half of this
gate therefore rests on general electrophysiological expectation, which is a reasonable thing to
expect but is not a number admitted under `data/README.md`, and is not what the cited source says.

That stays a disclosure. It is **not** grounds to edit the criterion: `CLAUDE.md` forbids designing
a fix from a test item, and a criterion relaxed after seeing the result it fails would be worthless.
The gate stays FAIL as scored. What is needed to score this honestly is a real dataset — a
measured human ventricular resting potential under Ba²⁺ or IK1 block, from a table, admitted before
scoring. It is not in the ORd paper, whose Figures 6B and 8A carry the only relevant numbers and
carry them as graphs with no table, and digitizing them by eye is forbidden.

## Known limitation, as recorded

**In this model, 90% IK1 block hyperpolarizes the resting potential by about 0.8 mV (quiescent) to
1.1 mV (paced) instead of depolarizing it**, because ORd's resting potential sits ~0.17 mV negative
of E_K, held there by the electrogenic Na/K pump, so IK1 is an inward current at rest. APD90
prolongation under IK1 block (+38.7 ms) is in the right direction. Anything built on top of this
layer that depends on the sign of a resting-potential change under IK1 block — hyperkalaemia,
Andersen-Tawil / KCNJ2 variants, Ba²⁺ exposure, ischaemic K⁺ accumulation — inherits this and must
not trust it. `t2_ik1_block` stays on the scoreboard as a failure.

## Wanted, to close this properly

1. A measured human ventricular resting membrane potential with and without IK1 block (Ba²⁺), **in
   a table**, meeting `data/README.md`'s admission rule. ORd's own Figure 6B/8A will not do.
2. Nothing else. There is no code change to make here.
