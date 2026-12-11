#!/usr/bin/env python3
"""Export real voltage and calcium traces from the graded model, as JSON for a figure.

Every number this writes comes out of the same `Cardiomyocyte` the gates are scored against,
with drug effects applied the only way this repo allows: as scale factors on published
conductances through `block=`, never as edits to parameters. Nothing here is drawn by hand or
adjusted to look better.

    uv run python scripts/export_traces.py [out.json]

Steady states come from `cache/steady/`, so a warm cache makes this seconds and a cold one
makes it tens of minutes. Traces are decimated for file size; the decimation is recorded in
the output so a reader knows the curve is sampled, not smoothed.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

LAYER = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAYER / "src"))
sys.path.insert(0, str(LAYER / "scripts"))

from fetch_sources import ensure_sources  # noqa: E402

ensure_sources()

from human.cardiomyocyte import Cardiomyocyte, Ports  # noqa: E402

#: Keep files small enough to inline in a page. 2 samples/ms in, so step 4 is one point per 2 ms.
STEP = 4


def _trace(celltype: str = "endo", cycle_length: float = 1000.0,
           block: dict[str, float] | None = None) -> dict:
    """Pace to steady state, then record one beat."""
    cell = Cardiomyocyte(celltype=celltype, block=block)
    out = cell.steady_state(Ports(cycle_length=cycle_length))
    _, trace = cell.beat()
    return {
        "t": [round(float(x), 2) for x in trace.t[::STEP]],
        "v": [round(float(x), 3) for x in trace.v[::STEP]],
        "cai": [round(float(x), 6) for x in trace.cai[::STEP]],
        "apd90": round(float(out.apd90), 1),
        "v_peak": round(float(out.v_peak), 1),
        "v_rest": round(float(out.v_rest), 1),
        "triangulation": round(float(out.triangulation), 1),
        "ca_amplitude": round(float(out.ca_amplitude), 6),
        "ead": bool(out.ead),
        "repolarized": bool(out.repolarized),
        "qnet": round(float(out.qnet), 4),
        "beats_to_steady_state": int(out.beats),
        "celltype": celltype,
        "cycle_length_ms": cycle_length,
        "block": block or {},
    }


def main(argv: list[str]) -> int:
    out_path = Path(argv[1]) if len(argv) > 1 else LAYER / "gates" / "traces.json"

    runs: dict[str, dict] = {}

    print("control, endo, CL=1000 ...", flush=True)
    runs["control"] = _trace()

    # Gate t2_ikr_block: the hERG block every antiarrhythmic and many withdrawn drugs share.
    print("70% IKr block, CL=1000 ...", flush=True)
    runs["ikr70"] = _trace(block={"IKr": 0.70})

    # Gate t2_ical_block and t2_inal_block, the two that shorten the plateau.
    print("90% ICaL block, CL=1000 ...", flush=True)
    runs["ical90"] = _trace(block={"ICaL": 0.90})
    print("90% INaL block, CL=1000 ...", flush=True)
    runs["inal90"] = _trace(block={"INaL": 0.90})

    # Gate t2_ead_dofetilide. Slow pacing plus heavy IKr block is the standard way to provoke an
    # early afterdepolarization; this is the cellular event behind torsade de pointes.
    print("EAD protocol, CL=4000 control ...", flush=True)
    runs["ead_control"] = _trace(cycle_length=4000.0)
    print("EAD protocol, CL=4000 with 85% IKr block ...", flush=True)
    runs["ead_ikr85"] = _trace(cycle_length=4000.0, block={"IKr": 0.85})

    # Gate t1_celltype_order: M > endo > epi, which is the published ordering.
    for celltype in ("epi", "M"):
        print(f"{celltype}, CL=1000 ...", flush=True)
        runs[f"celltype_{celltype}"] = _trace(celltype=celltype)

    # Gate t1_rate_dependence: APD shortens as pacing speeds up.
    rate = {}
    for cl in (400.0, 600.0, 800.0, 1000.0, 2000.0):
        print(f"rate dependence, CL={cl:.0f} ...", flush=True)
        cell = Cardiomyocyte()
        out = cell.steady_state(Ports(cycle_length=cl))
        rate[str(int(cl))] = round(float(out.apd90), 1)

    payload = {
        "source": "O'Hara-Rudy 2011 human ventricular myocyte, CellML -> Python by libCellML",
        "generated_by": "modules/cardiomyocyte/scripts/export_traces.py",
        "units": {"t": "ms", "v": "mV", "cai": "mM", "apd90": "ms"},
        "decimation": f"every {STEP}th sample of a 2 samples/ms solution, i.e. one point per "
                      f"{STEP / 2:.0f} ms; curves are sampled, not smoothed",
        "drug_effects_applied_as": "scale factors on published conductances via block=, never "
                                   "edits to published parameter values",
        "rate_dependence_apd90": rate,
        "runs": runs,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=1))
    size = out_path.stat().st_size
    print(f"\nwrote {out_path.relative_to(LAYER)}  ({size / 1024:.0f} KB, {len(runs)} runs)")
    for name, run in runs.items():
        print(f"  {name:14s} APD90 {run['apd90']:7.1f} ms   peak {run['v_peak']:6.1f} mV   "
              f"rest {run['v_rest']:6.1f} mV   EAD {str(run['ead']):5s}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
