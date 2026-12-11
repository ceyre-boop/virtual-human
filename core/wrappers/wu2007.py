"""Wu 2007 wrapped in the repo-wide :class:`core.module.Module` contract.

The second engine into the contract, after ``beard2005``. Same rules: no biology added here, the
equations come from the published CellML file converted by libCellML into
``modules/mitochondria/src/cell/organelles/mitochondrion/model_wu2007/generated.py``, and this
file only declares units, attaches citations and renames into the contract.

Two things about this model are worth stating at the top, because both are already recorded in
the layer's own notes and both would otherwise be invisible to anyone reading only the contract:

* **It has a TCA cycle**, so unlike Beard 2005 it has substrate inputs (pyruvate, malate,
  succinate) and the ``pdh`` and ``sdh`` activities. That is why the succinate bypass can be
  asked of this engine and not of the other.
* **The published CellML has an ANT exponent defect** (``theta*(F-1)``). The layer ships both the
  patched and the unpatched conversion, and ``patched=True`` is the default used for every score.
  Running unpatched is available through the constructor, labelled, rather than hidden.

Citation: Wu F, Yang F, Vinnakota KC, Beard DA, *Computer modeling of mitochondrial tricarboxylic
acid cycle, oxidative phosphorylation, metabolite transport, and electrophysiology*, J Biol Chem
2007;282(34):24525-37.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Mapping, Sequence

_SRC = Path(__file__).resolve().parents[2] / "modules" / "mitochondria" / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

import numpy as np  # noqa: E402

from cell.organelles.mitochondrion.wu2007 import (  # noqa: E402
    _ALG,
    _CONST,
    _STATE,
    Conditions,
    Wu2007,
)

from ..module import Module, Parameter, Quantity  # noqa: E402

SOURCE = "Wu 2007 JBC 282:24525, CellML file (ANT exponent patched; see the layer's PROVENANCE.md)"

#: Buffer composition. Molar, except pH.
_INPUTS = (
    Quantity("ADP", "M", "buffer ADP"),
    Quantity("ATP", "M", "buffer ATP"),
    Quantity("Pi", "M", "buffer inorganic phosphate"),
    Quantity("pH", "dimensionless", "buffer pH"),
    Quantity("K", "M", "buffer potassium"),
    Quantity("Mg", "M", "buffer magnesium"),
    Quantity("O2", "M", "dissolved oxygen"),
    Quantity("PYR_c", "M", "cytosolic pyruvate"),
    Quantity("MAL_c", "M", "cytosolic malate"),
    Quantity("SUC_c", "M", "cytosolic succinate (the Complex II bypass)"),
)

_OUTPUTS = (
    Quantity("o2_consumption", "M/s", "J_C4 / 2, per litre of mitochondria"),
    Quantity("atp_export_flux", "M/s", "ANT flux, per litre of mitochondria"),
    Quantity("membrane_potential", "mV", "inner-membrane potential"),
    Quantity("nadh_fraction", "fraction", "matrix NADH / NAD total"),
)

#: Substrate inputs are set through Conditions.substrates, not as direct attributes.
_SUBSTRATES = ("PYR_c", "MAL_c", "SUC_c")

_STATE_UNITS = {"dPsi": "mV"}


class Wu2007Module(Module):
    """The published Wu 2007 mitochondrion, in the contract."""

    name = "wu2007"
    source = SOURCE

    def __init__(self, patched: bool = True) -> None:
        #: patched=False is the CellML exactly as published, ANT exponent defect included.
        self.patched = patched
        self._m = Wu2007(patched=patched)

    # ---- contract ---------------------------------------------------------------------------

    def states(self) -> Sequence[Quantity]:
        return tuple(
            Quantity(d["name"], _STATE_UNITS.get(d["name"], "M"), d.get("component", ""))
            for d in self._m._g.STATE_INFO
        )

    def parameters(self) -> Sequence[Parameter]:
        """Every constant, with duplicated names qualified by their component.

        Wu 2007 reuses Michaelis-Menten names across enzymes: ``K_mA`` belongs to several
        reactions, each with its own value. The contract needs unique names, so a name that
        appears more than once is reported as ``component.name`` and one that appears once keeps
        its bare name.

        Worth knowing, and not fixed here: the layer's own ``_CONST`` is a flat
        ``{name: index}`` dict, so for those duplicated names it holds only the **last**
        occurrence. Nothing scored depends on it, because ``set_activity`` is only ever given
        the ``X_*`` activity constants and those names are unique. It would bite anyone who
        tried to set one of the duplicated kinetic constants by bare name, so
        :meth:`set_activity` below refuses exactly those.
        """
        info = self._m._g.CONSTANT_INFO
        seen: dict[str, int] = {}
        for d in info:
            seen[d["name"]] = seen.get(d["name"], 0) + 1
        out = []
        for i, d in enumerate(info):
            bare = d["name"]
            comp = d.get("component", "")
            out.append(
                Parameter(
                    name=f"{comp}.{bare}" if seen[bare] > 1 and comp else bare,
                    value=float(self._m._const[i]),
                    unit=d.get("units") or "dimensionless",
                    source=SOURCE,
                    description=comp,
                )
            )
        return tuple(out)

    def ambiguous_parameters(self) -> frozenset[str]:
        """Bare names that belong to more than one component, so are unsafe to set by name."""
        counts: dict[str, int] = {}
        for d in self._m._g.CONSTANT_INFO:
            counts[d["name"]] = counts.get(d["name"], 0) + 1
        return frozenset(n for n, c in counts.items() if c > 1)

    def inputs(self) -> Sequence[Quantity]:
        return _INPUTS

    def outputs(self) -> Sequence[Quantity]:
        return _OUTPUTS

    def initial_state(self) -> Sequence[float]:
        return tuple(float(v) for v in self._m._g.create_states_array())

    def _conditions(self, inputs: Mapping[str, float]) -> Conditions:
        self.check_inputs(inputs)
        subs = {k: float(v) for k, v in inputs.items() if k in _SUBSTRATES}
        plain = {k: float(v) for k, v in inputs.items() if k not in _SUBSTRATES}
        return Conditions(substrates=subs, **plain) if subs else Conditions(**plain)

    def rhs(self, t: float, y: Sequence[float], inputs: Mapping[str, float]) -> Sequence[float]:
        self._m._apply(self._conditions(inputs))
        return self._m._rhs(float(t), np.asarray(y, dtype=float))

    def steady_state(self, inputs: Mapping[str, float]) -> Mapping[str, float]:
        o2 = self._m.steady_state(self._conditions(inputs))
        return {
            "o2_consumption": float(o2),
            "atp_export_flux": float(self._m.probe("J_ANT")),
            "membrane_potential": float(self._m.probe("dPsi")),
            "nadh_fraction": float(self._m.probe("NADH_x") / self._m._const[_CONST["NAD_tot"]]),
        }

    # ---- the one way a variant or a drug is allowed to act ----------------------------------

    def set_activity(self, parameter: str, percent: float) -> None:
        """Scale a published activity constant to ``percent`` of its published value."""
        if parameter not in _CONST:
            raise KeyError(f"wu2007 has no parameter {parameter!r}")
        if parameter in self.ambiguous_parameters():
            raise KeyError(
                f"wu2007 has more than one constant named {parameter!r}, one per enzyme, and the "
                "layer's flat index keeps only the last. Refusing rather than scaling whichever "
                "one that happens to be."
            )
        self._m.set_activity(parameter, percent)

    def state_index(self, name: str) -> int:
        if name not in _STATE:
            raise KeyError(f"wu2007 has no state {name!r}")
        return _STATE[name]
