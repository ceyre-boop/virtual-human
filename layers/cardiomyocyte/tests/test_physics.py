"""Sanity checks on the solver and on the physics, independent of any published comparison.

These are cheap: a few beats each, no steady state. They are here to catch a broken solve, not to
grade the model. Grading is `gates/`.
"""
from __future__ import annotations

import numpy as np
import pytest

from human.cardiomyocyte import BLOCK_TARGETS, Cardiomyocyte, Ports


@pytest.fixture(scope="module")
def paced() -> tuple[Cardiomyocyte, object]:
    cell = Cardiomyocyte()
    out = None
    for _ in range(5):
        out, _ = cell.beat()
    return cell, out


def test_the_solve_produces_no_nan_or_inf(paced) -> None:
    cell, _ = paced
    assert np.all(np.isfinite(cell.states())), "state vector went non-finite"


def test_an_action_potential_happens_and_repolarizes(paced) -> None:
    _, out = paced
    assert out.v_rest < -70.0, f"resting potential {out.v_rest} mV is not a resting myocyte"
    assert out.v_peak > 0.0, f"peak voltage {out.v_peak} mV: the cell did not fire"
    assert out.repolarized, "the cell did not return to rest before the next stimulus"
    assert 100.0 < out.apd90 < 500.0, f"APD90 {out.apd90} ms is outside anything physiological"


def test_calcium_rises_and_falls_with_the_beat(paced) -> None:
    _, out = paced
    assert out.ca_systolic > out.ca_diastolic, "no calcium transient"
    assert out.ca_diastolic < 1e-3, f"diastolic [Ca2+]i {out.ca_diastolic} mM is not diastolic"


def test_concentrations_stay_positive_over_many_beats() -> None:
    """Ion concentrations are states here. A negative one means the solve has gone wrong."""
    cell = Cardiomyocyte()
    for _ in range(20):
        cell.beat()
    states = cell.states()
    for name in ("nai", "nass", "ki", "kss", "cai", "cass", "cansr", "cajsr"):
        value = states[cell.state_index(name)]
        assert value > 0.0, f"{name} went to {value}"


def test_a_stimulus_is_required_to_fire() -> None:
    """With the stimulus amplitude zeroed, the cell must sit still rather than beat on its own.

    A ventricular myocyte is not a pacemaker cell. If this fires, something is driving it that
    should not be.
    """
    cell = Cardiomyocyte(param_overrides={"amp": 0.0})
    out, _ = cell.beat()
    assert out.v_peak < -50.0, f"the cell fired without a stimulus (peak {out.v_peak} mV)"


def test_full_block_of_a_current_is_not_the_same_as_none(paced) -> None:
    """A block has to actually reach the equations."""
    _, control = paced
    blocked = Cardiomyocyte(block={"ICaL": 0.9})
    out = None
    for _ in range(5):
        out, _ = blocked.beat()
    assert abs(out.apd90 - control.apd90) > 1.0, "90% ICaL block changed nothing"


@pytest.mark.parametrize("current", sorted(BLOCK_TARGETS))
def test_every_blockable_current_has_a_real_parameter(current: str) -> None:
    """Each entry in BLOCK_TARGETS must name a constant the generated code actually has."""
    cell = Cardiomyocyte()
    cell.set_block(current, 0.5)
    assert cell.blocks()[current] == 0.5


def test_blocking_more_prolongs_more_for_ikr() -> None:
    """Monotonicity: a dose-response has to be ordered, whatever the absolute numbers are."""
    apds = []
    for fraction in (0.0, 0.3, 0.6):
        cell = Cardiomyocyte(block={"IKr": fraction} if fraction else None)
        out = None
        for _ in range(8):
            out, _ = cell.beat()
        apds.append(out.apd90)
    assert apds[0] < apds[1] < apds[2], f"APD90 not ordered with IKr block: {apds}"


def test_the_solver_survives_a_condition_that_fails_to_repolarize() -> None:
    """Near-complete IKr block is a brutal condition. It must return a result, not raise."""
    cell = Cardiomyocyte(block={"IKr": 0.99})
    out, _ = cell.beat()
    assert np.isfinite(out.apd90) or out.repolarized is False
