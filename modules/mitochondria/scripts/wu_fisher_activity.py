"""Identifiability with measured enzyme activities added, exactly as pre-registered in ENZYME_ACTIVITY_PLAN.md.
Rows (e_i - e_s)/sigma_i for i in X_C1, X_C3, X_C4, X_F1 are appended to the existing 45-point Fisher matrix; s is a nuisance scale.
Usage: python scripts/wu_fisher_activity.py -> predictions/model_selection/wu2007_fisher_activity.json, appends to IDENTIFIABILITY.md"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "predictions/model_selection/wu2007_fisher.json").read_text())
P = D["parameters"]
ACT = {"X_C1": (376, 13), "X_C3": (2481, 141), "X_C4": (2616, 234), "X_F1": (3068, 105)}  # PMC8583836 Table 4, CR group, nmol/min/mg
PINNED = 0.25


def profile_sd(J, extra_rows):
    n = len(P) + 1  # + ln s
    Jf = np.hstack([J, np.zeros((J.shape[0], 1))])
    rows = [Jf] + extra_rows
    F = sum(r.T @ r for r in rows)
    out = {}
    for i, p in enumerate(P):
        idx = [j for j in range(n) if j != i]
        sc = F[i, i] - F[i, idx] @ np.linalg.pinv(F[np.ix_(idx, idx)], rcond=1e-12) @ F[idx, i]
        out[p] = float(1 / np.sqrt(sc)) if sc > 1e-12 else float("inf")
    return out


def rows_for(sigma_c, which=ACT):
    r = []
    for name, (m, sem) in which.items():
        row = np.zeros((1, len(P) + 1))
        row[0, P.index(name)], row[0, -1] = 1.0, -1.0
        r.append(row / np.hypot(sem / m, sigma_c))
    return r


res = {}
for pt in D["points"]:
    J = np.array(pt["J"])
    res[pt["label"]] = {"before": profile_sd(J, []), **{f"sigma_c={s}": profile_sd(J, rows_for(s)) for s in (0.2, 0.405, 0.7)}}
(ROOT / "predictions/model_selection/wu2007_fisher_activity.json").write_text(json.dumps(res, indent=1))
cls = lambda v: "pinned" if v <= PINNED else "weak" if v <= 0.69 else "free"
L = ["", "## With measured enzyme activities added (ENZYME_ACTIVITY_PLAN.md, 2026-11-06)", "",
     "Rows from PMC8583836 Table 4 (control rat heart mitochondria: Complex I 376 +- 13, III 2481 +- 141, IV 2616 +- 234, V 3068 +- 105 nmol/min/mg) on X_C1, X_C3, X_C4, X_F1 with a free common scale. "
     "Profile SD of ln(p); sigma_c is the assumed assay-to-model log error (primary 0.405, fixed before the run).", ""]
for label in res:
    L += [f"At the {label} point:", "", "| Parameter | before | sigma_c 0.2 | **sigma_c 0.405 (primary)** | sigma_c 0.7 |", "|---|---|---|---|---|"]
    for p in ("X_C1", "X_C3", "X_C4", "X_F1"):
        a = res[label]
        L.append(f"| {p} | {a['before'][p]:.3g} | {a['sigma_c=0.2'][p]:.3g} ({cls(a['sigma_c=0.2'][p])}) | **{a['sigma_c=0.405'][p]:.3g} ({cls(a['sigma_c=0.405'][p])})** | {a['sigma_c=0.7'][p]:.3g} ({cls(a['sigma_c=0.7'][p])}) |")
    L.append("")
refit = res["refit"]["sigma_c=0.405"]
allpinned = all(refit[p] <= PINNED for p in ("X_C1", "X_C3", "X_C4", "X_F1"))
L += [f"Decision rule (pre-registered): refit only if all four are pinned at the refit point at the primary sigma_c. Result: **{'MET' if allpinned else 'NOT MET'}**.", ""]
with open(ROOT / "IDENTIFIABILITY.md", "a") as f:
    f.write("\n".join(L))
print("\n".join(L))
