"""Drug block of ion channels: the simple pore-block (Hill) model, plus the published CiPA drug data.

Pore block: fractional block of a current at concentration C is

    block = 1 / (1 + (IC50 / C) ** h)

the conductance-scaling form used throughout the proarrhythmia literature (Mirams et al. 2011,
Cardiovasc Res 91:53; Li et al. 2017, Circ Arrhythm Electrophysiol 10:e004628 Eq. 1). It is a
simplification: it ignores state- and time-dependent (trapped) hERG binding, which is exactly why the
CiPA v1.0 model replaced it for IKr. Any failure of a held-out test here must be read with that in mind.

Data, downloaded from the FDA's own CiPA repository (github.com/FDA/CiPA, commit 539ff80, 2026-12-10):
  data/cipa/Li2017_IC50.csv         - IC50 (nM) and Hill coefficient per drug per current
  data/cipa/CiPA_training_drugs.csv - free therapeutic plasma concentration Cmax (nM) and CiPA
                                      torsade risk category (2 high, 1 intermediate, 0 low)
Neither file was used to build or tune this layer; see gates/README.md.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[3] / "data/cipa"

#: Li 2017 column prefix -> the current name used by Cardiomyocyte.set_block.
CHANNEL_COLUMNS = {
    "ICaL": "ICaL", "Ito": "Ito", "IK1": "IK1", "IKs": "IKs",
    "INaL": "INaL", "INa": "INa", "hERG": "IKr",
}


def pore_block(concentration: float, ic50: float, hill: float) -> float:
    """Fraction of a current blocked at `concentration` (same units as ic50)."""
    if concentration <= 0.0:
        return 0.0
    if ic50 <= 0.0:
        raise ValueError("IC50 must be positive")
    return 1.0 / (1.0 + (ic50 / concentration) ** hill)


@dataclass(frozen=True)
class Drug:
    name: str
    cmax_nm: float                 # free therapeutic plasma concentration, nM
    risk: int                      # CiPA category: 2 high, 1 intermediate, 0 low
    ic50_nm: dict[str, float]      # current -> IC50 in nM
    hill: dict[str, float]         # current -> Hill coefficient

    def block_at(self, multiple_of_cmax: float) -> dict[str, float]:
        """Fractional block of every measured current at `multiple_of_cmax` x Cmax."""
        c = self.cmax_nm * multiple_of_cmax
        return {cur: pore_block(c, self.ic50_nm[cur], self.hill[cur]) for cur in self.ic50_nm}


def _f(row: dict[str, str], key: str) -> float | None:
    value = (row.get(key) or "").strip()
    if value in ("", "NA", "NaN"):
        return None
    return float(value)


def load_cipa_drugs(data_dir: Path | None = None) -> dict[str, Drug]:
    """The 12 CiPA training drugs with their published IC50s, Cmax and risk category."""
    data_dir = data_dir or DATA_DIR
    with (data_dir / "CiPA_training_drugs.csv").open() as fh:
        clinical = {r["drug"]: r for r in csv.DictReader(fh)}
    with (data_dir / "Li2017_IC50.csv").open() as fh:
        potency = {r["drug"]: r for r in csv.DictReader(fh)}
    drugs: dict[str, Drug] = {}
    for name, row in potency.items():
        if name not in clinical:
            continue
        ic50, hill = {}, {}
        for column, current in CHANNEL_COLUMNS.items():
            value = _f(row, f"{column}_IC50")
            coefficient = _f(row, f"{column}_h")
            if value is None or coefficient is None:
                continue  # not measured for this drug: no block applied, as in Li 2017
            ic50[current], hill[current] = value, coefficient
        drugs[name] = Drug(
            name=name,
            cmax_nm=float(clinical[name]["therapeutic"]),
            risk=int(clinical[name]["CiPA"]),
            ic50_nm=ic50,
            hill=hill,
        )
    return drugs
