"""Run the six-row reality check and the excess-capacity table for every candidate; write predictions/reality_check.json.

Run: uv run python scripts/reality_check.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
from model.gates.reality_check import MODELS, excess_capacity, reality_check, score


def main() -> None:
    out = {}
    for key, cls in MODELS.items():
        rows = reality_check(key)
        cap = excess_capacity(key)
        out[key] = {
            "name": cls.name,
            "score": score(rows),
            "rows": [{"target": r.target, "reagent": r.reagent, "change_pct": round(r.change_pct, 1), "agrees": bool(r.agrees)} for r in rows],
            "excess_capacity_t10_inhibition_pct": {k: ("never" if v == float("inf") else round(v, 1)) for k, v in cap.items()},
        }
        print(f"{cls.name}: {score(rows)}/6  excess capacity {out[key]['excess_capacity_t10_inhibition_pct']}", flush=True)
    extra = ROOT / "predictions" / "collins2016_reality_check.json"  # run by hand in Octave, see scripts/collins/README.md
    if extra.exists():
        out["collins2016"] = json.loads(extra.read_text())
    path = ROOT / "predictions" / "reality_check.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
