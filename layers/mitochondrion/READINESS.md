# Readiness: when is a problem solvable?

Three systems, kept separate:

| System | Folder | Job | May not |
|---|---|---|---|
| Model (the control) | `model/` | Engines (Beard 2005, Wu 2007, Collins 2016) and reality-check gates (`model/gates/`). A model is usable only when all six gate rows pass. | Read the verifier. |
| Experiments | `experiments/` | Virtual patients, environments, interventions, solver, compound matcher, report. Proposes answers. | Import the verifier or read its data (`tests/test_separation.py`). |
| Verifier | `verifier/` | Locked held-out data (`verifier/data/`). Scores only predictions already committed to git. Answers PASS, FAIL or CANNOT_VERIFY. | Import the other two. |

`CANNOT_VERIFY` (no data, data not clean, or data already scored for that model) is the most important answer: it stops the machine from fooling you.

## The six requirements

1. **Numeric finish line**, e.g. 95% of patients (lower 95% bound) back in the healthy range through every stress scenario (`goal:` in `experiments/diseases/*.yaml`; scenarios in `experiments/environment.py`).
2. **A model of the parts involved that passes its reality checks** (`model/gates/reality_check.py`).
3. **Measured data, split in two:** a build set (`model/gates/`) and a locked set (`verifier/data/`).
4. **The disease as a mechanism:** which parts break, how badly, from what source.
5. **A list of real interventions**, each with real limits (`experiments/interventions/*.yaml`).
6. **A real-world test path:** a lab that can check the top prediction in cells (`test_path:` in the disease file).

`bin/mito ready <disease>` checks all six and prints which are missing. For most diseases the missing piece is #3, the data, not the code.

## Status: complex_I_deficiency (wu2007), 2026-10-28

| # | Requirement | Status | What is missing |
|---|---|---|---|
| 1 | Numeric goal | partial | Only `state3_standard` can run; resting, low oxygen and high demand are not implemented. |
| 2 | Validated model parts | **missing** | Wu 2007 passes 3/6 gates and fails the Complex I row (-22.9%, needs below -50%). No gate row tests pdh. |
| 3 | Split data | **missing** | No measurement of this disease in either set. Generic data only: 12 build series, 3 locked observables, 1 still clean (and it was already scored for Beard and Wu). |
| 4 | Disease mechanism | partial | Severity (10-50% residual) is a design range, not patient data. |
| 5 | Intervention list | partial | 3 interventions; none of the bounds comes from a measured effect. |
| 6 | Real-world test path | **missing** | No lab or assay named. |

0 of 6 met. `mito solve` therefore runs only with `--research`, and its output is a research run, not an answer.

## Using the verifier

1. Write the prediction as a JSON file in `verifier/predictions/` (`id`, `engine`, `observable`, `predicted`).
2. Commit it. An untracked or edited file is rejected (`NotCommitted`).
3. `bin/mito verify verifier/predictions/<file>.json` scores it and appends the verdict to `verifier/scores.jsonl`.
4. Add held-out data only to `verifier/data/heldout.yaml`, and only data the model was never fitted to. Mark anything already used `contaminated`.
