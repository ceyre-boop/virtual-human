"""Evaluate the Wu et al. 2007 model (ANT-patched) against the repo's digitized Bose 2003 data (Tier 1) and Tier-2 values.

Conditions in, observables out; no model constant is touched unless `overrides` (activity multipliers) are passed.
"""
from __future__ import annotations

import sys
from functools import partial
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cell.organelles.mitochondrion.wu2007 import Conditions, Wu2007, _CONST

EXP = ROOT / "model" / "gates" / "experiments"
SUBSTRATES = {"pyr_mal": {"PYR_c": 5e-3, "MAL_c": 2e-3}, "glu_mal": {"GLU_c": 1e-2, "MAL_c": 2e-3}}
FLOOR = 1e-9
OBS = {"nadh_fraction", "cytc_reduced_fraction", "matrix_ph", "membrane_potential", "mvo2_norm"}


def observe(w: Wu2007) -> dict[str, float]:
    S = w._states
    from cell.organelles.mitochondrion.wu2007 import _STATE

    return {
        "nadh_fraction": float(S[_STATE["NADH_x"]] / w._const[_CONST["NAD_tot"]]),
        "cytc_reduced_fraction": float(S[_STATE["Cred_i"]] / w._const[_CONST["cytC_tot"]]),
        "matrix_ph": float(-np.log10(S[_STATE["H_x"]])),
        "membrane_potential": float(S[_STATE["dPsi"]]),
        "mvo2": w.j_o2(),
    }


def steady(args) -> dict[str, float]:
    """args = (conditions dict, substrate key, overrides dict). Returns observables, or NaNs if no steady state."""
    cond, sub, overrides, warm = args
    c = Conditions(ADP=max(cond["ADP_mM"] * 1e-3, FLOOR), ATP=max(cond["ATP_mM"] * 1e-3, FLOOR), Pi=cond["Pi_mM"] * 1e-3,
                   pH=cond["pH"], K=cond["K_mM"] * 1e-3, Mg=cond.get("Mg_mM", 5.0) * 1e-3, O2=cond["O2_uM"] * 1e-6,
                   substrates=SUBSTRATES[sub])
    w = Wu2007()
    if warm is not None:
        w._states[:] = warm  # steady state of a neighbouring parameter set: only a starting guess, the solve is unchanged
    try:
        for name, pct in overrides.items():
            w.set_activity(name, pct)
        w.steady_state(c)
        return observe(w), np.array(w._states)
    except Exception:
        return {k: float("nan") for k in ("nadh_fraction", "cytc_reduced_fraction", "matrix_ph", "membrane_potential", "mvo2")}, warm


def tier1() -> list[dict]:
    return [yaml.safe_load(p.read_text()) for p in sorted(EXP.glob("t1_*.yaml"))]


def residual_jobs(sub: str, overrides: dict) -> tuple[list, list]:
    """One job per data point. Returns (jobs, meta) where meta rows are (exp_id, quantity, x, data, sigma, is_anchor)."""
    jobs, meta = [], []
    for e in tier1():
        c = dict(e["conditions"])
        for p in e["points"]:
            if p.get("data") is None:
                continue
            cond = {**c, "Pi_mM": p["x"]}
            jobs.append((cond, sub, overrides))
            meta.append((e["id"], e["quantity"], p["x"], p["data"], p["sigma_data"], bool(p.get("is_scale_anchor")), e.get("normalize")))
    return jobs, meta


def evaluate(sub: str, overrides: dict | None = None, procs: int = 11, cache: dict | None = None):
    overrides = overrides or {}
    jobs, meta = residual_jobs(sub, overrides)
    anchors = {}
    for m in meta:
        if m[6]:
            anchors[m[0]] = {**[e for e in tier1() if e["id"] == m[0]][0]["conditions"], "ADP_mM": m[6]["anchor_adp_mM"], "Pi_mM": m[6]["anchor_Pi_mM"]}
    anchor_jobs = [(a, sub, overrides) for a in anchors.values()]
    alljobs = jobs + anchor_jobs
    cache = cache if cache is not None else {}
    keys = [(sub, tuple(sorted((k, v) for k, v in j[0].items())), ) for j in alljobs]
    with Pool(procs) as pool:
        res = pool.map(steady, [(j[0], j[1], j[2], cache.get(k)) for j, k in zip(alljobs, keys)])
    for k, (_, st) in zip(keys, res):
        if st is not None:
            cache[k] = st
    res = [o for o, _ in res]
    pts, anc = res[: len(jobs)], dict(zip(anchors, res[len(jobs):]))
    rows = []
    for m, o in zip(meta, pts):
        eid, q, x, d, sg, is_anchor, norm = m
        if is_anchor:
            continue
        model = o["mvo2"] / anc[eid]["mvo2"] if q == "mvo2_norm" else o[q]
        rows.append((eid, q, x, d, model, sg))
    return rows


def summarize(rows, floor_rel: float = 0.05):
    by = {}
    for eid, q, x, d, m, sg in rows:
        s = np.hypot(sg, floor_rel * abs(d))
        by.setdefault(eid, []).append(((m - d) / s, m - d))
    out = {}
    for eid, v in by.items():
        z = np.array([a for a, _ in v])
        out[eid] = (float(np.sqrt(np.nanmean(z**2))), float(np.nanmean([b for _, b in v])), int(np.isnan(z).sum()))
    return out


if __name__ == "__main__":
    for sub in SUBSTRATES:
        rows = evaluate(sub)
        print(f"== {sub}: per-dataset RMS z (5% floor), mean (model - data), failed points")
        s = summarize(rows)
        for k, (z, bias, nan) in s.items():
            print(f"  {k:26s} z_rms={z:7.2f} bias={bias:+9.4f} nan={nan}")
        print(f"  TOTAL z_rms={np.sqrt(np.mean([v[0]**2 for v in s.values()])):.2f}", flush=True)
