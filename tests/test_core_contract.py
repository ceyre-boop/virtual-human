"""The contract and the unit layer, tested on their own.

These are the guardrails every layer leans on, so they are tested without any biology attached:
if the unit conversion is wrong, every coupling built on it is wrong in a way that looks
plausible.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.coupling import Coupling, Link, null_check  # noqa: E402
from core.module import Module, Parameter, Quantity  # noqa: E402
from core.units import UnitError, convert, factor, same_dimension  # noqa: E402


# ---- units -------------------------------------------------------------------------------

def test_the_conversion_that_matters_here() -> None:
    """Molar/seconds (mitochondrion) to millimolar/milliseconds (heart cell)."""
    assert convert(1.0, "M", "mM") == 1000.0
    assert convert(1.0, "mM", "M") == 0.001
    # 1 M/s is 1 mM/ms: the two powers of ten cancel. This is the one that bites.
    assert factor("M/s", "mM/ms") == 1.0
    assert convert(2.5, "M/s", "mM/s") == 2500.0


def test_a_conversion_between_different_kinds_of_thing_is_refused() -> None:
    with pytest.raises(UnitError, match="different kinds"):
        convert(1.0, "mM", "ms")
    with pytest.raises(UnitError, match="unknown unit"):
        convert(1.0, "furlongs", "mM")


def test_same_dimension() -> None:
    assert same_dimension("M", "nM")
    assert not same_dimension("mV", "mM")


# ---- the contract ------------------------------------------------------------------------

def test_a_parameter_without_a_source_is_refused() -> None:
    """The rule that keeps uncited numbers out of the model."""
    with pytest.raises(ValueError, match="source citation"):
        Parameter(name="x_C1", value=1.0, unit="dimensionless", source="")
    # ...unless it is openly declared an assumption, with a reason.
    p = Parameter(
        name="guess", value=1.0, unit="mM", source="",
        assumption="not published; placeholder, nothing depends on it yet",
    )
    assert p.assumption


def test_a_quantity_without_a_unit_is_refused() -> None:
    with pytest.raises(ValueError, match="needs a unit"):
        Quantity("cai", "")
    assert Quantity("ead", "dimensionless").unit == "dimensionless"


class _Toy(Module):
    """Smallest thing that satisfies the contract: dy/dt = -y, driven by one input."""

    name = "toy"
    source = "none, test fixture"

    def states(self):
        return (Quantity("y", "mM"),)

    def parameters(self):
        return (Parameter("k", 1.0, "1/ms", "test fixture"),)

    def inputs(self):
        return (Quantity("drive", "mM"),)

    def outputs(self):
        return (Quantity("y_final", "mM"),)

    def initial_state(self):
        return (1.0,)

    def rhs(self, t, y, inputs):
        self.check_inputs(inputs)
        return (-y[0] + inputs.get("drive", 0.0),)

    def steady_state(self, inputs):
        self.check_inputs(inputs)
        return {"y_final": float(inputs.get("drive", 0.0))}


def test_the_contract_self_check_passes_on_a_valid_module() -> None:
    _Toy().check_contract()


def test_an_unknown_input_is_refused_with_the_names_it_does_have() -> None:
    with pytest.raises(KeyError, match="drive"):
        _Toy().steady_state({"oxygen": 1.0})


def test_the_solver_integrates_a_module() -> None:
    from core.solver import integrate

    sol = integrate(_Toy(), 20.0, {"drive": 0.0}, method="BDF")
    assert sol.success
    assert sol.final()[0] == pytest.approx(0.0, abs=1e-6)


def test_the_solver_refuses_a_wrong_sized_initial_state() -> None:
    from core.solver import integrate

    with pytest.raises(ValueError, match="declares 1 states"):
        integrate(_Toy(), 1.0, {"drive": 0.0}, y0=[1.0, 2.0])


def test_to_steady_state_raises_rather_than_returning_a_drifting_state() -> None:
    """A half-settled state handed upwards is how a wrong number becomes a published number."""
    from core.solver import to_steady_state

    class _NeverSettles(_Toy):
        def rhs(self, t, y, inputs):
            return (1.0,)  # always climbing

    with pytest.raises(RuntimeError, match="no steady state"):
        to_steady_state(_NeverSettles(), {"drive": 0.0}, t_chunk=1.0, max_chunks=3)


# ---- coupling ----------------------------------------------------------------------------

class _Outer(_Toy):
    name = "outer"

    def inputs(self):
        return (Quantity("atp", "mM/ms"), Quantity("drive", "mM"))


class _Inner(_Toy):
    name = "inner"

    def outputs(self):
        return (Quantity("atp_export_flux", "M/s"),)


def test_a_coupling_converts_units_and_applies_its_scale() -> None:
    c = Coupling(
        inner=_Inner(),
        outer=_Outer(),
        links=(Link("atp_export_flux", "atp", scale=0.34, scale_source="test fixture"),),
    )
    # 1 M/s is 1 mM/ms, then 34% of the cell is mitochondria.
    assert c.transfer({"atp_export_flux": 1.0})["atp"] == pytest.approx(0.34)


def test_a_coupling_that_mixes_kinds_of_quantity_is_refused_when_it_is_built() -> None:
    class _Volts(_Inner):
        def outputs(self):
            return (Quantity("atp_export_flux", "mV"),)

    with pytest.raises(ValueError, match="different kinds"):
        Coupling(_Volts(), _Outer(), (Link("atp_export_flux", "atp"),))


def test_a_scale_without_a_source_is_refused() -> None:
    with pytest.raises(ValueError, match="scale_source"):
        Link("atp_export_flux", "atp", scale=0.34)


def test_a_link_to_a_port_that_does_not_exist_is_refused() -> None:
    with pytest.raises(KeyError, match="no input"):
        Coupling(_Inner(), _Outer(), (Link("atp_export_flux", "nonsense"),))
    with pytest.raises(KeyError, match="no output"):
        Coupling(_Inner(), _Outer(), (Link("nonsense", "atp"),))


def test_null_check_passes_when_nothing_changed_and_fails_when_something_did() -> None:
    """CONTRACT.md: a coupling that should change nothing must change nothing."""
    base = {"apd90": 268.01, "v_peak": 40.02, "qnet": float("nan")}
    ok, detail = null_check(lambda: base, lambda: dict(base))
    assert ok, detail
    assert "unchanged" in detail

    drifted = {**base, "apd90": 268.0100000000001}
    ok, detail = null_check(lambda: base, lambda: drifted)
    assert not ok
    assert "apd90" in detail
