"""Joining one layer to the layer above it.

A coupling is a list of links: an output of the inner layer feeding an input of the outer one,
through a unit conversion and an optional scale factor (a volume fraction, for instance, when a
per-litre-of-mitochondria flux becomes a per-litre-of-cytosol flux).

The rule this module enforces, from CONTRACT.md: **a coupling that should change nothing must
change nothing.** :func:`null_check` is the test every coupling has to pass before it is believed
— attach the inner layer, change no condition, and every output of the outer layer must come back
identical. If it does not, the coupling has a bug, not a biological finding.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Mapping, Sequence

from .module import Module, Quantity
from .units import factor, same_dimension


@dataclass(frozen=True, slots=True)
class Link:
    """One output of the inner layer feeding one input of the outer layer."""

    inner_output: str
    outer_input: str
    #: Multiplied in after the unit conversion: a volume fraction, a surface-to-volume ratio.
    scale: float = 1.0
    #: Why the scale is what it is, with its citation. Required when scale != 1.
    scale_source: str = ""

    def __post_init__(self) -> None:
        if self.scale != 1.0 and not self.scale_source:
            raise ValueError(
                f"{self.inner_output} -> {self.outer_input}: a scale of {self.scale} needs "
                "scale_source saying where the number comes from"
            )


@dataclass
class Coupling:
    """The inner layer, the outer layer, and the links between them."""

    inner: Module
    outer: Module
    links: Sequence[Link] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        inner_out = {q.name: q for q in self.inner.outputs()}
        outer_in = {q.name: q for q in self.outer.inputs()}
        for link in self.links:
            if link.inner_output not in inner_out:
                raise KeyError(
                    f"{self.inner.name} has no output {link.inner_output!r}; "
                    f"it has {sorted(inner_out)}"
                )
            if link.outer_input not in outer_in:
                raise KeyError(
                    f"{self.outer.name} has no input {link.outer_input!r}; it has {sorted(outer_in)}"
                )
            a, b = inner_out[link.inner_output].unit, outer_in[link.outer_input].unit
            if not same_dimension(a, b):
                raise ValueError(
                    f"{link.inner_output} ({a}) cannot feed {link.outer_input} ({b}): "
                    "different kinds of quantity"
                )

    def transfer(self, inner_outputs: Mapping[str, float]) -> dict[str, float]:
        """Convert the inner layer's outputs into the outer layer's inputs."""
        inner_out = {q.name: q for q in self.inner.outputs()}
        outer_in = {q.name: q for q in self.outer.inputs()}
        out: dict[str, float] = {}
        for link in self.links:
            value = inner_outputs[link.inner_output]
            f = factor(inner_out[link.inner_output].unit, outer_in[link.outer_input].unit)
            out[link.outer_input] = value * f * link.scale
        return out


def null_check(
    run_without: Callable[[], Mapping[str, float]],
    run_with: Callable[[], Mapping[str, float]],
    *,
    exact: bool = True,
    rtol: float = 0.0,
) -> tuple[bool, str]:
    """Run the outer layer with and without the inner one attached and compare every output.

    With ``exact`` (the default) the outputs must be bit-identical. NaN is treated as equal to
    NaN, because a biomarker that was not requested is reported as NaN and two NaNs are not a
    difference. Returns ``(passed, detail)`` rather than asserting, so a gate file can record the
    numbers either way.
    """
    import math

    a, b = dict(run_without()), dict(run_with())
    missing = sorted(set(a) ^ set(b))
    if missing:
        return False, f"different output names: {missing}"
    bad: list[str] = []
    for k in sorted(a):
        x, y = a[k], b[k]
        if isinstance(x, float) and isinstance(y, float) and math.isnan(x) and math.isnan(y):
            continue
        if exact:
            if x != y:
                bad.append(f"{k}: {x!r} -> {y!r}")
        elif x != y and (x == 0 or abs(y - x) / abs(x) > rtol):
            bad.append(f"{k}: {x!r} -> {y!r} ({abs(y - x) / abs(x) if x else float('inf'):.3g} relative)")
    if bad:
        return False, "attaching the inner layer changed " + "; ".join(bad)
    return True, f"all {len(a)} outputs unchanged"
