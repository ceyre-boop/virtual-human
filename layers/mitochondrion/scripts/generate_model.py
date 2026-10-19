"""Regenerate model/generated.py from the vendored Beard 2005 CellML (1.0 -> 2.0 -> Python)."""
import sys
from pathlib import Path

from libcellml import Analyser, Generator, GeneratorProfile, Parser, Validator

MODEL_DIR = Path(__file__).resolve().parents[1] / "src/cell/organelles/mitochondrion/model"


def main() -> int:
    model = Parser(False).parseModel((MODEL_DIR / "beard_2005.cellml").read_text())
    validator = Validator()
    validator.validateModel(model)
    analyser = Analyser()
    analyser.analyseModel(model)
    for src in (validator, analyser):
        for i in range(src.issueCount()):
            print(src.issue(i).description(), file=sys.stderr)
    if validator.issueCount() or analyser.issueCount():
        return 1
    profile = GeneratorProfile(GeneratorProfile.Profile.PYTHON)
    code = Generator().implementationCode(analyser.analyserModel(), profile)
    (MODEL_DIR / "generated.py").write_text(code)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
