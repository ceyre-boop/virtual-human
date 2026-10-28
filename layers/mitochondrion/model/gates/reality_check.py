"""Six-row reality check and excess-capacity table, one code path for every candidate model.

State 3 (ADP 1.3 mM, Pi 10 mM, pH 7.1, K 150 mM, O2 26 uM, ATP 0 for Beard / 10 uM for Wu). Zero tuning: only
activities are scaled. Rows and pass rules are the viewer's (`viewer/src/app.js`, realityCheck): each reagent
target is cut to 5% of normal activity and respiration must fall by more than 50%; the uncoupler row raises
proton leak x20 and respiration must rise by more than 20%.

A model is "ready for disease work" only when all six rows agree.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from cell.organelles.mitochondrion import Mitochondrion, Ports
from cell.organelles.mitochondrion.wu2007 import Conditions, Wu2007

O2 = 26e-6
# (label, reagent, percent of normal activity, expected direction); parameter names per model are in MODELS.
ROWS = [
    ("Complex I", "rotenone", 5.0, -1, "C1"),
    ("Complex III", "antimycin A", 5.0, -1, "C3"),
    ("Complex IV", "cyanide", 5.0, -1, "C4"),
    ("ATP synthase", "oligomycin", 5.0, -1, "F1"),
    ("ADP/ATP carrier", "carboxyatractyloside", 5.0, -1, "ANT"),
    ("Proton leak x20", "FCCP", 2000.0, +1, "Hle"),
]
# Titration grid for the excess-capacity table: 5% steps, then a fine tail (the cliff sits near 100% inhibition).
ACT = np.array(list(range(100, 0, -5)) + [4, 3, 2, 1, 0.5])


class _Beard:
    name = "Beard 2005"
    prefix = "x_"

    def __init__(self) -> None:
        self.m = Mitochondrion()
        self.ports = Ports(ADP=1.3e-3, ATP=0.0, Pi=1e-2, pH=7.1, K=0.15, O2=O2)

    def settle(self) -> float:
        return self.m.steady_state(self.ports, t_max=20000.0, tol=1e-5).o2_consumption

    def scale(self, key: str, percent: float) -> None:
        self.m.set_activity(self.prefix + key, percent)


class _Wu:
    name = "Wu 2007 (ANT patched)"
    prefix = "X_"

    def __init__(self) -> None:
        self.w = Wu2007(patched=True)
        self.c = Conditions(O2=O2)

    def settle(self) -> float:
        return self.w.steady_state(self.c)

    def scale(self, key: str, percent: float) -> None:
        self.w.set_activity(self.prefix + key, percent)


MODELS = {"beard2005": _Beard, "wu2007": _Wu}


@dataclass(frozen=True)
class Row:
    target: str
    reagent: str
    change_pct: float
    expected: int
    agrees: bool


def reality_check(model: str) -> list[Row]:
    j0 = MODELS[model]().settle()
    out = []
    for target, reagent, pct, direction, key in ROWS:
        m = MODELS[model]()
        m.settle()
        m.scale(key, pct)
        ch = (m.settle() / j0 - 1) * 100
        out.append(Row(target, reagent, ch, direction, ch < -50 if direction < 0 else ch > 20))
    return out


def score(rows: list[Row]) -> int:
    return int(sum(bool(r.agrees) for r in rows))


def ready_for_disease_work(model: str) -> bool:
    return score(reality_check(model)) == len(ROWS)


def t10(inhibition: np.ndarray, rel: np.ndarray) -> float:
    """Inhibition (%) at which respiration is 10% below control (linear interpolation); NaN if it never is."""
    for i in range(1, len(inhibition)):
        if rel[i] <= 0.9:
            return float(np.interp(0.9, [rel[i], rel[i - 1]], [inhibition[i], inhibition[i - 1]]))
    return float("nan")


def excess_capacity(model: str, keys=("C1", "C3", "C4", "F1", "ANT")) -> dict[str, float]:
    """For each enzyme: how far activity must drop (% inhibition) before state-3 respiration falls 10%."""
    result = {}
    for key in keys:
        m = MODELS[model]()
        j0 = m.settle()
        rel = [1.0]
        for a in ACT[1:]:
            m.scale(key, float(a))
            try:
                rel.append(m.settle() / j0)
            except RuntimeError:
                rel.append(float("nan"))
        rel = np.array(rel)
        ok = ~np.isnan(rel)
        value = t10((100 - ACT)[ok], rel[ok])
        result[key] = float("inf") if np.isnan(value) and ok.all() else value  # inf: never falls 10%, even at 99.5% inhibition
    return result
