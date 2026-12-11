"""Scrutiny of the Gate 1 titration test (TEST_SCRUTINY_PLAN.md, committed before any result).

Model-vs-model on synthetic curves only: no measured data is read, admitted or scored; no model parameter changes.
D1 discrimination, D2 pass mark, D3 binding law (tight binding / Morrison), D4 residual respiration.
Single process, existing grids only (no new solves). Writes predictions/test_scrutiny/results.json.

usage: uv run python scripts/test_scrutiny.py"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from model.engine import curve_grid as G  # noqa: E402

_spec = importlib.util.spec_from_file_location("titration_test", ROOT / "scripts" / "titration_test.py")
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)

OUT = ROOT / "predictions" / "test_scrutiny"
ENGINES = ("beard2005", "wu2007", "beardlab", "collins2016")
STEPS = ("C1", "C3", "C4", "F1", "ANT")
INHIB = {"C1": "rotenone", "C3": "antimycin", "C4": "cyanide", "F1": "oligomycin", "ANT": "CAT"}
TIGHT = ("C1", "C3", "F1", "ANT")
PASS = T.RMSE_PASS
SIGMAS = (0.02, 0.05, 0.10)
REPS = 200
SEED = 20261123
RATIOS = (1.0, 10.0, 100.0)
RESID = (0.02, 0.05)
N_DOSES = 10


# ---------- curves ----------
def load_curves() -> dict:
    """{(engine, step): {"curve": Curve, "provisional": bool, "check": float}} for every usable grid."""
    out = {}
    msf = Path(T.GRID_DIR) / "multistability.json"
    ms = json.loads(msf.read_text()) if msf.exists() else {}
    for e in ENGINES:
        for s in STEPS:
            if e in T.OCTAVE:
                pts = G.octave_points(e, s, Path(T.GRID_DIR))
                prov = bool(ms.get(f"{e}/{s}", {}).get("multistable_flag")) and not T._all_cold(e, s)
            else:
                cache = json.loads(Path(T.CACHE_DIR, f"{e}_curves.json").read_text())
                pts = cache.get(f"{s}|{T._cond_key({})}", {})
                prov = False
            if not pts:
                continue
            cv, rep = G.from_points(pts, s)
            if cv is None or not rep.get("check_ok"):
                continue
            out[(e, s)] = {"curve": cv, "provisional": prov, "check": rep["check_max_abs_err"]}
    return out


def proportional(a):
    return np.asarray(a, float)


# ---------- binding laws ----------
def a_simple(I, K):
    return 1.0 / (1.0 + I / K)


def a_morrison(I, K, E):
    """Fraction of enzyme free (tight binding, total inhibitor I, total sites E). E = 0 gives a_simple. Stable form."""
    I, K, E = np.broadcast_arrays(np.asarray(I, float), np.asarray(K, float), np.asarray(E, float))
    d = E - I - K
    r = np.sqrt(d * d + 4.0 * E * K)
    with np.errstate(divide="ignore", invalid="ignore"):
        pos = (d + r) / (2.0 * E)
        neg = 2.0 * K / (r - d)
    return np.where(d >= 0, pos, neg)


# ---------- synthetic data ----------
def i_max(truth, law) -> float:
    """Smallest dose where truth(law(I)) has made 95% of its drop to its lowest solved level (Kd* = 1)."""
    y_inf = float(truth(truth.floor)) if hasattr(truth, "floor") else 0.0
    target = 0.95 * (1.0 - y_inf)
    grid = np.logspace(-4, 13, 4000)
    drop = 1.0 - truth(law(grid))
    k = int(np.argmax(drop >= target))
    if drop[k] < target:
        return float(grid[-1])
    lo, hi = (grid[k - 1] if k else 0.0), grid[k]
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if 1.0 - float(truth(law(np.array([mid])))[0]) >= target:
            hi = mid
        else:
            lo = mid
    return float(hi)


def doses(imax: float, design: str) -> np.ndarray:
    if design == "L":
        return np.linspace(0.0, imax, N_DOSES + 1)
    return np.concatenate([[0.0], np.geomspace(imax / 1000.0, imax, N_DOSES)])


# ---------- fits ----------
def floor_of(cand) -> float:
    return getattr(cand, "floor", G.A_LOG_MIN)


def below_floor(I: np.ndarray, kd: np.ndarray, cand) -> np.ndarray:
    """Per row: does the fit put the top dose below the candidate's lowest solved activity (value held there)?"""
    return 1.0 / (1.0 + np.max(I) / kd) < floor_of(cand)


def fit_simple(I: np.ndarray, Y: np.ndarray, cand) -> tuple[np.ndarray, np.ndarray]:
    """Vectorised copy of titration_test.best_kd over replicate rows of Y (R, n). Returns (kd, rmse) per row."""
    Y = np.atleast_2d(Y)
    grid = T.kd_grid(I, floor_of(cand))
    M = cand(1.0 / (1.0 + I[None, :] / grid[:, None]))              # (400, n)
    errs = np.sqrt(np.mean((M[None, :, :] - Y[:, None, :]) ** 2, axis=2))  # (R, 400)
    i = np.argmin(errs, axis=1)
    lo, hi = grid[np.maximum(i - 1, 0)], grid[np.minimum(i + 1, len(grid) - 1)]

    def err(kd):
        m = cand(1.0 / (1.0 + I[None, :] / kd[:, None]))
        return np.sqrt(np.mean((m - Y) ** 2, axis=1))

    for _ in range(25):
        la, lh = np.log(lo), np.log(hi)
        a, b = np.exp(la + 0.382 * (lh - la)), np.exp(la + 0.618 * (lh - la))
        left = err(a) < err(b)
        hi = np.where(left, b, hi)
        lo = np.where(left, lo, a)
    kd = np.sqrt(lo * hi)
    return kd, err(kd)


def fit_morrison(I: np.ndarray, y: np.ndarray, cand) -> dict:
    """Kd and E both fitted (one data row). Grid over (K, E incl. 0) then Nelder-Mead in log space; the protocol
    fit (E = 0) is included, so this can only match or beat it."""
    med = np.median(I[I > 0])
    kg = T.kd_grid(I, floor_of(cand))
    Ks = np.geomspace(kg[0], kg[-1], 121)
    Es = np.concatenate([[0.0], med * np.logspace(-3, 3, 61)])
    KK, EE = np.meshgrid(Ks, Es, indexing="ij")
    A = a_morrison(I[None, None, :], KK[..., None], EE[..., None])
    err = np.sqrt(np.mean((cand(A) - y) ** 2, axis=2))
    kd0, r0 = fit_simple(I, y, cand)
    best = {"K": float(kd0[0]), "E": 0.0, "rmse": float(r0[0])}
    j = np.unravel_index(np.argmin(np.where(EE > 0, err, np.inf)), err.shape)

    def f(p):
        K, E = 10.0 ** p
        return float(np.sqrt(np.mean((cand(a_morrison(I, K, E)) - y) ** 2)))

    res = minimize(f, np.log10([KK[j], EE[j]]), method="Nelder-Mead",
                   options={"xatol": 1e-6, "fatol": 1e-10, "maxiter": 2000})
    if res.fun < best["rmse"]:
        best = {"K": float(10 ** res.x[0]), "E": float(10 ** res.x[1]), "rmse": float(res.fun)}
    return best


def verify_fitter(curves, rng) -> float:
    """Vectorised fit must reproduce titration_test.best_kd exactly (plan: max |dRMSE| <= 1e-9), on single rows and on
    one 50-row batch per case (the batched path is what D1/D2 use); Kd is compared too."""
    keys = list(curves)
    worst = 0.0
    for _ in range(20):
        tk, ck = keys[rng.integers(len(keys))], keys[rng.integers(len(keys))]
        tr, ca = curves[tk]["curve"], curves[ck]["curve"]
        I = doses(i_max(tr, lambda I: a_simple(I, 1.0)), "LG"[rng.integers(2)])
        Y = tr(a_simple(I, 1.0))[None, :] + np.c_[np.zeros(50), rng.normal(0, 0.05, (50, len(I) - 1))]
        kd_v, r_v = fit_simple(I, Y, ca)
        for k in range(50):
            kd_ref, r_ref = T.best_kd(I, Y[k], ca)
            worst = max(worst, abs(float(r_v[k]) - r_ref), abs(float(kd_v[k]) - kd_ref) / kd_ref)
    for _ in range(100):
        tk, ck = keys[rng.integers(len(keys))], keys[rng.integers(len(keys))]
        tr, ca = curves[tk]["curve"], curves[ck]["curve"]
        law = lambda I: a_simple(I, 1.0)  # noqa: E731
        I = doses(i_max(tr, law), "LG"[rng.integers(2)])
        y = tr(law(I)) + np.r_[0.0, rng.normal(0, 0.05, len(I) - 1)]
        kd_ref, r_ref = T.best_kd(I, y, ca)
        kd_v, r_v = fit_simple(I, y, ca)
        worst = max(worst, abs(float(r_v[0]) - r_ref), abs(float(kd_v[0]) - kd_ref) / kd_ref)
    return worst


def shape_facts(c) -> dict:
    """a_half: activity where J/J(1) first falls to 0.5 (None if it never does down to the floor);
    a_half_drop: activity where J/J(1) has made half of its drop to its floor value. Both by bisection on the curve."""
    y_floor = float(c(c.floor))
    aa = np.logspace(0, np.log10(c.floor), 4000)
    y = c(aa)

    def cross(level):
        k = int(np.argmax(y <= level))
        return None if y[k] > level else float(aa[k])
    return {"floor": c.floor, "y_at_floor": y_floor, "a_half": cross(0.5), "a_half_drop": cross(1 - (1 - y_floor) / 2),
            "tail_slope_last_decade": float(c(c.floor * 10) - y_floor) if c.floor < 1e-4 else None}


# ---------- checks ----------
def main() -> None:
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    curves = load_curves()
    worst = verify_fitter(curves, np.random.default_rng(SEED + 1))
    if worst > 1e-9:
        raise SystemExit(f"vectorised fitter differs from best_kd by {worst:g} > 1e-9; plan says use the original")
    simple = lambda I: a_simple(I, 1.0)  # noqa: E731
    res = {"plan": "TEST_SCRUTINY_PLAN.md", "seed": SEED, "reps": REPS, "pass_mark": PASS,
           "fitter_check_max_abs_drmse": worst,
           "curves": {f"{e}/{s}": {"provisional": v["provisional"], "check": v["check"], **shape_facts(v["curve"])}
                      for (e, s), v in curves.items()},
           "D1": {}, "D2": {}, "D3": {}, "D4": {}}
    for s in STEPS:
        engs = [e for e in ENGINES if (e, s) in curves]
        cands = {e: curves[(e, s)]["curve"] for e in engs} | {"proportional": proportional}
        for design in ("L", "G"):
            tag = f"{s}/{design}"
            d1 = {"noise_free": {}, "noisy_pass_rate": {}}
            d2 = {}
            for tr in engs:
                tc = curves[(tr, s)]["curve"]
                I = doses(i_max(tc, simple), design)
                y = tc(simple(I))
                fits = {c: fit_simple(I, y, cf) for c, cf in cands.items()}
                d1["noise_free"][tr] = {c: float(f[1][0]) for c, f in fits.items()}
                d1.setdefault("below_floor", {})[tr] = [c for c, f in fits.items() if bool(below_floor(I, f[0], cands[c])[0])]
                d1["noisy_pass_rate"][tr] = {}
                for sg in SIGMAS:
                    Y = y[None, :] + np.c_[np.zeros(REPS), rng.normal(0, sg, (REPS, len(I) - 1))]
                    d1["noisy_pass_rate"][tr][str(sg)] = {c: float(np.mean(fit_simple(I, Y, cf)[1] <= PASS))
                                                         for c, cf in cands.items()}
                d2[tr] = {str(sg): d1["noisy_pass_rate"][tr][str(sg)][tr] for sg in SIGMAS}
            pairs = {}
            for i, a in enumerate(engs):
                for b in engs[i + 1:]:
                    fa, fb = d1["noise_free"][a][b] > PASS, d1["noise_free"][b][a] > PASS
                    pairs[f"{a}|{b}"] = "separable" if fa and fb else "one-way" if fa or fb else "inseparable"
            d1["pairs"] = pairs
            d1["proportional_passes"] = {tr: d1["noise_free"][tr]["proportional"] <= PASS for tr in engs}
            res["D1"][tag], res["D2"][tag] = d1, d2

            # D3: tight-binding truth, fitted with the protocol law and with Morrison (Kd and E fitted)
            d3 = {}
            for r in RATIOS:
                law = lambda I, r=r: a_morrison(I, 1.0, r)  # noqa: E731
                d3[str(r)] = {}
                for tr in engs:
                    tc = curves[(tr, s)]["curve"]
                    I = doses(i_max(tc, law), design)
                    y = tc(law(I))
                    row = {}
                    for c, cf in cands.items():
                        m = fit_morrison(I, y, cf)
                        row[c] = {"simple_rmse": float(fit_simple(I, y, cf)[1][0]), "morrison_rmse": m["rmse"],
                                  "morrison_E_over_K": (m["E"] / m["K"]) if m["K"] else None}
                    d3[str(r)][tr] = row
            # discrimination under the Morrison fit, protocol-law truth (cost of the extra freedom)
            d3["simple_truth_morrison_fit"] = {}
            for tr in engs:
                tc = curves[(tr, s)]["curve"]
                I = doses(i_max(tc, simple), design)
                y = tc(simple(I))
                d3["simple_truth_morrison_fit"][tr] = {c: fit_morrison(I, y, cf)["rmse"] for c, cf in cands.items()}
            res["D3"][tag] = d3

            # D4: residual (inhibitor-insensitive) rate b, truth's own curve, noise-free
            d4 = {}
            for b in RESID:
                d4[str(b)] = {}
                for tr in engs:
                    tc = curves[(tr, s)]["curve"]
                    I = doses(i_max(tc, simple), design)
                    y = b + (1 - b) * tc(simple(I))
                    d4[str(b)][tr] = float(fit_simple(I, y, tc)[1][0])
            res["D4"][tag] = d4
            print(tag, "done", round(time.time() - t0, 1), "s", flush=True)

    # decision rules (plan)
    d2_fail = [f"{tag}/{tr}" for tag, d in res["D2"].items() for tr, v in d.items() if v["0.05"] < 0.95]
    d3_trig = [f"{tag}/{tr}" for tag, d in res["D3"].items() if tag.split("/")[0] in TIGHT
               for tr, row in d["10.0"].items() if row[tr]["simple_rmse"] > PASS]
    cn_trig = [f"{tag}/{tr}" for tag, d in res["D3"].items() if tag.startswith("C4/")
               for tr, row in d["1.0"].items() if row[tr]["simple_rmse"] > PASS]
    d4_flag = [f"{tag}/{b}/{tr}" for tag, d in res["D4"].items() for b, row in d.items() for tr, v in row.items() if v > PASS]
    res["near_pass_mark"] = sorted(f"{tag} truth={tr} cand={c}: {v:.4f}" for tag, d in res["D1"].items()
                                   for tr, row in d["noise_free"].items() for c, v in row.items()
                                   if c != tr and abs(v - PASS) <= 0.005)
    res["decisions"] = {"D2_too_strict": d2_fail, "D2_rule_triggered": bool(d2_fail),
                        "D3_triggered_tight": d3_trig, "D3_rule_triggered": bool(d3_trig),
                        "D3_cyanide_triggered_at_1": cn_trig, "D4_flagged": d4_flag}
    res["seconds"] = round(time.time() - t0, 1)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res["decisions"], indent=1))
    print("fitter check", worst, "seconds", res["seconds"])


if __name__ == "__main__":
    main()
