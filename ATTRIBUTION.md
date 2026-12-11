# Attribution and licence terms of the vendored material

Every model and dataset in this repo came from someone else. This file records what each one is,
where it came from, and what its terms actually say — checked on 2026-12-10, not assumed. Where a
source states no licence, this file says so rather than guessing.

The original `Mitochondria-` repo had no LICENSE or attribution file to carry over; there was
nothing to keep, so this file is new.

## This repo has no licence of its own

Deliberately: choosing one is the owner's decision, not an implementation detail. Until a LICENSE
file is added, no permission is granted to anyone else to reuse this code, and the obligations
below are unresolved. **Read the two warnings before making this repository public.**

## Models

### Beard 2005 — `modules/mitochondria/.../model/beard_2005.cellml`

Beard DA, *A biophysical model of the mitochondrial respiratory system and oxidative
phosphorylation*, PLoS Comput Biol 2005;1(4):e36. The paper itself is open access. Parameter
values used are the corrected Table 1 of Wu 2007 (below), as recorded in the layer's
`PROVENANCE.md`.

### Wu, Yang, Vinnakota & Beard 2007 — `modules/mitochondria/.../model_wu2007/`

Wu F, Yang F, Vinnakota KC, Beard DA, J Biol Chem 2007;282(34):24525-37. Two conversions are
vendored: the file as published, and one with the ANT exponent defect patched. Which one ran is
recorded on the object and in the layer's notes.

### Collins 2016 — Octave, in the layer's notes

Not wrapped into the contract and not scored here; it is Octave-only and raises if asked for a
phenotype. Upstream commit `3ecca6b`.

### New Beard-lab model — not vendored

Code at github.com/beards-lab/mitochondrial-carb-tca-oxphos. Octave. Referred to only by that
name and that URL.

### O'Hara-Rudy 2011 — `modules/cardiomyocyte/.../model/ohara_rudy_2011*.cellml`

O'Hara T, Virag L, Varro A, Rudy Y, PLoS Comput Biol 2011;7(5):e1002061. Two CellML exposures are
vendored, with URLs, md5s and retrieval date in the layer's `PROVENANCE.md`:

* https://models.physiomeproject.org/e/71/Ohara_Rudy_2011.cellml
* https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml

The CellML 1.0 encoding was contributed by Steven Niederer, based on the Matlab code at
rudylab.wustl.edu. The `Copyright 2002-2011 Dr Alan Garny` line inside both files is the banner of
COR, the tool that generated them, and is not a licence on the model.

> **Warning, checked 2026-12-10.** Both exposure pages state, per model: *"The terms of use/license
> for this work is unspecified."* Separately, the repository's citation page carries a site-wide
> statement that *"All publicly accessible content of the Physiome model repository is licensed to
> the public under the Creative Commons Attribution 3.0 License"*
> (https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml/license_citation). The pages do
> not say how the per-model "unspecified" and the site-wide CC BY 3.0 relate, and neither mentions
> the rights of the original ORd authors or of the Matlab source. **Redistributing these two files
> publicly rests on the site-wide statement alone.** If that is not good enough, the fix is cheap:
> stop vendoring the files, and have `scripts/generate_model.py` download them by URL and check the
> recorded md5s.

If the CC BY 3.0 route is taken, that licence requires attribution, and the repository asks that
citations give the model name, the exposure URL, the download date and time, and the CellML model
authors, plus: Lloyd CM et al., *The CellML Model Repository*, Bioinformatics 2008;24(18):2122-3.

## Data

### CiPA 12 training drugs — `modules/cardiomyocyte/data/cipa/*.csv`

Two CSVs from the FDA's CiPA repository, github.com/FDA/CiPA, commit
`539ff80d6616895de5d943e7bfb77b346d195db4`; both checksums are in the layer's `PROVENANCE.md`.
Risk categories and the IC50/Hill table are from Li Z et al., Circ Arrhythm Electrophysiol
2017;10:e004628.

> **Warning, checked 2026-12-10.** That repository carries a **GNU GPL v3** LICENSE file
> (github.com/FDA/CiPA/blob/master/LICENSE), standard unmodified text, with no project-specific
> copyright line and no "or any later version" grant. Vendoring GPL-3.0 files into this repo and
> publishing it brings GPL obligations with it, which is a question for whatever licence this repo
> chooses. The same cheap fix applies: download the CSVs by URL at run time and check the recorded
> md5s instead of committing them.

Its README adds a disclaimer worth repeating here: the software was developed by its authors as
ORISE research fellows at the FDA, the FDA "assumes no responsibility whatsoever for use by other
parties", and *"the use of this code in no way implies endorsement by the FDA or confers any
advantage in regulatory decisions."* Nothing in this repo is endorsed by, or affiliated with, the
FDA.

### Passini 2017 human biomarker ranges

Numbers quoted from the published Tables S1 and S2, recorded in
`modules/cardiomyocyte/gates/gates.yaml`. No file vendored.

### ORd 2011 Figures 6B, 7A, 8A

**Not used.** Graphs with no accompanying table. Nothing was digitized by eye; the gap is recorded
in the layer's `PROVENANCE.md` instead.

## Blocked sources

Logged and skipped, never worked around: `pmc.ncbi.nlm.nih.gov` (reCAPTCHA) and `pnas.org`
(HTTP 403).
