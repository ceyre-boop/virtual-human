"""System 1, the model: engines plus reality-check gates. A model is usable only when its gates pass.

Gates are the six reagent rows in `model/gates/reality_check.py` (results recorded in predictions/reality_check.json).
Nothing here reads the verifier or its data.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# disease/intervention parameter -> the gate row that tests it. Parts with no row are unvalidated.
PART_TO_ROW = {"C1": "Complex I", "C3": "Complex III", "C4": "Complex IV", "F1": "ATP synthase", "ANT": "ADP/ATP carrier", "Hle": "Proton leak x20"}


def gate_results(engine: str) -> dict | None:
    rc = json.loads((ROOT / "predictions" / "reality_check.json").read_text())
    return rc.get(engine)


def titration_verdict(engine: str) -> str:
    """Gate 1 verdict from the raw-curve titration test (TITRATION_PROTOCOL.md): PASS, FAIL, CANNOT_VERIFY or NOT_SCORED."""
    f = ROOT / "predictions" / "titration_scores.json"
    if not f.exists():
        return "NOT_SCORED"
    return json.loads(f.read_text()).get("models", {}).get(engine, {}).get("data_verdict", "NOT_SCORED")


def usable(engine: str) -> bool:
    """Usable for disease work only once Gate 1 (titration test) passes. The 6/6 sanity screen is not a gate."""
    return titration_verdict(engine) == "PASS"


def part_status(engine: str, part: str) -> tuple[bool, str]:
    """Is this model part validated? Returns (ok, reason)."""
    g = gate_results(engine)
    if not g:
        return False, f"{engine} has no recorded gate results"
    row = PART_TO_ROW.get(part)
    if row is None:
        return False, f"no gate row tests {part}"
    r = next(r for r in g["rows"] if r["target"] == row)
    return r["agrees"], f"{row} row {'agrees' if r['agrees'] else 'disagrees'} ({r['change_pct']:+.1f}%)"
