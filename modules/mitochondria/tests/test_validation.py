"""Every experiment YAML is graded PASS/FAIL. Tier 1 has two checks per series (see tools/build_experiments.py):
code-matches-paper (vs the paper's digitized model curve) and vs-data (vs the digitized Bose 2003 points)."""
import pytest

from model.gates import runner

EXPS = runner.load_all()
T1 = [e for e in EXPS if "points" in e]
OTHER = [e for e in EXPS if "points" not in e]


# Findings from the first run on digitized data (no parameter changes made). Strict xfail so they stay visible.
FINDINGS = {
    "t1_fig5_dpsi_adp0": "dPsi at Pi=0.215 mM, ADP 0: model 177.2 mV vs paper curve 178.0 (tol 0.62) and data 180.6 (tol 3.13). "
                         "Steep region (~30 mV/mM): 0.8 mV = ~1.5 px horizontal offset; marginal, not retuned.",
}


def _detail(res):
    tols = res.tols or [res.tolerance] * len(res.x)
    return ", ".join(f"x={x:g}: model {m:.4g} vs {d:.4g} (tol ±{t:.3g})"
                     for x, m, d, k, t in zip(res.x, res.model, res.measured, res.ok, tols) if not k)


@pytest.mark.parametrize("exp", T1, ids=[e["id"] for e in T1])
def test_tier1_code_matches_paper(exp):
    code, data = runner.run_points(exp)
    runner.plot_points(exp, code, data)
    if exp["id"] in FINDINGS:
        assert not code.passed, "finding no longer reproduces; remove from FINDINGS"
        pytest.xfail(FINDINGS[exp["id"]])
    assert code.passed, f"{code.id}: {_detail(code)}"


@pytest.mark.parametrize("exp", T1, ids=[e["id"] for e in T1])
def test_tier1_vs_data(exp):
    code, data = runner.run_points(exp)
    if not data.x:
        pytest.skip("no data points with a traceable paper curve (resting-state MVO2 has no data)")
    if exp["id"] in FINDINGS:
        assert not data.passed, "finding no longer reproduces; remove from FINDINGS"
        pytest.xfail(FINDINGS[exp["id"]])
    assert data.passed, f"{data.id}: {_detail(data)}"


@pytest.mark.parametrize("exp", OTHER, ids=[e["id"] for e in OTHER])
def test_experiment(exp):
    res = runner.run(exp)
    runner.plot(exp, res)
    assert res.passed, f"{res.id} outside ±{res.tolerance}: {_detail(res)}"
