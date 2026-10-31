"""Round 2 scoring (HELDOUT_ROUND2.md): control coefficients against the locked Tepp 2011 (J_ATP) and Moreno-Sanchez 1991 (JO2) items.
All items are reference_only, so nothing here can make a model PASS. Run once after the refit. Output: predictions/model_selection/round2_scores.json
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from cell.organelles.mitochondrion import Mitochondrion, Ports
import wu_heldout as W

OUT = ROOT / "predictions" / "model_selection"
OBS = {k: v for k, v in yaml.safe_load((ROOT / "verifier/data/heldout.yaml").read_text())["observables"].items() if k.startswith(("tepp2011", "morenosanchez1991"))}
STEPS = {"complexI": ("x_C1", "X_C1"), "complexIII": ("x_C3", "X_C3"), "complexIV": ("x_C4", "X_C4"), "atpsynthase": ("x_F1", "X_F1"), "ant": ("x_ANT", "X_ANT")}


def beard() -> dict:
    m, base = Mitochondrion(), dict(ADP=1.3e-3, ATP=0.0, Pi=1e-2, pH=7.1, K=0.15)
    p = Ports(O2=26e-6, **base)
    m.steady_state(p, t_max=20000.0, tol=1e-5)
    o0 = m.steady_state(p, t_max=20000.0, tol=1e-5)
    cc = {"o2": {}, "atp_export": {}}
    for s, (k, _) in STEPS.items():
        o = []
        for pct in (99, 101):
            m.set_activity(k, float(pct))
            o.append(m.steady_state(p, t_max=20000.0, tol=1e-5))
        m.set_activity(k, 100.0)
        cc["o2"][s] = (o[1].o2_consumption - o[0].o2_consumption) / o0.o2_consumption / 0.02
        cc["atp_export"][s] = (o[1].atp_export_flux - o[0].atp_export_flux) / o0.atp_export_flux / 0.02
    return cc


def wu(mult: dict) -> dict:
    c = W.cond(o2=26.0)
    w0 = W.make(mult)
    j0 = w0.steady_state(c)
    a0 = w0.probe("J_ANT")
    cc = {"o2": {}, "atp_export": {}}
    for s, (_, X) in STEPS.items():
        r = []
        for pct in (99, 101):
            w = W.make(mult)
            w.steady_state(c)
            w.set_activity(X, pct * mult.get(X, 1.0))
            r.append((w.steady_state(c), w.probe("J_ANT")))
        cc["o2"][s] = (r[1][0] - r[0][0]) / j0 / 0.02
        cc["atp_export"][s] = (r[1][1] - r[0][1]) / a0 / 0.02
    return cc


def main() -> None:
    fit = json.loads((OUT / "wu2007_fit.json").read_text())["best"]["mult"]
    res = {"beard2005": beard(), "wu2007_published": wu({}), "wu2007_fitted": wu(fit)}
    table = {}
    for name, obs in OBS.items():
        step = name.rsplit("_", 1)[1] if name.startswith("tepp") else name.split("_")[2]
        flux = obs["flux"]
        row = {"measured": obs["value"], "flux": flux, "status": obs["status"]}
        for m, r in res.items():
            v = r[flux][step]
            row[m] = {"model": round(float(v), 3), "gap": round(abs(v - obs["value"]), 3), "within_tol": bool(abs(v - obs["value"]) <= obs["tolerance"])}
        table[name] = row
    out = {"cc": res, "items": table}
    (OUT / "round2_scores.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(table, indent=1))


if __name__ == "__main__":
    main()
