"""mito solve <disease>: disease -> virtual patients -> intervention search -> matched compounds -> HTML report.

Everything is stamped UNCALIBRATED until the engine scores 6/6 on the reality check (model/gates/reality_check.py).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

import model  # noqa: E402
from experiments import matcher  # noqa: E402
from experiments import population as P  # noqa: E402
from experiments import report  # noqa: E402
from experiments import newton  # noqa: E402
from experiments import solver  # noqa: E402
from model.engine import get_engine  # noqa: E402
from model.engine.emulator import Emulator  # noqa: E402

N = 1000
TOP_VERIFIED = 3
N_VERIFY = 12


def _verify_one(args):
    engine, act, cond = args
    return get_engine(engine).phenotype(act, cond)


def calibration(engine: str) -> dict:
    rc = json.loads((ROOT / "predictions" / "reality_check.json").read_text())
    score = rc.get(engine, {}).get("score")
    if score == 6:
        return {"stamp": "CALIBRATION: reality check 6/6", "detail": "The engine passed all six reality-check rows.", "score": 6}
    s = "not scored" if score is None else f"{score}/6"
    return {"stamp": f"UNCALIBRATED: {engine} scores {s} on the reality check (ready for disease work needs 6/6)",
            "detail": "The model does not yet respond to complex I, III, IV and ATP synthase block the way real mitochondria do, so absolute numbers below describe the model, not patients.", "score": score}


def cmd_solve(disease_name: str, engine: str, out: Path | None, research: bool = False) -> int:
    t0 = time.time()
    if not model.usable(engine) and not research:
        g = model.gate_results(engine)
        bad = ", ".join(r["target"] for r in g["rows"] if not r["agrees"]) if g else "no gate results"
        print(f"REFUSED: {engine} is not usable (reality gates {g['score'] if g else '?'}/6; failing: {bad}).\nRe-run with --research to run it anyway; every output is then stamped UNCALIBRATED.")
        return 2
    emu = Emulator.load(engine)
    disease = P.load_disease(disease_name)
    names = [n for n in P.ACTIVITIES if n in emu.names]
    healthy, pts = P.sample(N, 1, names=names), P.sample(N, 2, disease, names=names)
    ph_h, ph_d = emu.predict(healthy), emu.predict(pts)
    hrange = P.healthy_range(ph_h)
    healthy_ok = float(P.in_range(ph_h, hrange).mean())

    all_iv = solver.load_interventions()
    usable, skipped = [], []
    for iv in all_iv:
        missing = [m["name"] for m in iv["moves"] if m["name"] not in emu.names]
        (skipped if missing else usable).append((iv, missing))
    ivs = [iv for iv, _ in usable]
    res = solver.solve(emu, disease, pts, hrange, ivs)
    by_id = {iv["id"]: iv for iv in ivs}

    # re-check the top profiles on the real ODE model with a subset of patients
    verify_txt, jobs = [], []
    for t in res["ranked"][:TOP_VERIFIED]:
        treated = solver.apply(pts, [(by_id[i], d) for i, d in zip(t["ids"], t["doses"])])
        for j in range(N_VERIFY):
            act = {k: float(treated[k][j]) for k in names}
            cond = {"SUC": float(treated["SUC"][j]) * 1e-3} if "SUC" in treated and "SUC" in emu.names else {}
            jobs.append((engine, act, cond))
        emu_ok = P.in_range(emu.predict({k: v[:N_VERIFY] for k, v in treated.items()}), hrange)
        t["_emu_ok"] = int(emu_ok.sum())
    with Pool(min(11, len(jobs))) as pool:
        outs = pool.map(_verify_one, jobs) if jobs else []
    for i, t in enumerate(res["ranked"][:TOP_VERIFIED]):
        chunk = outs[i * N_VERIFY:(i + 1) * N_VERIFY]
        ph = {k: np.array([o[k] for o in chunk]) for k in chunk[0]}
        ode_ok = int(P.in_range(ph, hrange).sum())
        verify_txt.append(f"ODE {ode_ok}/{N_VERIFY} in range vs emulator {t.pop('_emu_ok')}/{N_VERIFY}")

    matches = []
    for iid in dict.fromkeys(i for t in res["ranked"][:TOP_VERIFIED] for i in t["ids"]):
        matches.append(matcher.match(by_id[iid]))

    pc = disease.get("positive_control")
    top_ids = [i for t in res["ranked"][:5] for i in t["ids"]]
    pc_passed = bool(pc) and pc["intervention"] in top_ids
    if not pc:
        pc_text = "no positive control defined for this disease"
    elif pc_passed:
        best_pc = max((t for t in res["ranked"][:5] if pc["intervention"] in t["ids"]), key=lambda t: t["fraction"])
        gain = 100 * (best_pc["fraction"] - res["baseline_fraction"])
        weak = gain < 5
        pc_text = (f"{pc['intervention']} ({pc['source']}) appears among the top 5 profiles (best: {100 * best_pc['fraction']:.1f}% in range vs {100 * res['baseline_fraction']:.1f}% untreated, {gain:+.1f} points)."
                   + (" WEAK: the gain is small and no profile meets the 95% target. Most untreated patients are already in the healthy range, and larger doses push respiration past it." if weak else ""))
    else:
        alone = [r for r in res["all_improving"] if r["ids"] == [pc["intervention"]]]
        why = (f"Best single-intervention dose reaches {100 * alone[0]['fraction']:.1f}% in range." if alone else f"No dose of it beats no treatment (untreated {100 * res['baseline_fraction']:.1f}% in range): it moves patients past the healthy range instead of back into it.")
        pc_text = f"{pc['intervention']} ({pc['source']}) is NOT among the top 5 profiles that beat no treatment. {why} This is a failure of the pipeline or the model, not a footnote."

    best = res["ranked"][0]
    treated = solver.apply(pts, [(by_id[i], d) for i, d in zip(best["ids"], best["doses"])])
    o2 = {"healthy": ph_h["o2"], "disease": ph_d["o2"], "treated": emu.predict(treated)["o2"]}
    span = (float(np.percentile(np.concatenate(list(o2.values())), 0.5)), float(np.percentile(np.concatenate(list(o2.values())), 99.5)))
    cal = calibration(engine)
    cannot = [
        f"Nothing here is calibrated: the engine scores {cal['score'] if cal['score'] is not None else 'not scored'} on the six-row reality check.",
        "Healthy variation (CV 15% on each activity) is an assumption, not measured, and sets the width of the healthy range.",
        "Disease severity (residual activity 10-50%) is a design range from ROADMAP.md, not taken from patient data." if not disease.get("verified") else "",
        "Every intervention bound is a design bound; none is taken from a measured effect size (bounds_verified: false in interventions/*.yaml).",
        "Compound links are database associations (ChEMBL, DGIdb), not evidence that a compound produces the modelled change in patient cells.",
        "State 3 steady state only: no time course, Ca2+, ROS, mtDNA or tissue context. Predictions of what to test, never cures.",
        f"Interventions skipped because the engine lacks the part they move: {', '.join(iv['id'] + ' (' + ', '.join(m) + ')' for iv, m in skipped)}." if skipped else "",
    ]
    if res["baseline_lower95"] > 0.5:
        cannot.append(f"{100 * res['baseline_fraction']:.0f}% of untreated patients already sit inside the healthy range: in this model the disease barely shows, which is itself a model-validity warning.")
    run = {"engine": engine, "n": N, "n_interventions": len(ivs), "calibration": cal, "disease": disease, "healthy_range": hrange, "healthy_in_range": healthy_ok, "healthy_cv": P.HEALTHY_CV,
           "disease_text": "complex I activity reduced to " + "%d-%d%% of normal (beta 2,2)." % (100 * disease["changes"][0]["residual_activity"]["low"], 100 * disease["changes"][0]["residual_activity"]["high"]),
           "result": res, "verify": verify_txt, "matches": matches, "positive_control": {"passed": pc_passed, "text": pc_text}, "baseline": res["baseline_fraction"], "cannot_claim": [c for c in cannot if c],
           "o2": {**o2, "span": span}, "emulator_check": {k: (round(v["rmse_over_sd"], 3) if isinstance(v, dict) else v) for k, v in emu.check.items()}, "seconds": time.time() - t0}
    b = res["ranked"][0] if res["ranked"] else None
    run["headline"] = ("A combination meets the 95% target (in the UNCALIBRATED model)." if res["any_meets_target"] else
                       f"No combination of the {len(ivs)} interventions meets the 95% target. " + (f"Best found: {100 * b['fraction']:.1f}% in range vs {100 * res['baseline_fraction']:.1f}% untreated." if b else "None beats no treatment."))
    path = out or ROOT / "runs" / f"{disease_name}-{engine}.html"
    path.parent.mkdir(exist_ok=True)
    run["seconds"] = time.time() - t0
    path.write_text(report.render(run))
    print(cal["stamp"])
    print(f"{disease['name']}, {engine}, N={N}: untreated {100 * res['baseline_fraction']:.1f}% in healthy range (healthy {100 * healthy_ok:.1f}%)")
    for i, t in enumerate(res["ranked"][:5], 1):
        print(f"  {i}. {' + '.join(t['labels'])}  ->  {100 * t['fraction']:.1f}% in range (lower 95% {100 * t['lower95']:.1f}%) {'MEETS TARGET' if t['meets_target'] else 'below target'}")
    print(("POSITIVE CONTROL PASS: " if pc_passed else "POSITIVE CONTROL FAIL: ") + pc_text)
    print("HEADLINE: " + run["headline"])
    print(f"report: {path}  ({run['seconds']:.0f} s)")
    return 0


def cmd_newton(disease_name: str, engine: str, out: Path | None, research: bool = False) -> int:
    """Newton's method: drive the diseased model's phenotype to the healthy control at low / middle / high residual activity."""
    if not model.usable(engine) and not research:
        print(f"REFUSED: {engine} is not usable (reality check < 6/6). Re-run with --research; output is then stamped UNCALIBRATED.")
        return 2
    from model.engine import PHENOTYPE
    emu, eng, disease = Emulator.load(engine), get_engine(engine), P.load_disease(disease_name)
    names = [n for n in P.ACTIVITIES if n in emu.names]
    spread = np.array([emu.predict(P.sample(N, 1, names=names))[k].std() for k in PHENOTYPE])  # healthy SD of each output

    def one(act, cond_mM):
        out = emu.predict({n: np.array([v]) for n, v in {"C1": 1.0, **act, **cond_mM}.items()})
        return [float(out[k][0]) for k in PHENOTYPE]

    def real(act, cond_mM):
        p = eng.phenotype(act, {k: v * 1e-3 for k, v in cond_mM.items()})
        return [p[k] for k in PHENOTYPE]

    r = disease["changes"][0]["residual_activity"]
    ivs = [iv for iv in solver.load_interventions() if all(m["name"] in emu.names for m in iv["moves"])]
    runs = []
    for res in (r["low"], (r["low"] + r["high"]) / 2, r["high"]):
        o = newton.restore_patient(one, disease, res, ivs, tuple(emu.names), scale=spread)
        act = {**{c["parameter"]: res for c in disease["changes"]}, **{k["name"]: k["value"] for k in o["knobs"] if k["multiplier"]}}
        cond = {k["name"]: k["value"] for k in o["knobs"] if not k["multiplier"]}
        ctrl_real = np.array(real({}, {}))
        o["engine_check"] = {"treated": real(act, cond), "control": ctrl_real.tolist(), "untreated": real({c["parameter"]: res for c in disease["changes"]}, {}),
                             "distance": float(np.linalg.norm((np.array(real(act, cond)) - ctrl_real) / spread))}
        runs.append(o)
        print(f"C1 at {100 * res:.0f}%: distance to control {o['untreated_distance']:.2f} -> {o['distance']:.2f} SD ({o['status']}, {o['iterations']} iterations; real engine {o['engine_check']['distance']:.2f})")
        z = (np.array(o["engine_check"]["treated"]) - ctrl_real) / spread
        o["residual_z"] = dict(zip(PHENOTYPE, z.tolist()))
        print("   still off (SD from control):", ", ".join(f"{k} {v:+.1f}" for k, v in o["residual_z"].items()))
        print("   knobs:", ", ".join(f"{k['name']} {k['value']:.3g}" for k in o["knobs"]))
    cal = calibration(engine)
    result = {"disease": disease_name, "engine": engine, "outputs": list(PHENOTYPE), "healthy_sd": spread.tolist(), "stamp": cal["stamp"], "runs": runs}
    out = out or ROOT / "runs" / f"newton-{disease_name}-{engine}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result, indent=1))
    print(cal["stamp"], "\nwrote", out)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="mito")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("solve", help="run the disease-to-compound pipeline")
    s.add_argument("disease")
    s.add_argument("--engine", default="wu2007", choices=["wu2007", "beard2005"])
    s.add_argument("--out", type=Path)
    s.add_argument("--research", action="store_true", help="run a model whose reality gates do not all pass (outputs stamped UNCALIBRATED)")
    n = sub.add_parser("newton", help="Newton's method: tune the interventions until the diseased model matches the control")
    n.add_argument("disease")
    n.add_argument("--engine", default="wu2007", choices=["wu2007", "beard2005"])
    n.add_argument("--out", type=Path)
    n.add_argument("--research", action="store_true")
    r = sub.add_parser("ready", help="check the six requirements for solving a disease")
    r.add_argument("disease")
    r.add_argument("--engine", default="wu2007")
    v = sub.add_parser("verify", help="score a committed prediction against the locked held-out data")
    v.add_argument("prediction", type=Path)
    a = ap.parse_args()
    if a.cmd == "newton":
        return cmd_newton(a.disease, a.engine, a.out, a.research)
    if a.cmd == "ready":
        import readiness
        return readiness.main(a.disease, a.engine)
    if a.cmd == "verify":
        import verifier
        res = verifier.score(a.prediction)
        with open(ROOT / "verifier" / "scores.jsonl", "a") as f:
            f.write(json.dumps(res) + "\n")
        print(f"{res['verdict']}: {res['prediction']} ({res['observable']}). {res['reason']}")
        return 0 if res["verdict"] == verifier.PASS else 1
    return cmd_solve(a.disease, a.engine, a.out, a.research)


if __name__ == "__main__":
    sys.exit(main())
