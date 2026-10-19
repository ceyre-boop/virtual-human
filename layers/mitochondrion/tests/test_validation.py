"""Every experiment YAML is one test: PASS if the model is within tolerance of the measurement at every point."""
import pytest

from validation import runner

EXPS = runner.load_all()


@pytest.mark.parametrize("exp", EXPS, ids=[e["id"] for e in EXPS])
def test_experiment(exp):
    res = runner.run(exp)
    runner.plot(exp, res)
    if res.expected_failure:
        # The paper documents a misfit here. Strict: if it ever passes, the xfail note is stale and must be revisited.
        if res.passed:
            pytest.fail(f"expected documented misfit but passed: {res.expected_failure}")
        pytest.xfail(res.expected_failure)
    detail = ", ".join(f"x={x:g}: model {m:.4g} vs {d:.4g}" for x, m, d, k in zip(res.x, res.model, res.measured, res.ok) if not k)
    assert res.passed, f"{res.id} outside ±{res.tolerance}: {detail}"
