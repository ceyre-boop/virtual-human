"""Score every gate in gates/gates.yaml and write gates/results.json plus the README scoreboard.

The criteria live in gates/gates.yaml, committed before this ever runs. This script only measures and
compares. It never changes a parameter.

    uv run python scripts/run_gates.py            # all gates
    uv run python scripts/run_gates.py t2_        # only gates whose id starts with t2_
"""
from __future__ import annotations

import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from human.cardiomyocyte import Cardiomyocyte, Ports, load_cipa_drugs  # noqa: E402
from human.cardiomyocyte.model import generated as _g  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
GATES = ROOT / "gates/gates.yaml"
RESULTS = ROOT / "gates/results.json"
README = ROOT / "README.md"

# The machine overheats above two parallel solver workers (see layers/mitochondrion/CLAUDE.md).
WORKERS = 2

BLOCKERS = {"IKr": 0.70, "IKs": 0.90, "ICaL": 0.90, "IK1": 0.90, "INaL": 0.90}
RATE_CLS = (400.0, 600.0, 800.0, 1000.0, 2000.0)
CIPA_CL = 2000.0


def _run(job: tuple) -> tuple[str, dict]:
    """One paced steady state in its own process. (key, celltype, cycle_length, block)"""
    key, celltype, cycle_length, block = job
    cell = Cardiomyocyte(celltype=celltype, block=block)
    out = cell.steady_state(Ports(cycle_length=cycle_length))
    return key, asdict(out)


def measure(jobs: list[tuple]) -> dict[str, dict]:
    if WORKERS == 1:
        return dict(_run(j) for j in jobs)
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        return dict(pool.map(_run, jobs))


def jobs_for(wanted: set[str]) -> list[tuple]:
    jobs: list[tuple] = []
    need = lambda *ids: any(i in wanted for i in ids)  # noqa: E731
    if need("t1_biomarkers_passini668", "t1_biomarkers_passini278", "t1_apd90_paper_value",
            "t1_dvdt_max", "t1_rate_dependence", "t1_celltype_order", *(f"t2_{k.lower()}_block" for k in BLOCKERS)):
        jobs.append(("control_endo_1000", "endo", 1000.0, {}))
    if need("t1_celltype_order"):
        jobs += [("control_epi_1000", "epi", 1000.0, {}), ("control_M_1000", "M", 1000.0, {})]
    if need("t1_rate_dependence"):
        jobs += [(f"control_endo_{int(cl)}", "endo", cl, {}) for cl in RATE_CLS if cl != 1000.0]
    for current, fraction in BLOCKERS.items():
        if need(f"t2_{current.lower()}_block", "t2_ikr_block"):
            jobs.append((f"block_{current}_endo_1000", "endo", 1000.0, {current: fraction}))
    if need("t2_ead_dofetilide"):
        jobs += [("control_endo_4000", "endo", 4000.0, {}),
                 ("ikr85_endo_4000", "endo", 4000.0, {"IKr": 0.85})]
    if need("t2_cipa_separation", "t2_verapamil_paradox"):
        jobs.append((f"control_endo_{int(CIPA_CL)}", "endo", CIPA_CL, {}))
        for name, drug in sorted(load_cipa_drugs().items()):
            jobs.append((f"cipa_{name}", "endo", CIPA_CL, drug.block_at(1.0)))
    seen, unique = set(), []
    for job in jobs:
        if job[0] not in seen:
            seen.add(job[0])
            unique.append(job)
    return unique


def _in(value: float, low: float, high: float) -> bool:
    return low <= value <= high


def score(spec: dict, m: dict[str, dict]) -> dict:
    """Return {result, detail, points} for one gate."""
    gid = spec["id"]
    control = m.get("control_endo_1000")

    if gid == "t0_exposure_agreement":
        from compare_exposures import compare  # type: ignore
        same, detail = compare()
        return {"result": "PASS" if same else "FAIL", "detail": detail}

    if gid == "t0_state_count":
        ok = _g.STATE_COUNT == 41
        return {"result": "PASS" if ok else "FAIL", "detail": f"STATE_COUNT = {_g.STATE_COUNT}"}

    if gid == "t1_biomarkers_passini668":
        checks = {
            "apd40": (control["apd40"], 85, 320), "apd50": (control["apd50"], 110, 350),
            "apd90": (control["apd90"], 180, 440), "triangulation": (control["triangulation"], 50, 150),
            "dvdt_max": (control["dvdt_max"], 100, 1000), "v_peak": (control["v_peak"], 10, 55),
            "v_rest": (control["v_rest"], -95, -80),
        }
        return _range_gate(checks)

    if gid == "t1_biomarkers_passini278":
        checks = {
            "v_peak": (control["v_peak"], 7.3, 39.6), "v_rest": (control["v_rest"], -94.4, -78.5),
            "apd90": (control["apd90"], 178.1, 442.7), "apd40": (control["apd40"], 84.9, 323.6),
            "apd50": (control["apd50"], 106.6, 349.4), "triangulation": (control["triangulation"], 61.2, 153.0),
            "time_to_peak": (control["time_to_peak"], 3.1, 14.0),
        }
        return _range_gate(checks)

    if gid == "t1_apd90_paper_value":
        value, target = control["apd90"], 273.0
        ok = abs(value - target) <= 0.05 * target
        return {"result": "PASS" if ok else "FAIL",
                "detail": f"APD90 {value:.1f} ms vs paper's model value {target:.0f} ms "
                          f"({100 * (value - target) / target:+.1f}%)"}

    if gid == "t1_dvdt_max":
        value = control["dvdt_max"]
        return {"result": "PASS" if _in(value, 206, 262) else "FAIL",
                "detail": f"dV/dt max {value:.1f} mV/ms, experimental 234 +/- 28 "
                          f"(206-262), paper's model value 254"}

    if gid == "t1_rate_dependence":
        series = [(cl, m[f"control_endo_{int(cl)}"]["apd90"]) for cl in RATE_CLS]
        ok = all(b[1] > a[1] for a, b in zip(series, series[1:]))
        return {"result": "PASS" if ok else "FAIL",
                "detail": ", ".join(f"CL {int(cl)} -> {v:.1f} ms" for cl, v in series),
                "points": f"{sum(1 for a, b in zip(series, series[1:]) if b[1] > a[1])}/{len(series) - 1} increasing"}

    if gid == "t1_celltype_order":
        endo, epi, mid = control["apd90"], m["control_epi_1000"]["apd90"], m["control_M_1000"]["apd90"]
        ok = mid > endo > epi
        return {"result": "PASS" if ok else "FAIL",
                "detail": f"M {mid:.1f} ms, endo {endo:.1f} ms, epi {epi:.1f} ms (want M > endo > epi)"}

    if gid.startswith("t2_") and gid.endswith("_block"):
        current = {"t2_ikr_block": "IKr", "t2_iks_block": "IKs", "t2_ical_block": "ICaL",
                   "t2_ik1_block": "IK1", "t2_inal_block": "INaL"}[gid]
        blocked = m[f"block_{current}_endo_1000"]
        delta = blocked["apd90"] - control["apd90"]
        deltas = {c: m[f"block_{c}_endo_1000"]["apd90"] - control["apd90"] for c in BLOCKERS}
        detail = (f"{int(100 * BLOCKERS[current])}% {current} block: APD90 {blocked['apd90']:.1f} ms "
                  f"vs control {control['apd90']:.1f} ms ({delta:+.1f} ms)")
        if current == "IKr":
            biggest = max(deltas, key=lambda c: abs(deltas[c]))
            ok = delta > 0 and biggest == "IKr"
            detail += f"; largest absolute change of the five blockers: {biggest} ({deltas[biggest]:+.1f} ms)"
        elif current == "IKs":
            ok = 0 < delta < 15
        elif current == "ICaL":
            ok = delta < 0
        elif current == "IK1":
            ok = delta > 0 and blocked["v_rest"] > control["v_rest"]
            detail += f"; resting potential {blocked['v_rest']:.1f} mV vs {control['v_rest']:.1f} mV"
        else:  # INaL
            ok = delta <= -10.0
        return {"result": "PASS" if ok else "FAIL", "detail": detail}

    if gid == "t2_ead_dofetilide":
        plain, blocked = m["control_endo_4000"], m["ikr85_endo_4000"]
        ok = blocked["ead"] and not plain["ead"]
        return {"result": "PASS" if ok else "FAIL",
                "detail": f"CL 4000 ms control: EAD {plain['ead']}, APD90 {plain['apd90']:.1f} ms; "
                          f"with 85% IKr block: EAD {blocked['ead']}, "
                          f"APD90 {blocked['apd90']:.1f} ms, repolarized {blocked['repolarized']}"}

    if gid == "t2_cipa_separation":
        base = m[f"control_endo_{int(CIPA_CL)}"]["apd90"]
        drugs = load_cipa_drugs()
        rows = sorted(((name, drugs[name].risk, m[f"cipa_{name}"]["apd90"] - base) for name in drugs),
                      key=lambda r: -r[2])
        high = [d for _, r, d in rows if r == 2]
        low = [d for _, r, d in rows if r == 0]
        ok = bool(high) and bool(low) and min(high) > max(low)
        order = "; ".join(f"{n} (risk {r}) {d:+.1f}" for n, r, d in rows)
        return {"result": "PASS" if ok else "FAIL",
                "detail": f"dAPD90 vs control {base:.1f} ms at CL {int(CIPA_CL)} ms, 1x Cmax, ranked: {order}",
                "points": f"high-risk min {min(high):+.1f} ms vs low-risk max {max(low):+.1f} ms"}

    if gid == "t2_verapamil_paradox":
        base = m[f"control_endo_{int(CIPA_CL)}"]["apd90"]
        verapamil = load_cipa_drugs()["verapamil"]
        blocks = verapamil.block_at(1.0)
        delta = m["cipa_verapamil"]["apd90"] - base
        ok = blocks.get("IKr", 0.0) > 0.10 and abs(delta) < 10.0
        return {"result": "PASS" if ok else "FAIL",
                "detail": f"at 1x Cmax ({verapamil.cmax_nm:.0f} nM): IKr block "
                          f"{100 * blocks.get('IKr', 0.0):.0f}%, ICaL block {100 * blocks.get('ICaL', 0.0):.0f}%, "
                          f"APD90 change {delta:+.1f} ms"}

    return {"result": "NOT SCORED", "detail": "no scorer for this id"}


def _range_gate(checks: dict[str, tuple[float, float, float]]) -> dict:
    failures = [f"{k} {v:.1f} outside [{lo}, {hi}]" for k, (v, lo, hi) in checks.items() if not _in(v, lo, hi)]
    passed = len(checks) - len(failures)
    detail = ", ".join(f"{k} {v:.1f}" for k, (v, _, _) in checks.items())
    if failures:
        detail += " -- OUTSIDE: " + "; ".join(failures)
    return {"result": "PASS" if not failures else "FAIL", "detail": detail,
            "points": f"{passed}/{len(checks)}"}


def main(argv: list[str]) -> int:
    spec = yaml.safe_load(GATES.read_text())
    all_gates = [(tier, g) for tier in ("tier0", "tier1", "tier2") for g in spec.get(tier, [])]
    prefix = argv[1] if len(argv) > 1 else ""
    wanted = {g["id"] for _, g in all_gates if g["id"].startswith(prefix)}
    jobs = jobs_for(wanted)
    print(f"{len(wanted)} gates, {len(jobs)} paced steady states (cached after the first run)",
          file=sys.stderr)
    measured = measure(jobs) if jobs else {}
    results = []
    for tier, gate in all_gates:
        if gate["id"] not in wanted:
            continue
        outcome = score(gate, measured)
        results.append({"tier": tier, "id": gate["id"], "what": gate["what"],
                        "source": " ".join(str(gate["source"]).split())[:300], **outcome})
        print(f"[{outcome['result']:>9}] {gate['id']}: {outcome['detail']}", file=sys.stderr)
    payload = {"gates": results, "measurements": measured}
    if prefix and RESULTS.exists():  # a partial run keeps the gates it did not re-score
        old = json.loads(RESULTS.read_text())
        kept = [g for g in old["gates"] if g["id"] not in wanted]
        order = {g["id"]: i for i, (_, g) in enumerate(all_gates)}
        payload["gates"] = sorted(kept + results, key=lambda g: order.get(g["id"], 999))
        payload["measurements"] = {**old.get("measurements", {}), **measured}
    RESULTS.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    write_scoreboard(payload["gates"])
    failed = [g["id"] for g in payload["gates"] if g["result"] == "FAIL"]
    print(f"\n{len(payload['gates']) - len(failed)} PASS, {len(failed)} FAIL"
          + (f": {', '.join(failed)}" if failed else ""), file=sys.stderr)
    return 0


def write_scoreboard(gates: list[dict]) -> None:
    lines = ["| Tier | Gate | What | Result | Numbers |", "|---|---|---|---|---|"]
    for g in gates:
        tier = g["tier"].replace("tier", "")
        result = f"**{g['result']}**" if g["result"] == "FAIL" else g["result"]
        points = f" ({g['points']})" if g.get("points") else ""
        lines.append(f"| {tier} | `{g['id']}` | {g['what']} | {result}{points} | {g['detail']} |")
    table = "\n".join(lines)
    text = README.read_text()
    text = re.sub(r"<!-- SCOREBOARD:START -->.*<!-- SCOREBOARD:END -->",
                  f"<!-- SCOREBOARD:START -->\n{table}\n<!-- SCOREBOARD:END -->", text, flags=re.S)
    README.write_text(text)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
