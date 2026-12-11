"""The published file became working code without being altered.

These tests are the reason the layer is allowed to claim it is O'Hara-Rudy 2011 and not something
that merely resembles it.
"""
from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "src/human/cardiomyocyte/model"
sys.path.insert(0, str(ROOT / "scripts"))

#: Checksums recorded in PROVENANCE.md when the files were downloaded (2026-12-10).
VENDORED = {
    "ohara_rudy_2011.cellml": "dd2a89e71b0834c76a7de3bd2b767af7",
    "ohara_rudy_2011_exposure639.cellml": "387b98a85500b55d27e1edc6b62520e4",
}


@pytest.mark.parametrize("name,md5", sorted(VENDORED.items()))
def test_vendored_model_file_unchanged(name: str, md5: str) -> None:
    """The CellML we are running is the one we downloaded and documented."""
    digest = hashlib.md5((MODEL_DIR / name).read_bytes()).hexdigest()
    assert digest == md5, f"{name} no longer matches the checksum in PROVENANCE.md"


def test_generated_code_regenerates_identically(tmp_path: Path) -> None:
    """Re-running the converter on the published file reproduces the committed code.

    Only the libCellML version banner at the top of the file may differ, which is why the comparison
    skips lines naming a version.
    """
    out = tmp_path / "regenerated.py"
    rc = subprocess.run(
        [sys.executable, str(ROOT / "scripts/generate_model.py"), str(out)],
        capture_output=True, text=True,
    )
    assert rc.returncode == 0, rc.stderr

    def strip_banner(text: str) -> list[str]:
        return [ln for ln in text.splitlines()
                if "libCellML" not in ln and "LIBCELLML_VERSION" not in ln
                and not ln.startswith("__version__")]

    committed = strip_banner((MODEL_DIR / "generated.py").read_text())
    fresh = strip_banner(out.read_text())
    assert fresh == committed, "generated.py is not what the converter produces from the CellML"


def test_two_exposures_of_the_same_model_agree() -> None:
    """Gate t0_exposure_agreement, as a test: two independent publications of ORd 2011 match."""
    from compare_exposures import compare

    same, detail = compare()
    assert same, detail


def test_state_count_is_41() -> None:
    """ORd 2011 is a 41-state model (Methods)."""
    from human.cardiomyocyte.model import generated

    assert generated.STATE_COUNT == 41


def test_no_error_level_issues_in_the_published_file() -> None:
    """libCellML reports unit-consistency warnings on this file but no errors.

    PROVENANCE.md records 62 warnings. We assert zero errors, and that the warning count has not
    grown, so a changed file or a changed libCellML cannot slip past unnoticed.
    """
    from libcellml import Analyser, Parser, Validator

    model = Parser(False).parseModel((MODEL_DIR / "ohara_rudy_2011.cellml").read_text())
    validator = Validator()
    validator.validateModel(model)
    analyser = Analyser()
    analyser.analyseModel(model)
    assert validator.errorCount() == 0
    assert analyser.errorCount() == 0
    assert validator.warningCount() + analyser.warningCount() == 62
