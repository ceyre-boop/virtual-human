"""Titration-only engines for the Octave models (new Beard-lab model, Collins 2016).

One Octave state-3 solve takes about 2 minutes, so the Gate 1 harness cannot call the model inside its Kd search.
Instead the model is solved once per point of a fixed activity grid (scripts/titration/run_grid.sh, zero tuning) and
J(a)/J(1) is interpolated linearly in log(a) between grid points. Below the smallest grid activity (0.005) the value
at 0.005 is held; harness output flags any fit that reaches that region. Only "o2" is returned. These engines are not
usable by the population pipeline."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

GRID_DIR = Path(__file__).resolve().parents[2] / "predictions" / "titration_grid"
A_MIN = 0.005


class GridHole(KeyError):
    """A step whose Octave grid has a failed solve; the harness reports CANNOT_VERIFY for it."""


class OctaveGridEngine:
    activities = ("C1", "C3", "C4", "F1", "ANT")
    conditions: tuple[str, ...] = ()

    def __init__(self, name: str):
        self.name = name
        f = GRID_DIR / f"{name}.json"
        if not f.exists():
            raise FileNotFoundError(f"{f} missing: run scripts/titration/run_grid.sh then scripts/titration/collect_grid.py")
        d = json.loads(f.read_text())
        self.j0 = d["control"]["1"]["jo2"]
        self.curves, self.missing = {}, {}
        for k in self.activities:
            miss = sorted(a for a, v in d.get(k, {}).items() if v.get("jo2") is None)
            if miss:  # a grid point whose solve failed: no curve for this step (never interpolated across a hole)
                self.missing[k] = miss
                continue
            pts = sorted((float(a), v["jo2"]) for a, v in d[k].items())
            pts.append((1.0, self.j0))
            a, j = np.array(pts).T
            self.curves[k] = (np.log(a), j)

    def phenotype(self, activity, conditions=None):
        if conditions:
            raise KeyError(f"{self.name} grid engine takes no conditions")
        changed = {k: v for k, v in activity.items() if v != 1.0}
        bad = set(activity) - set(self.activities)
        if bad or len(changed) > 1:
            raise KeyError(f"{self.name} grid engine: one of {self.activities} at a time (got {activity})")
        if not changed:
            return {"o2": self.j0}
        (k, a), = changed.items()
        if k in self.missing:
            raise GridHole(f"{self.name}: step {k} has failed grid solves at activity {self.missing[k]}")
        la, j = self.curves[k]
        return {"o2": float(np.interp(np.log(max(a, A_MIN)), la, j))}
