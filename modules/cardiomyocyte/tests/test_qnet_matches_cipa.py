"""qNet must be the quantity CiPA publishes, not something that merely resembles it.

CiPA's reference implementation defines the integrand in one line of C
(github.com/FDA/CiPA at commit 539ff80, AP_simulation/models/newordherg_qNet.c):

    ydot[49] = INaL+ICaL+Ito+IKr+IKs+IK1;

Until 2026-12-12 this layer's QNET_CURRENTS omitted Ito and added INaCa_i, INaCa_ss and INaK,
while its comment cited CiPA. That is the kind of error that is invisible until someone scores a
gate on it, so it gets a test rather than a comment.
"""
from __future__ import annotations

import numpy as np

from human.cardiomyocyte.cardiomyocyte import _ALG, QNET_CURRENTS, Cardiomyocyte

#: Transcribed from the one line of C above. Order is CiPA's, so the test also catches a reorder
#: that would silently change nothing today but confuse a later reader.
CIPA_INET = ("INaL", "ICaL", "Ito", "IKr", "IKs", "IK1")


def test_qnet_currents_are_exactly_cipas_inet():
    assert QNET_CURRENTS == CIPA_INET, (
        "qNet's integrand must match FDA/CiPA newordherg_qNet.c. "
        f"expected {CIPA_INET}, got {QNET_CURRENTS}"
    )


def test_qnet_excludes_the_exchanger_and_the_pump():
    """INaCa and INaK are electrogenic and carry charge, but CiPA's qNet leaves them out.
    Including them is defensible physics and indefensible as "qNet"."""
    for name in ("INaCa_i", "INaCa_ss", "INaK"):
        assert name not in QNET_CURRENTS


def test_every_qnet_current_exists_in_the_generated_model():
    """Checked against the generated model's own variable index, not against the helper that
    reads QNET_CURRENTS, which would make this circular."""
    for name in QNET_CURRENTS:
        assert name in _ALG, f"{name} is not an algebraic variable of the generated model"


def test_qnet_is_integrated_only_when_asked_and_is_finite_when_it_is():
    cell = Cardiomyocyte()
    without, _ = cell.beat()
    assert np.isnan(without.qnet), "qnet should be NaN unless with_qnet was requested"
    with_it, _ = cell.beat(with_qnet=True)
    assert np.isfinite(with_it.qnet), "qnet should be finite when requested"
