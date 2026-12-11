"""POST-HOC DIAGNOSTIC, not a prediction and not scored: does the 10x cytochrome c pool (Ctot 2.7 mM; Beard Table 1
note e: ten times the cited value) explain the extreme Complex IV threshold? Re-runs the P3 Complex IV titration at
O2 200 uM with Ctot = 0.27 mM. Committed parameters and PREDICTIONS.md are untouched."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import numpy as np
import threshold_prediction as tp

real = tp.Mitochondrion
for ctot in (2.7e-3, 0.27e-3):
    tp.Mitochondrion = lambda c=ctot: real(param_overrides={"Ctot": c})
    jo2 = tp.curve("x_C4", 200.0)
    rel = jo2 / jo2[0]
    inh = (100 - tp.ACT).astype(float)
    print(f"Ctot={ctot*1e3:.2f} mM  JO2_ctrl={jo2[0]:.4g}  T10={tp.t10(inh, rel):.1f}%  TBRK={tp.two_line(inh, rel):.1f}%")
    for i, r in zip(inh, rel):
        if i in (50.0, 60.0, 70.0, 80.0, 90.0, 95.0):
            print(f"    inhibition {i:4.0f}%  JO2/ctrl = {r:.3f}")
