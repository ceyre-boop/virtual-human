"""The contract every layer of the body model implements.

One layer is one published model: a mitochondrion, a heart cell, later a tissue, an organ, a
body. A layer is only allowed into the repo wrapped in this contract, so that the layer above it
can be written against the contract instead of against that particular paper's variable names.

Four things make up the contract:

* ``states()``    the state variables the layer integrates, each with a unit.
* ``parameters()``  every parameter, each carrying its value, its unit and the citation it came
  from. A parameter without a source is a typo waiting to happen, so :class:`Parameter` makes the
  citation required rather than optional.
* ``inputs()`` / ``outputs()``  what the layer needs from its surroundings and what it offers to
  the layer above, both with units, so a coupling that mixes molar with millimolar fails at the
  boundary instead of producing a plausible wrong number.
* ``rhs(t, y, inputs)`` and ``steady_state(inputs)``  the two ways to run it.

Nothing here solves anything. The contract is a shape; ``core/solver.py`` integrates it and
``core/coupling.py`` joins two layers that satisfy it.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Mapping, Sequence


@dataclass(frozen=True, slots=True)
class Quantity:
    """A named number with a unit. Used for states, inputs and outputs."""

    name: str
    unit: str
    description: str = ""

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("a quantity needs a name")
        if not self.unit:
            raise ValueError(f"{self.name}: a quantity needs a unit, use 'dimensionless' if it has none")


@dataclass(frozen=True, slots=True)
class Parameter:
    """A parameter of a published model, with the citation it came from.

    ``source`` is required and must be specific enough to find the number again: a paper with a
    table or equation number, or the model file it was converted from. "estimated" and "tuned"
    are not sources; a value that was not published belongs in ``assumption`` with a reason.
    """

    name: str
    value: float
    unit: str
    source: str
    description: str = ""
    assumption: str = ""

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("a parameter needs a name")
        if not self.unit:
            raise ValueError(f"{self.name}: a parameter needs a unit, use 'dimensionless' if it has none")
        if not self.source and not self.assumption:
            raise ValueError(
                f"{self.name}: every parameter needs a source citation, or an assumption saying "
                "plainly that the value was not published and why it is here anyway"
            )


class Module(ABC):
    """A layer of the body model.

    Implementations wrap a published model. They do not re-derive it: the equations come from the
    model file the paper published, converted by a tool, and the wrapper only renames things into
    the contract and declares units.
    """

    #: Short identifier, e.g. "beard2005". Used in scoreboards and gate files.
    name: str = ""

    #: The citation this layer is an implementation of.
    source: str = ""

    @abstractmethod
    def states(self) -> Sequence[Quantity]:
        """The state variables, in the order ``rhs`` expects them in ``y``."""

    @abstractmethod
    def parameters(self) -> Sequence[Parameter]:
        """Every parameter, each with value, unit and citation."""

    @abstractmethod
    def inputs(self) -> Sequence[Quantity]:
        """What this layer needs from its surroundings."""

    @abstractmethod
    def outputs(self) -> Sequence[Quantity]:
        """What this layer offers to the layer above it."""

    @abstractmethod
    def rhs(self, t: float, y: Sequence[float], inputs: Mapping[str, float]) -> Sequence[float]:
        """Time derivatives of ``states()`` at time ``t``."""

    @abstractmethod
    def steady_state(self, inputs: Mapping[str, float]) -> Mapping[str, float]:
        """Run to steady state under ``inputs`` and return ``outputs()``."""

    # ---- derived, not overridden ------------------------------------------------------------

    def initial_state(self) -> Sequence[float]:
        """The published initial values of ``states()``. Override if the model publishes them."""
        raise NotImplementedError(f"{self.name}: no published initial state")

    def state_names(self) -> tuple[str, ...]:
        return tuple(q.name for q in self.states())

    def parameter(self, name: str) -> Parameter:
        for p in self.parameters():
            if p.name == name:
                return p
        raise KeyError(f"{self.name} has no parameter {name!r}")

    def check_inputs(self, inputs: Mapping[str, float]) -> None:
        """Refuse an input this layer does not have, loudly.

        A pipeline step that sets a condition the model lacks must fail, not silently do nothing.
        """
        unknown = sorted(set(inputs) - {q.name for q in self.inputs()})
        if unknown:
            raise KeyError(f"{self.name} has no input(s) {unknown}; it has {sorted(q.name for q in self.inputs())}")

    def check_contract(self) -> None:
        """Self-check: names unique, units declared, nothing empty. Cheap enough to run in tests."""
        if not self.name:
            raise ValueError("a module needs a name")
        if not self.source:
            raise ValueError(f"{self.name}: a module needs the citation it implements")
        for label, items in (("state", self.states()), ("input", self.inputs()), ("output", self.outputs())):
            names = [q.name for q in items]
            if len(names) != len(set(names)):
                raise ValueError(f"{self.name}: duplicate {label} name in {names}")
        if not self.states():
            raise ValueError(f"{self.name}: a module with no state variables is not a model")
        pnames = [p.name for p in self.parameters()]
        if len(pnames) != len(set(pnames)):
            dupes = sorted({n for n in pnames if pnames.count(n) > 1})
            raise ValueError(f"{self.name}: duplicate parameter name(s) {dupes}")
