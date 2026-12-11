# Roadmap: disease pipeline

Goal: a pipeline that turns a disease into a validated simulation on a virtual population and screens real treatments on it. Prove it end-to-end on one mitochondrial disease (Complex I deficiency), then reuse it for the next. A phase starts only after the previous gate passes. A gate is a fixed pass/fail rule written before the result is seen; a FAIL is reported as a FAIL.

Design rules:
- **Virtual population, not clones.** The model is deterministic, so identical copies pass or fail together. Each virtual mitochondrion gets its own enzyme levels and disease severity, drawn from measured ranges.
- **N = 1000.** Thirty of thirty cured only shows >= 88% at 95% confidence. A disease counts as cured when the lower 95% confidence bound of the cured fraction is >= 95%.
- **Real mechanisms only.** Treatments come from `interventions/*.yaml`. Each entry has a mechanism, the model parameter it moves, literature bounds on the effect, and a source. The search never sets the broken parameter back to normal.
- **Coverage first.** The model can only get sick where it has parts. Step one is a coverage map, not hundreds of simulations.
- **Positive control.** Rediscover a known treatment before trusting new ones.
- **Claims.** Predictions, never cures.

| Phase | What | Gate | Status |
|---|---|---|---|
| P0 | Threshold blind test (Complex I / IV titration in state 3, rat heart) | Prediction committed and scored | Committed `5fdfa5e`. Complex IV scored FAIL; Complex I unscored (no numeric value reachable). Gate met for Complex IV only; Complex I scoring pending |
| P1 | Disease catalog + coverage report (`catalog/mito_disease_genes.csv`, `catalog/COVERAGE.md`) | Honest coverage numbers | Done: see `catalog/COVERAGE.md` |
| P2 | Virtual population: 1,000 healthy mitochondria, parameters sampled from measured variability. "Normal" = central 95% of their outputs (ATP synthesis, membrane potential, O2 use, NADH redox) | Population mean still passes Tier 1 | Not started |
| P3 | Port Wu et al. 2007 (J Biol Chem 282; TCA cycle + Complex II) with the same Tier 1 / Tier 2 discipline. Build the Complex I deficiency population (residual activity sampled from patient ranges) | A blind-committed disease signature matches patient data | Not started |
| P4 | Treatment screen over `interventions/*.yaml`. Positive control: rediscover the succinate-prodrug bypass of Complex I (Ehinger et al. 2016, Nat Commun 7:12317) within the measured effect. Cure = lower 95% bound of cured fraction >= 95% at N = 1000 | Positive control rediscovered at roughly the measured size | Not started |
| P5 | Preprint: methods, positive control, new predictions, what to test in patient cells | Predictions only, no cure claims | Not started |
| P6 | Next disease = one new disease config through the same pipeline; new modules only when a disease needs them | Config-only run reproduces the pipeline | Not started |

Cells and cancer come after the pipeline is proven.

## Known risks (stated now)
- P0 already failed for Complex IV: the model gives Complex I and IV almost no flux control (90% inhibition leaves >= 99% of state-3 flux; hypotheses in `PREDICTIONS.md`). A Complex I deficiency model that shows no phenotype at realistic residual activity (typically 10-50% of control in patients) would fail the P3 gate. This needs fixing, not tuning to a target, before P3 can pass.
- The model is parameterized on steady state only (see `README.md`), so any kinetic claim is weakly identified.
- Patient Complex I residual-activity ranges and the Ehinger 2016 effect size must be taken from the papers; they are not in the repo yet.

## Gate 3 (parked until Gate 1 passes)
- **Newton restore solver** (`experiments/newton/`, `mito newton`) is built and tested but parked. Gate 1 still fails, so no output of it is a result.
- **No NADH-supply-decrease lever (PDH decrease etc.) will be added.** High NADH is the disease signature; lowering supply would fake a match while starving the cell.
- **Future lever: NADH re-oxidation** (Titov et al. 2016, Science 352:231, LbNOX). Bounds from that paper only, nothing invented.
