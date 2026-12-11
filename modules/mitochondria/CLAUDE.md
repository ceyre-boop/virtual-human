# Mitochondrion layer — session brief (auto-loaded)

> **Scope.** This file governs work on the mitochondrion layer only. It came in with this layer's
> 71 commits of history from the `Mitochondria-` repo, which is now `modules/mitochondria/` of
> `virtual-human`; see `../../README.md` and `../../ROADMAP.md`. The repo-wide rules are in
> `../../CLAUDE.md` and the module contract in `../../CONTRACT.md`.
>
> The gate ladder and the "one gate at a time, no Gate 2+ work" rule below are about **this layer's**
> own ladder towards a Complex I deficiency prediction. They do not stop work on the layers above it,
> which have their own gates. What does stop a layer above is a FAIL here: `scripts/run_all.py` will
> not grade the cardiomyocyte layer if these tests fail.

## Goal
Take one mitochondrial disease (Complex I deficiency) from a validated model to a lab-tested **prediction**, up a gated ladder. Nothing from a later gate is built until the current gate passes on data the model never saw.
1. **Engine: raw inhibitor-titration test (CURRENT GATE).** `TITRATION_PROTOCOL.md` + its 2026-11-13 amendment. Data admission: isolated mitochondria with **RCR >= 10**.
2–3. Disease shows up like real patients; the succinate bypass is rediscovered.
4. Treatment lever + compound matcher + preprint.
5. A lab tests the top prediction in cells.

## On session start
1. Read `NEXT.md` (first task), then `MODELS.md` (mapping, grid status) and `TITRATION_DATA.md` (admission record).
2. Check `~/Downloads/mito-papers/` for new PDFs. If present, screen them against the `TITRATION_DATA.md` admission rules, **commit the admitted list BEFORE scoring**, then run the titration test (2 workers max). Wanted papers: `PAPERS_NEEDED.md`.

## Engine status (2026-11-23, evening). No admitted data, so every engine is CANNOT_VERIFY.
| Engine | Ready to score | Not ready |
|---|---|---|
| beard2005 (Python) | all 5 steps | — |
| wu2007 (Python) | all 5 steps | — |
| new Beard-lab model (Octave, de0d991) | C1, C4, F1, ANT | C3: bistable near 1.3% activity (warm 0.646 vs cold 0.065); cold-only grid timed out at 0.6 and 0.5 twice |
| collins2016 (Octave, upstream 3ecca6b) | C4, F1, ANT (F1 and ANT cold-only, 2026-11-23) | C1: 5 cold levels timed out twice (0.7 0.5 0.14 0.1 0.07); C3: bistable (warm vs cold 0.74), 6 cold levels timed out twice |
Run: `uv run python scripts/titration_test.py` (grid mode, about 1 s once curves exist); `TITRATION_MODE=direct` is the reference mode. Synthetic checks go through `TITRATION_DATA` / `TITRATION_OUT` env, never the real files.

## Rules (non-negotiable)
- Lock held-out data before scoring; commit predictions, plans and admitted lists before they meet data.
- Never design a fix from a test item.
- Log every attempt in `predictions/attempts.md`; the count goes into any write-up.
- Never bypass CAPTCHAs, paywalls or bot checks. Blocked source: log it in `BLOCKED.md`, skip, continue.
- Never say "cure". Predictions only.
- One gate at a time. No Gate 2+ work.
- Curation, if needed: authors' published equations only, each cited, engine labelled "curated".

## CONFIDENTIAL
Dr. Beard's unpublished paper (in review) lives in `~/private/beard/`, outside the repo. It never enters the repo, a commit message, or any output that leaves this machine: no quotes, no summaries. Public text may say only: "new Beard-lab model (code: github.com/beards-lab/mitochondrial-carb-tca-oxphos)".

## Machine limit
**Max 2 parallel Octave/Python workers.** The Mac overheats above that (2026-11-13). One Octave state-3 solve is about 50 s warm-started, about 140 s cold. Pause long jobs (SIGSTOP) rather than kill them, and state an ETA before starting one.

## Status
- Dr. Beard was emailed Fri 2026-11-13 asking for raw isolated-heart inhibitor titrations. Still no reply on Mon 2026-11-23. **Colin's call (2026-11-23): no follow-up yet.** First do everything possible with what we already have (scrutinise our own tests, analyse results, more iterations), then send one email with the findings and a specific ask. Not a search for more free data.
- Test scrutiny done 2026-11-23 (`TEST_SCRUTINY.md`, run 3 after an independent review): with Kd free the test separates 2 of 44 model pairs; paired curves (respiration + the target's own activity per dose) would separate 34. Protocol amendments 7 (Kd window) and 9 (tails to 1e-10, complex III cliff levels) active; amendment 8 (paired curves) proposed, NOT active, pending Dr. Beard's view.
