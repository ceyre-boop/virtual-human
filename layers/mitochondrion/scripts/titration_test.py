"""Gate 1 titration test, implementing TITRATION_PROTOCOL.md. Model curve J(I)/J(0) with one binding law a = 1/(1 + I/Kd).

With no admitted curves in verifier/data/titration.yaml the data verdict is CANNOT_VERIFY; the model-only curves are still written
so the harness can be checked. Per-model step -> parameter mapping is fixed below and not changed after scoring."""
from __future__ import annotations

import json
import os
import sys

import numpy as np
import yaml

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model.engine import get_engine  # noqa: E402
from model.engine.octave_grid import A_MIN, GridHole, OctaveGridEngine  # noqa: E402

# Inhibitor -> step -> each engine's own activity parameter (see MODELS.md, "Gate 1 titration mapping"). Fixed before scoring.
# rotenone -> complexI, antimycin -> complexIII, cyanide -> complexIV, oligomycin -> atpsynthase, CAT -> ant. No engine maps mersalyl.
_STD = {"complexI": "C1", "complexIII": "C3", "complexIV": "C4", "atpsynthase": "F1", "ant": "ANT"}
MAP = {"beard2005": _STD, "wu2007": _STD, "collins2016": _STD, "beardlab": _STD}
OCTAVE = {"collins2016", "beardlab"}  # solved on a fixed grid, interpolated (model/engine/octave_grid.py)
RMSE_PASS = 0.10


CACHE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "model", "engine", "cache", "titration")


def _cached_o2(engine, act: dict) -> float:
    """Exact memo of engine.phenotype(act)["o2"], keyed on the exact float (repr), persisted per engine. Lossless:
    a hit returns the value the same solve produced before. Delete the cache dir after changing an engine."""
    key = json.dumps(sorted((k, repr(float(v))) for k, v in act.items()))
    mem = _MEMO.setdefault(engine.name, _load(engine.name))
    if key not in mem:
        mem[key] = engine.phenotype(act)["o2"]
        _DIRTY.add(engine.name)
    return mem[key]


_MEMO: dict = {}
_DIRTY: set = set()


def _load(name: str) -> dict:
    f = os.path.join(CACHE_DIR, f"{name}.json")
    return json.load(open(f)) if os.path.exists(f) else {}


def _save() -> None:
    os.makedirs(CACHE_DIR, exist_ok=True)
    for name in _DIRTY:
        f = os.path.join(CACHE_DIR, f"{name}.json")
        merged = {**_load(name), **_MEMO[name]}
        json.dump(merged, open(f + ".tmp", "w"))
        os.replace(f + ".tmp", f)
    _DIRTY.clear()


def model_curve(engine, par: str, activity_left: np.ndarray) -> np.ndarray:
    j0 = _cached_o2(engine, {})
    return np.array([_cached_o2(engine, {par: float(a)}) / j0 for a in activity_left])


def best_kd(I: np.ndarray, y: np.ndarray, curve_of_a) -> tuple[float, float]:
    grid = _grid(I)
    cache = {}

    def err(kd):
        m = curve_of_a(1.0 / (1.0 + I / kd))
        return float(np.sqrt(np.mean((m - y) ** 2)))

    errs = [err(k) for k in grid]
    i = int(np.argmin(errs))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    for _ in range(25):  # golden-section refinement in log kd
        a, b = np.exp(np.log(lo) + 0.382 * (np.log(hi) - np.log(lo))), np.exp(np.log(lo) + 0.618 * (np.log(hi) - np.log(lo)))
        if err(a) < err(b):
            hi = b
        else:
            lo = a
    kd = float(np.sqrt(lo * hi))
    return kd, err(kd)


def _grid(I: np.ndarray) -> np.ndarray:
    return np.median(I[I > 0]) * np.logspace(-3, 3, 400)


def _solve_one(t):
    n, p, a = t
    return get_engine(n).phenotype({p: a})["o2"]


def _fit(args):
    name, step, cid, I, y = args
    eng = OctaveGridEngine(name) if name in OCTAVE else get_engine(name)
    I, y = np.array(I, float), np.array(y, float)
    kd, rmse = best_kd(I, y, lambda a: model_curve(eng, MAP[name][step], a))
    _save()
    row = {"id": cid, "step": step, "kd": kd, "rmse": rmse, "verdict": "PASS" if rmse <= RMSE_PASS else "FAIL"}
    if name in OCTAVE and float(np.min(1.0 / (1.0 + I / kd))) < A_MIN:
        row["note"] = f"fit reaches activity < {A_MIN}, below the solved grid (value held)"
    return name, row


def main() -> None:
    # TITRATION_DATA / TITRATION_OUT override the paths, for the synthetic end-to-end check only (never for scoring).
    src, dst = os.environ.get("TITRATION_DATA", "verifier/data/titration.yaml"), os.environ.get("TITRATION_OUT", "predictions/titration_scores.json")
    data = yaml.safe_load(open(src)) if os.path.exists(src) else {"curves": []}
    curves = [c for c in data.get("curves", []) if c.get("rcr", 0) >= 10]
    out = {"protocol": "TITRATION_PROTOCOL.md", "admitted_curves": len(curves), "models": {}}
    pct = np.array([1.0, 0.5, 0.2, 0.1, 0.05, 0.02])  # activity left, for the data-free model-only curve
    only = [a for a in sys.argv[1:] if a in MAP] or list(MAP)
    prev = json.load(open(dst)) if os.path.exists(dst) else {"models": {}}
    out["models"] = {k: v for k, v in prev.get("models", {}).items() if k in MAP and k not in only}
    jobs = []
    for name in only:
        eng = OctaveGridEngine(name) if name in OCTAVE else get_engine(name)
        res = {"model_only_respiration_vs_activity_left": {}, "data_verdict": "CANNOT_VERIFY" if not curves else "SCORED", "curves": []}
        holes = set(getattr(eng, "missing", {}))
        for step, par in MAP[name].items():
            if par in holes:
                res["model_only_respiration_vs_activity_left"][step] = f"grid hole: failed solves at {eng.missing[par]}"
                continue
            res["model_only_respiration_vs_activity_left"][step] = dict(zip(map(str, pct), model_curve(eng, par, pct).round(4).tolist()))
        for c in curves:
            if c["step"] not in MAP[name]:
                res["curves"].append({"id": c["id"], "verdict": "CANNOT_VERIFY", "why": f"{name} has no {c['step']}"})
            elif MAP[name][c["step"]] in holes:
                res["curves"].append({"id": c["id"], "step": c["step"], "verdict": "CANNOT_VERIFY", "why": f"{name} grid has failed solves for {c['step']}"})
            else:
                jobs.append((name, c["step"], c["id"], c["I"], c["y"]))
        _save()
        out["models"][name] = res
    from multiprocessing import Pool
    # Warm the cache: every activity the 400-point Kd grid will ask for, solved once, in parallel across all cores.
    need = sorted({(n, MAP[n][st], float(a)) for n, st, _, I, _ in jobs
                   for kd in _grid(np.array(I, float)) for a in 1.0 / (1.0 + np.array(I, float) / kd)})
    todo = [t for t in need if t[0] not in OCTAVE and json.dumps([[t[1], repr(t[2])]]) not in _MEMO.setdefault(t[0], _load(t[0]))]
    if todo:
        with Pool(os.cpu_count() or 1) as pool:
            for (n, p, a), o2 in zip(todo, pool.map(_solve_one, todo, chunksize=4)):
                _MEMO[n][json.dumps([[p, repr(a)]])] = o2
                _DIRTY.add(n)
        _save()
    with Pool(min(len(jobs), os.cpu_count() or 1) or 1) as pool:
        for name, row in pool.map(_fit, jobs):
            out["models"][name]["curves"].append(row)
    for name in only:
        res = out["models"][name]
        if curves:
            v = {r["verdict"] for r in res["curves"]}
            res["data_verdict"] = "FAIL" if "FAIL" in v else "CANNOT_VERIFY" if "CANNOT_VERIFY" in v else "PASS"
    json.dump(out, open(dst, "w"), indent=1)
    print(json.dumps({n: {"data_verdict": r["data_verdict"], "curves": r["curves"]} for n, r in out["models"].items()}, indent=1))


if __name__ == "__main__":
    main()
