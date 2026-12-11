"""Beard 2005 wrapped in the repo-wide :class:`core.module.Module` contract.

This adds no biology. The equations and every parameter value come from the CellML file the paper
published, converted by libCellML into ``modules/mitochondria/src/cell/organelles/mitochondrion/
model/generated.py`` and checksummed in that module's ``PROVENANCE.md``. All this file does is
declare units, attach a citation to each parameter, and rename things into the contract.

Units, stated once: Beard's model is **molar and seconds**, and fluxes are per litre of
mitochondria. Anything joining it to the heart cell (millimolar, milliseconds) converts through
``core.units``, never by hand.

Citation: Beard DA, *A biophysical model of the mitochondrial respiratory system and oxidative
phosphorylation*, PLoS Comput Biol 2005;1(4):e36. Parameter values are the corrected Table 1 of
Wu F, Yang F, Vinnakota KC, Beard DA, J Biol Chem 2007;282(34):24525-37, as recorded in the
module's PROVENANCE.md.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Mapping, Sequence

_SRC = Path(__file__).resolve().parents[2] / "modules" / "mitochondria" / "src"
if str(_SRC) not in sys.path:  # the layer is a self-contained uv project, imported by path
    sys.path.insert(0, str(_SRC))

from cell.organelles.mitochondrion import Mitochondrion, Ports  # noqa: E402
from cell.organelles.mitochondrion.mitochondrion import _CONST, _STATE  # noqa: E402
from cell.organelles.mitochondrion.model import generated as _g  # noqa: E402

from ..module import Module, Parameter, Quantity  # noqa: E402

#: The citation every parameter of this model carries.
SOURCE = "Beard 2005 PLoS Comput Biol 1(4):e36, CellML file; values = corrected Table 1 of Wu 2007 JBC 282:24525"

#: Cytosolic conditions, with the units they are in. These are the contract's inputs().
_INPUTS = (
    Quantity("ADP", "M", "cytosolic ADP"),
    Quantity("ATP", "M", "cytosolic ATP (Beard's state-3 boundary condition is 0)"),
    Quantity("Pi", "M", "cytosolic inorganic phosphate"),
    Quantity("pH", "dimensionless", "cytosolic pH"),
    Quantity("K", "M", "cytosolic potassium"),
    Quantity("O2", "M", "dissolved oxygen"),
)

#: What the layer above may read. Fluxes are per litre of mitochondria.
_OUTPUTS = (
    Quantity("atp_export_flux", "M/s", "ANT flux, per litre of mitochondria"),
    Quantity("o2_consumption", "M/s", "O2 consumed, per litre of mitochondria"),
    Quantity("membrane_potential", "mV", "inner-membrane potential"),
    Quantity("matrix_nadh", "M", "matrix NADH"),
    Quantity("nadh_fraction", "fraction", "NADH / NAD total, what a fluorimeter reports"),
    Quantity("cytc_reduced_fraction", "fraction", "reduced cytochrome c / total"),
    Quantity("matrix_ph", "dimensionless", "matrix pH"),
    Quantity("atp_synthesis_flux", "M/s", "F1F0 flux, per litre of mitochondria"),
)

#: Units for the model's own state variables, by the prefix the CellML file uses.
#: Everything in this model is a matrix or inter-membrane-space concentration in molar, except
#: the membrane potential in millivolts and the two dimensionless redox fractions.
_STATE_UNITS = {"dPsi": "mV"}


def _state_unit(name: str) -> str:
    return _STATE_UNITS.get(name, "M")


class Beard2005(Module):
    """The published mitochondrion, in the contract."""

    name = "beard2005"
    source = SOURCE

    def __init__(self) -> None:
        self._m = Mitochondrion()

    # ---- contract ---------------------------------------------------------------------------

    def states(self) -> Sequence[Quantity]:
        return tuple(
            Quantity(d["name"], _state_unit(d["name"]), d.get("component", ""))
            for d in _g.STATE_INFO
        )

    def parameters(self) -> Sequence[Parameter]:
        """Every constant of the converted model, with its CellML-declared unit and the citation.

        The unit string is the one in the model file. ``core.units`` only has to understand the
        units that actually cross a layer boundary, so a unit it does not know is carried through
        as text here and will be refused at the boundary rather than guessed at.
        """
        return tuple(
            Parameter(
                name=d["name"],
                value=float(self._m._const[i]),
                unit=d.get("units") or "dimensionless",
                source=SOURCE,
                description=d.get("component", ""),
            )
            for i, d in enumerate(_g.CONSTANT_INFO)
        )

    def inputs(self) -> Sequence[Quantity]:
        return _INPUTS

    def outputs(self) -> Sequence[Quantity]:
        return _OUTPUTS

    def initial_state(self) -> Sequence[float]:
        return tuple(float(v) for v in _g.create_states_array() or ())

    def rhs(self, t: float, y: Sequence[float], inputs: Mapping[str, float]) -> Sequence[float]:
        self.check_inputs(inputs)
        self._m._apply(Ports(**{k: float(v) for k, v in inputs.items()}))
        import numpy as np

        return self._m._rhs(float(t), np.asarray(y, dtype=float))

    def steady_state(self, inputs: Mapping[str, float]) -> Mapping[str, float]:
        """State 3, the condition the paper reports. Solver settings match the engine's."""
        self.check_inputs(inputs)
        out = self._m.steady_state(Ports(**{k: float(v) for k, v in inputs.items()}), t_max=20000.0, tol=1e-5)
        return {q.name: float(getattr(out, q.name)) for q in _OUTPUTS}

    # ---- the one way a variant or a drug is allowed to act ----------------------------------

    def set_activity(self, parameter: str, percent: float) -> None:
        """Scale a published parameter to ``percent`` of its published value.

        This is how a drug or a genetic variant enters the model: a scale factor on a published
        number, never an edit to the number itself. Refuses a parameter the model does not have.
        """
        if parameter not in _CONST:
            raise KeyError(f"beard2005 has no parameter {parameter!r}")
        self._m.set_activity(parameter, percent)

    def state_index(self, name: str) -> int:
        if name not in _STATE:
            raise KeyError(f"beard2005 has no state {name!r}")
        return _STATE[name]
