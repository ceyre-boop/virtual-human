"""Vendored CellML carries the corrected Table 1 (Beard 2006, e8), 'with phosphate control' column."""
import pytest

from cell.organelles.mitochondrion import mitochondrion as M

CORRECTED = {  # SI units as in the CellML (mM -> M)
    "r": 4.5807, "k_Pi1": 1.3413e-4, "k_Pi2": 6.7668e-4, "k_Pi3": 1.9172e-4, "k_Pi4": 2.5310e-2,
    "x_DH": 0.09183, "x_C1": 0.36923, "x_C3": 0.091737, "x_C4": 3.2562e-5, "x_F1": 150.93,
    "x_ANT": 0.0079204, "k_PiH": 4.5082e-4, "x_KH": 2.9802e7, "x_K": 0.0, "x_Hle": 250.0,
}


@pytest.mark.parametrize("name,value", CORRECTED.items())
def test_corrected_value(name, value):
    assert M.Mitochondrion()._const[M._CONST[name]] == pytest.approx(value, rel=1e-4)
