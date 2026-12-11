"""Score the models on Rossignol 1999 (thresholds) and 2000 (control coefficients), rat heart. Rule fixed in ROSSIGNOL_SPLIT.md.

Usage: python scripts/rossignol_score.py   -> predictions/model_selection/rossignol_heart_scores.json
No parameter is changed; Wu 'fitted' reads the frozen multipliers from wu2007_fit.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from cell.organelles.mitochondrion import Mitochondrion, Ports
from threshold_prediction import ACT, curve, t10, two_line
import wu_heldout as W

OUT = ROOT / "predictions" / "model_selection"
TARGET = {k: v for k, v in yaml.safe_load((ROOT / "verifier/data/heldout.yaml").read_text())["observables"].items() if k.startswith("rossignol_heart_")}
STEPS = {"complexI": ("x_C1", "X_C1"), "complexIII": ("x_C3", "X_C3"), "complexIV": ("x_C4", "X_C4"), "atpsynthase": ("x_F1", "X_F1"), "ant": ("x_ANT", "X_ANT")}
INH = (100 - ACT).astype(float)


def beard(o2: float) -> dict:
    thr, cc = {}, {}
    for s, (p, _) in STEPS.items():
        j = curve(p, o2)
        thr[s] = two_line(INH, j / j[0])
    m = Mitochondrion()
    base = dict(ADP=1.3e-3, ATP=0.0, Pi=1e-2, pH=7.1, K=0.15)
    for x in sorted({26.0, 60.0, 120.0, o2}):
        if x <= o2:
            m.steady_state(Ports(O2=x * 1e-6, **base), t_max=20000.0, tol=1e-5)
    j0 = m.steady_state(Ports(O2=o2 * 1e-6, **base), t_max=20000.0, tol=1e-5).o2_consumption
    for s, (p, _) in STEPS.items():
        js = []
        for pct in (99, 101):
            m.set_activity(p, float(pct))
            js.append(m.steady_state(Ports(O2=o2 * 1e-6, **base), t_max=20000.0, tol=1e-5).o2_consumption)
        m.set_activity(p, 100.0)
        cc[s] = (js[1] - js[0]) / j0 / 0.02
    return {"thr": thr, "cc": cc}


def wu(mult: dict, o2: float) -> dict:
    thr = {s: W.thresholds(mult, X, o2)[1] for s, (_, X) in STEPS.items()}
    c = W.cond(o2=o2)
    j0 = W.make(mult).steady_state(c)
    cc = {}
    for s, (_, X) in STEPS.items():
        js = []
        for pct in (99, 101):
            w = W.make(mult)
            w.steady_state(c)
            w.set_activity(X, pct * mult.get(X, 1.0))
            js.append(w.steady_state(c))
        cc[s] = (js[1] - js[0]) / j0 / 0.02
    return {"thr": thr, "cc": cc}


def judge(res: dict) -> dict:
    rows, ok = {}, True
    for kind, key in (("thr", "threshold"), ("cc", "control")):
        for s, v in res[kind].items():
            t = TARGET[f"rossignol_heart_{key}_{s}{'_pct' if kind == 'thr' else ''}"]
            gap = abs(v - t["value"])
            passed = bool(gap <= t["tolerance"])
            counted = t["status"] == "clean"
            rows[f"{key}_{s}"] = {"model": round(float(v), 3), "measured": t["value"], "gap": round(float(gap), 3), "tol": t["tolerance"], "pass": passed, "counted": counted}
            ok &= passed or not counted
    return {"items": rows, "n_counted": sum(r["counted"] for r in rows.values()), "n_pass": sum(r["pass"] and r["counted"] for r in rows.values()), "heldout_pass": bool(ok)}


def main() -> None:
    fit = json.loads((OUT / "wu2007_fit.json").read_text())["best"]["mult"]
    runs = {"beard2005_O2_26": lambda: beard(26.0), "wu2007_published_O2_26": lambda: wu({}, 26.0), "wu2007_fitted_O2_26": lambda: wu(fit, 26.0),
            "wu2007_published_O2_200": lambda: wu({}, 200.0), "wu2007_fitted_O2_200": lambda: wu(fit, 200.0)}
    out = {}
    for name, f in runs.items():
        out[name] = judge(f())
        print(name, out[name]["n_pass"], "/", out[name]["n_counted"], "heldout_pass", out[name]["heldout_pass"], flush=True)
    (OUT / "rossignol_heart_scores.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
