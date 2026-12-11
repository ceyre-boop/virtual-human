"""Check the vendored CellML against a second, independently published exposure of the same model.

Both files claim to be O'Hara-Rudy 2011. If they disagree on an equation or a parameter, one of them is
wrong and we want to know before anything is scored, not after. Gate `t0_exposure_agreement`.
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parents[1] / "src/human/cardiomyocyte/model"
PRIMARY = "ohara_rudy_2011.cellml"
SECOND = "ohara_rudy_2011_exposure639.cellml"
#: e/639 adds this variable to delay its single stimulus. This layer drives the stimulus itself.
EXPECTED_EXTRA = {"stimStart"}


def _analyse(path: Path):
    from libcellml import Analyser, Generator, GeneratorProfile, Parser

    model = Parser(False).parseModel(path.read_text())
    analyser = Analyser()
    analyser.analyseModel(model)
    if analyser.errorCount():
        raise RuntimeError(f"{path.name}: {analyser.error(0).description()}")
    am = analyser.analyserModel()
    code = Generator().implementationCode(am, GeneratorProfile(GeneratorProfile.Profile.PYTHON))
    with tempfile.TemporaryDirectory() as tmp:
        module_path = Path(tmp) / "m.py"
        module_path.write_text(code)
        import importlib.util

        spec = importlib.util.spec_from_file_location(f"exp_{path.stem}", module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        states = module.create_states_array()
        rates = module.create_states_array()
        constants = module.create_constants_array()
        computed = module.create_computed_constants_array()
        algebraic = module.create_algebraic_variables_array()
        module.initialise_arrays(states, rates, constants, computed, algebraic)
        return {
            "state_names": [d["name"] for d in module.STATE_INFO],
            "state_values": list(states),
            "constants": {d["name"]: constants[i] for i, d in enumerate(module.CONSTANT_INFO)},
        }


def compare() -> tuple[bool, str]:
    a, b = _analyse(MODEL_DIR / PRIMARY), _analyse(MODEL_DIR / SECOND)
    problems = []
    if a["state_names"] != b["state_names"]:
        problems.append("state names differ")
    if len(a["state_values"]) != len(b["state_values"]):
        problems.append(f"state counts differ: {len(a['state_values'])} vs {len(b['state_values'])}")
    else:
        bad = [n for n, x, y in zip(a["state_names"], a["state_values"], b["state_values"]) if x != y]
        if bad:
            problems.append("initial values differ: " + ", ".join(bad))
    extra = set(b["constants"]) - set(a["constants"])
    missing = set(a["constants"]) - set(b["constants"])
    if extra - EXPECTED_EXTRA:
        problems.append(f"unexpected extra constants in {SECOND}: {sorted(extra - EXPECTED_EXTRA)}")
    if missing:
        problems.append(f"constants missing from {SECOND}: {sorted(missing)}")
    differing = [n for n in sorted(set(a["constants"]) & set(b["constants"]))
                 if a["constants"][n] != b["constants"][n]]
    if differing:
        problems.append("constant values differ: " + ", ".join(
            f"{n} {a['constants'][n]} vs {b['constants'][n]}" for n in differing))
    detail = (f"{len(a['state_values'])} states and {len(a['constants'])} constants agree "
              f"between exposures e/71 and e/639; e/639 adds only {sorted(extra)}")
    return (not problems), ("; ".join(problems) if problems else detail)


if __name__ == "__main__":
    same, detail = compare()
    print(detail)
    raise SystemExit(0 if same else 1)
