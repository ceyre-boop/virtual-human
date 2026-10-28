"""Held-out scoring for the Wu 2007 refit, exactly as specified in FIT_PLAN.md. Run ONCE, after the parameter set is frozen.

Usage: python scripts/wu_heldout.py [published|fitted]   (fitted reads predictions/model_selection/wu2007_fit.json -> best)
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from cell.organelles.mitochondrion.wu2007 import Conditions, Wu2007, _CONST
from threshold_prediction import ACT, t10, two_line
from wu_eval import SUBSTRATES, FLOOR

SUB = SUBSTRATES["pyr_mal"]
OUT = ROOT / "predictions" / "model_selection"
MEASURED_IV = [58.0, 39.0, 65.0, 80.0]  # Spagnolo 2023 x3; Rossignol 1999 (secondary)


def make(mult: dict) -> Wu2007:
    w = Wu2007()
    for n, m in mult.items():
        w.set_activity(n, 100.0 * m)
    return w


def cond(adp=1.3, atp=0.0, pi=10.0, o2=200.0) -> Conditions:
    return Conditions(ADP=max(adp * 1e-3, FLOOR), ATP=max(atp * 1e-3, FLOOR), Pi=pi * 1e-3, O2=o2 * 1e-6, substrates=SUB)


def p50(mult: dict) -> float:
    """O2 at half the state-3 consumption at 26 uM (same definition as model/gates/runner.py), ADP 1 mM, ATP floor, Pi 10 mM."""
    w = make(mult)
    vmax = w.steady_state(cond(adp=1.0, o2=26.0))
    lo, hi = 1e-3, 26.0
    for _ in range(30):
        mid = float(np.sqrt(lo * hi))
        if w.steady_state(cond(adp=1.0, o2=mid)) < 0.5 * vmax:
            lo = mid
        else:
            hi = mid
    return float(np.sqrt(lo * hi))


def cytc_liver(mult: dict) -> float:
    from cell.organelles.mitochondrion.wu2007 import _STATE
    w = make(mult)
    w.steady_state(cond(adp=0.5, atp=0.87, o2=50.0))
    return float(w._states[_STATE["Cred_i"]] / w._const[_CONST["cytC_tot"]])


def thresholds(mult: dict, param: str, o2: float):
    w = make(mult)
    c = cond(o2=o2)
    w.steady_state(c)
    jo2 = []
    for a in ACT:
        if a == 0:
            jo2.append(0.0)
            continue
        w.set_activity(param, float(a) * mult.get(param, 1.0))
        try:
            jo2.append(w.steady_state(c))
        except RuntimeError:
            jo2.append(float("nan"))
    jo2 = np.array(jo2)
    rel = jo2 / jo2[0]
    inh = (100 - ACT).astype(float)
    ok = ~np.isnan(rel)
    return t10(inh[ok], rel[ok]), two_line(inh[ok], rel[ok])


def control(mult: dict) -> dict:
    c = cond()
    base = make(mult)
    j0 = base.steady_state(c)
    tab = {}
    for e in [n for n in _CONST if n.startswith("X_") and n not in ("X_CK", "X_HK")]:
        js = []
        for pct in (99, 101):
            w = make(mult)
            w.steady_state(c)
            w.set_activity(e, pct * mult.get(e, 1.0))
            js.append(w.steady_state(c))
        tab[e] = (js[1] - js[0]) / j0 / 0.02
    tab["J0"] = j0
    return tab


def main(which: str) -> None:
    mult = {} if which == "published" else json.loads((OUT / "wu2007_fit.json").read_text())["best"]["mult"]
    res = {"which": which, "mult": mult}
    res["P50_uM"] = p50(mult)
    res["H2_pass"] = abs(res["P50_uM"] - 0.35) <= 0.07
    res["H2_near"] = abs(res["P50_uM"] - 0.35) <= 0.14
    res["H3_cytc_liver"] = cytc_liver(mult)
    for o2 in (200.0, 26.0):
        t, b = thresholds(mult, "X_C4", o2)
        gap_t, gap_b = min(abs(t - m) for m in MEASURED_IV), min(abs(b - m) for m in MEASURED_IV)
        res[f"ComplexIV_O2_{o2:g}"] = {"T10": t, "two_line": b, "gap_T10": gap_t, "gap_two_line": gap_b, "pass_both": gap_t <= 10 and gap_b <= 10}
        t1, b1 = thresholds(mult, "X_C1", o2)
        res[f"ComplexI_O2_{o2:g}_unscored"] = {"T10": t1, "two_line": b1}
    tab = control(mult)
    chain = sum(tab[k] for k in ("X_C1", "X_C3", "X_C4"))
    phos = sum(tab[k] for k in ("X_F1", "X_ANT", "X_PiHt"))
    res["control"] = {k: round(v, 5) for k, v in tab.items() if k == "J0" or abs(v) > 0.004}
    res["summation"] = sum(v for k, v in tab.items() if k != "J0")
    res["summation_ok"] = abs(res["summation"] - 1) <= 0.05
    res["chain_share"], res["phos_share"], res["control_check_pass"] = chain, phos, chain > phos
    (OUT / f"wu2007_heldout_{which}.json").write_text(json.dumps(res, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)))
    print(json.dumps(res, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "published")
