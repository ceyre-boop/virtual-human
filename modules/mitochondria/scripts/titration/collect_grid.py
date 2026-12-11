"""Collect raw Octave grid points (scripts/titration/run_grid.sh) into predictions/titration_grid/<engine>.json.

Each entry: activity multiplier -> state-3 JO2 (model units) and the relative change over the last solver interval."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "predictions" / "titration_grid" / "raw"


def main() -> None:
    out: dict = {}
    for f in sorted(RAW.glob("*.txt")):
        eng, key, mult = f.stem.split("_", 2)
        m = re.search(r"^JO2 (\S+) PREV (\S+)", f.read_text(), re.M)
        if not m:
            print(f"FAILED {f.name}: {f.read_text().strip()[:80]}")
            out.setdefault(eng, {}).setdefault(key, {})[mult] = {"jo2": None, "failed": f.read_text().strip()[:200]}
            continue
        j, jp = float(m.group(1)), float(m.group(2))
        out.setdefault(eng, {}).setdefault(key, {})[mult] = {"jo2": j, "settled_rel_diff": abs(j - jp) / max(abs(j), 1e-30)}
    for eng, d in out.items():
        (ROOT / "predictions" / "titration_grid" / f"{eng}.json").write_text(json.dumps(d, indent=1, sort_keys=True))
        print(eng, {k: len(v) for k, v in d.items()})


if __name__ == "__main__":
    main()
