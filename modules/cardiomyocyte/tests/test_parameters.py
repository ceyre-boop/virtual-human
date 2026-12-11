"""Locks on the published parameters, and on how a block reaches them.

Read this for what it is. The values here are NOT an independent check against the paper: they come
from the same CellML the model is built from, so asserting them against each other would be
circular. The independent check on the file itself is `tests/test_conversion.py`, which pins the
CellML's checksum and compares two separately published exposures of the model against each other.

What these tests do is lock the parameters so that no later commit can quietly change one. In a
project whose whole claim is "no parameter was altered to make a test pass", that lock is the point.
"""
from __future__ import annotations

import hashlib

import numpy as np
import pytest

from human.cardiomyocyte import BLOCK_TARGETS, Cardiomyocyte
from human.cardiomyocyte.cardiomyocyte import _CONST, CELLTYPE
from human.cardiomyocyte.model import generated as _g


def _constant_digest() -> str:
    states = _g.create_states_array()
    rates = _g.create_states_array()
    constants = _g.create_constants_array()
    computed = _g.create_computed_constants_array()
    algebraic = _g.create_algebraic_variables_array()
    _g.initialise_arrays(states, rates, constants, computed, algebraic)
    blob = ";".join(f"{d['name']}={constants[i]!r}" for i, d in enumerate(_g.CONSTANT_INFO))
    return hashlib.sha256(blob.encode()).hexdigest()


def test_the_constant_vector_is_the_one_recorded_in_this_file() -> None:
    """A tripwire on every published constant at once.

    If this fails, a parameter changed. That is allowed only with a citation in the commit message,
    at which point the expected digest here is updated in the same commit.
    """
    expected = "264082bed6e5581968236a2f1786e91bee0e7e5c4391e63d095c4292378ef6dd"
    assert _constant_digest() == expected, (
        "a published constant changed. Expected digest "
        f"{expected}, got {_constant_digest()}. If this is intentional, say in the commit message "
        "which parameter changed and which paper justifies it, and update this value."
    )


def test_every_block_target_names_a_constant_in_the_published_file() -> None:
    for current, parameter in sorted(BLOCK_TARGETS.items()):
        assert parameter in _CONST, f"{current} maps to {parameter}, which the model does not have"


def test_blocking_ical_scales_all_of_its_published_permeabilities_together() -> None:
    """ICaL is the awkward one.

    In ORd the single base permeability PCa_b is used to compute PCa, PCap, PCaNa, PCaK, PCaNap and
    PCaKp (the CaMK-phosphorylated and Na+/K+-carrying variants). A drug blocks the channel, not one
    of its ion pathways, so the block has to land on the base parameter and flow through all six.
    Blocking one of the derived values instead would silently leave the others at full strength.
    """
    control = Cardiomyocyte()
    blocked = Cardiomyocyte(block={"ICaL": 0.5})
    derived = [d["name"] for d in _g.COMPUTED_CONSTANT_INFO if d["name"].startswith("PCa")]
    assert len(derived) >= 4, f"expected the PCa family, found {derived}"
    index = {d["name"]: i for i, d in enumerate(_g.COMPUTED_CONSTANT_INFO)}
    for name in derived:
        a = control._comp[index[name]]
        b = blocked._comp[index[name]]
        assert b == pytest.approx(0.5 * a, rel=1e-12), f"{name} did not halve with the block"


@pytest.mark.parametrize("celltype", sorted(CELLTYPE))
def test_celltype_reaches_the_computed_conductances(celltype: str) -> None:
    """endo/epi/M differ only through the published celltype switch, not through our code."""
    cell = Cardiomyocyte(celltype=celltype)
    assert cell._const[_CONST["celltype"]] == CELLTYPE[celltype]


def test_the_three_cell_types_are_not_the_same_cell() -> None:
    """A regression on a bug that was in this layer: the celltype was being set and then overwritten
    by the parameter restore, so endo, epi and M all returned identical results."""
    vectors = {}
    for celltype in sorted(CELLTYPE):
        cell = Cardiomyocyte(celltype=celltype)
        vectors[celltype] = np.asarray(cell._comp, dtype=float).copy()
    assert not np.allclose(vectors["endo"], vectors["epi"]), "endo and epi are identical"
    assert not np.allclose(vectors["endo"], vectors["M"]), "endo and M are identical"
    assert not np.allclose(vectors["epi"], vectors["M"]), "epi and M are identical"


def test_a_block_is_removed_cleanly() -> None:
    """Applying and then undoing a block must return the exact published value, not drift.

    _apply restores every base constant before re-applying the scale factors, which is what makes
    repeated blocks safe. This test is the reason that order matters.
    """
    cell = Cardiomyocyte()
    before = np.asarray(cell._const, dtype=float).copy()
    cell.set_block("IKr", 0.7)
    cell.set_block("IKr", 0.0)
    assert np.array_equal(np.asarray(cell._const, dtype=float), before)


def test_the_stimulus_is_the_published_one() -> None:
    """ORd's own stimulus, not one we chose: -80 uA/uF for 0.5 ms."""
    cell = Cardiomyocyte()
    assert cell._const[_CONST["amp"]] == pytest.approx(-80.0)
    assert cell._const[_CONST["duration"]] == pytest.approx(0.5)
