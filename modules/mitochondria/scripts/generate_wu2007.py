"""Regenerate model_wu2007/generated.py from the vendored Wu et al. 2007 CellML (1.0 -> Python via libcellml).

Source: Physiome Model Repository exposure 357bde3407ba7c30baafce4903674d97 (CC-BY 3.0), obtained as the
Biosimulations OMEX of run 626179194679625b3247020a. The libcellml analyser reports one units warning
(a piecewise condition compares NAD_x and ICIT_x with `minCon`); it does not block code generation and is printed.
"""
import re
import sys
from pathlib import Path

from libcellml import Analyser, Generator, GeneratorProfile, Parser, Validator

MODEL_DIR = Path(__file__).resolve().parents[1] / "src/cell/organelles/mitochondrion/model_wu2007"


# Source defect, found 2026-10-27: J_ANT's matrix-side exponent is theta*(F-1)*dPsi/RT, which subtracts a
# dimensionless 1 from F (kJ/mol/mV). A one-charge exchanger needs the two sides' exponents to differ by exactly
# F*dPsi/RT, i.e. (theta-1)*F. Unpatched results are kept in generated_unpatched.py and reported alongside.
ANT_BUG = re.compile(
    r"(<apply>\s*<times/>\s*)<ci>theta</ci>(\s*)<apply>\s*<minus/>\s*<ci>F</ci>\s*(<cn[^>]*>1</cn>)\s*</apply>(\s*<ci>dPsi</ci>)"
)


def patched_source() -> str:
    text = (MODEL_DIR / "wu_yang_vinnakota_beard_2007.orig.cellml").read_text()
    text, n = ANT_BUG.subn(lambda g: g.group(1) + "<apply><minus/><ci>theta</ci>" + g.group(3) + "</apply>" + g.group(2) + "<ci>F</ci>" + g.group(4), text)
    assert n == 1, f"expected one ANT exponent to patch, found {n}"
    return text


def main() -> int:
    source = patched_source()
    (MODEL_DIR / "wu_yang_vinnakota_beard_2007.cellml").write_text(source)
    model = Parser(False).parseModel(source)
    validator = Validator()
    validator.validateModel(model)
    analyser = Analyser()
    analyser.analyseModel(model)
    for src in (validator, analyser):
        for i in range(src.issueCount()):
            print(src.issue(i).description()[:200], file=sys.stderr)
    if validator.issueCount():
        return 1
    profile = GeneratorProfile(GeneratorProfile.Profile.PYTHON)
    (MODEL_DIR / "generated.py").write_text(Generator().implementationCode(analyser.analyserModel(), profile))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
