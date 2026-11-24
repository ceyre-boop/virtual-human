# Attempts log: every candidate fix tried (count goes in any write-up)

A candidate = one distinct model structure or parameter set scored against any held-out item. Optimiser starts inside one fit count as one candidate.

| # | Candidate | What changed | Where recorded |
|---|---|---|---|
| 1 | Beard 2005 | none (as published) | MODEL_SELECTION.md, README |
| 2 | Wu 2007 (published CellML) | ported | MODEL_SELECTION.md |
| 3 | Wu 2007 + J_ANT exponent patch | one exponent in the source CellML | MODEL_SELECTION.md |
| 4 | Wu 2007 patched + 5-parameter refit | X_Hle, X_C4, X_ANT, X_mdh, X_C3 multipliers, 4 optimiser starts, FIT_PLAN.md | FIT_RESULTS.md |
| 5 | Collins 2016 | none (Octave, as published) | predictions/collins2016_reality_check.json |

Candidates tried: **5**. Held-out items looked at so far: P50 (clean, spent), Complex IV threshold (contaminated), Rossignol 1999/2000 heart items (9 clean, spent, scored for candidates 1, 3, 4), round 2 items (reference_only).
Reproduction (not a new candidate): the FIT_PLAN refit re-run on 2026-10-31; see FIT_RESULTS.md.


## 2026-11-06 (no new candidate; count stays 5)
- Analysis only, no model change: Tepp 2011 items promoted to clean (full text read), enzyme-activity constraint analysis (ENZYME_ACTIVITY_PLAN.md decision rule NOT MET, so no refit), Pi-carrier condition check (`scripts/pi_condition_check.py`), identifiability and physics tests. Structural fixes for the Pi carrier and `p_A` are listed in `predictions/finding.md`, not implemented.


## 2026-11-11 (no new candidate; count stays 5)
- **Correction check, Tepp 2011 Table 2.** Dr. Beard read the Pi-carrier FCC as 0.064 and the rotenone value as below 0.19; we had used 0.20 and 0.19. Table 2 was re-extracted from the thesis scan (Publication V, reprint page 167, rendered at 300 dpi and read by eye, not by OCR). Column 1 (isolated heart mitochondria, ADP activation) reads: rotenone 0.19 +/- 0.07, antimycin 0.06 +/- 0.03, NaCN 0.18 +/- 0.07, CAT 0.11 +/- 0.02, oligomycin 0.01 +/- 0.01, mersalyl 0.20 +/- 0.06, sum 0.75 +/- 0.26. These match what we had; no number changed. The 0.064 is not in Table 2 (any of its three columns). **Follow-up 2026-11-11: found.** Table 3 of the same paper (permeabilized rat-heart cardiomyocytes, not isolated mitochondria), column 'ADP activation' (2 mM ADP, MtCK not activated), row Pi carrier / mersalyl: 0.064 +/- 0.04. Its 'Cr activation' column gives 0.06 +/- 0.05. So Beard read the cardiomyocyte Table 3, not the isolated-mitochondria Table 2; our column-1 value (Table 2, isolated mitochondria, 0.20 +/- 0.06) is unchanged. For rotenone, Table 3 reads 0.20 +/- 0.04 (ADP activation) and 0.64 +/- 0.03 (Cr activation); no value below 0.19 was found in Table 2 or Table 3 of the scan.
- **Data admission rule** (test data only from preps with RCR >= 10): the six Tepp items are now `reference_only` in `verifier/data/heldout.yaml` (Tepp RCR >= 6). They no longer count toward Gate 1.
- **Pi-carrier structural-gap claim withdrawn** from `predictions/finding.md` pending re-verification; its only evidence was the Tepp value, now reference-only and disputed.

## 2026-11-13 — Rossignol PDF check (no scoring)
- Looked in ~/Downloads for Rossignol 1999 (JBC 274:33426) and Rossignol 2000 (Biochem J 347:45). Not present. No curve admitted, nothing scored. Gate 1 verdict unchanged: CANNOT_VERIFY for every engine.
- Stamp/usable() rewired to read the Gate 1 titration verdict instead of the 6/6 sanity screen. Not a model attempt; no parameters touched.

## 2026-11-13 — Harness extension (no scoring; count unchanged)
- Rossignol 1999 and 2000 read from PDF: heart RCR 5.1 +/- 1.2, both rejected (TITRATION_DATA.md, committed 1355cdf before any scoring).
- collins2016 (upstream 3ecca6b) and the new Beard-lab model (de0d991) added to the titration harness via a fixed Octave activity grid; mapping in MODELS.md. Synthetic-curve plumbing check only (invented curve, kept out of the repo). 6 grid solves hung and were recorded as holes.
- Harness speed-up: exact on-disk memo plus parallel pre-solve and fits. Nothing approximated for the Python engines.

## 2026-11-13 (later) — Harness method amendment (no scoring; count unchanged)
- Pre-solved curve per step with held-out accuracy check; Octave warm starts with warm/cold multistability check. Synthetic-only verification (invented curve, kept out of the repo). Collins C1/C3/F1/ANT flagged (C3 likely bistable), cold re-solve deferred; Octave C4 grids fail the accuracy check at a = 0.6, levels queued.

## 2026-11-23 — Complex IV grid levels (no scoring; count unchanged)
- Harness numerics only, no model or parameter change: levels 0.85 / 0.65 / 0.55 added for step C4 (`curve_grid.STEP_LEVELS`, protocol amendment item 6). Octave warm chains for the new Beard-lab model and Collins 2016 (2 workers, logs in `predictions/titration_grid/chainlogs/*_C4_levels_2026-11-23.log`); Python C4 grids filled the same levels.
- C4 accuracy check: new Beard-lab model 1.03e-3 -> 1.86e-4, Collins 2.5e-3 -> 1.80e-4 (limit 1e-3). Both now usable for C4; Python C4 checks unchanged. 0 admitted curves, every engine CANNOT_VERIFY.

## 2026-11-23 — Test scrutiny (no scoring; count unchanged)
- Model-vs-model synthetic analysis of the titration test (`TEST_SCRUTINY_PLAN.md` committed first; `TEST_SCRUTINY.md`). No measured data read, no model parameter changed, so no candidate.
- Run 1 found a fitter artifact (Kd window excluded the true Kd of thresholded models); protocol amendment 7 widens it. Run 2: D2 pass mark kept, D3 binding law not triggered (open risk at E/K = 100), D4 harmless.
- Finding: with Kd free, hyperbolic reserve is absorbed into Kd; cyanide separates no model pair. Protocol sentence corrected; paired-curve scoring written as proposed amendment 8 (not active).

## 2026-11-23 (evening) — Test scrutiny run 3 (no scoring; count unchanged)
- Independent read-only review of runs 1-2 found numerical limits behind some separations (Python tails unfinished at 1e-6, unprobed complex III cliff, capped K in the exploration). Deviation 2 logged and committed before run 3; protocol amendment 9 (tails to 1e-10 for Python engines, complex III levels 0.013/0.011 and check 0.012).
- Run 3: 2 of 32 model pairs separate with Kd free; paired curves 26 of 32. D2-D4 not triggered.
- New Beard-lab model complex III flagged for multistability (warm 0.646 vs cold 0.065 at a = 0.013). No model parameter touched.

## 2026-11-24 — Cold re-solves finished; scrutiny final numbers (no scoring; count unchanged)
- Collins F1 and ANT cold-only (usable); Collins C1, C3 and new Beard-lab C3 keep cold-timeout holes after one retry (CANNOT_VERIFY).
- Scrutiny rerun with the same code, rules and seed, Collins F1/ANT added: 2 of 44 pairs separate with Kd free, 34 of 44 with paired curves; D2-D4 not triggered. No model parameter touched.
