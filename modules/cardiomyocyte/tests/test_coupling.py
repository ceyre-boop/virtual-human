"""The mitochondrion inside the heart cell, under the contract.

The headline test is the null test: attaching a mitochondrion must change nothing about the action
potential, because the published O'Hara-Rudy equations have no ATP dependence. A coupling that
changed something here would mean we had introduced an effect no paper supports.
"""
from __future__ import annotations

import dataclasses
import math

import pytest

from human.cardiomyocyte import Cardiomyocyte, Ports
from human.cardiomyocyte.coupling import MITO_VOLUME_FRACTION, CoupledMyocyte, Energetics


@pytest.fixture(scope="module")
def coupled() -> CoupledMyocyte:
    return CoupledMyocyte()


def test_the_mitochondrion_layer_is_importable_from_here() -> None:
    """Each layer is its own uv project; this is the one place that crosses between them."""
    cell = CoupledMyocyte()
    assert cell.mito is not None
    assert cell.cell is not None


def test_the_mitochondrion_reaches_its_published_operating_point(coupled) -> None:
    """Beard 2005 reports a mitochondrial membrane potential of roughly 175 mV in state 3.

    This is not a gate: the mitochondrion layer grades itself against its own data. It is here so a
    broken import or a mangled unit shows up as a failure in this layer rather than as a silently
    wrong ATP flux.
    """
    e = coupled.energetics()
    assert isinstance(e, Energetics)
    assert 150.0 < e.membrane_potential_mV < 200.0, e.membrane_potential_mV
    assert e.atp_export_mM_per_ms > 0.0, "the mitochondrion is exporting no ATP"
    assert e.o2_consumption_mM_per_ms > 0.0, "the mitochondrion is consuming no oxygen"


def test_atp_export_is_in_a_plausible_cytosolic_range(coupled) -> None:
    """Converted to the cell's units, ATP delivery should land in the mM/s range measured for
    working heart (order 1-10 mM/s). A unit slip would be out by 1000, which is what this catches."""
    per_second = coupled.energetics().atp_export_mM_per_ms * 1000.0
    assert 0.1 < per_second < 100.0, f"{per_second} mM/s is not a heart-like ATP turnover"


def test_the_volume_fraction_is_recorded_and_sane() -> None:
    assert 0.2 < MITO_VOLUME_FRACTION < 0.45


def test_the_energy_state_arrives_at_the_myocyte_ports(coupled) -> None:
    ports = coupled.ports()
    assert ports.adp is not None and ports.pi is not None
    assert ports.adp == pytest.approx(0.1)   # 1e-4 M -> 0.1 mM
    assert ports.pi == pytest.approx(10.0)   # 1e-2 M -> 10 mM


def test_attaching_a_mitochondrion_changes_nothing(coupled) -> None:
    """THE NULL TEST.

    The published ORd equations contain no ATP, ADP or Pi term, so a correctly wired mitochondrion
    must leave every biomarker identical. Not close: identical, because the ports it fills are not
    read by any equation. If this ever fails, either the coupling has started changing the cell
    without a published equation to justify it, or an ATP-dependent current has been added and this
    test needs to be replaced by one that grades that current against its own paper.
    """
    alone = Cardiomyocyte()
    together = coupled.cell
    bare, _ = alone.beat()
    wired, _ = together.beat(coupled.ports())
    for field in dataclasses.fields(bare):
        a, b = getattr(bare, field.name), getattr(wired, field.name)
        if isinstance(a, float) and math.isnan(a):
            # qnet is only integrated when it is asked for; both sides report NaN here.
            assert math.isnan(b), f"{field.name}: {a} -> {b}"
            continue
        assert a == b, f"{field.name} changed when the mitochondrion was attached: {a} -> {b}"


def test_the_null_test_also_holds_under_a_drug(coupled) -> None:
    """Same claim, with IKr blocked, so the null test is not passing only at the baseline."""
    alone = Cardiomyocyte(block={"IKr": 0.7})
    wired_cell = CoupledMyocyte(block={"IKr": 0.7})
    a = b = None
    for _ in range(3):
        a, _ = alone.beat()
        b, _ = wired_cell.cell.beat(wired_cell.ports())
    assert a.apd90 == b.apd90


def test_set_activity_routes_a_mitochondrial_enzyme_downward(coupled) -> None:
    """Complex I deficiency enters through the mitochondrion, with no change to the cell's code.

    This is the pattern DNA variants will use: a variant is a percentage change to one published
    parameter in whichever layer owns it.
    """
    cell = CoupledMyocyte()
    before = cell.energetics().o2_consumption_mM_per_ms
    cell.set_activity("x_C1", 25.0)   # 25% of normal complex I
    after = cell.energetics().o2_consumption_mM_per_ms
    assert after < before, "reducing complex I did not reduce oxygen consumption"


def test_set_activity_routes_a_myocyte_parameter_to_the_cell() -> None:
    cell = CoupledMyocyte()
    cell.set_activity("GKr_b", 50.0)
    assert cell.cell.blocks()["IKr"] == pytest.approx(0.5)


def test_an_unknown_parameter_is_refused_by_both_layers() -> None:
    cell = CoupledMyocyte()
    with pytest.raises(ValueError):
        cell.set_activity("not_a_parameter_in_either_layer", 50.0)
