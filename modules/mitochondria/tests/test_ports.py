import cell.organelles.mitochondrion as pkg
from cell.organelles.mitochondrion import Mitochondrion, Ports


def test_public_surface_is_ports_only():
    assert set(pkg.__all__) == {"Mitochondrion", "Outputs", "Ports"}


def test_no_atp_export_without_adp_and_o2_consumed():
    out = Mitochondrion().steady_state(Ports(ADP=0.0, Pi=0.0))
    assert out.atp_export_flux == 0.0
    assert out.o2_consumption > 0  # basal respiration against proton leak


def test_adp_stimulates_respiration():
    s4 = Mitochondrion().steady_state(Ports(ADP=0.0, Pi=0.01)).o2_consumption
    s3 = Mitochondrion().steady_state(Ports(ADP=1.3e-3, Pi=0.01)).o2_consumption
    assert s3 > 3 * s4
