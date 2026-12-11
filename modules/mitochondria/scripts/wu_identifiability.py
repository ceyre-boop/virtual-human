"""Identifiability check for the Wu 2007 refit, on the FIT data only (Bose 2003 Tier 1). No held-out data is touched.

Sensitivity of the weighted residuals z_i = (model_i - data_i)/s_i to ln(parameter) at the published values, then
column-pivoted QR: a parameter is kept while its orthogonalised column norm stays >= 5% of the first pivot.
"""
import json
import sys
from pathlib import Path

import numpy as np
import scipy.linalg as sla

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wu_eval import evaluate

CANDIDATES = ["X_C1", "X_C3", "X_C4", "X_F1", "X_ANT", "X_PiHt", "X_Hle", "X_KH", "X_mdh", "X_pdh", "X_sdh", "X_isod", "cytC_tot", "Q_tot"]
STEP = 1.10  # +10%
SUB = "pyr_mal"
OUT = Path(__file__).resolve().parents[1] / "predictions" / "model_selection" / "wu2007_identifiability.json"


def zvec(rows, floor_rel=0.05):
    return np.array([(m - d) / np.hypot(sg, floor_rel * abs(d)) for _, _, _, d, m, sg in rows])


if __name__ == "__main__":
    cache: dict = {}
    z0 = zvec(evaluate(SUB, {}, cache=cache))
    cols = []
    for name in CANDIDATES:
        z1 = zvec(evaluate(SUB, {name: 110.0}, cache=cache))
        d = (z1 - z0) / np.log(STEP)
        cols.append(np.nan_to_num(d))
        print(f"{name:9s} |col|={np.linalg.norm(cols[-1]):9.2f} nan_points={int(np.isnan(z1).sum())}", flush=True)
    J = np.array(cols).T
    Jn = J / np.maximum(np.linalg.norm(J, axis=0), 1e-12)  # unit columns -> pivoting reflects collinearity, not scale
    Q, R, piv = sla.qr(J, pivoting=True, mode="economic")
    diag = np.abs(np.diag(R))
    keep = [CANDIDATES[i] for i, dg in zip(piv, diag) if dg >= 0.05 * diag[0]]
    corr = np.corrcoef(Jn.T)
    sv = np.linalg.svd(J, compute_uv=False)
    print("pivot order:", [CANDIDATES[i] for i in piv])
    print("|R_ii|:", np.round(diag, 2))
    print("singular values:", np.round(sv, 2))
    print("KEEP:", keep)
    OUT.write_text(json.dumps({"candidates": CANDIDATES, "pivot_order": [CANDIDATES[i] for i in piv], "R_diag": diag.tolist(),
                               "singular_values": sv.tolist(), "keep": keep, "z0_rms": float(np.sqrt(np.nanmean(z0**2))),
                               "n_points": int(len(z0)), "J_columns_norm": {n: float(np.linalg.norm(c)) for n, c in zip(CANDIDATES, cols)}}, indent=1))
