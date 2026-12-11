# virtual-human — session brief

A human body model built one layer at a time. Each layer is a published, machine-readable model,
imported rather than hand-typed, wrapped in the same contract ([CONTRACT.md](CONTRACT.md)), and
graded PASS/FAIL against published data. Read [ROADMAP.md](ROADMAP.md) for where the work is.

Each layer under `modules/` is a self-contained uv project with its own `README.md` scoreboard,
`PROVENANCE.md`, tests and gates. `modules/mitochondria/CLAUDE.md` is that layer's own brief and
still governs work inside it. `core/` holds the contract, units, the solver wrapper and coupling;
`validation/` holds locked re-derivation cases; `data/` holds the admission rule.

## Gate status

| Gate | What | Status |
|---|---|---|
| M0 | mitochondrion ported behind the contract, no number changed | **PASS** 2026-12-10 |
| C1 | cardiomyocyte, 16 locked gates | **11 PASS, 5 FAIL** 2026-12-10 |
| C2 | mitochondrion inside the heart cell | coupling built and null-tested, **not load-bearing** |

**Gate 1 of the mitochondrion layer is blocked, not passed**, and that is the most important fact
in this repo. The raw inhibitor-titration test has never run on real data, because no dataset
meeting its admission rule (isolated mitochondria, RCR >= 10) has been obtained; wanted papers
are listed in `modules/mitochondria/PAPERS_NEEDED.md`. Every mitochondrial result is stamped
`UNCALIBRATED`. The layer's own `TEST_SCRUTINY.md` adds that with the binding constant free, the
test separates only 2 of 44 model pairs. Dr. Beard was followed up with about data; nothing
admissible has arrived. Do not describe the mitochondrion model as validated.

## CONFIDENTIAL — applies to this whole repository

Dr. Beard's unpublished paper (in review) lives in `~/private/beard/`, outside the repo. It never
enters the repo, a commit message, or any output that leaves this machine: no quotes, no summaries.
Public text may say only: "new Beard-lab model (code: github.com/beards-lab/mitochondrial-carb-tca-oxphos)".

## Rules (non-negotiable)

- **Lock criteria before scoring.** Gate files, predictions and admitted lists are committed before
  they meet data. If a tolerance was chosen after a number was seen, the gate says so in a
  `disclosure:` field. No exceptions, and no quiet edits to a locked file — a formatting fix to one
  gets its own commit that proves no criterion changed.
- **Never design a fix from a test item.** A failing gate is a result. It stays on the scoreboard
  with its numbers.
- **No parameter is altered to make a test pass.** Drug block and genetic variants are scale factors
  on published parameters, applied through `set_activity`, never edits to the published values.
- **Equations come from the published model file**, converted by a tool, with the source file
  checksummed in the layer's `PROVENANCE.md` — fetched by URL against that checksum where its
  licence does not clearly permit redistribution, vendored where it does. Hand-typed equations are how typos get in.
- **Never bypass CAPTCHAs, paywalls or bot checks.** Blocked source: log it (`PROVENANCE.md` or
  `BLOCKED.md`), skip it, continue. Never digitize a figure by eye and present it as data.
- **Never say "cure".** The model re-derives, reproduces, or predicts. Nothing here has cured anyone.
- **Say what was skipped.** Skipped points and unavailable comparisons are counted on the scoreboard,
  not omitted from it.
- **A layer that fails its gates blocks the layer above it.** `scripts/run_all.py` enforces this
  order.
- **Each session ends at its stated scope. Extra ideas go in `NEXT.md`, not in code.** A session
  that was asked for four things delivers four things; the fifth good idea is written down for the
  next one. Time left over is not permission to widen the scope.

## Machine limit

**Max 2 parallel Octave/Python solver workers.** The Mac overheats above that (2026-11-13).
`modules/cardiomyocyte/scripts/run_gates.py` sets `WORKERS = 2` for this reason. Pause long jobs
(SIGSTOP) rather than kill them, and state an ETA before starting one.

Rough costs: one cardiomyocyte steady state is 200-600 paced beats, about 80 s at CL = 1000 ms and
proportionally longer at slower pacing; a full gate run is 26 of them, about 20-30 minutes on two
workers, then seconds once `cache/steady/` is warm. One Octave mitochondrion state-3 solve is about
50 s warm-started, about 140 s cold.
