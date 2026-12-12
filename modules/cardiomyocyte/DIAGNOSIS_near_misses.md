# Diagnosis: the two C1 near-misses

Gates `t1_biomarkers_passini278` (peak voltage 40.015 mV against a 39.6 mV ceiling, +0.415 mV) and
`t2_iks_block` (ΔAPD90 +15.302 ms against a "< 15 ms" bound, +0.302 ms).

Run `uv run python scripts/diagnose_near_misses.py`. It changes no parameter, no protocol and no
criterion; it only measures. Date 2026-12-12.

**Both gates stay FAIL.** Neither verdict below is a reason to move a bound, and no bound was moved.
What follows is the reason each one cannot be settled at this layer, which is a more useful result
than the 0.4 mV and 0.3 mV misses themselves.

---

## 1. `t1_biomarkers_passini278` — the comparison is not between like things

### 1a. The gate cited the wrong authors

Fixed in its own commit (`830382e`), criteria untouched. Front Physiol 2017;8:278 is **Britton OJ,
Bueno-Orovio A, Virág L, Varró A, Rodriguez B**, "The Electrogenic Na+/K+ Pump Is a Key Determinant
of Repolarization Abnormality Susceptibility in Human Ventricular Cardiomyocytes", not Passini et al.
The bounds themselves are Britton's and were transcribed correctly. The gate `id` keeps the misnomer
on purpose: it is the key the already-published result is filed under.

While checking it, the sibling gate turned out to rest on the same data. Passini et al.,
Front Physiol 2017;8:668, says of its own Table S1 ranges that it kept
"only the AP models exhibiting a phenotype in agreement with human experimental data from undiseased
hearts (Britton et al., 2017)". So **both** biomarker gates trace back to Britton's one data set.
`t1_biomarkers_passini668` PASS and `t1_biomarkers_passini278` FAIL are not two independent checks;
they are a wide and a narrow reading of the same 62 recordings.

### 1b. Those recordings are tissue, and this layer is one cell

Britton's Methods: "Experimental recordings of human AP were obtained as described in O'Hara et al.
(2011) from human right ventricular trabeculae and papillary tissue preparations of <2 cm in
diameter, dissected from non-failing human hearts, perfused and paced at 1 Hz", and, explicitly,
"Small tissue preparations, rather than isolated cells, were used". 62 experiments, 37 hearts. The
same data set produces the Table S2 ranges this gate scores against.

A myocyte in a multicellular preparation is electrically loaded by its neighbours, which draw
current during the upstroke and blunt the peak. An isolated cell has no such load and overshoots
higher. **The direction of our failure is the direction that mismatch predicts**, so the 0.415 mV
is not evidence about the model.

Corroboration from the same paper, which is the strongest single number here: Britton ran baseline
ORd themselves and report it "has a slightly higher peak membrane potential (45.6 mV) than the
highest values seen in our data (39.6 mV)". **The authors who defined this ceiling documented this
model exceeding it by 6.0 mV.** Our run exceeds it by 0.4 mV. Our conversion sits closer to their
experimental data than their own report of the same model does.

### 1c. The bound cannot be pinned to a protocol, because the protocol is unpublished

Britton's main text defers the simulation protocol to its Supplementary Material, which could not be
retrieved (the article page carries no file URL; no CAPTCHA or paywall was bypassed — root
`CLAUDE.md`). So the stimulus behind the 39.6 mV is unknown. Peak voltage is strongly
stimulus-dependent, and this is the part worth looking at. All at CL = 1000 ms, endo, steady state:

| amp (µA/µF) | dur (ms) | v_peak (mV) | vs 39.6 ceiling | apd90 (ms) | dvdt_max |
|---|---|---|---|---|---|
| −40 | 0.5 | −68.556 | −108.156 | 0.010 | 40.0 |
| −60 | 0.5 | 36.722 | **−2.878** | 269.712 | 70.0 |
| **−80** | **0.5** | **40.015** | **+0.415** | **268.014** | **256.3** |
| −100 | 0.5 | 42.112 | +2.512 | 266.108 | 313.2 |
| −120 | 0.5 | 43.071 | +3.471 | 265.692 | 331.3 |
| −80 | 1.0 | 46.478 | +6.878 | 262.443 | 355.2 |
| −80 | 2.0 | 120.272 | +80.672 | 237.036 | 365.5 |
| −40 | 2.0 | 49.575 | +9.975 | 258.930 | 255.9 |

−80 µA/µF for 0.5 ms is **ORd's own published stimulus**, read from the model constants, and it is
what this layer uses and keeps. At −40/0.5 the cell does not fire at all (apd90 0.010 ms), which is
the sanity check that the sweep is doing what it claims.

Read the middle rows: plausible stimuli that all produce a normal action potential span
36.7 → 46.5 mV, a range of 9.8 mV. **The 0.415 mV miss is 4% of the spread caused by a protocol
parameter the source paper does not report.** A weaker stimulus would pass this gate. That is
exactly why the stimulus is not being changed: picking −60 µA/µF after seeing which way the gate
failed is designing a fix from a test item, and it would also break `t1_dvdt_max`, which passes at
256.3 mV/ms against an experimental 234 ± 28 and would read 70.0 mV/ms at −60.

Cell type, for scale only — the gate scores endo and stays endo, because Britton's data is
endocardial ("recorded from endocardial tissue in the right ventricle"):
endo 40.015, epi 35.284, M 40.436 mV.

### Verdict: **not decidable at this layer.** Gate stays FAIL.

Not "model property", not "protocol bug". The gate as written compares an isolated-cell peak voltage
against a tissue-measured ceiling whose own stimulus is unpublished, and the quantity is sensitive to
that stimulus at ten times the size of the miss. Settling it needs one of:

* **layer T1 (tissue)** — the same comparison run on a multicellular preparation, which is the
  honest like-for-like test and is already on `ROADMAP.md`; or
* Britton's Supplementary Material, if it becomes retrievable, which would fix the protocol and
  confirm or refute the 13 bounds that have not been re-verified (including the 7.3 mV floor).

Thirteen of the fourteen bounds in this gate's criterion remain as first transcribed and
unverified against the table. Only 39.6 mV is confirmed, from Britton's Results text.

---

## 2. `t2_iks_block` — the bound is prose about a figure, and the tissue argument is weaker here

### 2a. Same single-cell-versus-tissue mismatch

ORd's sentence, verbatim, is the whole basis of the bound: "In ORd, the role of IKs was validated
using small tissue preparations, where selective IKs block prolonged APD, but only very modestly
under basal conditions (no β-adrenergic stimulation, <15 milliseconds in experiments and simulations
at CL = 1000 ms, Figure 8)." Experimental drug HMR-1556 1 µM, simulated here as 90% IKs block.

Measured, CL = 1000 ms, steady state, 90% IKs block:

| celltype | control apd90 | IKs-block apd90 | ΔAPD90 (ms) | vs the 15 ms bound |
|---|---|---|---|---|
| **endo** | 268.014 | 283.315 | **+15.302** | **+0.302** |
| epi | 227.381 | 238.384 | +11.003 | −3.997 |
| M | 327.943 | 353.415 | +25.473 | +10.473 |

The gate scores endo and stays endo: ORd's own context for that sentence is endocardial
("Measurements of undiseased human endo APs were performed in small tissue preparations (1–3 gram
pieces)"). Cell type is not a menu to pick from after seeing the result.

### 2b. But ORd says "and simulations", which blunts that argument

This is the part a careful reader should push on, and it is why this verdict is not simply the same
as §1. The sentence claims < 15 ms **in simulations as well as experiments** — and ORd's simulations
are of this same model. If their simulated value was under 15 ms and ours is 15.302 ms, the
single-cell-versus-tissue mismatch does not explain the gap; something about the protocol does.

Three candidates, none of which can be settled from what is published:

1. **Their simulated number is never printed.** It is in Figure 8 and nowhere in the text or the
   tables (searched). The "<15" is a prose summary of a figure, so there is no published value to
   compare 15.302 against — only an inequality stated to one significant figure. Digitizing Figure 8
   by eye is forbidden (root `CLAUDE.md`), so this stays unresolved rather than being guessed at.
2. **Stimulus.** As §1c shows, this model's output moves with a stimulus ORd states only in its
   supplementary equations (Text S1, not fetched). The published constants give −80 µA/µF for
   0.5 ms, which is what is used.
3. **How "90% block" maps to 1 µM HMR-1556.** The gate chose 90% as a stand-in for a selective
   blocker at a saturating dose. ORd does not state the fraction it simulated. A smaller fraction
   would give a smaller ΔAPD90, and choosing one now would be designing a fix from a test item.

### Verdict: **not decidable as written.** Gate stays FAIL.

The criterion asks whether a number is below a bound that its source never states numerically, using
a block fraction the source never states either, in a preparation (one cell) that is not the one the
bound was measured in (tissue). +15.302 against "< 15" is inside the resolution of the sentence the
bound came from. That makes the gate a bad gate, not the model wrong — and a bad gate that has
already been scored stays on the board as FAIL. It is not rewritten, because rewriting a criterion
after seeing the number it failed on is the one move that would make the whole scoreboard worthless.

What would settle it: the ΔAPD90 from ORd's Figure 8 if a machine-readable source for it appears, or
layer T1, where "small tissue preparations" is something this repo can actually simulate.

---

## What these two have in common, and why it matters more than either gate

Three of the sixteen C1 gates — `t1_biomarkers_passini668` (PASS),
`t1_biomarkers_passini278` (FAIL) and `t2_iks_block` (FAIL) — score **one isolated myocyte** against
data recorded in **multicellular tissue preparations**. That is not a coincidence: human ventricular
AP data is overwhelmingly tissue data, because isolated undiseased human myocytes are close to
unobtainable. ORd itself was validated that way.

So one of the two tiers of this layer's gates has a systematic ceiling on how hard it can press, and
a near-miss against tissue data is close to uninformative in either direction. **The PASS at
`t1_biomarkers_passini668` is weakened by exactly the same fact as the two FAILs** — it is not a
clean pass that two unlucky gates are spoiling. It is worth saying plainly that this cuts against the
repo's own scoreboard: 11/16 is a count of gates, not a measure of agreement, and three of those
gates are measuring something other than what they claim.

The useful consequence is a priority, not a repair: **gate T1 (tissue) is what makes these three
gates mean anything**, and it is worth more than a fourth cell-level drug gate. Recorded in
`NEXT.md` and `ROADMAP.md` rather than acted on here, per the scope rule in `CLAUDE.md`.

## Not done here

* Britton's and ORd's supplementary files were not retrieved; both are the single thing that would
  firm up these verdicts. Nothing was bypassed to try.
* The 13 unverified bounds in `t1_biomarkers_passini278` were left as transcribed, not re-derived.
* No criterion, parameter, stimulus, cell type or block fraction was changed by this diagnosis.
