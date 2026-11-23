"""Warm-vs-cold check for the Octave dense grids (protocol amendment 2026-11-13, safeguard 5).

Cold reference: predictions/titration_grid/<engine>.json (the first, cold-start grid: 0.5 ... 0.005, including the
steep low-activity levels). Warm: <engine>_dense_<step>.json. Both normalised to their own control. A difference in
J/J(1) above 0.001 flags possible multistability; that step must then be re-solved with octave_chain.py --cold.
Also lists where the 2026-11-13 hung cold solves sit. Writes predictions/titration_grid/multistability.json."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "predictions" / "titration_grid"
TOL = 1e-3


def main() -> None:
    rep = {}
    for eng in ("beardlab", "collins2016"):
        cold = json.loads((D / f"{eng}.json").read_text())
        c1 = cold["control"]["1"]["jo2"]
        for step in ("C1", "C3", "C4", "F1", "ANT"):
            f = D / f"{eng}_dense_{step}_warm.json"   # warm results, archived when the step was re-solved cold
            if not f.exists():
                f = D / f"{eng}_dense_{step}.json"
            if not f.exists():
                continue
            warm = json.loads(f.read_text())
            w1 = warm["1.0"]["jo2"]
            rows, hung = [], []
            for a, v in cold[step].items():
                wa = warm.get(repr(float(a)), {})
                if v.get("jo2") is None:
                    hung.append({"a": float(a), "warm_jo2_rel": None if wa.get("jo2") is None else wa["jo2"] / w1,
                                 "warm_start": wa.get("start"), "warm_seconds": wa.get("seconds")})
                    continue
                if wa.get("jo2") is None:
                    continue
                d = abs(wa["jo2"] / w1 - v["jo2"] / c1)
                rows.append({"a": float(a), "cold_rel": v["jo2"] / c1, "warm_rel": wa["jo2"] / w1, "abs_diff": d,
                             "warm_start": wa.get("start")})
            cf = D / f"{eng}_{step}_cliff_cold.json"   # extra cold solves at chosen levels (scripts/titration/cliff_cold.py)
            if cf.exists():
                for a, v in json.loads(cf.read_text()).items():
                    wa = warm.get(a, {})
                    if v.get("jo2") is None or wa.get("jo2") is None:
                        continue
                    d = abs(wa["jo2"] - v["jo2"]) / w1   # both against the grid's cold-start control
                    rows.append({"a": float(a), "cold_rel": v["jo2"] / w1, "warm_rel": wa["jo2"] / w1, "abs_diff": d,
                                 "warm_start": wa.get("start"), "source": "cliff_cold",
                                 "cold_settled_rel_diff": v.get("settled_rel_diff")})
            mx = max((r["abs_diff"] for r in rows), default=None)
            rep[f"{eng}/{step}"] = {"compared": len(rows), "max_abs_diff": mx,
                                    "multistable_flag": bool(mx is not None and mx > TOL), "rows": rows, "hung_cold_points": hung}
            print(f"{eng}/{step}: n={len(rows)} max|warm-cold|={mx if mx is None else f'{mx:.2e}'}"
                  f"{'  FLAG' if mx and mx > TOL else ''}  hung-cold points: {[(h['a'], h['warm_start'], h['warm_jo2_rel'] and round(h['warm_jo2_rel'], 4)) for h in hung]}")
    (D / "multistability.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
