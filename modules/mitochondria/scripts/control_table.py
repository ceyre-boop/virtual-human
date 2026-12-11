"""Flux control coefficient of every rate parameter on state-3 O2 flux, for Beard 2005, Wu 2007 published and Wu 2007 refit.

Same conditions as the reality check (ADP 1.3 mM, ATP 0, Pi 10 mM, O2 26 uM). CC = (dJ/J)/(dA/A) from a +-1% step.
No parameter is tuned. Output: predictions/model_selection/control_table.json (read by tests/test_physics.py).
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "src", ROOT / "scripts"):
    sys.path.insert(0, str(p))
OUT = ROOT / "predictions" / "model_selection" / "control_table.json"
FIT = ROOT / "predictions" / "model_selection" / "wu2007_fit.json"
EXCLUDE_WU = {"X_CK", "X_HK"}  # creatine kinase / hexokinase act on the clamped buffer, not on the mitochondrion's own fluxes
PASSIVE_WU = ["p_A", "p_PI", "p_TI"]  # passive permeabilities of adenylates / Pi / TCA anions: fluxes with no X_ scaler. Without them the sum is 0.948 (published), 0.828 (refit)
EXCLUDE_BEARD = {"x_buff", "x_MgA"}  # buffering / Mg binding rate scalers (conserve the pool, carry no net flux) checked in the output


def _beard(args):
    from cell.organelles.mitochondrion import Mitochondrion, Ports
    names = args
    base = dict(ADP=1.3e-3, ATP=0.0, Pi=1e-2, pH=7.1, K=0.15, O2=26e-6)
    out = {}
    for n in names:
        js = []
        for pct in (99.0, 101.0):
            m = Mitochondrion()
            m.steady_state(Ports(**base), t_max=20000.0, tol=1e-5)
            m.set_activity(n, pct)
            js.append(m.steady_state(Ports(**base), t_max=20000.0, tol=1e-5).o2_consumption)
        m = Mitochondrion()
        j0 = m.steady_state(Ports(**base), t_max=20000.0, tol=1e-5).o2_consumption
        out[n] = (js[1] - js[0]) / j0 / 0.02
        out["J0"] = j0
    return out


def _wu(args):
    import wu_heldout as W
    names, mult = args
    c = W.cond()
    j0 = W.make(mult).steady_state(c)
    out = {"J0": j0}
    for n in names:
        js = []
        for pct in (99, 101):
            w = W.make(mult)
            w.steady_state(c)
            w.set_activity(n, pct * mult.get(n, 1.0))
            js.append(w.steady_state(c))
        out[n] = (js[1] - js[0]) / j0 / 0.02
    return out


def main() -> None:
    from cell.organelles.mitochondrion.mitochondrion import _CONST as BC
    from cell.organelles.mitochondrion.wu2007 import _CONST as WC
    bn = [n for n in BC if n.startswith("x_") and n not in EXCLUDE_BEARD]
    wn = [n for n in WC if n.startswith("X_") and n not in EXCLUDE_WU] + PASSIVE_WU
    fit = json.loads(FIT.read_text())["best"]["mult"]
    jobs = [("beard2005", _beard, [(c,) for c in (bn[i::6] for i in range(6))]),
            ("wu2007_published", _wu, [(wn[i::6], {}) for i in range(6)]),
            ("wu2007_refit", _wu, [(wn[i::6], fit) for i in range(6)])]
    with Pool(11) as pool:
        res = {}
        for name, fn, parts in jobs:
            merged = {}
            for r in pool.map(fn, [p[0] if name == "beard2005" else p for p in parts]):
                merged.update(r)
            j0 = merged.pop("J0")
            res[name] = {"J0": j0, "cc": merged, "sum": sum(merged.values())}
            print(f"{name}: J0={j0:.5g} sum of CC = {res[name]['sum']:.4f}", flush=True)
    OUT.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
