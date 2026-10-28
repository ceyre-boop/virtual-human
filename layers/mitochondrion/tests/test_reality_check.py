"""Reality check (model/gates/reality_check.py): does each candidate respond to reagents the way real mitochondria do?

Same six rows and numbers as the viewer's "Reality check" table. A model is ready for disease work only when all
six agree. Current scores are pinned so a change is noticed; the readiness tests are strict xfails that flip the
day a model reaches 6/6.
"""
import pytest

from model.gates.reality_check import ROWS, MODELS, ready_for_disease_work, reality_check, score

# Expected change in state-3 respiration (%), same numbers the viewer prints for Beard 2005.
BEARD_VIEWER = [-3.9, -13.1, -5.4, -0.2, -84.1, 76.7]
SCORE = {"beard2005": 2, "wu2007": 3}


@pytest.fixture(scope="module")
def results():
    return {m: reality_check(m) for m in MODELS}


def test_beard_matches_viewer_numbers(results):
    assert [round(r.change_pct, 1) for r in results["beard2005"]] == BEARD_VIEWER


@pytest.mark.parametrize("model", MODELS)
def test_score_is_recorded(results, model):
    assert score(results[model]) == SCORE[model], [(r.target, round(r.change_pct, 1)) for r in results[model]]


def test_six_rows():
    assert len(ROWS) == 6


@pytest.mark.parametrize("model", MODELS)
@pytest.mark.xfail(strict=True, reason="not ready for disease work: respiration barely responds to complex I/III/IV/ATP synthase")
def test_ready_for_disease_work(model):
    assert ready_for_disease_work(model)


def test_collins_recorded_score():
    """Collins 2016 runs in Octave (scripts/collins), too slow for CI; its recorded result is pinned here."""
    import json
    from pathlib import Path
    d = json.loads((Path(__file__).resolve().parents[1] / "predictions" / "collins2016_reality_check.json").read_text())
    assert d["score"] == sum(r["agrees"] for r in d["rows"]) == 3
