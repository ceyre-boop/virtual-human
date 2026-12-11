# data — what is allowed in, and what is actually here

Every dataset in this repo is admitted by a written rule before it is looked at, and carries its
provenance. The rule exists because of an easy and very common failure: screen a pile of papers,
notice which ones agree with the model, and admit those. The admission rule has to be written
first, and committed first, so that choice is not available.

## The admission rule, in general

A dataset may be used to score a model only if all five hold:

1. **Human**, or stated plainly as not human in every place the result appears.
2. **Measured, not read off a picture.** Numbers come from a table, a supplementary file, or a
   repository. Digitizing a figure by eye and presenting it as data is forbidden by `CLAUDE.md`.
   A model's own published figure may be quoted as "the paper's model value" with that label.
3. **Reachable without defeating a bot check.** A source behind a CAPTCHA, a paywall or a login
   is logged as blocked, skipped, and the gap reported. Never bypassed.
4. **Admitted before scoring.** The file list is committed before any model is run against it.
5. **Provenance recorded**: URL, checksum, retrieval date, and the table or column used.

Each layer may add conditions of its own; where it does, the layer's rule is the stricter one and
it wins. The mitochondrion layer's rule is isolated mitochondria with a respiratory control ratio
of **10 or better** (`modules/mitochondria/TITRATION_DATA.md`, amended 2026-11-13).

## What is actually here

**No data.** This directory holds the rule ([`README.md`](README.md), this file) and the repo-level
provenance record for every file that is downloaded rather than shipped
([`PROVENANCE.md`](PROVENANCE.md)). Both layers' datasets live with the layer
that uses them, which is where their checksums and admission records already are:

| Layer | Dataset | Where | Status |
|---|---|---|---|
| cardiomyocyte | CiPA 12 training drugs, IC50 and Hill table | **not committed**: downloaded on demand from FDA repo commit `539ff80d` against recorded md5s, see [`PROVENANCE.md`](PROVENANCE.md) | admitted, used |
| cardiomyocyte | Passini 2017 Tables S1 and S2 (human biomarker ranges) | numbers quoted from the paper's tables, recorded in `gates/gates.yaml` | admitted, used |
| cardiomyocyte | ORd 2011 Figures 6B, 7A, 8A | not admitted: graphs only, no table | **skipped, not digitized** |
| mitochondria | raw inhibitor-titration data, RCR >= 10 | `modules/mitochondria/TITRATION_DATA.md` | **none admitted yet** |

The last row is the honest headline of this repo and is repeated in `ROADMAP.md`: the
mitochondrion layer has never met raw titration data, because none that meets the admission rule
has been obtained. Every mitochondrial result is marked `UNCALIBRATED` for that reason, and the
layer's Gate 1 is blocked on it rather than passed.

## Blocked sources

Logged, skipped, never worked around. Current list, from the cardiomyocyte layer's
`PROVENANCE.md`: `pmc.ncbi.nlm.nih.gov` (reCAPTCHA), `pnas.org` (HTTP 403).
