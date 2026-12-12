# Attribution and licence terms of the third-party material

Every model and dataset in this repo came from someone else. This file records what each one is,
where it came from, and what its terms actually say — checked on 2026-12-10, not assumed. Where a
source states no licence, this file says so rather than guessing.

The original `Mitochondria-` repo had no LICENSE or attribution file to carry over; there was
nothing to keep, so this file is new.

## This repo's own licence: MIT, and what it does not cover

[`LICENSE`](LICENSE) is the MIT License, added 2026-12-12, copyright Colin Eyre. **It covers this
project's own work and nothing else**: the module contract and `core/`, each layer's wrapper code,
scripts, tests, gate criteria and documentation. It is not a licence on anybody else's model or
data, and it cannot be — this project does not hold the rights to grant one.

Three third-party files **are** redistributed here, all three **CC BY 3.0 Unported** and committed
on that basis: `beard_2005.cellml`, `wu_yang_vinnakota_beard_2007.orig.cellml` and the ANT-patched
`wu_yang_vinnakota_beard_2007.cellml` (see the Models section below for the licence wording checked
on each file's own page, and for the attribution CC BY requires). Those three stay under CC BY 3.0;
the MIT grant does not reach them. Anyone reusing them carries the attribution and
indicate-changes conditions with them.

Everything else whose licence did not clearly permit redistribution was removed from git on
2026-12-11 and is now downloaded on demand and checked against a recorded MD5 by
`modules/cardiomyocyte/scripts/fetch_sources.py`, which that layer's `conftest.py` runs once per
test session. From a bare checkout with none of those files present, the layer's tests pass. **No
GPL-3.0 file and neither O'Hara-Rudy CellML file is distributed by this repository**, so the MIT
grant is not entangled with the FDA CiPA repo's GPL or with the Physiome pages' unspecified terms.
Every URL, md5 and licence wording for the four downloaded files is in
[`data/PROVENANCE.md`](data/PROVENANCE.md).

Numbers quoted from published papers with citations, in `gates.yaml` and in the write-ups, are
quotation of measured values, not redistribution of a dataset.

### History was deliberately not rewritten

The removal commit is `aa90861` (2026-12-11). **Commits before it still contain all four files**,
so a clone still carries those bytes in its object store. Two reasons, both deliberate: `468b0a3`
is cited in `validation/cases/LOCKED.md` as the proof that the gate criteria were committed before
any gate was scored, and rewriting history would change that SHA and destroy the only evidence of
the lock; and the same author emails are already public in the predecessor repo `Mitochondria-`,
whose history this one inherited, so a rewrite here would not make them private. The current tree
distributes none of these files; the past commits are not claimed to be clean of them. See
[`data/PROVENANCE.md`](data/PROVENANCE.md) for the full note.

## Models

### Beard 2005 — `modules/mitochondria/.../model/beard_2005.cellml`

Beard DA, *A biophysical model of the mitochondrial respiratory system and oxidative
phosphorylation*, PLoS Comput Biol 2005;1(4):e36. The paper itself is open access. Parameter
values used are the corrected Table 1 of Wu 2007 (below), as recorded in the layer's
`PROVENANCE.md`.

**Licensed CC BY 3.0 Unported, and so committed here.** Checked 2026-12-11: the file's own page in
the Physiome Model Repository states *"This work is licensed under a Creative Commons Attribution
3.0 Unported License."* This is the difference between these files and the O'Hara-Rudy ones below —
here the licence is stated on the model, not left unspecified.

* Exposure: https://models.physiomeproject.org/exposure/959a4da5d8a0638f4b36adf5800f4fc0/view
* Committed copy md5 `168034028fa4747026020135e0cdc969`. The exposure's own changeset is
  `8ec69b34c31cd1cbb53580d1853841bb333de78e`; this copy came in with the inherited history and its
  bytes were not re-verified against that changeset.

Attribution, as CC BY requires: the CellML encoding is the work of the Physiome Model Repository
contributors, from the model of D.A. Beard. No copyright holder is named in the licence box.

### Wu, Yang, Vinnakota & Beard 2007 — `modules/mitochondria/.../model_wu2007/`

Wu F, Yang F, Vinnakota KC, Beard DA, J Biol Chem 2007;282(34):24525-37. Two conversions are
present: the file as published, and one with the ANT exponent defect patched. Which one ran is
recorded on the object and in the layer's notes.

**Licensed CC BY 3.0 Unported, and so committed here.** Checked 2026-12-11, same wording as above,
on the file's own page.

* Exposure: https://models.physiomeproject.org/exposure/357bde3407ba7c30baafce4903674d97/view
* Committed copies: `wu_yang_vinnakota_beard_2007.orig.cellml` md5
  `0481cd7eef773f996ab404be3175a4d5` (as published) and
  `wu_yang_vinnakota_beard_2007.cellml` md5 `63af6132d4f93e11d6c8f374440addb9` (ANT exponent
  patched — a modification by this project, not by the authors, and labelled as such in the code).
  The exposure's changeset is `2c59abde505fb98db7fb7c8f4f6d53937abc7a7c`; these bytes came in with
  the inherited history and were not re-verified against it.

CC BY permits modification provided the change is indicated; the patched file is marked as modified
here, in the layer's notes, and on the wrapper object (`patched=True`).

### Collins 2016 — Octave, in the layer's notes

Not wrapped into the contract and not scored here; it is Octave-only and raises if asked for a
phenotype. Upstream commit `3ecca6b`.

### New Beard-lab model — not vendored

Code at github.com/beards-lab/mitochondrial-carb-tca-oxphos. Octave. Referred to only by that
name and that URL.

### O'Hara-Rudy 2011 — `modules/cardiomyocyte/.../model/ohara_rudy_2011*.cellml`

O'Hara T, Virag L, Varro A, Rudy Y, PLoS Comput Biol 2011;7(5):e1002061. Two CellML exposures are
used but **not committed**; their URLs, md5s and retrieval date are in the layer's `PROVENANCE.md`:

* https://models.physiomeproject.org/e/71/Ohara_Rudy_2011.cellml
* https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml

The CellML 1.0 encoding was contributed by Steven Niederer, based on the Matlab code at
rudylab.wustl.edu. The `Copyright 2002-2011 Dr Alan Garny` line inside both files is the banner of
COR, the tool that generated them, and is not a licence on the model.

> **Resolved 2026-12-11: neither file is committed.** Both exposure pages state, per model: *"The terms of use/license
> for this work is unspecified."* Separately, the repository's citation page carries a site-wide
> statement that *"All publicly accessible content of the Physiome model repository is licensed to
> the public under the Creative Commons Attribution 3.0 License"*
> (https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml/license_citation). The pages do
> not say how the per-model "unspecified" and the site-wide CC BY 3.0 relate, and neither mentions
> the rights of the original ORd authors or of the Matlab source. **Redistributing these two files
> publicly rests on the site-wide statement alone.** If that is not good enough, the fix is cheap:
> stop vendoring the files, and have `scripts/generate_model.py` download them by URL and check the
> recorded md5s.

Whoever downloads them takes the terms as the Physiome pages state them. The repository asks that
citations give the model name, the exposure URL, the download date and time, and the CellML model
authors, plus: Lloyd CM et al., *The CellML Model Repository*, Bioinformatics 2008;24(18):2122-3.

## Data

### CiPA 12 training drugs — `modules/cardiomyocyte/data/cipa/*.csv`

Two CSVs from the FDA's CiPA repository, **not committed here**, fetched from
github.com/FDA/CiPA, commit
`539ff80d6616895de5d943e7bfb77b346d195db4`; both checksums are in the layer's `PROVENANCE.md`.
Risk categories and the IC50/Hill table are from Li Z et al., Circ Arrhythm Electrophysiol
2017;10:e004628.

> **Resolved 2026-12-11: neither CSV is committed.** That repository carries a **GNU GPL v3** LICENSE file
> (github.com/FDA/CiPA/blob/master/LICENSE), standard unmodified text, with no project-specific
> copyright line and no "or any later version" grant. Committing GPL-3.0 files here and publishing
> the repo would have brought GPL obligations with it, entangled with whatever licence this repo
> later chooses. Instead the CSVs are downloaded by URL at run time and checked against the
> recorded md5s. This repo distributes no GPL-3.0 code and makes no claim about the GPL's reach.

Its README adds a disclaimer worth repeating here: the software was developed by its authors as
ORISE research fellows at the FDA, the FDA "assumes no responsibility whatsoever for use by other
parties", and *"the use of this code in no way implies endorsement by the FDA or confers any
advantage in regulatory decisions."* Nothing in this repo is endorsed by, or affiliated with, the
FDA.

### Human AP biomarker ranges — Britton 2017, not Passini

**Corrected 2026-12-12.** These ranges were credited here and in `gates.yaml` to Passini et al.
They are Britton OJ, Bueno-Orovio A, Virag L, Varro A, Rodriguez B, *Early afterdepolarisations and
the proarrhythmic risk of human ventricular models*, Front Physiol 2017;8:278. Passini et al.,
Front Physiol 2017;8:668, uses the same ranges and says so in its Methods: the models selected were
those agreeing with "human experimental data from undiseased hearts (Britton et al., 2017)". Both
gate ids keep their original spelling because that is the key the scored results are filed under;
the `source:` and `disclosure:` fields carry the correction (commit `830382e`).

Britton's 62 recordings are **small tissue preparations, not isolated cells** — which is a
limitation of three gates here, recorded in `modules/cardiomyocyte/DIAGNOSIS_near_misses.md`.

Numbers quoted from the published text, recorded in `modules/cardiomyocyte/gates/gates.yaml`. No
file involved: quoting measured values from a paper with a citation is ordinary scholarly use.
Neither paper's supplementary file was reachable, so only the 39.6 mV ceiling is confirmed against
published text; the gate's `disclosure:` field says which bounds were never re-verified.

### ORd 2011 Figures 6B, 7A, 8A

**Not used.** Graphs with no accompanying table. Nothing was digitized by eye; the gap is recorded
in the layer's `PROVENANCE.md` instead.

## Blocked sources

Logged and skipped, never worked around: `pmc.ncbi.nlm.nih.gov` (reCAPTCHA) and `pnas.org`
(HTTP 403).
