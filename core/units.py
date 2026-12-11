"""Units at the boundary between layers.

The two layers in the repo today were published in different units: Beard's mitochondrion is
molar and seconds, O'Hara-Rudy's heart cell is millimolar and milliseconds. Every real coupling
bug so far has been a factor of a thousand, so conversion lives here, once, with a test, instead
of being done by hand at each call site.

This is deliberately not a full unit library. It knows the handful of units the layers actually
declare, and it refuses anything else rather than guessing.
"""
from __future__ import annotations

#: Multiply a value in the key's unit by this to get the SI base unit.
_TO_SI: dict[str, float] = {
    # amount concentration -> molar (mol/L)
    "M": 1.0,
    "mM": 1e-3,
    "uM": 1e-6,
    "nM": 1e-9,
    # time -> second
    "s": 1.0,
    "ms": 1e-3,
    # potential -> volt
    "V": 1.0,
    "mV": 1e-3,
    # flux -> molar per second
    "M/s": 1.0,
    "mM/s": 1e-3,
    "mM/ms": 1.0,  # 1 mM/ms = 1e-3 M / 1e-3 s = 1 M/s
    "M/ms": 1e3,
    # dimensionless
    "dimensionless": 1.0,
    "fraction": 1.0,
}

#: Units that measure the same kind of thing can be converted between; others cannot.
_DIMENSION: dict[str, str] = {
    "M": "concentration",
    "mM": "concentration",
    "uM": "concentration",
    "nM": "concentration",
    "s": "time",
    "ms": "time",
    "V": "potential",
    "mV": "potential",
    "M/s": "flux",
    "mM/s": "flux",
    "mM/ms": "flux",
    "M/ms": "flux",
    "dimensionless": "dimensionless",
    "fraction": "dimensionless",
}


class UnitError(ValueError):
    """Raised for an unknown unit, or a conversion between different kinds of quantity."""


def factor(frm: str, to: str) -> float:
    """The number to multiply a value in ``frm`` by to express it in ``to``."""
    for u in (frm, to):
        if u not in _TO_SI:
            raise UnitError(f"unknown unit {u!r}; known units are {sorted(_TO_SI)}")
    if _DIMENSION[frm] != _DIMENSION[to]:
        raise UnitError(
            f"cannot convert {frm} ({_DIMENSION[frm]}) to {to} ({_DIMENSION[to]}): "
            "these measure different kinds of thing"
        )
    return _TO_SI[frm] / _TO_SI[to]


def convert(value: float, frm: str, to: str) -> float:
    """``value``, given in ``frm``, expressed in ``to``."""
    return value * factor(frm, to)


def same_dimension(a: str, b: str) -> bool:
    """True if the two units measure the same kind of quantity, so a coupling may join them."""
    for u in (a, b):
        if u not in _DIMENSION:
            raise UnitError(f"unknown unit {u!r}; known units are {sorted(_TO_SI)}")
    return _DIMENSION[a] == _DIMENSION[b]
