"""One interface to the mitochondrion models, so the pipeline can swap them.

An engine maps (activity multipliers, conditions) -> state-3 phenotype. Multipliers are relative to the model's own
value (1.0 = normal); keys are short names shared across models ("C1", "pdh", "Hle"). Conditions are cytosolic
concentrations in molar ("SUC" = cytosolic succinate). An engine rejects keys its model does not have, so a pipeline
step that needs a part the model lacks fails loudly instead of silently doing nothing.
"""
from __future__ import annotations

from typing import Protocol

PHENOTYPE = ("o2", "atp", "dPsi", "nadh")  # O2 use, ATP export (mol s^-1 (L mito)^-1), membrane potential (mV), NADH fraction


class Engine(Protocol):
    name: str
    activities: tuple[str, ...]
    conditions: tuple[str, ...]

    def phenotype(self, activity: dict[str, float], conditions: dict[str, float] | None = None) -> dict[str, float]: ...


def get_engine(name: str) -> Engine:
    if name in ("wu2007", "wu"):
        from .wu2007 import WuEngine
        return WuEngine()
    if name in ("beard2005", "beard"):
        from .beard2005 import BeardEngine
        return BeardEngine()
    if name in ("collins2016", "collins"):
        from .collins2016 import CollinsEngine
        return CollinsEngine()
    raise KeyError(f"unknown engine {name!r}: wu2007, beard2005, collins2016")
