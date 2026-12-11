"""mito solve: guards that keep the pipeline honest."""
import pytest

from experiments import population as P
from experiments import solver


def test_wilson_lower_bound():
    assert solver.wilson_lower(1000, 1000) > 0.99
    assert 0.74 < solver.wilson_lower(776, 1000) < 0.78


def test_intervention_cannot_move_the_broken_parameter():
    disease = P.load_disease("complex_I_deficiency")
    bad = {"id": "restore_c1", "moves": [{"kind": "multiply", "name": "C1", "bounds": [1, 3]}]}
    with pytest.raises(ValueError, match="refused"):
        solver.check_allowed(bad, disease, ("C1",))


def test_every_intervention_has_a_source_and_bounds():
    for iv in solver.load_interventions():
        assert iv["source"] and iv["moves"] and all(len(m["bounds"]) == 2 for m in iv["moves"])
        assert iv["bounds_verified"] is False or iv["bounds_source"]


def test_population_is_reproducible_and_disease_lowers_c1():
    h1, h2 = P.sample(200, 1), P.sample(200, 1)
    assert (h1["C1"] == h2["C1"]).all()
    d = P.sample(200, 1, P.load_disease("complex_I_deficiency"))
    assert d["C1"].max() < 0.5 * 1.6 and d["C1"].mean() < 0.5 * h1["C1"].mean()


def test_solve_end_to_end_is_stamped_uncalibrated(tmp_path):
    import mito_cli
    out = tmp_path / "r.html"
    assert mito_cli.cmd_solve("complex_I_deficiency", "wu2007", out, research=True) == 0
    html = out.read_text()
    assert "UNCALIBRATED" in html and "What this run cannot claim" in html and "Positive control" in html


def test_solve_refuses_an_unusable_model_without_research_flag(tmp_path):
    import mito_cli
    assert mito_cli.cmd_solve("complex_I_deficiency", "wu2007", tmp_path / "x.html") == 2
    assert not (tmp_path / "x.html").exists()
