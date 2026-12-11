"""Regenerate model/generated.py from the vendored O'Hara-Rudy 2011 CellML (1.0 -> 2.0 -> Python).

Same route as the mitochondrion layer: the published CellML is converted by libCellML, never hand-typed.
libCellML reports 62 unit-consistency WARNINGS on this file (the published CellML mixes dimensionless
and microA_per_microF in ICaL/IK1); they are warnings, not errors, and the equations are used as published.
Errors abort.
"""
import sys
from pathlib import Path

from libcellml import Analyser, Generator, GeneratorProfile, Parser, Validator

MODEL_DIR = Path(__file__).resolve().parents[1] / "src/human/cardiomyocyte/model"
SOURCE = "ohara_rudy_2011.cellml"


def generate(source: Path, out: Path | None) -> int:
    model = Parser(False).parseModel(source.read_text())
    validator = Validator()
    validator.validateModel(model)
    analyser = Analyser()
    analyser.analyseModel(model)
    for src in (validator, analyser):
        for i in range(src.errorCount()):
            print("ERROR", src.error(i).description(), file=sys.stderr)
    if validator.errorCount() or analyser.errorCount():
        return 1
    print(f"{source.name}: {analyser.warningCount()} unit warnings, "
          f"{analyser.analyserModel().stateCount()} states", file=sys.stderr)
    code = Generator().implementationCode(analyser.analyserModel(), GeneratorProfile(GeneratorProfile.Profile.PYTHON))
    if out is not None:
        out.write_text(code)
    return 0


def main() -> int:
    return generate(MODEL_DIR / SOURCE, MODEL_DIR / "generated.py")


if __name__ == "__main__":
    raise SystemExit(main())
