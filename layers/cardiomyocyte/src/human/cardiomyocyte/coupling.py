"""Put the mitochondrion layer inside the heart cell, under the module contract.

The honest position, stated plainly: **the published O'Hara-Rudy 2011 equations contain no ATP, ADP
or Pi dependence.** Not one current or pump in that paper is written as a function of the energy
state. So a correctly wired mitochondrion must change nothing about the action potential under
normal oxygen, and `tests/test_coupling.py` asserts exactly that, to solver tolerance.

That is not a disappointing result, it is the only honest one. Making the coupling matter means
adding published ATP-dependent equations (IKATP, ATP/ADP dependence of the Na/K pump and SERCA, pH
effects), each from a cited paper, each as its own commit, which is the months 3-6 work in
../../../../ROADMAP.md. Wiring it up now, inert, buys two things: the units and the port mapping are
written down and tested while they are easy to check, and the regression test that proves the
coupling is inert today will be the test that proves the ATP-dependent version is doing its work
tomorrow.

Units at the port, because the two layers do not share them:

| Quantity | Mitochondrion | Cardiomyocyte |
|---|---|---|
| time | seconds | milliseconds |
| concentration | molar (M) | millimolar (mM) |
| oxygen | molar | not represented |

The mitochondrion's state is per litre of mitochondria; the myocyte's per litre of cytosol. The
mitochondrial volume fraction below is needed the moment a flux has to balance a cytosolic
consumption rate, so it is recorded with its source now rather than invented later.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, replace
from pathlib import Path

from .cardiomyocyte import Cardiomyocyte, Outputs, Ports

#: Each layer is its own uv project, so the mitochondrion layer is imported by path. Its generated
#: code needs only numpy and scipy at run time, both of which this layer already has.
_MITO_SRC = Path(__file__).resolve().parents[4] / "mitochondrion/src"

#: Fraction of ventricular myocyte volume that is mitochondria, 0.34 (ORd 2011 uses 0.68 of the cell
#: volume as cytosolic; Barth AS et al., J Mol Cell Cardiol 2009 and Vendelin M et al., Am J Physiol
#: Cell Physiol 2005 both give ~0.3-0.36 for human/mammalian ventricle). Not yet used by any
#: equation, which is why nothing is graded on it; it is here so the number has a citation before
#: something depends on it.
MITO_VOLUME_FRACTION = 0.34

#: Cytosolic conditions a normally respiring myocyte presents to its mitochondria. These are the
#: mitochondrion layer's own published operating point: Beard DA, PLoS Comput Biol 2005;1(4):e36
#: (with the 2006 corrected Table 1), O2 at 2.6e-5 M being that paper's normoxic value.
#:
#: ATP is deliberately left at that layer's published 0.0. In Beard 2005 it is a boundary condition
#: for maximal (state 3) respiration, NOT a measurement of cytosolic ATP, which in human ventricle
#: is of order 6-8 mM. We do not substitute a physiological number here, because no equation in this
#: repository yet depends on cytosolic ATP, and inventing one would put an uncited value into a layer
#: that is supposed to carry only published ones. The moment an ATP-dependent current is added
#: (months 3-6), the cytosolic ATP/ADP/Pi set has to arrive with its own citation, and
#: `Energetics.atp_mM` will stop being a passthrough of this boundary condition.
NORMOXIC_CYTOSOL = {"ATP": 0.0, "ADP": 1e-4, "Pi": 1e-2, "pH": 7.1, "K": 0.15, "O2": 2.6e-5}


@dataclass(frozen=True)
class Energetics:
    """What the mitochondrion reports up to the cell, in the cell's units."""
    atp_mM: float            # cytosolic ATP, mM
    adp_mM: float            # cytosolic ADP, mM
    pi_mM: float             # cytosolic Pi, mM
    atp_export_mM_per_ms: float   # ANT flux converted to cytosolic mM/ms
    o2_consumption_mM_per_ms: float
    membrane_potential_mV: float


def _import_mitochondrion():
    if str(_MITO_SRC) not in sys.path:
        sys.path.insert(0, str(_MITO_SRC))
    from cell.organelles.mitochondrion.mitochondrion import (  # type: ignore
        Mitochondrion,
        Ports as MitoPorts,
    )
    return Mitochondrion, MitoPorts


class CoupledMyocyte:
    """A heart cell with a mitochondrion inside it.

    The cell does not reach into the mitochondrion and the mitochondrion does not reach into the
    cell: they meet only at their `Ports`. `energetics()` is the whole of what crosses upward.
    """

    def __init__(self, celltype: str = "endo", block: dict[str, float] | None = None,
                 oxygen: float | None = None) -> None:
        Mitochondrion, MitoPorts = _import_mitochondrion()
        self.cell = Cardiomyocyte(celltype=celltype, block=block)
        self.mito = Mitochondrion()
        conditions = dict(NORMOXIC_CYTOSOL)
        if oxygen is not None:
            conditions["O2"] = oxygen
        self._mito_ports = MitoPorts(**conditions)
        self._energetics: Energetics | None = None

    # ---- the port between the layers --------------------------------------
    def energetics(self) -> Energetics:
        """Solve the mitochondrion at the cell's cytosolic conditions and convert to cell units.

        mol s^-1 (L mito)^-1  ->  mM ms^-1 (L cytosol)^-1 is
            flux * 1e3 mM/M * 1e-3 s/ms * (V_mito / V_cytosol)
        and the two powers of ten cancel, which is worth saying out loud because it looks like a
        missing conversion otherwise.
        """
        if self._energetics is None:
            out = self.mito.steady_state(self._mito_ports)
            ratio = MITO_VOLUME_FRACTION / (1.0 - MITO_VOLUME_FRACTION)
            self._energetics = Energetics(
                atp_mM=self._mito_ports.ATP * 1e3,
                adp_mM=self._mito_ports.ADP * 1e3,
                pi_mM=self._mito_ports.Pi * 1e3,
                atp_export_mM_per_ms=out.atp_export_flux * ratio,
                o2_consumption_mM_per_ms=out.o2_consumption * ratio,
                membrane_potential_mV=out.membrane_potential,
            )
        return self._energetics

    def ports(self, base: Ports | None = None) -> Ports:
        """The myocyte ports with the mitochondrion's energy state filled in."""
        e = self.energetics()
        return replace(base or Ports(), atp=e.atp_mM, adp=e.adp_mM, pi=e.pi_mM)

    # ---- contract surface --------------------------------------------------
    def steady_state(self, base: Ports | None = None, **kwargs) -> Outputs:
        return self.cell.steady_state(self.ports(base), **kwargs)

    def step(self, base: Ports, dt: float) -> Outputs:
        return self.cell.step(self.ports(base), dt)

    def set_activity(self, parameter: str, percent: float) -> None:
        """Route a parameter to whichever layer owns it.

        A mitochondrial enzyme name goes down to the mitochondrion (this is how complex I deficiency
        enters), anything else to the myocyte. No name is in both.
        """
        try:
            self.mito.set_activity(parameter, percent)
        except (KeyError, ValueError):
            self.cell.set_activity(parameter, percent)
        else:
            self._energetics = None
