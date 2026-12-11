"""The module contract (../../../CONTRACT.md) holds for this layer.

Every layer is tested this way, so a layer above can rely on the surface without reading inside.
"""
from __future__ import annotations

import dataclasses

import pytest

from human.cardiomyocyte import Cardiomyocyte, Outputs, Ports


def test_ports_and_outputs_are_frozen_dataclasses() -> None:
    """Frozen, so a layer above cannot reach in and mutate a condition halfway through a solve."""
    for cls in (Ports, Outputs):
        assert dataclasses.is_dataclass(cls)
        assert cls.__dataclass_params__.frozen, f"{cls.__name__} must be frozen"


def test_ports_rejects_an_unknown_field() -> None:
    with pytest.raises(TypeError):
        Ports(unknown_condition=1.0)  # type: ignore[call-arg]


def test_the_contract_methods_exist_with_the_agreed_names() -> None:
    cell = Cardiomyocyte()
    for name in ("step", "steady_state", "set_activity"):
        assert callable(getattr(cell, name)), f"contract requires {name}()"


def test_step_returns_outputs_and_advances_the_cell() -> None:
    cell = Cardiomyocyte()
    before = cell.states()
    out = cell.step(Ports(), dt=2000.0)
    assert isinstance(out, Outputs)
    assert not (cell.states() == before).all(), "step() did not advance the state"
    assert out.beats == 2, f"dt of two cycle lengths should be two beats, got {out.beats}"


def test_set_activity_and_set_block_are_the_same_operation() -> None:
    """A drug and a loss-of-function variant arrive the same way. 30% block == 70% activity."""
    by_block = Cardiomyocyte(block={"IKr": 0.3})
    by_activity = Cardiomyocyte()
    by_activity.set_activity("GKr_b", 70.0)
    a, b = None, None
    for _ in range(5):
        a, _ = by_block.beat()
        b, _ = by_activity.beat()
    assert a.apd90 == pytest.approx(b.apd90, rel=1e-9)


def test_set_activity_refuses_a_parameter_that_does_not_exist() -> None:
    cell = Cardiomyocyte()
    with pytest.raises(ValueError):
        cell.set_activity("not_a_published_parameter", 50.0)


def test_set_block_refuses_a_current_with_no_published_parameter() -> None:
    """RyR release is the real case: ORd's Jrel equations expose no amplitude constant, so a
    90% RyR block cannot be applied without editing published equations. We refuse rather than
    approximate it. Gate t2 records that point as not runnable."""
    cell = Cardiomyocyte()
    with pytest.raises(ValueError):
        cell.set_block("Jrel", 0.9)
    with pytest.raises(ValueError):
        cell.set_block("RyR", 0.9)


def test_set_block_refuses_a_fraction_outside_zero_to_one() -> None:
    cell = Cardiomyocyte()
    for bad in (-0.1, 1.1):
        with pytest.raises(ValueError):
            cell.set_block("IKr", bad)


def test_outputs_carries_every_biomarker_the_gates_grade() -> None:
    """If a field is renamed, the gate file must be updated with it, not silently skipped."""
    required = {"apd30", "apd40", "apd50", "apd90", "triangulation", "time_to_peak", "v_rest",
                "v_peak", "dvdt_max", "ca_diastolic", "ca_systolic", "ca_amplitude", "nai", "ki",
                "qnet", "repolarized", "ead", "beats"}
    assert required <= {f.name for f in dataclasses.fields(Outputs)}


def test_the_same_conditions_give_the_same_answer_twice() -> None:
    """Determinism. Without it, no PASS or FAIL on the scoreboard means anything."""
    runs = []
    for _ in range(2):
        cell = Cardiomyocyte(block={"IKs": 0.5})
        out = None
        for _ in range(4):
            out, _ = cell.beat()
        runs.append(out.apd90)
    assert runs[0] == runs[1]
