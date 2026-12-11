# Provenance

Everything in this layer that is not our own code came from somewhere public. This file says where,
when, and with what checksum, so any of it can be re-fetched and compared.

## The model

O'Hara T, Virag L, Varro A, Rudy Y. "Simulation of the undiseased human cardiac ventricular action
potential: model formulation and experimental validation." PLoS Comput Biol 2011;7(5):e1002061.
doi:10.1371/journal.pcbi.1002061 (PMC3102752).

None of the files in the table below are committed to this repository: their licence terms do not
clearly permit redistribution, so `scripts/fetch_sources.py` downloads them on demand and checks
each one against the MD5 recorded here. A file that does not match is deleted rather than used,
because every gate below was scored against these exact bytes. `conftest.py` runs that fetch once
per test session, so no extra step is needed. See `ATTRIBUTION.md` at the repo root.

| File (not committed) | Source | Fetched | MD5 |
|---|---|---|---|
| `src/human/cardiomyocyte/model/ohara_rudy_2011.cellml` | https://models.physiomeproject.org/e/71/Ohara_Rudy_2011.cellml | 2026-12-10 | `dd2a89e71b0834c76a7de3bd2b767af7` |
| `src/human/cardiomyocyte/model/ohara_rudy_2011_exposure639.cellml` | https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml | 2026-12-10 | `387b98a85500b55d27e1edc6b62520e4` |

The second file is a second, independently published exposure of the same model, kept only so that
gate `t0_exposure_agreement` can check one file against the other. Exposure e/4eb is byte-identical to
e/639 and is not fetched at all. The two files differ in exactly one way: e/639 adds a `stimStart` variable
that delays the model's single stimulus by 50 ms. This layer drives the stimulus itself, one stimulus
per cycle, so that variable is not used.

`src/human/cardiomyocyte/model/generated.py` is produced from the first file by
`scripts/generate_model.py` using libCellML 0.7.2 (CellML 1.0 -> 2.0 -> Python). It is committed so the
layer runs without libCellML, and `tests/test_conversion.py` regenerates it and asserts it is unchanged.

libCellML reports **62 unit-consistency warnings and 0 errors** on this file: the published CellML mixes
`dimensionless` with `microA_per_microF` in the ICaL and IK1 equations. These are warnings in the
published file, not changes we made, and the equations are used exactly as published.

## The drug data (held out)

Downloaded from the US FDA's own CiPA repository, https://github.com/FDA/CiPA, at commit
`539ff80d6616895de5d943e7bfb77b346d195db4`, on 2026-12-10.

These two are not committed either, for the same reason, and are fetched from the pinned commit
below by the same script.

| File (not committed) | Repository path | MD5 | Contents |
|---|---|---|---|
| `data/cipa/Li2017_IC50.csv` | `Hill_fitting/data/Li2017_IC50.csv` | `e30ee9cd0486dac33a5647375f7196be` | IC50 (nM) and Hill coefficient per drug per current |
| `data/cipa/CiPA_training_drugs.csv` | `AP_simulation/data/CiPA_training_drugs.csv` | `df335651a0f78041c8c782c672a4712f` | free therapeutic plasma Cmax (nM) and CiPA torsade risk category |

Underlying publications: Li Z et al., Circ Arrhythm Electrophysiol 2017;10:e004628 (the IC50/Hill
fits); Crumb WJ Jr et al., J Pharmacol Toxicol Methods 2016;81:251-262 (the patch clamp screen).

Neither file was used to build, fit or tune anything in this layer. They are read only by
`gates/gates.yaml` Tier 2 gates.

## Numbers quoted from papers

Every experimental number used as a pass criterion is quoted in `gates/gates.yaml` with its paper,
figure or table, and sample size. Two things to know about them:

- **ORd Figures 6B, 7A and 8A are published as graphs only.** No numeric values per cycle length or
  per blocker condition are published in the paper, its Text S1 supplement, or any later paper we could
  reach. Nothing in this repository was digitized from a figure by eye. Gates that would need those
  values test the published monotonic shape or the paper's own quantitative sentences instead, and say
  so.
- The admissible biomarker ranges come from the supplements of Passini E et al., Front Physiol
  2017;8:668 (Table S1) and Front Physiol 2017;8:278 (Table S2, n = 62 human ventricular recordings).

## Blocked sources

- `pmc.ncbi.nlm.nih.gov` HTML (reCAPTCHA) and `pnas.org` (HTTP 403) refused automated access. Not
  bypassed. Europe PMC's REST full-text service was used instead.
- Drouin E et al., J Am Coll Cardiol 1995;26:185-192 and Jost N et al., Circulation 2005;112:1392 were
  not opened; their numbers are quoted as the ORd paper and the Passini supplements quote them, and that
  is stated at each use.
