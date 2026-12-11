"""Model-selection measurements from MODEL_SELECTION.md for candidate B (Wu et al. 2007), patched and as published.

Zero tuning: only conditions are set. Writes predictions/model_selection/*.csv. Thresholds use the committed
definitions in scripts/threshold_prediction.py (t10, two_line).
"""
import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from cell.organelles.mitochondrion.wu2007 import Conditions, Wu2007, _CONST
from threshold_prediction import ACT, t10, two_line

OUT = ROOT / "predictions" / "model_selection"
SUBSTRATES = {
    "pyr_mal": {"PYR_c": 5e-3, "MAL_c": 2e-3},
    "glu_mal": {"GLU_c": 1e-2, "MAL_c": 2e-3},
}
TCA = ["X_pdh", "X_cits", "X_acon", "X_isod", "X_akgd", "X_scoas", "X_sdh", "X_fum", "X_mdh", "X_ndk", "X_got"]
CARRIERS = ["X_PYRH", "X_GLUH", "X_CITMAL", "X_AKGMAL", "X_SUCMAL", "X_MALPI", "X_ASPGLU"]
CHAIN = ["X_C1", "X_C3", "X_C4"]
PHOS = ["X_F1", "X_ANT", "X_PiHt"]


def conditions(sub: str, o2_uM: float = 200.0) -> Conditions:
    return Conditions(O2=o2_uM * 1e-6, substrates=SUBSTRATES[sub])


def control_table(patched: bool, sub: str) -> dict[str, float]:
    c = conditions(sub)
    j0 = Wu2007(patched=patched).steady_state(c)
    enzymes = [n for n in _CONST if n.startswith("X_") and n not in ("X_CK", "X_HK")]
    table = {"J0": j0}
    for e in enzymes:
        js = []
        for pct in (99, 101):
            w = Wu2007(patched=patched)
            w.steady_state(c)
            w.set_activity(e, pct)
            js.append(w.steady_state(c))
        table[e] = (js[1] - js[0]) / j0 / 0.02
    return table


def threshold(patched: bool, sub: str, param: str, o2_uM: float) -> np.ndarray:
    c = conditions(sub, o2_uM)
    w = Wu2007(patched=patched)
    w.steady_state(c)
    jo2 = []
    for a in ACT:
        if a == 0:
            jo2.append(0.0)
            continue
        w.set_activity(param, float(a))
        try:
            jo2.append(w.steady_state(c))
        except RuntimeError:
            jo2.append(float("nan"))
    return np.array(jo2)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    inh = (100 - ACT).astype(float)
    summary = []
    for patched in (True, False):
        tag = "patched" if patched else "published"
        for sub in SUBSTRATES:
            tab = control_table(patched, sub)
            with open(OUT / f"wu2007_control_{tag}_{sub}.csv", "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["parameter", "control_coefficient"])
                for k, v in tab.items():
                    w.writerow([k, f"{v:.5f}"])
            total = sum(v for k, v in tab.items() if k != "J0")
            chain = sum(tab[k] for k in CHAIN)
            phos = sum(tab[k] for k in PHOS)
            print(f"[{tag}/{sub}] J0={tab['J0']:.4g} sum={total:.3f} chain={chain:.3f} phos={phos:.3f} "
                  f"TCA={sum(tab[k] for k in TCA):.3f} carriers={sum(tab[k] for k in CARRIERS):.3f} leak={tab['X_Hle']:.3f}", flush=True)
            for o2 in (200.0, 26.0):
                for label, param in (("ComplexIV", "X_C4"), ("ComplexI", "X_C1")):
                    jo2 = threshold(patched, sub, param, o2)
                    rel = jo2 / jo2[0]
                    ok = ~np.isnan(rel)
                    with open(OUT / f"wu2007_threshold_{tag}_{sub}_{label}_O2_{o2:g}uM.csv", "w", newline="") as f:
                        w = csv.writer(f)
                        w.writerow(["activity_pct", "inhibition_pct", "JO2_mol_s_Lmito", "JO2_relative"])
                        for a, i, j, r in zip(ACT, inh, jo2, rel):
                            w.writerow([a, i, f"{j:.6g}", f"{r:.5f}"])
                    row = (tag, sub, label, o2, jo2[0], t10(inh[ok], rel[ok]), two_line(inh[ok], rel[ok]), int((~ok).sum()))
                    summary.append(row)
                    print("  %s %s %s O2=%guM JO2=%.4g T10=%.1f TBRK=%.1f failed_points=%d" % row, flush=True)
    with open(OUT / "wu2007_summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["variant", "substrate", "complex", "O2_uM", "JO2_control", "T10_inhibition_pct", "TBRK_inhibition_pct", "failed_points"])
        for r in summary:
            w.writerow([r[0], r[1], r[2], r[3], f"{r[4]:.6g}", f"{r[5]:.1f}", f"{r[6]:.1f}", r[7]])


if __name__ == "__main__":
    main()
