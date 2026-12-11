"""The three systems stay separate: experiments/ cannot see the verifier; the verifier needs nothing from them."""
import ast
import json
import subprocess
from pathlib import Path

import pytest

import verifier

ROOT = Path(__file__).resolve().parents[1]


def _py(dirname):
    return [p for p in (ROOT / dirname).rglob("*.py") if "cache" not in p.parts]


def _imports(path):
    for n in ast.walk(ast.parse(path.read_text())):
        if isinstance(n, ast.Import):
            yield from (a.name for a in n.names)
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            yield n.module


@pytest.mark.parametrize("path", _py("experiments"), ids=lambda p: str(p.relative_to(ROOT)))
def test_experiments_never_import_or_mention_the_verifier(path):
    assert not [m for m in _imports(path) if m.split(".")[0] == "verifier"]
    assert "verifier" not in path.read_text().lower()  # no path strings, no data reads


def test_experiments_data_files_do_not_point_at_verifier_data():
    for p in (ROOT / "experiments").rglob("*.yaml"):
        assert "verifier" not in p.read_text().lower()


@pytest.mark.parametrize("path", _py("verifier"), ids=lambda p: str(p.relative_to(ROOT)))
def test_verifier_imports_nothing_from_the_other_systems(path):
    assert not [m for m in _imports(path) if m.split(".")[0] in ("experiments", "model", "mito_cli", "readiness")]


def test_model_does_not_read_the_verifier():
    for p in _py("model"):
        assert not [m for m in _imports(p) if m.split(".")[0] == "verifier"], p


def test_uncommitted_prediction_is_rejected(tmp_path):
    p = ROOT / "verifier" / "predictions" / "_untracked_test.json"
    p.write_text(json.dumps({"id": "x", "observable": "p50_rat_heart_mvo2_uM", "predicted": 0.35, "engine": "newmodel"}))
    try:
        with pytest.raises(verifier.NotCommitted):
            verifier.score(p)
    finally:
        p.unlink()


def _committed(tmp_repo_pred):  # score a committed prediction against synthetic data
    return verifier.score(tmp_repo_pred)


@pytest.fixture
def committed_prediction():
    """A real committed prediction file in this repo (the first one the pipeline made)."""
    return ROOT / "verifier" / "predictions" / "complex_I_deficiency-wu2007-untreated-in-range.json"


def test_no_data_means_cannot_verify(committed_prediction):
    r = verifier.score(committed_prediction)
    assert r["verdict"] == verifier.CANNOT and "no held-out data" in r["reason"]


def test_verdicts_against_synthetic_data(committed_prediction, tmp_path):
    import yaml
    pred = json.loads(committed_prediction.read_text())
    def run(value, status="clean", scored=()):
        d = tmp_path / "d.yaml"
        d.write_text(yaml.safe_dump({"observables": {pred["observable"]: {"value": value, "tolerance": 0.05, "status": status, "already_scored_for": list(scored), "source": "synthetic", "note": "synthetic"}}}))
        return verifier.score(committed_prediction, d)["verdict"]
    assert run(0.78) == verifier.PASS
    assert run(0.40) == verifier.FAIL
    assert run(0.78, status="contaminated") == verifier.CANNOT
    assert run(0.78, scored=["wu2007"]) == verifier.CANNOT
