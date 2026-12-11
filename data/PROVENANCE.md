# Provenance of every third-party file this repo downloads rather than ships

This is the repo-level record for the four files that are **not committed**: two O'Hara-Rudy 2011
CellML exposures and two FDA CiPA CSVs. They are fetched on demand by
`modules/cardiomyocyte/scripts/fetch_sources.py`, which is the single machine-readable source of
truth for their URLs and MD5s; this file is the human-readable one, and
`modules/cardiomyocyte/tests/test_provenance_matches_manifest.py` fails if the two disagree.

The licence column says what the source page **actually states**, checked on the date given, not
what would be convenient. Where a page states nothing, this file says so.

For the files that *are* committed (the Beard 2005 and Wu 2007 CellML, both CC BY 3.0 Unported),
see [`../ATTRIBUTION.md`](../ATTRIBUTION.md) and `modules/mitochondria/PROVENANCE.md`. For the
admission rule that governs datasets, see [`README.md`](README.md). For the layer-level record of
what each file is used for, see `modules/cardiomyocyte/PROVENANCE.md`.

## The four fetched files

Fetched and checksummed **2026-12-10**; licence wording re-checked **2026-12-11**.

### 1. `modules/cardiomyocyte/src/human/cardiomyocyte/model/ohara_rudy_2011.cellml`

* **URL** https://models.physiomeproject.org/e/71/Ohara_Rudy_2011.cellml
* **MD5** `dd2a89e71b0834c76a7de3bd2b767af7`
* **Licence, as the page states it:** the exposure page states, per model, *"The terms of use/license
  for this work is unspecified."* Separately, the repository's citation page carries a site-wide
  statement that *"All publicly accessible content of the Physiome model repository is licensed to
  the public under the Creative Commons Attribution 3.0 License"*. The pages do not say how the
  per-model "unspecified" and the site-wide CC BY 3.0 relate. **Because the per-model terms are
  unspecified, this repo does not redistribute the file.**
* The `Copyright 2002-2011 Dr Alan Garny` line inside the file is the banner of COR, the tool that
  generated it, and is not a licence on the model. The CellML 1.0 encoding was contributed by
  Steven Niederer, from the Matlab code at rudylab.wustl.edu.
* **Paper** O'Hara T, Virag L, Varro A, Rudy Y, PLoS Comput Biol 2011;7(5):e1002061 (open access).
* **Used for** all 16 C1 gates. This is the exposure the model is generated from.

### 2. `modules/cardiomyocyte/src/human/cardiomyocyte/model/ohara_rudy_2011_exposure639.cellml`

* **URL** https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml
* **MD5** `387b98a85500b55d27e1edc6b62520e4`
* **Licence, as the page states it:** identical wording to exposure e/71 above — per-model terms
  *unspecified*, site-wide CC BY 3.0 statement at
  https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml/license_citation. **Not
  redistributed here.**
* **Used for** gate `t0_exposure_agreement` only: the same model from a second exposure, converted
  independently, to show the conversion is not exposure-specific. The two agree on 41 states and 93
  constants; e/639 adds only `stimStart`.

### 3. `modules/cardiomyocyte/data/cipa/Li2017_IC50.csv`

* **URL** https://raw.githubusercontent.com/FDA/CiPA/539ff80d6616895de5d943e7bfb77b346d195db4/Hill_fitting/data/Li2017_IC50.csv
* **MD5** `e30ee9cd0486dac33a5647375f7196be`
* **Licence, as the repository states it:** github.com/FDA/CiPA carries a **GNU GPL v3** LICENSE
  file, standard unmodified text, with no project-specific copyright line and no "or any later
  version" grant. **Not redistributed here:** committing GPL-3.0 files and publishing this repo
  would bring GPL obligations with it, entangled with whatever licence this repo later chooses.
  This repo distributes no GPL-3.0 code and makes no claim about the GPL's reach.
* **Columns used** IC50 (nM) and Hill coefficient, per drug per current.
* **Paper** Li Z et al., Circ Arrhythm Electrophysiol 2017;10:e004628.
* **FDA disclaimer, repeated because its README asks:** the software was developed by its authors as
  ORISE research fellows at the FDA; the FDA "assumes no responsibility whatsoever for use by other
  parties", and *"the use of this code in no way implies endorsement by the FDA or confers any
  advantage in regulatory decisions."* Nothing in this repo is endorsed by or affiliated with the FDA.

### 4. `modules/cardiomyocyte/data/cipa/CiPA_training_drugs.csv`

* **URL** https://raw.githubusercontent.com/FDA/CiPA/539ff80d6616895de5d943e7bfb77b346d195db4/AP_simulation/data/CiPA_training_drugs.csv
* **MD5** `df335651a0f78041c8c782c672a4712f`
* **Licence** as above: GPL-3.0, not redistributed here.
* **Columns used** free therapeutic plasma Cmax (nM) and torsade risk category (2/1/0).
* **Used for** gates `t2_cipa_separation` and `t2_verapamil_paradox`, and for every drug-block run.

## How the fetch behaves

`fetch_sources.py` downloads a missing file, hashes it, and **writes nothing** if the MD5 does not
match the one recorded above — it deletes and raises instead. There is no fallback to an unverified
copy, because a silently changed upstream file would invalidate every gate scored against it.
`modules/cardiomyocyte/conftest.py` calls `ensure_sources()` once per test session, so the tests
need no extra step. The destination paths are gitignored. Verified from a bare clone with none of
the four files present: `uv sync && uv run pytest -q` → all of the layer's tests pass.

    uv run python scripts/fetch_sources.py          # fetch whatever is missing
    uv run python scripts/fetch_sources.py --check  # report, fetch nothing

## History was deliberately not rewritten

The four files were removed from the working tree and gitignored in commit `aa90861` on
2026-12-11. **Commits before `aa90861` still contain all four files**, and a clone of this
repository therefore still contains those bytes in its object store. That was a deliberate choice,
not an oversight:

* `468b0a3` is cited in `validation/cases/LOCKED.md` as the proof that `gates.yaml` was committed
  before any gate was scored. Rewriting history would change that SHA and destroy the only
  evidence that the criteria were locked first. The lock proof is worth more than a tidy history.
* The same author email addresses are already public in the predecessor repo `Mitochondria-`, whose
  history this repo inherited, so rewriting here would not make them private anyway.

So: this repository does not *distribute* these files going forward — nothing in the current tree
is a copy of them, and nothing in a release or an archive of `HEAD` contains them — but it does not
claim its past commits are clean of them. If a rights holder asks for those objects to be gone,
the answer is to rewrite history and re-record a new lock proof, and that trade-off is a decision
for the repo's owner, not something to do quietly.

## Blocked sources

Logged, skipped, never worked around, per `CLAUDE.md`:

| Source | Why | What was lost |
|---|---|---|
| `pmc.ncbi.nlm.nih.gov` | reCAPTCHA | nothing: the ORd paper is open access at journals.plos.org and was read there |
| `pnas.org` | HTTP 403 | logged in `modules/cardiomyocyte/PROVENANCE.md` |
| ORd 2011 Figures 6B, 7A, 8A | graphs with no accompanying table | the paper's own IK1-block and resting-potential numbers; see `modules/cardiomyocyte/DIAGNOSIS_ik1.md` |
