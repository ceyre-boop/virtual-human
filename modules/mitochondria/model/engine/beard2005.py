"""Beard 2005, state 3 (the model has no TCA cycle, so no pdh / sdh / succinate: asking for them raises)."""
from __future__ import annotations

from cell.organelles.mitochondrion import Mitochondrion, Ports

ACTIVITIES = ("C1", "C3", "C4", "F1", "ANT", "Hle")
_PORTS = Ports(ADP=1.3e-3, ATP=0.0, Pi=1e-2, pH=7.1, K=0.15, O2=26e-6)


class BeardEngine:
    name = "beard2005"
    activities = ACTIVITIES
    conditions: tuple[str, ...] = ()

    def phenotype(self, activity, conditions=None):
        bad = set(activity) - set(ACTIVITIES) | set(conditions or {})
        if bad:
            raise KeyError(f"beard2005 has no {sorted(bad)}")
        m = Mitochondrion()
        m.steady_state(_PORTS, t_max=20000.0, tol=1e-5)
        for k, f in activity.items():
            m.set_activity("x_" + k, 100.0 * f)
        o = m.steady_state(_PORTS, t_max=20000.0, tol=1e-5)
        return {"o2": o.o2_consumption, "atp": o.atp_export_flux, "dPsi": o.membrane_potential, "nadh": o.nadh_fraction}
