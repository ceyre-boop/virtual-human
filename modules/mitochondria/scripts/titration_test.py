"""Gate 1 titration test, implementing TITRATION_PROTOCOL.md (with its 2026-11-13 amendment).

Model curve J(I)/J(0) under one binding law a = 1/(1 + I/Kd); only Kd is fitted. Two modes:
- grid (default): J(a)/J(1) is solved once per step on curve_grid.levels(step) and interpolated; held-out CHECK levels must
  agree within curve_grid.TOL or that step refuses to score (CANNOT_VERIFY). Valid because the law only scales one
  activity (no concentration-dependent term), so the curve depends on a alone for fixed conditions.
- direct (TITRATION_MODE=direct): reference mode, solves the model at every activity the Kd search asks for (Python
  engines only; exact on-disk memo).
No admitted curves in verifier/data/titration.yaml -> CANNOT_VERIFY. Mapping (MODELS.md) is fixed before scoring."""
from __future__ import annotations

import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from model.engine import get_engine  # noqa: E402
from model.engine import curve_grid as G  # noqa: E402

# Inhibitor -> step -> each engine's own activity parameter (MODELS.md, "Gate 1 titration mapping"). Fixed before scoring.
# rotenone -> complexI, antimycin -> complexIII, cyanide -> complexIV, oligomycin -> atpsynthase, CAT -> ant. No engine maps mersalyl.
_STD = {"complexI": "C1", "complexIII": "C3", "complexIV": "C4", "atpsynthase": "F1", "ant": "ANT"}
MAP = {"beard2005": _STD, "wu2007": _STD, "collins2016": _STD, "beardlab": _STD}
OCTAVE = {"collins2016", "beardlab"}
RMSE_PASS = 0.10
GRID_DIR = os.path.join(ROOT, "predictions", "titration_grid")
CACHE_DIR = os.path.join(ROOT, "model", "engine", "cache", "titration")


# ---------- direct (reference) mode: exact memo of every solve ----------
_MEMO: dict = {}


def _memo_file(name):
    return os.path.join(CACHE_DIR, f"{name}.json")


def _direct_o2(eng, act: dict) -> float:
    key = json.dumps(sorted((k, repr(float(v))) for k, v in act.items()))
    mem = _MEMO.setdefault(eng.name, json.load(open(_memo_file(eng.name))) if os.path.exists(_memo_file(eng.name)) else {})
    if key not in mem:
        mem[key] = eng.phenotype(act)["o2"]
    return mem[key]


def _direct_save():
    os.makedirs(CACHE_DIR, exist_ok=True)
    for name, mem in _MEMO.items():
        old = json.load(open(_memo_file(name))) if os.path.exists(_memo_file(name)) else {}
        json.dump({**old, **mem}, open(_memo_file(name) + ".tmp", "w"))
        os.replace(_memo_file(name) + ".tmp", _memo_file(name))


def direct_curve(eng, par):
    def f(a):
        j0 = _direct_o2(eng, {})
        return np.array([_direct_o2(eng, {par: float(x)}) / j0 for x in np.atleast_1d(a)])
    return f


# ---------- grid mode ----------
def _cond_key(cond):
    return json.dumps(cond or {}, sort_keys=True)


def _all_cold(name: str, par: str) -> bool:
    f = os.path.join(GRID_DIR, f"{name}_dense_{par}.json")
    return os.path.exists(f) and all(v.get("start") == "cold" for v in json.load(open(f)).values())


def grid_curves(name: str, conds: list[dict], pool) -> dict:
    """{(par, cond_key): (Curve or None, report)} for every mapped step and condition set."""
    out = {}
    pars = sorted(set(MAP[name].values()))
    if name in OCTAVE:
        msf = os.path.join(GRID_DIR, "multistability.json")
        ms = json.load(open(msf)) if os.path.exists(msf) else {}
        for c in conds:
            for p in pars:
                if c:
                    out[(p, _cond_key(c))] = (None, {"why": f"{name} grid is solved only at the reality-check conditions"})
                elif ms.get(f"{name}/{p}", {}).get("multistable_flag") and not _all_cold(name, p):
                    out[(p, _cond_key(c))] = (None, {"why": "flagged, cold re-solve deferred"})
                else:
                    pts = G.octave_points(name, p, __import__("pathlib").Path(GRID_DIR))
                    out[(p, _cond_key(c))] = G.from_points(pts, p) if pts else (None, {"why": "no dense grid"})
        return out
    cache_f = os.path.join(CACHE_DIR, f"{name}_curves.json")
    cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
    for c in conds:
        for p in pars:
            k = f"{p}|{_cond_key(c)}"
            want = {repr(a) for a in set(G.levels(p)) | set(G.checks(p))}
            if not want <= set(cache.get(k, {})):
                cache[k] = G.python_points(get_engine(name), p, c, pool, cache.get(k))
            out[(p, _cond_key(c))] = G.from_points(cache[k], p)
    os.makedirs(CACHE_DIR, exist_ok=True)
    json.dump(cache, open(cache_f, "w"), indent=0)
    return out


def kd_grid(I: np.ndarray, floor: float = G.A_LOG_MIN) -> np.ndarray:
    """Kd search grid (protocol amendment item 7, 2026-11-23): from max(I) * floor, where the top dose reaches the
    curve's lowest solved activity, up to 1e3 * median nonzero I; same density as the original 400 points over 6 decades.
    The original lower end (1e-3 * median) excluded the true Kd of strongly thresholded models (TEST_SCRUTINY.md)."""
    lo = np.log10(np.max(I) * floor)
    hi = np.log10(np.median(I[I > 0]) * 1e3)
    return np.logspace(lo, hi, int(np.ceil((hi - lo) * 399 / 6)) + 1)


def best_kd(I: np.ndarray, y: np.ndarray, curve_of_a) -> tuple[float, float]:
    grid = kd_grid(I, getattr(curve_of_a, "floor", G.A_LOG_MIN))

    def err(kd):
        m = curve_of_a(1.0 / (1.0 + I / kd))
        return float(np.sqrt(np.mean((np.asarray(m) - y) ** 2)))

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


def _direct_fit(job):
    name, step, cid, I, y = job
    eng = get_engine(name)
    kd, rmse = best_kd(np.array(I, float), np.array(y, float), direct_curve(eng, MAP[name][step]))
    _direct_save()
    return name, {"id": cid, "step": step, "kd": kd, "rmse": rmse, "verdict": "PASS" if rmse <= RMSE_PASS else "FAIL"}


def main() -> None:
    t0 = time.time()
    mode = os.environ.get("TITRATION_MODE", "grid")
    # TITRATION_DATA / TITRATION_OUT override the paths, for the synthetic end-to-end check only (never for scoring).
    src = os.environ.get("TITRATION_DATA", os.path.join(ROOT, "verifier/data/titration.yaml"))
    dst = os.environ.get("TITRATION_OUT", os.path.join(ROOT, "predictions/titration_scores.json"))
    data = yaml.safe_load(open(src)) if os.path.exists(src) else {"curves": []}
    curves = [c for c in data.get("curves", []) if c.get("rcr", 0) >= 10]
    only = [a for a in sys.argv[1:] if a in MAP] or list(MAP)
    prev = json.load(open(dst)) if os.path.exists(dst) else {"models": {}}
    out = {"protocol": "TITRATION_PROTOCOL.md (amended 2026-11-13)", "mode": mode, "admitted_curves": len(curves),
           "models": {k: v for k, v in prev.get("models", {}).items() if k in MAP and k not in only}}
    pct = np.array([1.0, 0.5, 0.2, 0.1, 0.05, 0.02])
    conds = [{}] + [c["conditions"] for c in curves if c.get("conditions")]
    direct_jobs = []
    with Pool(os.cpu_count() or 1) as pool:
        for name in only:
            res = {"model_only_respiration_vs_activity_left": {}, "grid_checks": {}, "curves": []}
            if mode == "grid":
                gc = grid_curves(name, conds, pool)
                for (p, ck), (cv, rep) in gc.items():
                    res["grid_checks"][f"{p}|{ck}"] = rep
                for step, p in MAP[name].items():
                    cv, rep = gc[(p, _cond_key({}))]
                    res["model_only_respiration_vs_activity_left"][step] = (
                        dict(zip(map(str, pct), np.round(cv(pct), 4).tolist())) if cv else f"no curve: {rep}")
            for c in curves:
                step, ck = c["step"], _cond_key(c.get("conditions"))
                if step not in MAP[name]:
                    res["curves"].append({"id": c["id"], "verdict": "CANNOT_VERIFY", "why": f"{name} has no {step}"})
                    continue
                if mode == "direct":
                    if name in OCTAVE or c.get("conditions"):
                        res["curves"].append({"id": c["id"], "step": step, "verdict": "CANNOT_VERIFY", "why": "direct mode: Python engines, default conditions only"})
                    else:
                        direct_jobs.append((name, step, c["id"], c["I"], c["y"]))
                    continue
                cv, rep = gc[(MAP[name][step], ck)]
                if cv is None or not rep.get("check_ok"):
                    res["curves"].append({"id": c["id"], "step": step, "verdict": "CANNOT_VERIFY", "why": f"grid not usable: {rep}"})
                    continue
                I = np.array(c["I"], float)
                kd, rmse = best_kd(I, np.array(c["y"], float), cv)
                row = {"id": c["id"], "step": step, "kd": kd, "rmse": rmse, "verdict": "PASS" if rmse <= RMSE_PASS else "FAIL"}
                if float(np.min(1.0 / (1.0 + I / kd))) < cv.floor:
                    row["note"] = f"fit reaches activity < {cv.floor:g} (lowest solved level); model value held there"
                res["curves"].append(row)
            out["models"][name] = res
        if direct_jobs:
            for name, row in pool.map(_direct_fit, direct_jobs):
                out["models"][name]["curves"].append(row)
    for name in only:
        res = out["models"][name]
        v = {r["verdict"] for r in res["curves"]}
        res["data_verdict"] = ("CANNOT_VERIFY" if not curves else "FAIL" if "FAIL" in v
                               else "CANNOT_VERIFY" if "CANNOT_VERIFY" in v else "PASS")
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(dst, "w"), indent=1)
    print(json.dumps({n: {"data_verdict": r["data_verdict"], "curves": r["curves"]} for n, r in out["models"].items()}, indent=1))
    print(f"seconds {out['seconds']}")


if __name__ == "__main__":
    main()
