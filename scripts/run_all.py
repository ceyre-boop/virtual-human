#!/usr/bin/env python3
"""Grade every layer: tests then gates, in dependency order.

A layer that fails blocks the layer above it, so this stops at the first layer whose tests fail and
says so, rather than reporting a heart cell that passed on top of a mitochondrion that did not.

    python3 scripts/run_all.py            # tests then gates for every layer
    python3 scripts/run_all.py --tests    # tests only (fast; gates pace cells for many minutes)
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

#: In contract order: a layer appears after the layers it contains.
LAYERS = [
    ("mitochondrion", ["uv", "run", "pytest", "-q"], ["uv", "run", "python", "scripts/scoreboard.py"]),
    ("cardiomyocyte", ["uv", "run", "pytest", "-q"], ["uv", "run", "python", "scripts/run_gates.py"]),
]


def run(cwd: Path, cmd: list[str], label: str) -> int:
    print(f"\n=== {label}: {' '.join(cmd)}", flush=True)
    return subprocess.run(cmd, cwd=cwd).returncode


def main(argv: list[str]) -> int:
    tests_only = "--tests" in argv
    for name, test_cmd, gate_cmd in LAYERS:
        layer = ROOT / "layers" / name
        if not layer.is_dir():
            print(f"!!! {name}: no such layer", file=sys.stderr)
            return 2
        if run(layer, test_cmd, f"{name} tests") != 0:
            print(f"\n!!! {name} tests FAILED. Layers above it are not graded.", file=sys.stderr)
            return 1
        if not tests_only and run(layer, gate_cmd, f"{name} gates") != 0:
            print(f"\n!!! {name} gates reported a failure. See its README scoreboard.",
                  file=sys.stderr)
            return 1
    print("\nAll layers graded. Read each layer's README scoreboard for the numbers, "
          "including any FAIL.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
