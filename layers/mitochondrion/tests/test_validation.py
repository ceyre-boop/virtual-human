"""Every experiment YAML is graded PASS/FAIL. Tier 1 has two checks per series (see tools/build_experiments.py):
code-matches-paper (vs the paper's digitized model curve) and vs-data (vs the digitized Bose 2003 points)."""
import pytest

from validation import runner

EXPS = runner.load_all()
T1 = [e for e in EXPS if "points" in e]
OTHER = [e for e in EXPS if "points" not in e]


def _detail(res):
    tols = res.tols or [res.tolerance] * len(res.x)
    return ", ".join(f"x={x:g}: model {m:.4g} vs {d:.4g} (tol ±{t:.3g})"
                     for x, m, d, k, t in zip(res.x, res.model, res.measured, res.ok, tols) if not k)


@pytest.mark.parametrize("exp", T1, ids=[e["id"] for e in T1])
def test_tier1_code_matches_paper(exp):
    code, data = runner.run_points(exp)
    runner.plot_points(exp, code, data)
    assert code.passed, f"{code.id}: {_detail(code)}"


@pytest.mark.parametrize("exp", T1, ids=[e["id"] for e in T1])
def test_tier1_vs_data(exp):
    code, data = runner.run_points(exp)
    if not data.x:
        pytest.skip("no data points with a traceable paper curve (resting-state MVO2 has no data)")
    assert data.passed, f"{data.id}: {_detail(data)}"


@pytest.mark.parametrize("exp", OTHER, ids=[e["id"] for e in OTHER])
def test_experiment(exp):
    res = runner.run(exp)
    runner.plot(exp, res)
    assert res.passed, f"{res.id} outside ±{res.tolerance}: {_detail(res)}"
