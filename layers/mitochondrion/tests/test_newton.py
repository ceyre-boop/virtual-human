"""Newton restore: recovers a known answer, respects bounds, refuses the disease's own parameter, and reports an unreachable target."""
import numpy as np
import pytest

from experiments import newton, population as P


def _f(x):  # smooth nonlinear 3-output map of 2 knobs
    return [np.exp(0.5 * x[0]) + x[1], x[0] * x[1] + 2.0, np.sin(x[0]) + 0.3 * x[1]]


def test_round_trip_recovers_the_known_knobs():
    truth = np.array([0.7, -0.4])
    out = newton.newton_restore(_f, [0.0, 0.0], [-2, -2], [2, 2], _f(truth), [1, 1, 1])
    assert out["status"] == "converged" and out["distance"] < 1e-6
    assert np.allclose(out["x"], truth, atol=1e-4)
    d = [t["distance"] for t in out["trace"]]
    assert all(b <= a for a, b in zip(d, d[1:]))  # never gets worse


def test_unreachable_target_stops_at_the_bound_and_says_so():
    out = newton.newton_restore(_f, [0.0, 0.0], [-2, -2], [0.2, 2], _f([1.0, 0.5]), [1, 1, 1])
    assert out["x"][0] <= 0.2 + 1e-9 and out["at_upper"][0] and out["distance"] > 0.01


def test_refuses_the_disease_own_parameter():
    disease = P.load_disease("complex_I_deficiency")
    bad = {"id": "restore_c1", "moves": [{"kind": "multiply", "name": "C1", "bounds": [1, 3]}]}
    with pytest.raises(ValueError, match="refused"):
        newton.knobs([bad], disease, ("C1",))


def test_wu2007_newton_never_worsens_and_stays_in_bounds():
    from model.engine import PHENOTYPE
    from model.engine.emulator import Emulator
    from experiments import solver
    emu = Emulator.load("wu2007")
    disease = P.load_disease("complex_I_deficiency")

    def one(act, cond):
        out = emu.predict({n: np.array([v]) for n, v in {"C1": 1.0, **act, **cond}.items()})
        return [float(out[k][0]) for k in PHENOTYPE]

    ivs = [iv for iv in solver.load_interventions() if all(m["name"] in emu.names for m in iv["moves"])]
    o = newton.restore_patient(one, disease, 0.3, ivs, tuple(emu.names), scale=np.array([1e-4, 1e-4, 1.0, 0.01]))
    assert o["distance"] <= o["untreated_distance"] + 1e-9
    assert all(k["value"] >= 1.0 - 1e-9 for k in o["knobs"] if k["multiplier"])  # no knob below its stated lower bound
