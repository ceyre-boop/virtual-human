"""Fast stand-in for an engine: a response surface fitted to real ODE solves (Sobol design, thin-plate RBF).

A 1000-patient population times a combination search needs millions of evaluations; the ODE model does ~2/s. The
emulator is built once per engine (`uv run python -m engine.emulator wu2007`), stored in engine/cache/, checked on held-out
ODE solves, and the pipeline re-verifies its final answers against the real model. Inputs are log multipliers
(conditions are linear, in mM); the box below is the region it is valid in, and queries outside it are clipped and counted.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.interpolate import RBFInterpolator
from scipy.stats import qmc

from . import PHENOTYPE, get_engine

CACHE = Path(__file__).parent / "cache"
# name -> (low, high, kind). kind "log": multiplier in [low, high]; "lin": condition in mM.
DESIGN = {
    "wu2007": {"C1": (0.03, 1.8, "log"), "C3": (0.5, 1.8, "log"), "C4": (0.5, 1.8, "log"), "F1": (0.5, 1.8, "log"),
               "ANT": (0.5, 1.8, "log"), "Hle": (0.5, 6.0, "log"), "sdh": (0.5, 1.8, "log"), "pdh": (0.5, 4.0, "log"),
               "SUC": (0.0, 10.0, "lin")},
    "beard2005": {"C1": (0.03, 1.8, "log"), "C3": (0.5, 1.8, "log"), "C4": (0.5, 1.8, "log"), "F1": (0.5, 1.8, "log"),
                  "ANT": (0.5, 1.8, "log"), "Hle": (0.5, 6.0, "log")},
}
_WORKER = {}


def _solve(args):
    engine_name, rows, names = args
    eng = _WORKER.setdefault(engine_name, get_engine(engine_name))
    out = []
    for row in rows:
        act = {n: float(v) for n, v in zip(names, row) if n != "SUC"}
        cond = {"SUC": float(row[names.index("SUC")]) * 1e-3} if "SUC" in names else {}
        try:
            p = eng.phenotype(act, cond)
            out.append([p[k] for k in PHENOTYPE])
        except Exception:  # solver failure at an extreme corner: drop the point, never fill it
            out.append([np.nan] * len(PHENOTYPE))
    return out


def _encode(X: np.ndarray, names, spec) -> np.ndarray:
    Z = np.array(X, float)
    for j, n in enumerate(names):
        lo, hi, kind = spec[n]
        Z[:, j] = (np.log(Z[:, j]) - np.log(lo)) / (np.log(hi) - np.log(lo)) if kind == "log" else (Z[:, j] - lo) / (hi - lo)
    return Z


@dataclass
class Emulator:
    engine: str
    names: list
    spec: dict
    models: dict  # phenotype key -> (RBFInterpolator, mean, std)
    check: dict   # held-out error per output

    @classmethod
    def build(cls, engine: str, n_train: int = 1024, n_test: int = 96, workers: int = 11) -> "Emulator":
        spec = DESIGN[engine]
        names = list(spec)
        u = qmc.Sobol(d=len(names), scramble=True, seed=20261028).random(n_train + n_test)
        X = np.empty_like(u)
        for j, n in enumerate(names):
            lo, hi, kind = spec[n]
            X[:, j] = np.exp(np.log(lo) + u[:, j] * (np.log(hi) - np.log(lo))) if kind == "log" else lo + u[:, j] * (hi - lo)
        chunks = np.array_split(X, workers * 4)
        with Pool(workers) as pool:
            Y = np.vstack([np.array(r) for r in pool.map(_solve, [(engine, c.tolist(), names) for c in chunks])])
        ok = ~np.isnan(Y).any(axis=1)
        tr = ok.copy(); tr[n_train:] = False
        te = ok.copy(); te[:n_train] = False
        Z = _encode(X, names, spec)
        models, check = {}, {}
        for i, k in enumerate(PHENOTYPE):
            mean, std = Y[tr, i].mean(), Y[tr, i].std()
            m = RBFInterpolator(Z[tr], (Y[tr, i] - mean) / std, kernel="thin_plate_spline", smoothing=1e-6)
            models[k] = (m, mean, std)
            pred = m(Z[te]) * std + mean
            check[k] = {"rmse_over_sd": float(np.sqrt(np.mean((pred - Y[te, i]) ** 2)) / Y[te, i].std()), "n_test": int(te.sum())}
        check["dropped_points"] = int((~ok).sum())
        emu = cls(engine, names, spec, models, check)
        CACHE.mkdir(exist_ok=True)
        np.savez_compressed(CACHE / f"{engine}_emulator.npz", Z=Z[tr], Y=Y[tr], names=names, check=repr(check))
        return emu

    @classmethod
    def load(cls, engine: str) -> "Emulator":
        path = CACHE / f"{engine}_emulator.npz"
        if not path.exists():
            raise FileNotFoundError(f"{path} missing: run `uv run python -m engine.emulator {engine}` (about a minute)")
        d = np.load(path, allow_pickle=False)
        names, spec, Z, Y = list(d["names"]), DESIGN[engine], d["Z"], d["Y"]
        models = {}
        for i, k in enumerate(PHENOTYPE):
            mean, std = Y[:, i].mean(), Y[:, i].std()
            models[k] = (RBFInterpolator(Z, (Y[:, i] - mean) / std, kernel="thin_plate_spline", smoothing=1e-6), mean, std)
        return cls(engine, names, spec, models, eval(str(d["check"])))

    def predict(self, X: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
        """X: name -> array (multipliers; SUC in mM). Missing names are 1.0 (SUC 0). Returns phenotype arrays and counts clipped queries."""
        n = len(next(iter(X.values())))
        cols = []
        for nm in self.names:
            lo, hi, kind = self.spec[nm]
            v = np.asarray(X.get(nm, np.zeros(n) if kind == "lin" else np.ones(n)), float)
            cols.append(np.clip(v, lo, hi))
            self.clipped = getattr(self, "clipped", 0) + int(((v < lo) | (v > hi)).sum())
        Z = _encode(np.column_stack(cols), self.names, self.spec)
        return {k: (m(Z) * std + mean) for k, (m, mean, std) in self.models.items()}


if __name__ == "__main__":
    e = sys.argv[1] if len(sys.argv) > 1 else "wu2007"
    emu = Emulator.build(e)
    print(e, "emulator built; held-out error (RMSE / SD of the output):", {k: v for k, v in emu.check.items()})
