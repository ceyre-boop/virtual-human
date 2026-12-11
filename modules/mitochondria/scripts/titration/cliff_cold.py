"""Cold-start solves at chosen levels of one Octave step, kept apart from the warm grid (amendment rules 4 and 9).

Used for the new Beard-lab model's complex III cliff (0.674 -> 0.044 between a = 0.014 and 0.01): the warm chain solves
0.013 / 0.012 / 0.011 into the dense grid; this solves the same levels from cold starts into
predictions/titration_grid/<engine>_<step>_cliff_cold.json, so warm and cold can be compared there (difference in
J/J(1) above 0.001 = possible multistability, rule 4).

usage: uv run python scripts/titration/cliff_cold.py beardlab C3 0.013 0.012 0.011 [--jobs 2]"""
from __future__ import annotations

import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("octave_chain", HERE / "octave_chain.py")
OC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(OC)


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 2
    if "--jobs" in sys.argv:
        args = [a for a in args if a != str(jobs)]
    engine, key, levels = args[0], args[1], [float(a) for a in args[2:]]
    f = OC.OUT / f"{engine}_{key}_cliff_cold.json"
    res = json.loads(f.read_text()) if f.exists() else {}
    todo = [a for a in levels if repr(a) not in res or res[repr(a)].get("jo2") is None]  # J(1) = the dense grid's cold control
    OC.STATES.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(jobs) as ex:
        for a, r in zip(todo, ex.map(lambda a: OC.solve(engine, key, a, None, OC.STATES / f"{engine}_{key}_{a!r}_cliffcold.txt",
                                                         OC.TIMEOUT_COLD), todo)):
            res[repr(a)] = {**r, "start": "cold"}
            f.write_text(json.dumps(res, indent=1))
            print(engine, key, a, res[repr(a)], flush=True)


if __name__ == "__main__":
    main()
