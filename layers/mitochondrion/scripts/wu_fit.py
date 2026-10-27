"""Refit of Wu 2007 (ANT-patched) exactly as specified in FIT_PLAN.md. Fit data only; held-out data are not touched here."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wu_eval import evaluate, summarize

FREE = ["X_Hle", "X_C4", "X_ANT", "X_mdh", "X_C3"]
LO, HI = 0.2, 5.0
SUB = "pyr_mal"
OUT = Path(__file__).resolve().parents[1] / "predictions" / "model_selection" / "wu2007_fit.json"
CACHE: dict = {}
LOG: list = []


def zvec(theta):
    over = {n: 100.0 * float(np.exp(t)) for n, t in zip(FREE, theta)}
    rows = evaluate(SUB, over, cache=CACHE)
    z = np.array([(m - d) / np.hypot(sg, 0.05 * abs(d)) for _, _, _, d, m, sg in rows])
    z = np.nan_to_num(z, nan=50.0, posinf=50.0, neginf=-50.0)
    LOG.append({"mult": dict(zip(FREE, np.exp(theta).round(4).tolist())), "cost": float((z**2).sum())})
    print(f"  eval {len(LOG):3d} mult={np.exp(theta).round(3).tolist()} rms_z={np.sqrt(np.mean(z**2)):.3f}", flush=True)
    return z


def main():
    rng = np.random.default_rng(20261027)
    starts = [np.zeros(len(FREE))] + [rng.uniform(np.log(LO), np.log(HI), len(FREE)) for _ in range(3)]
    results = []
    for k, x0 in enumerate(starts):
        print(f"start {k}: mult={np.exp(x0).round(3).tolist()}", flush=True)
        t = time.time()
        r = least_squares(zvec, x0, bounds=(np.log(LO), np.log(HI)), method="trf", ftol=1e-6, xtol=1e-6, max_nfev=80, diff_step=0.05)
        mult = np.exp(r.x)
        at_bound = [n for n, m in zip(FREE, mult) if m <= LO * 1.001 or m >= HI * 0.999]
        results.append({"start": k, "x0": np.exp(x0).tolist(), "mult": dict(zip(FREE, mult.tolist())), "cost": float(2 * r.cost),
                        "rms_z": float(np.sqrt(2 * r.cost / len(r.fun))), "at_bound": at_bound, "status": int(r.status), "nfev": int(r.nfev),
                        "seconds": time.time() - t})
        print(f"  -> rms_z={results[-1]['rms_z']:.3f} mult={mult.round(3).tolist()} at_bound={at_bound} ({results[-1]['seconds']:.0f}s)", flush=True)
        OUT.write_text(json.dumps({"free": FREE, "bounds": [LO, HI], "results": results}, indent=1))
    best = min(results, key=lambda r: r["cost"])
    print("BEST start", best["start"], best["mult"], "rms_z", best["rms_z"], flush=True)
    rows = evaluate(SUB, {n: 100.0 * m for n, m in best["mult"].items()}, cache=CACHE)
    for k, v in summarize(rows).items():
        print(f"  {k:26s} z_rms={v[0]:6.2f} bias={v[1]:+9.4f}")
    OUT.write_text(json.dumps({"free": FREE, "bounds": [LO, HI], "results": results, "best": best}, indent=1))


if __name__ == "__main__":
    main()
