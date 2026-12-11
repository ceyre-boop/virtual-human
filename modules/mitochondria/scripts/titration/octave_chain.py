"""Dense, warm-started activity grid for the Octave engines (Gate 1 harness, amendment 2026-11-13).

For each engine and step, walk down curve_grid.levels(step) (plus held-out CHECK levels) from full activity, starting each solve from
the previous level's settled state. Every solve has a hard timeout; a warm solve that times out is retried cold.
Output: predictions/titration_grid/<engine>_dense.json, per level: jo2, start (warm|cold), seconds, settled_rel_diff.

usage: uv run python scripts/titration/octave_chain.py <engine> <step> [--cold]   (engine: beardlab | collins2016)
--cold: every level from a cold start (used for a step flagged by scripts/titration/multistability.py); writes
<engine>_dense_<step>.json the same way, with start = cold."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from model.engine.curve_grid import checks, levels  # noqa: E402

OUT = ROOT / "predictions" / "titration_grid"
STATES = ROOT / "model" / "engine" / "cache" / "octave_states"
TIMEOUT_WARM, TIMEOUT_COLD = 900, 1800
# Octave curves are flat by 1e-5 (every engine and step changes <= 0.002 in J/J(1) from 1e-5 to 1e-6, 2026-11-23), so their
# optional tail stops at 1e-6; the 1e-7 ... 1e-10 tail levels (amendment item 9) are solved for the Python engines only.
OCTAVE_TAIL_MIN = 1e-6


def solve(engine: str, key: str, a: float, xin: Path | None, xout: Path, timeout: int) -> dict:
    args = f'"{engine}","{key}",{a!r},"{xin or ""}","{xout}"'
    cmd = ["octave", "--no-gui", "--eval", f'addpath("{ROOT}/scripts/titration"); titration_point({args})']
    t0 = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"jo2": None, "failed": f"timeout {timeout} s", "seconds": round(time.time() - t0, 1)}
    m = re.search(r"^JO2 (\S+) PREV (\S+)", r.stdout, re.M)
    if not m:
        return {"jo2": None, "failed": (r.stdout + r.stderr)[-300:], "seconds": round(time.time() - t0, 1)}
    j, jp = float(m.group(1)), float(m.group(2))
    return {"jo2": j, "settled_rel_diff": abs(j - jp) / max(abs(j), 1e-30), "seconds": round(time.time() - t0, 1)}


def main() -> None:
    engine, key = sys.argv[1], sys.argv[2]
    cold = "--cold" in sys.argv
    STATES.mkdir(parents=True, exist_ok=True)
    f = OUT / f"{engine}_dense_{key}.json"
    res = json.loads(f.read_text()) if f.exists() else {}
    prev = STATES / f"{engine}_{key}_1.0.txt"
    if "1.0" not in res:
        res["1.0"] = {**solve(engine, key, 1.0, None, prev, TIMEOUT_COLD), "start": "cold"}
    grid = sorted((a for a in set(levels(key)) | set(checks(key)) if a >= OCTAVE_TAIL_MIN), reverse=True)
    todo = [a for a in grid
            if a != 1.0 and (repr(a) not in res or res[repr(a)].get("jo2") is None)]
    if cold:  # independent solves: run them in parallel (--jobs N, default 2)
        from concurrent.futures import ThreadPoolExecutor
        jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 2
        with ThreadPoolExecutor(jobs) as ex:
            for a, r in zip(todo, ex.map(lambda a: solve(engine, key, a, None, STATES / f"{engine}_{key}_{a!r}_cold.txt", TIMEOUT_COLD), todo)):
                res[repr(a)] = {**r, "start": "cold"}
                f.write_text(json.dumps(res, indent=1))
                print(engine, key, a, res[repr(a)], flush=True)
        return
    for a in grid:
        if a == 1.0:
            continue
        xout = STATES / f"{engine}_{key}_{a!r}.txt"
        if repr(a) in res and res[repr(a)].get("jo2") is not None:
            prev = xout if xout.exists() else prev
            continue
        r = {**solve(engine, key, a, prev if prev.exists() else None, xout, TIMEOUT_WARM), "start": "warm"}
        if r["jo2"] is None:
            r = {**solve(engine, key, a, None, xout, TIMEOUT_COLD), "start": "cold", "warm_failed": r["failed"]}
        res[repr(a)] = r
        f.write_text(json.dumps(res, indent=1))
        print(engine, key, a, r, flush=True)
        if xout.exists():
            prev = xout
    f.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
