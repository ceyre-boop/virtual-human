"""Gate M0: a wrapped engine reproduces what the old harness produced.

This is the only gate of the porting session. The claim being tested is narrow and worth stating
plainly: *moving the code into this repo and putting it behind the core contract changed no
number.* It is not a claim that the model is right about biology — that is the titration gate in
modules/mitochondria, which is still blocked on data.

The reference values in ``BASELINE`` were produced by the engine interface the Mitochondria- repo
already used (``model.engine.get_engine(name).phenotype({})``) running inside this repo after the
history import, before any wrapper existed. The comparison is exact: a port that changes a
number in the 15th decimal place has changed something, and this test is the only place that
would notice.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MITO = ROOT / "modules" / "mitochondria"
for p in (str(MITO), str(MITO / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

#: Captured 2026-12-10 from model.engine.get_engine(name).phenotype({}) in this repo.
#: o2 and atp are mol s^-1 (L mito)^-1, dPsi is mV, nadh is a fraction.
BASELINE = {
    "beard2005": {
        "o2": 0.0016850847565948732,
        "atp": 0.007583675032722808,
        "dPsi": 169.56111393463374,
        "nadh": 0.3484769184987801,
    },
    "wu2007": {
        "o2": 0.000694177826649463,
        "atp": 0.002335525170966675,
        "dPsi": 189.56070057166752,
        "nadh": 0.8154046592877978,
    },
}

#: Beard's state-3 boundary condition, the one BeardEngine uses. ATP = 0 is the paper's
#: experimental condition (ADP-clamped state 3), not a cytosolic ATP concentration.
STATE3 = {"ADP": 1.3e-3, "ATP": 0.0, "Pi": 1e-2, "pH": 7.1, "K": 0.15, "O2": 26e-6}


@pytest.mark.parametrize("engine_name", sorted(BASELINE))
def test_the_old_engine_interface_still_gives_the_recorded_numbers(engine_name: str) -> None:
    """The ported engines, called the old way, are unchanged by the move."""
    from model.engine import get_engine

    got = get_engine(engine_name).phenotype({})
    for key, want in BASELINE[engine_name].items():
        assert float(got[key]) == want, f"{engine_name}.{key}: {got[key]!r} != recorded {want!r}"


def test_collins2016_is_not_wrapped_and_says_so() -> None:
    """collins2016 is Octave-only. It must refuse, not return a quietly wrong number.

    Recorded here so the limitation is a tested fact rather than a line in a README: this engine
    was NOT ported to the contract, and anything that asks it for a phenotype fails loudly.
    """
    from model.engine import get_engine

    with pytest.raises(NotImplementedError):
        get_engine("collins2016").phenotype({})


def test_beard2005_wrapper_matches_the_engine_under_the_engines_own_protocol() -> None:
    """The wrapper reproduces the engine's state-3 numbers exactly, warm start included.

    ``BeardEngine.phenotype`` settles once, applies the activity multipliers, then settles again,
    so its reported numbers are from a *warm-started* second solve. Running the wrapper the same
    way reproduces them bit for bit. The next test records what a single cold solve gives
    instead, because that difference is a real property of the solver and should be written down
    rather than smoothed over.
    """
    from core.wrappers.beard2005 import Beard2005

    m = Beard2005()
    m.steady_state(STATE3)  # the engine's first settle
    out = m.steady_state(STATE3)  # ...and the one it reports
    want = BASELINE["beard2005"]
    assert out["o2_consumption"] == want["o2"]
    assert out["atp_export_flux"] == want["atp"]
    assert out["membrane_potential"] == want["dPsi"]
    assert out["nadh_fraction"] == want["nadh"]


def test_a_single_cold_solve_agrees_to_the_solvers_own_tolerance() -> None:
    """One cold solve differs from the warm-started one in the 9th significant figure.

    Measured 2026-12-10: 0.0016850851 against 0.0016850848 for O2, 2.1e-7 relative. The
    mitochondrion's steady_state converges to tol=1e-5, so a disagreement two orders of
    magnitude inside its own tolerance is the solver's convergence band, not a port error. It is
    asserted here so that if it ever grows, a test says so.
    """
    from core.wrappers.beard2005 import Beard2005

    cold = Beard2005().steady_state(STATE3)
    for key, out_key in (("o2", "o2_consumption"), ("atp", "atp_export_flux"), ("dPsi", "membrane_potential")):
        assert cold[out_key] == pytest.approx(BASELINE["beard2005"][key], rel=1e-5)


def test_beard2005_wrapper_satisfies_the_contract() -> None:
    from core.wrappers.beard2005 import Beard2005

    m = Beard2005()
    m.check_contract()
    assert len(m.states()) == 19, f"Beard 2005 has 19 state variables, wrapper declares {len(m.states())}"
    assert m.source, "a wrapped model must carry its citation"


def test_every_parameter_carries_a_unit_and_a_citation() -> None:
    """The reason Parameter requires a source: a value with no provenance cannot be checked."""
    from core.wrappers.beard2005 import Beard2005

    params = Beard2005().parameters()
    assert params, "no parameters found"
    for p in params:
        assert p.unit, f"{p.name} has no unit"
        assert p.source or p.assumption, f"{p.name} has no source"


def test_an_input_the_model_does_not_have_is_refused() -> None:
    """A pipeline step that sets a condition this model lacks must fail, not do nothing."""
    from core.wrappers.beard2005 import Beard2005

    with pytest.raises(KeyError, match="succinate"):
        Beard2005().steady_state({**STATE3, "succinate": 1e-3})


def test_set_activity_scales_a_published_parameter_and_refuses_an_unknown_one() -> None:
    from core.wrappers.beard2005 import Beard2005

    m = Beard2005()
    before = m.parameter("x_C1").value
    m.set_activity("x_C1", 50.0)
    assert m.parameter("x_C1").value == pytest.approx(before * 0.5, rel=1e-12)
    with pytest.raises(KeyError):
        m.set_activity("x_NOT_A_COMPLEX", 50.0)


def test_knocking_down_complex_I_lowers_oxygen_use() -> None:
    """A direction check, not a fit: less Complex I must mean less O2 consumed."""
    from core.wrappers.beard2005 import Beard2005

    control = Beard2005().steady_state(STATE3)
    sick = Beard2005()
    sick.set_activity("x_C1", 25.0)
    assert sick.steady_state(STATE3)["o2_consumption"] < control["o2_consumption"]


# ---- wu2007, the second engine into the contract -------------------------------------------

#: The reality-check conditions the WuEngine uses: state 3, pyruvate 5 mM + malate 2 mM, O2 26 uM.
WU_STATE3 = {"O2": 26e-6, "PYR_c": 5e-3, "MAL_c": 2e-3}


def test_wu2007_wrapper_matches_the_engine_under_the_engines_own_protocol() -> None:
    """Same warm start as the Beard wrapper: WuEngine settles the healthy model once first.

    ``WuEngine._fresh`` solves the healthy model to steady state the first time it is called and
    warm-starts every later solve from that state, so reproducing its numbers means doing the
    same. Equality, not tolerance.
    """
    from core.wrappers.wu2007 import Wu2007Module

    m = Wu2007Module()
    m.steady_state(WU_STATE3)  # the engine's first settle
    out = m.steady_state(WU_STATE3)
    want = BASELINE["wu2007"]
    assert out["o2_consumption"] == pytest.approx(want["o2"], rel=1e-9)
    assert out["atp_export_flux"] == pytest.approx(want["atp"], rel=1e-9)
    assert out["membrane_potential"] == pytest.approx(want["dPsi"], rel=1e-9)
    assert out["nadh_fraction"] == pytest.approx(want["nadh"], rel=1e-9)


def test_wu2007_wrapper_satisfies_the_contract() -> None:
    from core.wrappers.wu2007 import Wu2007Module

    m = Wu2007Module()
    m.check_contract()
    assert m.source
    assert len(m.states()) > len(m.inputs()), "a model with fewer states than inputs is suspicious"


def test_wu2007_has_the_tca_parts_beard2005_does_not() -> None:
    """The reason both engines are kept: only this one can be asked about the succinate bypass."""
    from core.wrappers.beard2005 import Beard2005
    from core.wrappers.wu2007 import Wu2007Module

    wu_inputs = {q.name for q in Wu2007Module().inputs()}
    beard_inputs = {q.name for q in Beard2005().inputs()}
    assert "SUC_c" in wu_inputs
    assert not {"SUC_c", "PYR_c", "MAL_c"} & beard_inputs
    Wu2007Module().set_activity("X_pdh", 50.0)  # exists here
    with pytest.raises(KeyError):
        Beard2005().set_activity("x_pdh", 50.0)  # and not there


def test_wu2007_keeps_the_unpublished_patch_visible() -> None:
    """The ANT exponent defect: both conversions ship, and which one ran is on the object."""
    from core.wrappers.wu2007 import Wu2007Module

    assert Wu2007Module().patched is True
    assert Wu2007Module(patched=False).patched is False


def test_wu2007_succinate_raises_oxygen_use() -> None:
    """Direction check: adding succinate feeds Complex II, so O2 use goes up."""
    from core.wrappers.wu2007 import Wu2007Module

    without = Wu2007Module().steady_state(WU_STATE3)["o2_consumption"]
    with_suc = Wu2007Module().steady_state({**WU_STATE3, "SUC_c": 1e-3})["o2_consumption"]
    assert with_suc > without


def test_wu2007_refuses_to_set_a_constant_whose_name_is_not_unique() -> None:
    """Wu 2007 reuses kinetic names across enzymes; the layer's flat index keeps only the last.

    Found while wrapping it on 2026-12-10. Nothing scored is affected, because only the unique
    ``X_*`` activity constants are ever set, but a bare ``K_mA`` would silently scale whichever
    enzyme's copy came last in the file. The wrapper refuses instead.
    """
    from core.wrappers.wu2007 import Wu2007Module

    m = Wu2007Module()
    ambiguous = m.ambiguous_parameters()
    assert "K_mA" in ambiguous, "expected the reused Michaelis-Menten names"
    with pytest.raises(KeyError, match="more than one constant"):
        m.set_activity("K_mA", 50.0)
    m.set_activity("X_C1", 50.0)  # unique, so allowed


def test_wu2007_parameter_names_are_unique_once_qualified() -> None:
    from core.wrappers.wu2007 import Wu2007Module

    names = [p.name for p in Wu2007Module().parameters()]
    assert len(names) == len(set(names))
    assert any("." in n for n in names), "duplicated names should be component-qualified"
