"""mito ready <disease>: does the problem have what a solver needs? Prints which of the six requirements are missing.

This is the orchestrator's view, so it may look at all three systems; the experiment system itself may not look at the verifier.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

import model
import verifier
from experiments import environment, population as P, solver

ROOT = Path(__file__).resolve().parent
OK, PARTIAL, MISSING = "MET", "PARTIAL", "MISSING"


def checks(disease_name: str, engine: str) -> list[tuple[str, str, str]]:
    d = P.load_disease(disease_name)
    out = []
    # 1. numeric finish line
    goal = d.get("goal")
    if not goal or "lower95_at_least" not in goal:
        out.append(("1 numeric goal", MISSING, "no goal with a number in the disease file"))
    else:
        todo = [s for s in goal["scenarios"] if not environment.SCENARIOS.get(s, {}).get("implemented")]
        out.append(("1 numeric goal", PARTIAL if todo else OK, f"{goal['lower95_at_least']:.0%} lower bound in healthy range" + (f"; scenarios the environment cannot run yet: {', '.join(todo)}" if todo else "")))
    # 2. model of the parts involved passes its reality checks
    parts = [c["parameter"] for c in d["changes"]] + sorted({m["name"] for iv in solver.load_interventions() for m in iv["moves"] if m["kind"] == "multiply"})
    res = {p: model.part_status(engine, p) for p in parts}
    bad = [f"{p}: {why}" for p, (ok, why) in res.items() if not ok]
    g = model.gate_results(engine)
    out.append(("2 validated model parts", MISSING if not res[d["changes"][0]["parameter"]][0] else (PARTIAL if bad else OK),
                f"{engine} gates {g['score'] if g else '?'}/6, usable={model.usable(engine)}; " + ("; ".join(bad) if bad else "all parts validated")))
    # 3. measured data split in two: build set and locked set
    build = len(list((ROOT / "model" / "gates" / "experiments").glob("*.yaml")))
    obs = verifier.observables()
    own_build = [f for f in (ROOT / "model" / "gates" / "experiments").glob("*.yaml") if disease_name in f.name]
    own_locked = [k for k in obs if k.startswith(disease_name)]
    clean = [k for k, v in obs.items() if v["status"] == "clean"]
    if not own_build and not own_locked:
        out.append(("3 split data", MISSING, f"no measurements for {disease_name} in either set. Generic mitochondria data only: {build} build series, {len(obs)} locked observables ({len(clean)} still clean)"))
    else:
        out.append(("3 split data", PARTIAL if not (own_build and own_locked) else OK, f"{len(own_build)} build, {len(own_locked)} locked for {disease_name}"))
    # 4. disease as a mechanism
    ch = d["changes"][0]
    out.append(("4 disease mechanism", OK if d.get("verified") else PARTIAL, f"breaks {ch['parameter']}, severity {ch['residual_activity']['low']:.0%}-{ch['residual_activity']['high']:.0%} residual; source: {d['source']}" + ("" if d.get("verified") else " (unverified assumption)")))
    # 5. real interventions, each with real limits
    ivs = solver.load_interventions()
    unv = [iv["id"] for iv in ivs if not iv.get("bounds_verified")]
    out.append(("5 intervention list", MISSING if not ivs else (PARTIAL if unv else OK), f"{len(ivs)} interventions" + (f"; bounds not from a source: {', '.join(unv)}" if unv else "")))
    # 6. a way to test it in the real world
    out.append(("6 real-world test path", OK if d.get("test_path") else MISSING, d.get("test_path") or "no lab or assay named for checking the top prediction in cells"))
    return out


def main(disease_name: str, engine: str = "wu2007") -> int:
    rows = checks(disease_name, engine)
    print(f"mito ready {disease_name} (engine {engine})\n")
    for name, status, detail in rows:
        print(f"  {status:8} {name}: {detail}")
    met = sum(s == OK for _, s, _ in rows)
    missing = [n for n, s, _ in rows if s == MISSING]
    partial = [n for n, s, _ in rows if s == PARTIAL]
    print(f"\n{met}/6 met, {len(partial)} partial, {len(missing)} missing.")
    if missing:
        print("Missing: " + "; ".join(missing))
    print("Solvable now: " + ("YES" if met == 6 else "NO") + ". Anything `mito solve` prints for this disease is a research run, not an answer.")
    return 0 if met == 6 else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
