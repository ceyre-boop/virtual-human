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

MAP = {"beard2005": {"complexI": "C1", "complexIII": "C3", "complexIV": "C4", "atpsynthase": "F1", "ant": "ANT"},
       "wu2007": {"complexI": "C1", "complexIII": "C3", "complexIV": "C4", "atpsynthase": "F1", "ant": "ANT"}}
RMSE_PASS = 0.10


def model_curve(engine, par: str, activity_left: np.ndarray) -> np.ndarray:
    j0 = engine.phenotype({})["o2"]
    return np.array([engine.phenotype({par: float(a)})["o2"] / j0 for a in activity_left])


def best_kd(I: np.ndarray, y: np.ndarray, curve_of_a) -> tuple[float, float]:
    ref = np.median(I[I > 0])
    grid = ref * np.logspace(-3, 3, 400)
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


def main() -> None:
    data = yaml.safe_load(open("verifier/data/titration.yaml")) if os.path.exists("verifier/data/titration.yaml") else {"curves": []}
    curves = [c for c in data.get("curves", []) if c.get("rcr", 0) >= 10]
    out = {"protocol": "TITRATION_PROTOCOL.md", "admitted_curves": len(curves), "models": {}}
    pct = np.array([1.0, 0.5, 0.2, 0.1, 0.05, 0.02])  # activity left, for the data-free model-only curve
    for name in MAP:
        eng = get_engine(name)
        res = {"model_only_respiration_vs_activity_left": {}, "data_verdict": "CANNOT_VERIFY" if not curves else "SCORED", "curves": []}
        for step, par in MAP[name].items():
            res["model_only_respiration_vs_activity_left"][step] = dict(zip(map(str, pct), model_curve(eng, par, pct).round(4).tolist()))
        for c in curves:
            step = c["step"]
            if step not in MAP[name]:
                res["curves"].append({"id": c["id"], "verdict": "CANNOT_VERIFY", "why": f"{name} has no {step}"})
                continue
            I, y = np.array(c["I"], float), np.array(c["y"], float)
            kd, rmse = best_kd(I, y, lambda a: model_curve(eng, MAP[name][step], a))
            res["curves"].append({"id": c["id"], "step": step, "kd": kd, "rmse": rmse, "verdict": "PASS" if rmse <= RMSE_PASS else "FAIL"})
        out["models"][name] = res
    json.dump(out, open("predictions/titration_scores.json", "w"), indent=1)
    print(json.dumps({n: {"data_verdict": r["data_verdict"], "curves": r["curves"]} for n, r in out["models"].items()}, indent=1))


if __name__ == "__main__":
    main()
