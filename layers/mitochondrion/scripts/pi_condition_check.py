"""Pi-carrier control at Tepp 2011 conditions (ADP 2 mM, Pi 3 mM, 5 mM glutamate + 2 mM malate) vs the reality-check conditions (Pi 10 mM, pyr+mal).
Condition change only (no parameter changed, no refit). Wu published and refit. Output: predictions/model_selection/pi_condition_check.json"""
import json, sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "src", ROOT / "scripts"):
    sys.path.insert(0, str(p))
import wu_heldout as W
from cell.organelles.mitochondrion.wu2007 import Conditions

STEPS = {"complexI": "X_C1", "complexIII": "X_C3", "complexIV": "X_C4", "ant": "X_ANT", "atpsynthase": "X_F1", "pi_carrier": "X_PiHt", "leak": "X_Hle"}
CONDS = {"reality_check_Pi10_pyrmal": Conditions(ADP=1.3e-3, ATP=1e-9, Pi=10e-3, O2=26e-6, substrates=W.SUB),
         "tepp_Pi3_ADP2_glumal": Conditions(ADP=2e-3, ATP=1e-9, Pi=3e-3, O2=200e-6, substrates={"GLU_c": 5e-3, "MAL_c": 2e-3})}

def job(a):
    mult, cname, X = a
    c = CONDS[cname]
    j0 = W.make(mult).steady_state(c)
    js = []
    for pct in (99, 101):
        w = W.make(mult); w.steady_state(c); w.set_activity(X, pct * mult.get(X, 1.0)); js.append(w.steady_state(c))
    return (js[1] - js[0]) / j0 / 0.02

if __name__ == "__main__":
    fit = json.loads((ROOT / "predictions/model_selection/wu2007_fit.json").read_text())["best"]["mult"]
    out = {}
    with Pool(11) as pool:
        for lab, mult in (("wu_published", {}), ("wu_refit", fit)):
            for cn in CONDS:
                r = pool.map(job, [(mult, cn, X) for X in STEPS.values()])
                out[f"{lab}|{cn}"] = dict(zip(STEPS, [round(v, 4) for v in r]))
                print(lab, cn, out[f"{lab}|{cn}"], flush=True)
    (ROOT / "predictions/model_selection/pi_condition_check.json").write_text(json.dumps(out, indent=1))
