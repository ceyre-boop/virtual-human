"""Turn the digitizer output into Tier-1 experiment YAMLs. Uses ONLY digitized data, never the model, so the
tolerances can be committed before the model is compared.

Per point:  tol_code = 3 * sigma_curve_total               (does our code reproduce the paper's model curve?)
            tol_data = |paper_curve - data| + 3 * sigma_data (is our model at least as close to the data as the
                                                              paper's own model, within digitization error?)
sigma_*_total folds x-position uncertainty in through the local curve slope.
"""
import json
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
DIG = json.loads((ROOT / "model/gates/data/digitized_beard2005_figs4_5.json").read_text())
OUT = ROOT / "model/gates/experiments"
K = 3.0
MAX_GAP_PX = 25  # curves are masked around markers and dashed lines have gaps; bridged by interpolation

# panel -> (quantity, curve index for ADP 0 / ADP 1.3 (0 = upper curve), unit, source figure)
PANELS = {
    "fig5_dpsi": ("membrane_potential", {0.0: "curve_upper", 1.3: "curve_lower"}, "mV", "Fig 5"),
    "fig4a_nadh": ("nadh_fraction", {0.0: "curve_upper", 1.3: "curve_lower"}, "NADH/NADtot", "Fig 4A"),
    "fig4b_mvo2": ("mvo2_norm", {0.0: "curve_lower", 1.3: "curve_upper"}, "MVO2 / MVO2(anchor)", "Fig 4B"),
    "fig4c_cytc": ("cytc_reduced_fraction", {0.0: "curve_lower", 1.3: "curve_upper"}, "fraction", "Fig 4C"),
    "fig4d_ph": ("matrix_ph", {0.0: "curve_lower", 1.3: "curve_upper"}, "pH", "Fig 4D"),
}
SERIES_MARKER = {0.0: "circle", 1.3: "triangle"}


def curve_at(p, key, x):
    cx = np.array(p["curve_x"])
    cy = np.array([np.nan if v is None else v for v in p[key]])
    ok = ~np.isnan(cy)
    px_per_x = 1 / p["axes"]["x_per_px"]
    gap = MAX_GAP_PX / px_per_x
    xv, yv = cx[ok], cy[ok]
    # strict interpolation: valid samples must bracket x within the gap (no extrapolation into steep ends)
    left, right = xv[xv <= x], xv[xv >= x]
    if len(left) == 0 or len(right) == 0 or x - left.max() > gap or right.min() - x > gap:
        return None, None, None
    y = float(np.interp(x, xv, yv))
    # interpolation error: linear vs local quadratic fit through the 10 nearest valid samples
    idx = np.argsort(np.abs(xv - x))[:10]
    if len(idx) >= 6 and np.ptp(xv[idx]) > 0:
        y_quad = float(np.polyval(np.polyfit(xv[idx], yv[idx], 2), x))
        s_interp = abs(y - y_quad)
    else:
        s_interp = 0.0
    near = (xv > x - 0.15) & (xv < x + 0.15)
    xs = xv[near] if near.sum() >= 4 else xv[np.argsort(np.abs(xv - x))[:6]]
    ys = np.interp(xs, xv, yv)
    slope = float(np.polyfit(xs, ys, 1)[0]) if len(xs) >= 2 and np.ptp(xs) > 0 else 0.0
    return y, slope, s_interp


def main():
    for old in OUT.glob("fig*.yaml"):
        old.unlink()
    for name, (qty, curves, unit, fig) in PANELS.items():
        p = DIG[name]
        anchor = None
        pscale = 1.0  # scale for the paper curve (normalised by the curve's own value at the anchor Pi)
        if qty == "mvo2_norm":  # scale anchor: the largest-Pi ADP 1.3 marker (units need a conversion we lack)
            tri = sorted((m for m in p["markers"] if m["kind"] == "triangle"), key=lambda m: m["x"])
            anchor = tri[-1]
            pscale = 1.0 / curve_at(p, "curve_upper", anchor["x"])[0]  # fix after first run: see README
        for adp, ckey in curves.items():
            pts = []
            marks = sorted((m for m in p["markers"] if m["kind"] == SERIES_MARKER[adp]), key=lambda m: m["x"]) \
                if not (qty == "mvo2_norm" and adp == 0.0) else []
            xs_eval = [m["x"] for m in marks]
            if qty == "mvo2_norm" and adp == 0.0:  # no data for the resting state; test the paper's curve only
                xs_eval = [0.5, 1, 2, 3, 5, 8, 10]
                marks = [None] * len(xs_eval)
            for x_, m in zip(xs_eval, marks):
                x = max(float(x_), 0.0)
                yc, slope, s_int = curve_at(p, ckey, x)
                scale = 1.0 / anchor["y"] if anchor else 1.0
                sig_curve = np.sqrt(p["curve_sigma"] ** 2 + (slope * (m["sx"] if m else 0.0)) ** 2 + s_int ** 2) if yc is not None else None
                pt = dict(x=round(x, 4), sx=round(m["sx"], 4) if m else None, merged_markers=bool(m and m["merged"]),
                          marker_area_px=m["area"] if m else None)
                if m:
                    y, sy = m["y"], m["sy"]
                    sig_data = float(np.hypot(sy, slope * m["sx"])) if slope is not None else sy
                    if anchor:
                        sa = anchor["sy"]
                        y_n = y * scale
                        sy_n = y_n * np.hypot(sy / y, sa / anchor["y"])
                        pt.update(data=round(y_n, 5), sigma_data=round(float(sy_n), 5), is_scale_anchor=m is anchor)
                    else:
                        pt.update(data=round(y, 5), sigma_data=round(sig_data, 5))
                if yc is None:
                    pt.update(paper_model=None, note="paper curve not traceable here (curves converge/overlap); point skipped")
                else:
                    pt.update(paper_model=round(yc * pscale, 5), sigma_paper_model=round(float(sig_curve) * pscale, 5))
                    pt["tol_code"] = round(K * float(sig_curve) * pscale, 5)
                    if m:
                        pt["tol_data"] = round(abs(yc * scale - pt["data"]) + K * pt["sigma_data"], 5)  # residual on the data scale
                pts.append(pt)
            exp = dict(
                id=f"t1_{name}_adp{adp:g}", tier=1, quantity=qty, unit=unit,
                source=f"Beard 2005 {fig} (corrected params); Bose et al. 2003 data points replotted in the paper",
                figure=f"{fig} ({'dashed, circles' if adp == 0 else 'solid, triangles'})",
                digitization=("programmatic: tools/digitize.py on the native 200-ppi figure raster; see "
                              "model/gates/data/digitized_beard2005_figs4_5.json. Bose 2003 itself is paywalled."),
                conditions=dict(ADP_mM=adp, ATP_mM=0.0, pH=7.1, K_mM=150.0, Mg_mM=5.0, O2_uM=26.0),
                tolerance_rule=("tol_code = 3*sigma_paper_curve; tol_data = |paper_model - data| + 3*sigma_data "
                                "(tolerances fixed from digitization alone, before the model was compared)"),
                points=pts)
            if qty == "mvo2_norm":
                exp["normalize"] = dict(anchor_adp_mM=1.3, anchor_Pi_mM=round(anchor["x"], 4),
                                        note="data and model both divided by their own value at the anchor Pi; anchor excluded from pass/fail")
            if adp == 0.0 and qty == "mvo2_norm":
                exp["note"] = "No resting-state MVO2 data exist in the source; paper-model-curve check only."
            (OUT / f"{exp['id']}.yaml").write_text(yaml.safe_dump(exp, sort_keys=False))


if __name__ == "__main__":
    main()
