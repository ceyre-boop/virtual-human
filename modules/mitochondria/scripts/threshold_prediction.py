"""Blind prediction P3: state-3 respiration vs Complex I / IV activity (threshold effect), rat heart model.

Conditions fixed BEFORE reading any threshold paper: ADP 1.3 mM (the fit's state 3), ATP 0, Pi 10 mM, pH 7.1,
K 150 mM, Mg 5 mM, O2 200 uM (air-saturated buffer; the fit used 26 uM matrix O2, reported as a sensitivity run).
Activity scaled 100% -> 0% in 5% steps by multiplying x_C4 (or x_C1). No other parameter touched.
Thresholds (both defined here, fixed in advance):
  T10  : smallest inhibition (100 - activity, %) at which JO2 is >= 10% below control (linear interpolation)
  TBRK : intersection of two straight lines fitted by least squares to JO2/JO2_ctrl vs inhibition
         (breakpoint scanned over the grid points; fits are free lines, continuity not forced).
Grid: 5% steps 100..5% activity, plus 4, 3, 2, 1, 0.5% (added when the first run showed the cliff above 95%
inhibition). 0% activity is set to JO2 = 0 exactly (no steady state exists).
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cell.organelles.mitochondrion import Mitochondrion, Ports
from cell.organelles.mitochondrion import mitochondrion as _m

OUT = Path(__file__).resolve().parents[1] / "predictions"
ACT = np.array(list(range(100, 0, -5)) + [4, 3, 2, 1, 0.5, 0])  # percent activity: 5% steps, then a fine tail (the cliff sits near 100% inhibition)


def curve(param: str, o2_uM: float) -> np.ndarray:
    """Titration as a continuation: one mitochondrion, O2 ramped to target, then activity stepped down from 100%."""
    mito = Mitochondrion()
    base = dict(ADP=1.3e-3, ATP=0.0, Pi=1e-2, pH=7.1, K=0.15)
    for o2 in sorted({26.0, 60.0, 120.0, o2_uM}):
        if o2 <= o2_uM:
            mito.steady_state(Ports(O2=o2 * 1e-6, **base), t_max=20000.0, tol=1e-5)
    jo2 = []
    for a in ACT:
        if a == 0:  # J_C4 (or J_C1) is proportional to the activity: flux is exactly 0 and no steady state exists
            jo2.append(0.0)
            continue
        mito.set_activity(param, float(a))
        o = mito.steady_state(Ports(O2=o2_uM * 1e-6, **base), t_max=20000.0, tol=1e-5)
        jo2.append(o.o2_consumption)
    return np.array(jo2)


def t10(inh: np.ndarray, rel: np.ndarray) -> float:
    for i in range(1, len(inh)):
        if rel[i] <= 0.9:
            return float(np.interp(0.9, [rel[i], rel[i - 1]], [inh[i], inh[i - 1]]))
    return float("nan")


def two_line(inh: np.ndarray, rel: np.ndarray) -> float:
    best = (np.inf, float("nan"))
    for k in range(2, len(inh) - 2):  # k indexes grid points; the 0.5% point is the last interior candidate
        p1 = np.polyfit(inh[: k + 1], rel[: k + 1], 1)
        p2 = np.polyfit(inh[k:], rel[k:], 1)
        sse = ((np.polyval(p1, inh[: k + 1]) - rel[: k + 1]) ** 2).sum() + ((np.polyval(p2, inh[k:]) - rel[k:]) ** 2).sum()
        if sse < best[0] and abs(p1[0] - p2[0]) > 1e-9:
            best = (sse, float((p2[1] - p1[1]) / (p1[0] - p2[0])))
    return best[1]


def main() -> None:
    inh = (100 - ACT).astype(float)
    summary = []
    for o2 in (200.0, 26.0):
        for label, param in (("ComplexIV", "x_C4"), ("ComplexI", "x_C1")):
            jo2 = curve(param, o2)
            rel = jo2 / jo2[0]
            tag = f"{label}_O2_{o2:g}uM"
            with open(OUT / f"threshold_{tag}.csv", "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["activity_pct", "inhibition_pct", "JO2_mol_s_Lmito", "JO2_relative"])
                for a, i, j, r in zip(ACT, inh, jo2, rel):
                    w.writerow([a, i, f"{j:.6g}", f"{r:.5f}"])
            summary.append((tag, jo2[0], t10(inh, rel), two_line(inh, rel)))
    with open(OUT / "threshold_summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "JO2_control", "T10_inhibition_pct", "TBRK_inhibition_pct"])
        for row in summary:
            w.writerow([row[0], f"{row[1]:.6g}", f"{row[2]:.1f}", f"{row[3]:.1f}"])
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axs = plt.subplots(1, 2, figsize=(8, 3.2), sharey=True)
    for ax, o2 in zip(axs, (200.0, 26.0)):
        for label, c in (("ComplexIV", "tab:red"), ("ComplexI", "tab:blue")):
            d = np.genfromtxt(OUT / f"threshold_{label}_O2_{o2:g}uM.csv", delimiter=",", skip_header=1)
            ax.plot(d[:, 1], d[:, 3], "o-", ms=3, color=c, label=label)
        ax.set_title(f"state 3, O2 {o2:g} uM", fontsize=9)
        ax.set_xlabel("inhibition of activity (%)")
    axs[0].set_ylabel("JO2 / control")
    axs[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "threshold_curves.png", dpi=120)
    for row in summary:
        print(f"{row[0]:24s} JO2_ctrl={row[1]:.5g}  T10={row[2]:.1f}%  TBRK={row[3]:.1f}%")


if __name__ == "__main__":
    main()
