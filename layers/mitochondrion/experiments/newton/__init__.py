"""Newton's method for the function of illness: find the change that returns a diseased mitochondrion to the control.

Control = the healthy model's phenotype y*. Patient = the model with the disease applied. Knobs = the intervention moves
(each inside its stated bounds; the disease's own parameter is never a knob). Newton/Gauss-Newton solves
    J(x) dx = -(y(x) - y*) / s        x <- clip(x + dx)        repeat
where J is the finite-difference Jacobian of the engine, s the healthy spread of each output, and the damping (Levenberg-Marquardt)
is raised when a step makes the match worse. Multiplier knobs are searched as log(multiplier), conditions as plain numbers.
Not every disease can be matched: with fewer knobs than outputs the match stops at a floor, and the result reports that floor
and which knobs sit on a bound instead of claiming a cure. Same function for every illness: only the engine, knobs and target change.
"""
from __future__ import annotations

import numpy as np

from experiments import solver


def newton_restore(f, x0, lo, hi, target, scale, max_iter: int = 30, tol: float = 1e-6, damping: float = 1e-3, h: float = 1e-3) -> dict:
    """Minimise |(f(x) - target)/scale| over lo <= x <= hi by damped Gauss-Newton. Returns the final x and a per-iteration trace."""
    x, lo, hi = np.array(x0, float), np.array(lo, float), np.array(hi, float)
    target, scale = np.array(target, float), np.array(scale, float)
    r = lambda v: (np.asarray(f(v), float) - target) / scale
    res = r(x)
    trace = [{"iter": 0, "x": x.tolist(), "y": (res * scale + target).tolist(), "distance": float(np.linalg.norm(res)), "lambda": damping, "free": int(len(x))}]
    lam, status = damping, "max_iter"
    for it in range(1, max_iter + 1):
        step_h = h * np.maximum(hi - lo, 1e-9)
        J = np.empty((len(res), len(x)))
        for j in range(len(x)):  # central difference, one-sided at a bound
            a, b = x.copy(), x.copy()
            a[j], b[j] = max(x[j] - step_h[j], lo[j]), min(x[j] + step_h[j], hi[j])
            J[:, j] = (r(b) - r(a)) / max(b[j] - a[j], 1e-12)
        free = ~(((x <= lo + 1e-12) & (J.T @ res > 0)) | ((x >= hi - 1e-12) & (J.T @ res < 0)))  # a knob pushing into its bound is held there
        accepted = False
        for _ in range(12):
            Jf = J[:, free]
            dx = np.zeros(len(x))
            if free.any():
                dx[free] = np.linalg.solve(Jf.T @ Jf + lam * np.eye(int(free.sum())), -Jf.T @ res)
            xn = np.clip(x + dx, lo, hi)
            rn = r(xn)
            if np.linalg.norm(rn) < np.linalg.norm(res):
                accepted = True
                break
            lam *= 10
        if not accepted:
            status = "stalled"
            break
        moved = np.linalg.norm((xn - x) / np.maximum(hi - lo, 1e-9))
        x, res, lam = xn, rn, max(lam / 5, 1e-9)
        trace.append({"iter": it, "x": x.tolist(), "y": (res * scale + target).tolist(), "distance": float(np.linalg.norm(res)), "lambda": lam, "free": int(free.sum())})
        if moved < tol or np.linalg.norm(res) < tol:
            status = "converged"
            break
    sv = np.linalg.svd(J, compute_uv=False)
    return {"x": x.tolist(), "distance": float(np.linalg.norm(res)), "status": status, "iterations": len(trace) - 1, "trace": trace,
            "at_lower": (x <= lo + 1e-9).tolist(), "at_upper": (x >= hi - 1e-9).tolist(), "jacobian_singular_values": sv.tolist()}


def knobs(interventions: list[dict], disease: dict, available) -> list[dict]:
    """One knob per intervention move the engine has. Refuses any move of the disease's own parameter."""
    out = []
    for iv in interventions:
        solver.check_allowed(iv, disease, tuple(available))
        for m in iv["moves"]:
            lo, hi = m["bounds"]
            log = m["kind"] == "multiply"
            out.append({"iv": iv["id"], "name": m["name"], "log": log, "lo": float(np.log(lo)) if log else float(lo), "hi": float(np.log(hi)) if log else float(hi),
                        "start": 0.0 if log else float(lo), "unit": m.get("unit", "")})
    return out


def real_value(k: dict, x: float) -> float:
    return float(np.exp(x)) if k["log"] else float(x)


def restore_patient(predict_one, disease: dict, residual: float, interventions: list[dict], available, **kw) -> dict:
    """predict_one(activity: dict, condition_mM: dict) -> output vector (same order as the control). One patient at C1 = `residual`."""
    ks = knobs(interventions, disease, available)
    base = {c["parameter"]: residual for c in disease["changes"]}
    ctrl = np.asarray(predict_one({}, {}), float)

    def f(x):
        act, cond = dict(base), {}
        for k, v in zip(ks, x):
            (act.__setitem__ if k["log"] else cond.__setitem__)(k["name"], real_value(k, v))
        return predict_one(act, cond)

    scale = np.asarray(kw.pop("scale"), float)
    x0 = [k["start"] for k in ks]
    untreated = np.asarray(f(x0), float)
    out = newton_restore(f, x0, [k["lo"] for k in ks], [k["hi"] for k in ks], ctrl, scale, **kw)
    out.update({"residual_activity": residual, "control": ctrl.tolist(), "untreated": untreated.tolist(),
                "untreated_distance": float(np.linalg.norm((untreated - ctrl) / scale)),
                "knobs": [{"intervention": k["iv"], "name": k["name"], "value": real_value(k, v), "unit": k["unit"] or "x normal", "multiplier": k["log"]} for k, v in zip(ks, out["x"])]})
    return out
