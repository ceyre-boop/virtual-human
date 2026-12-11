"""PREDICTIONS.md P1, S1 as executable checks (committed before first comparison)."""
from cell.organelles.mitochondrion import Mitochondrion, Ports


def test_p1_state3_p_over_o():
    o = Mitochondrion().steady_state(Ports(ADP=1.3e-3, ATP=0.0, Pi=0.01, O2=26e-6))
    assert 2.2 <= o.atp_export_flux / (2 * o.o2_consumption) <= 2.8


def test_s1_hypoxia_reduces_nadh():
    kw = dict(ADP=1e-3, ATP=0.0, Pi=0.01)
    hi = Mitochondrion().steady_state(Ports(O2=26e-6, **kw)).nadh_fraction
    lo = Mitochondrion().steady_state(Ports(O2=0.5e-6, **kw)).nadh_fraction
    assert lo - hi >= 0.10
