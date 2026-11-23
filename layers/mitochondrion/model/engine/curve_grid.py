"""Pre-solved model curves for the Gate 1 titration harness (protocol amendment 2026-11-13).

The binding law a = 1/(1 + I/Kd) only scales one activity, so for fixed conditions the model curve J(a)/J(1) is a
function of a alone. It is solved once on levels(step) (1 down to 1e-10) and interpolated by PCHIP in log10 a; below the lowest
solved level (the curve's floor: 1e-4 at worst, lower while the optional tail solves) that value is held and the fit is flagged.
checks(step) levels are solved but never used for interpolation: they are the accuracy check (max |error| of J/J(1) must be
<= TOL, else the harness refuses to score)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

LEVELS = (1.0, 0.7, 0.5, 0.35, 0.2, 0.14, 0.1, 0.07, 0.05, 0.035, 0.02, 0.014, 0.01, 0.007, 0.005,
          0.0035, 0.002, 0.0014, 0.001, 7e-4, 5e-4, 3e-4, 2e-4, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10)
# 1e-7 ... 1e-10 (2026-11-23, amendment item 9, before any scoring): several Python curves were still falling at 1e-6
# (beard2005 complex I 0.356, wu2007 ATP synthase 0.501), so the held floor, not the model, decided fits. Optional tail.
# Extra interpolation levels for one step only (2026-11-23, before any scoring): complex IV's curve bends near
# a = 0.6, so both Octave engines missed the accuracy check there (1.03e-3 and 2.5e-3 > TOL). Other steps keep LEVELS.
# Complex III (amendment item 9): the new Beard-lab model falls 0.674 -> 0.044 between 0.014 and 0.01, unprobed by any
# check level; 0.013 / 0.011 are added and 0.012 is a held-out check inside the cliff.
STEP_LEVELS = {"C4": (0.85, 0.65, 0.55), "C3": (0.013, 0.011)}
CHECK = (0.6, 0.03, 0.003)
STEP_CHECK = {"C3": (0.012,)}
TOL = 1e-3
REQUIRED_MIN = 1e-4  # every level >= this must solve; 1e-5 ... 1e-10 extend the floor while they solve (first failure stops it)
A_LOG_MIN = 1e-10  # lowest grid level; each curve holds J/J(1) below its own floor; fits reaching it are flagged (a = 0 breaks the Python solver)


def levels(par: str) -> tuple[float, ...]:
    """Interpolation levels for one step: LEVELS plus that step's STEP_LEVELS, descending."""
    return tuple(sorted(set(LEVELS) | set(STEP_LEVELS.get(par, ())), reverse=True))


def checks(par: str) -> tuple[float, ...]:
    """Held-out accuracy-check levels for one step: CHECK plus that step's STEP_CHECK."""
    return tuple(sorted(set(CHECK) | set(STEP_CHECK.get(par, ())), reverse=True))


class Curve:
    """J(a)/J(1) for one step, from solved levels {a: jo2}."""

    def __init__(self, pts: dict[float, float]):
        self.j1 = pts[1.0]
        self.floor = min(pts)
        a = np.array(sorted(pts))
        self.pchip = PchipInterpolator(np.log10(a), np.array([pts[k] for k in a]) / self.j1)

    def __call__(self, a):
        return self.pchip(np.log10(np.maximum(np.asarray(a, float), self.floor)))

    def check(self, held_out: dict[float, float]) -> float:
        return max(abs(float(self(a)) - j / self.j1) for a, j in held_out.items())


def from_points(pts: dict, par: str) -> tuple[Curve | None, dict]:
    """pts: {repr(a): jo2 or None} for step `par`. Returns (curve or None, report)."""
    vals = {float(k): v for k, v in pts.items()}
    lv = levels(par)
    ck = checks(par)
    missing = sorted(a for a in set(lv) | set(ck) if vals.get(a) is None and a >= REQUIRED_MIN)
    if missing:
        return None, {"missing": missing}
    tail = [a for a in sorted((a for a in lv if a < REQUIRED_MIN), reverse=True)]
    use = [a for a in lv if a >= REQUIRED_MIN]
    for a in tail:  # optional tail: use contiguous solved levels only; the first failure sets the floor
        if vals.get(a) is None:
            break
        use.append(a)
    c = Curve({a: vals[a] for a in use})
    err = c.check({a: vals[a] for a in ck})
    return c, {"check_max_abs_err": float(err), "check_ok": bool(err <= TOL), "floor": c.floor}


def python_points(engine, par: str, conditions: dict | None = None, pool=None, have: dict | None = None) -> dict:
    """Solve a Python engine on levels(par) + checks(par) (engine-default start, exactly as a direct solve). Levels already
    in `have` are kept, so densifying the grid solves only the new levels."""
    have = dict(have or {})
    todo = [a for a in sorted(set(levels(par)) | set(checks(par)), reverse=True) if repr(a) not in have]
    if pool is None:
        vals = [_one((engine.name, par, a, conditions)) for a in todo]
    else:
        vals = pool.map(_one, [(engine.name, par, a, conditions) for a in todo])
    return {**have, **{repr(a): v for a, v in zip(todo, vals)}}


def _one(t):
    from model.engine import get_engine
    name, par, a, cond = t
    act = {} if a == 1.0 else {par: a}
    try:
        v = get_engine(name).phenotype(act, cond or None)["o2"]
    except Exception:  # noqa: BLE001  a failed solve is a grid hole, never a guessed value
        return None
    return v if np.isfinite(v) else None


def octave_points(engine: str, par: str, grid_dir: Path) -> dict:
    f = grid_dir / f"{engine}_dense_{par}.json"
    if not f.exists():
        return {}
    return {k: v.get("jo2") for k, v in json.loads(f.read_text()).items()}
