"""Wu 2007 (ANT patched), state 3, pyruvate 5 mM + malate 2 mM, O2 26 uM (the reality-check conditions)."""
from __future__ import annotations

import numpy as np

from cell.organelles.mitochondrion.wu2007 import Conditions, Wu2007, _STATE

ACTIVITIES = ("C1", "C3", "C4", "F1", "ANT", "Hle", "sdh", "pdh")
CONDITIONS = ("SUC",)
_BASE = {"PYR_c": 5e-3, "MAL_c": 2e-3}


class WuEngine:
    name = "wu2007"
    activities = ACTIVITIES
    conditions = CONDITIONS

    def __init__(self) -> None:
        self._base_states: np.ndarray | None = None

    def _fresh(self) -> Wu2007:
        w = Wu2007(patched=True)
        if self._base_states is None:  # settle the healthy model once, then warm-start every other solve from it
            w.steady_state(self._conditions({}))
            self._base_states = np.array(w._states)
        w._states[:] = self._base_states
        return w

    @staticmethod
    def _conditions(cond: dict[str, float]) -> Conditions:
        subs = dict(_BASE)
        if cond.get("SUC", 0.0) > 0:
            subs["SUC_c"] = cond["SUC"]
        return Conditions(O2=26e-6, substrates=subs)

    def phenotype(self, activity, conditions=None):
        bad = set(activity) - set(ACTIVITIES) | set(conditions or {}) - set(CONDITIONS)
        if bad:
            raise KeyError(f"wu2007 has no {sorted(bad)}")
        w = self._fresh()
        for k, m in activity.items():
            w.set_activity("X_" + k, 100.0 * m)
        c = self._conditions(conditions or {})
        j = w.steady_state(c)
        return {"o2": j, "atp": w.probe("J_ANT"), "dPsi": w.probe("dPsi"), "nadh": w.probe("NADH_x") / w._const[_NAD]}


from cell.organelles.mitochondrion.wu2007 import _CONST  # noqa: E402

_NAD = _CONST["NAD_tot"]
