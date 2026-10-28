"""Smallest combination of interventions that returns >= 95% of patients (lower 95% CI bound) to the healthy range.

Only interventions from interventions/*.yaml are searched; each moves a parameter or condition inside its stated bounds. An
intervention that touches the disease's own parameter is refused (the broken part is never restored directly).
Ranking: fewest interventions first, then smallest total dose (fraction of each bound range used).
"""
from __future__ import annotations

import itertools
from pathlib import Path

import numpy as np
import yaml

from experiments import population as P

ROOT = Path(__file__).resolve().parents[1]
LEVELS = (0.02, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0)  # doses tried per intervention, as a fraction of its bound range (off = not in the combination); fine at the low end because overshoot is the risk
TARGET = 0.95


def load_interventions() -> list[dict]:
    return [yaml.safe_load(f.read_text()) for f in sorted((ROOT / "interventions").glob("*.yaml"))]


def wilson_lower(k: int, n: int, z: float = 1.96) -> float:
    p = k / n
    d = 1 + z * z / n
    centre = p + z * z / (2 * n)
    return float((centre - z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / d)


def check_allowed(iv: dict, disease: dict, available: tuple[str, ...]) -> None:
    broken = {c["parameter"] for c in disease["changes"]}
    for m in iv["moves"]:
        if m["name"] in broken:
            raise ValueError(f"{iv['id']} moves {m['name']}, the disease's own parameter: refused")
        if m["name"] not in available:
            raise KeyError(f"{iv['id']} moves {m['name']}, which the engine does not have")


def apply(pop: dict[str, np.ndarray], iv_doses: list[tuple[dict, float]]) -> dict[str, np.ndarray]:
    out = {k: v.copy() for k, v in pop.items()}
    n = len(next(iter(out.values())))
    for iv, level in iv_doses:
        for m in iv["moves"]:
            lo, hi = m["bounds"]
            value = lo + level * (hi - lo)
            if m["kind"] == "multiply":
                out[m["name"]] = out[m["name"]] * value
            else:  # condition
                out[m["name"]] = out.get(m["name"], np.zeros(n)) + value
    return out


def describe(iv: dict, level: float) -> str:
    m = iv["moves"][0]
    lo, hi = m["bounds"]
    v = lo + level * (hi - lo)
    if m["kind"] == "multiply":
        return f"{iv['name']}: raise {m['name']} activity by {100 * (v - 1):.0f}%"
    return f"{iv['name']}: supply {v:.1f} {m['unit'].split()[0]} {m['name']}"


def solve(emu, disease: dict, patients: dict[str, np.ndarray], healthy_range: dict, interventions: list[dict], top: int = 6) -> dict:
    for iv in interventions:
        check_allowed(iv, disease, tuple(emu.names))
    n = len(next(iter(patients.values())))
    base_ok = P.in_range(emu.predict(patients), healthy_range)
    results = []
    levels = LEVELS
    for k in (1, 2, 3):
        for combo in itertools.combinations(interventions, k):
            for doses in itertools.product(levels, repeat=k):
                ok = P.in_range(emu.predict(apply(patients, list(zip(combo, doses)))), healthy_range)
                lower = wilson_lower(int(ok.sum()), n)
                results.append({"ids": [c["id"] for c in combo], "doses": [float(d) for d in doses], "labels": [describe(c, d) for c, d in zip(combo, doses)],
                                "fraction": float(ok.mean()), "lower95": lower, "cost": float(sum(doses)), "k": k, "meets_target": lower >= TARGET})
    results = [r for r in results if r["lower95"] > wilson_lower(int(base_ok.sum()), n)]  # a profile that does not beat doing nothing is not an intervention
    meets = sorted([r for r in results if r["meets_target"]], key=lambda r: (r["k"], r["cost"]))
    # one row per distinct set of interventions (cheapest dose), so the ranking is a list of different ideas
    seen, ranked = set(), []
    for r in (meets or sorted(results, key=lambda r: (-r["lower95"], r["k"], r["cost"]))):
        key = tuple(r["ids"])
        if key not in seen:
            seen.add(key); ranked.append(r)
    return {"baseline_fraction": float(base_ok.mean()), "baseline_lower95": wilson_lower(int(base_ok.sum()), n), "any_meets_target": bool(meets), "any_improves": bool(results),
            "ranked": ranked[:top], "all_improving": sorted(results, key=lambda r: -r["lower95"])[:50], "evaluated": len(results), "n": n}
