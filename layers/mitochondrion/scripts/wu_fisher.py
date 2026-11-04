"""Fisher-information identifiability of the Wu 2007 refit parameters, on the FIT data only (Bose 2003 Tier 1, 45 points). No held-out data.

At a parameter point theta0 (published, or the frozen refit) the weighted residual Jacobian J = dz/dln(theta) (+10% step, same z as FIT_PLAN)
gives F = J^T J. Per parameter: marginal SD (Cramer-Rao, pseudo-inverse), and profile SD = 1/sqrt(Schur complement of F), which is the exact
curvature of the profile likelihood under the quadratic approximation (a real re-optimised profile costs ~25 min per grid point at 18 s per
evaluation). Then a greedy design: which candidate new measurements most reduce the unidentified directions. Candidate measurement errors
are ASSUMPTIONS (listed in the output), not data.
Usage: python scripts/wu_fisher.py   -> predictions/model_selection/wu2007_fisher.json
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "src", ROOT / "scripts"):
    sys.path.insert(0, str(p))
from wu_eval import evaluate
from wu_identifiability import CANDIDATES, SUB, zvec
import wu_heldout as W

OUT = ROOT / "predictions" / "model_selection" / "wu2007_fisher.json"
FIT = ROOT / "predictions" / "model_selection" / "wu2007_fit.json"
STEP = 1.10
# candidate new measurements: name -> (assumed 1-sigma error, kind)
CAND = {"CC_C1": (0.05, "abs"), "CC_C3": (0.05, "abs"), "CC_C4": (0.05, "abs"), "CC_F1": (0.05, "abs"), "CC_ANT": (0.05, "abs"),
        "CC_PiHt": (0.05, "abs"), "CC_Hle": (0.05, "abs"), "state4_JO2": (0.10, "rel"), "state4_dPsi_mV": (5.0, "abs"), "PO_ratio": (0.10, "rel")}


def candidates(mult: dict) -> dict:
    """Candidate observables at activity multipliers `mult` (percent semantics as in wu_heldout.make)."""
    c3 = W.cond()
    base = W.make(mult)
    j0 = base.steady_state(c3)
    out = {"PO_ratio": base.probe("J_F1") / j0}
    for step, X in (("C1", "X_C1"), ("C3", "X_C3"), ("C4", "X_C4"), ("F1", "X_F1"), ("ANT", "X_ANT"), ("PiHt", "X_PiHt"), ("Hle", "X_Hle")):
        js = []
        for pct in (99, 101):
            w = W.make(mult)
            w.steady_state(c3)
            w.set_activity(X, pct * mult.get(X, 1.0))
            js.append(w.steady_state(c3))
        out[f"CC_{step}"] = (js[1] - js[0]) / j0 / 0.02
    w = W.make(mult)
    c4 = W.cond(adp=0.0, atp=0.0)
    try:
        out["state4_JO2"] = w.steady_state(c4)
        out["state4_dPsi_mV"] = w.probe("dPsi")
    except RuntimeError:
        out["state4_JO2"] = out["state4_dPsi_mV"] = float("nan")
    return out


def _cand_job(args):
    mult = args
    return candidates(mult)


def analyse(label: str, base_mult: dict) -> dict:
    over = lambda extra: {k: 100.0 * v for k, v in {**base_mult, **extra}.items()}
    cache: dict = {}
    z0 = zvec(evaluate(SUB, over({}), cache=cache))
    cols, mults = [], [dict(base_mult)]
    for n in CANDIDATES:
        m = {**base_mult, n: base_mult.get(n, 1.0) * STEP}
        z1 = zvec(evaluate(SUB, over(m), cache=cache))
        cols.append(np.nan_to_num((z1 - z0) / np.log(STEP)))
        mults.append(m)
        print(label, n, flush=True)
    J = np.array(cols).T
    with Pool(11) as pool:
        cands = pool.map(_cand_job, mults)
    names = list(CAND)
    base_c = np.array([cands[0][k] for k in names])
    Jc = np.array([[(cands[i + 1][k] - cands[0][k]) / np.log(STEP) / (CAND[k][0] if CAND[k][1] == "abs" else abs(cands[0][k]) * CAND[k][0])
                    for i in range(len(CANDIDATES))] for k in names])  # rows: candidate measurements, columns: parameters, in units of sigma
    return {"label": label, "z0_rms": float(np.sqrt(np.nanmean(z0 ** 2))), "J": J.tolist(), "Jcand": Jc.tolist(), "cand_names": names,
            "cand_values": base_c.tolist(), "n_points": int(len(z0))}


if __name__ == "__main__":
    fit = json.loads(FIT.read_text())["best"]["mult"]
    res = {"parameters": CANDIDATES, "step": STEP, "assumed_candidate_errors": {k: {"sigma": v[0], "kind": v[1]} for k, v in CAND.items()},
           "points": [analyse("published", {}), analyse("refit", fit)]}
    OUT.write_text(json.dumps(res))
    print("wrote", OUT)
