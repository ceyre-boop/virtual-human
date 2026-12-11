"""Physics gates for every engine: mass (moiety) conservation, charge balance, thermodynamic direction, summation theorem.

Each check is exact arithmetic on the model's own equations or on textbook constants, never a fit to data. A failure is a
finding about the model, not something to tune away.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "src"), str(ROOT / "scripts")]
from cell.organelles.mitochondrion import Mitochondrion, Ports
from cell.organelles.mitochondrion import mitochondrion as BM
from cell.organelles.mitochondrion import wu2007 as WM

RNG = np.random.default_rng(20261104)
RELAX = 1e-9  # relative tolerance for an identity that holds to rounding


def _beard():
    m = Mitochondrion()
    m.steady_state(Ports(ADP=1.3e-3, ATP=0.0, Pi=1e-2, O2=26e-6), t_max=20000.0, tol=1e-5)
    return m, BM._STATE, BM._g


def _wu():
    from model.engine import get_engine
    eng = get_engine("wu2007")
    w = eng._fresh()
    w.steady_state(eng._conditions({}))
    return w, WM._STATE, WM._g


ENGINES = {"beard2005": _beard, "wu2007": _wu}


def _samples(name, n=40):
    """Rates of the free (non-clamped) states at n random states within +-20% of the steady state."""
    obj, st, g = ENGINES[name]()
    y0 = np.array(obj._states)
    free = [i for i in range(len(y0)) if i not in set(getattr(obj, "_clamped", []))]
    out = []
    for _ in range(n):
        y = y0 * np.exp(RNG.uniform(-0.2, 0.2, len(y0)))
        y[list(set(range(len(y0))) - set(free))] = y0[list(set(range(len(y0))) - set(free))]
        r = obj._rhs(0.0, y)
        if np.all(np.isfinite(r)):
            out.append((y, r))
    assert len(out) >= n // 2
    return obj, st, g, out


def _null_weights(R, cols):
    """Smallest singular direction of the rate columns `cols`: a pool is conserved iff that singular value is ~0."""
    A = R[:, cols]
    A = A / np.maximum(np.abs(A).max(axis=0), 1e-300)
    u, s, vt = np.linalg.svd(A, full_matrices=False)
    return s[-1] / s[0], vt[-1] / vt[-1][np.argmax(np.abs(vt[-1]))]


POOLS = {  # sets of states whose weighted sum (weights = compartment volumes) the model must conserve
    "beard2005": {"matrix adenylate ATP_x+ADP_x": ["ATP_x", "ADP_x"], "matrix Mg: Mg_x+ATP_mx+ADP_mx": ["Mg_x", "ATP_mx", "ADP_mx"]},
    "wu2007": {"matrix adenylate ATP_x+ADP_x": ["ATP_x", "ADP_x"]},
}
NOT_POOLS = {  # sets that must NOT be conserved (guards against a test that passes everything)
    "beard2005": {"ATP_x+Pi_x": ["ATP_x", "Pi_x"]},
    "wu2007": {"ATP_x+PI_x": ["ATP_x", "PI_x"]},
}


@pytest.mark.parametrize("name", ENGINES)
def test_moiety_conservation(name):
    _, st, _, samples = _samples(name)
    R = np.array([r for _, r in samples])
    for label, members in POOLS[name].items():
        ratio, w = _null_weights(R, [st[m] for m in members])
        assert ratio < 1e-8, f"{name}: {label} is not conserved (singular ratio {ratio:.2e})"
        assert np.all(w > 0), f"{name}: {label} conserved only with mixed-sign weights {w}"
    for label, members in NOT_POOLS[name].items():
        ratio, _ = _null_weights(R, [st[m] for m in members])
        assert ratio > 1e-7, f"{name}: {label} looks conserved; the test would pass anything"


def test_electron_balance_at_steady_state():
    """Electrons in from the dehydrogenases = electrons delivered to oxygen (J_C4 counts electron pairs)."""
    m, st, g = _beard()
    g.compute_variables(0.0, m._states, m._rates, m._const, m._comp, m._alg)
    al = {d["name"]: i for i, d in enumerate(g.ALGEBRAIC_VARIABLE_INFO)}
    assert m._alg[al["J_DH"]] == pytest.approx(m._alg[al["J_C4"]], rel=1e-4)
    w, st, g = _wu()
    # Wu has several dehydrogenases: NADH-linked and succinate-linked electron entry
    assert w.probe("J_pdh") + w.probe("J_isod") + w.probe("J_akgd") + w.probe("J_mdh") + w.probe("J_sdh") == pytest.approx(w.probe("J_C4"), rel=1e-3)


CHARGE = {  # textbook charge moved across the inner membrane per unit flux (+ = out of the matrix, builds Psi)
    "beard2005": {"J_C1": 4.0, "J_C3": 2.0, "J_C4": 4.0, "J_F1": "-n_A", "J_ANT": -1.0, "J_Hle": -1.0, "J_K": -1.0},
    "wu2007": {"J_C1": 4.0, "J_C3": 2.0, "J_C4": 4.0, "J_F1": "-n_A", "J_ANT": -1.0, "J_Hle": -1.0, "J_ASPGLU": 1.0},
}


@pytest.mark.parametrize("name", ENGINES)
def test_charge_balance_matches_textbook_stoichiometry(name):
    obj, st, g, samples = _samples(name, 12)
    al = {d["name"]: i for i, d in enumerate(g.ALGEBRAIC_VARIABLE_INFO)}
    cn = {d["name"]: i for i, d in enumerate(g.CONSTANT_INFO)}
    cap = obj._const[cn["C_im"] if name == "beard2005" else cn["C_IM"]]
    assert 8.0 / 3.0 - 1e-9 <= obj._const[cn["n_A"]] <= 3.0 + 1e-9  # H+ per ATP: bovine ring 8/3 .. textbook 3 (both models use 3)
    for y, r in samples:
        obj._states[:] = y
        g.compute_variables(0.0, obj._states, obj._rates, obj._const, obj._comp, obj._alg)
        n_a = obj._const[cn["n_A"]]
        expected = sum((-n_a if c == "-n_A" else c) * obj._alg[al[j]] for j, c in CHARGE[name].items())
        assert r[st["dPsi"]] * cap == pytest.approx(expected, rel=1e-9, abs=1e-12)


def test_chain_flux_matches_driving_force_and_po_bound():
    """Complex I/III/IV run forward only where their free energy change is negative; ATP per O2 molecule cannot exceed H+ pumped (2 x 10) / H+ per ATP (3, the value both models use)."""
    m, st, g = _beard()
    g.compute_variables(0.0, m._states, m._rates, m._const, m._comp, m._alg)
    al = {d["name"]: i for i, d in enumerate(g.ALGEBRAIC_VARIABLE_INFO)}
    for step in ("C1", "C3", "C4"):
        j, dg = m._alg[al[f"J_{step}"]], m._alg[al[f"dG_{step}op"]]
        assert j > 0 and dg < 0, f"Beard {step}: J={j}, dG={dg}"
    assert m._alg[al["J_F1"]] / (m._alg[al["J_C4"]] / 2.0) <= 2 * (4 + 2 + 4) / 3.0 + 1e-9
    w, st, g = _wu()
    assert all(w.probe(f"J_{s}") > 0 for s in ("C1", "C3", "C4", "F1", "ANT"))
    assert w.probe("J_F1") / w.j_o2() <= 2 * (4 + 2 + 4) / 3.0 + 1e-9


TABLE = ROOT / "predictions" / "model_selection" / "control_table.json"


@pytest.mark.skipif(not TABLE.exists(), reason="run scripts/control_table.py")
@pytest.mark.parametrize("name,tol", [("beard2005", 0.005), ("wu2007_published", 1e-4), ("wu2007_refit", 1e-4)])
def test_summation_theorem(name, tol):
    """Flux control coefficients over every rate parameter sum to 1 (Kacser-Burns / Heinrich-Rapoport)."""
    assert abs(json.loads(TABLE.read_text())[name]["sum"] - 1.0) <= tol
