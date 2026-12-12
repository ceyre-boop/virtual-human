"""Diagnose the two C1 near-misses: t1_biomarkers_passini278 and t2_iks_block.

Both failed by a hair against a published bound (peak voltage +40.0 mV against a 39.6 mV
ceiling; IKs block +15.3 ms against a "< 15 ms" rule). Before either is called a model
failure, the question the IK1 diagnosis asked has to be asked here too: is the model wrong,
or is the PROTOCOL being compared the wrong one?

Diagnosis only. This script changes no published parameter and no gate criterion. It prints
the numbers that discriminate the hypotheses:

  1. peak voltage under the stimulus ORd itself publishes (amp = -80 uA/uF, duration 0.5 ms),
     and how much peak voltage MOVES when the stimulus is varied. If it barely moves, the
     "our stimulus is wrong" hypothesis is dead and +40.0 mV is a property of the equations.
  2. peak voltage for all three cell types, for scale -- NOT to pick the one that passes.
     The gate scores endo and this script does not change that.
  3. dAPD90 under 90% IKs block, which is what ORd's Figure 8 reports, for all three cell
     types, to show how tight a 15 ms bound actually is.

Run:  uv run python scripts/diagnose_near_misses.py

Takes ~10-15 min: every stimulus variant is a new steady state (the cache key includes the
overrides, so none of these are cache hits except the default endo pair).
"""
from __future__ import annotations

import sys
from pathlib import Path

LAYER = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAYER / "scripts"))
sys.path.insert(0, str(LAYER / "src"))

from fetch_sources import ensure_sources  # noqa: E402

ensure_sources()

from human.cardiomyocyte.cardiomyocyte import Cardiomyocyte  # noqa: E402

# The bound the gate scores, from Front Physiol 2017;8:278 Table S2.
VPEAK_CEILING = 39.6
# ORd's own published stimulus, from the CellML file.
ORD_AMP, ORD_DUR = -80.0, 0.5
IKS_BLOCK = 0.90
IKS_BOUND = 15.0


def rule(title: str) -> None:
    print(f"\n{'=' * 78}\n{title}\n{'=' * 78}")


def run(celltype: str = "endo", amp: float | None = None, duration: float | None = None,
        block: dict[str, float] | None = None):
    """One steady state. `amp`/`duration` go through param_overrides, so no published value is
    edited in place; `block` goes through set_block, which scales a published conductance."""
    over: dict[str, float] = {}
    if amp is not None:
        over["amp"] = amp
    if duration is not None:
        over["duration"] = duration
    cell = Cardiomyocyte(celltype=celltype, param_overrides=over or None)
    for current, fraction in (block or {}).items():
        cell.set_block(current, fraction)
    return cell.steady_state()


# ---------------------------------------------------------------------------
# 1. Is +40.0 mV peak voltage driven by the stimulus?
# ---------------------------------------------------------------------------
rule("1. PEAK VOLTAGE vs STIMULUS  (gate t1_biomarkers_passini278, ceiling "
     f"{VPEAK_CEILING} mV)")
print("ORd's published stimulus is amp = -80 uA/uF for 0.5 ms. Front Physiol 8:278 does not")
print("state its stimulus in the main text (checked), so the sweep below is the honest way to")
print("ask whether the answer could depend on it at all.\n")
print(f"{'amp (uA/uF)':>12} {'dur (ms)':>9} {'v_peak (mV)':>12} {'over ceiling':>13} "
      f"{'apd90 (ms)':>11} {'dvdt_max':>9} {'beats':>6}")

baseline = None
for amp, dur in [(-40.0, 0.5), (-60.0, 0.5), (ORD_AMP, ORD_DUR), (-100.0, 0.5),
                 (-120.0, 0.5), (ORD_AMP, 1.0), (ORD_AMP, 2.0), (-40.0, 2.0)]:
    try:
        o = run(amp=amp, duration=dur)
    except Exception as exc:  # a stimulus too small to excite is a legitimate outcome
        print(f"{amp:>12.1f} {dur:>9.2f}   FAILED TO PACE: {type(exc).__name__}: {exc}")
        continue
    tag = "published" if (amp, dur) == (ORD_AMP, ORD_DUR) else ""
    if (amp, dur) == (ORD_AMP, ORD_DUR):
        baseline = o
    print(f"{amp:>12.1f} {dur:>9.2f} {o.v_peak:>12.3f} {o.v_peak - VPEAK_CEILING:>+13.3f} "
          f"{o.apd90:>11.3f} {o.dvdt_max:>9.1f} {o.beats:>6d}  {tag}")

if baseline is not None:
    print(f"\nPublished stimulus: v_peak = {baseline.v_peak:.3f} mV, "
          f"{baseline.v_peak - VPEAK_CEILING:+.3f} mV past the {VPEAK_CEILING} mV ceiling.")

# ---------------------------------------------------------------------------
# 2. Peak voltage by cell type, for scale only
# ---------------------------------------------------------------------------
rule("2. PEAK VOLTAGE BY CELL TYPE  (information only -- the gate scores endo and stays endo)")
print(f"{'celltype':>10} {'v_peak (mV)':>12} {'over ceiling':>13} {'apd90 (ms)':>11}")
for ct in ("endo", "epi", "M"):
    o = run(celltype=ct)
    print(f"{ct:>10} {o.v_peak:>12.3f} {o.v_peak - VPEAK_CEILING:>+13.3f} {o.apd90:>11.3f}")
print("\nNot a menu. Front Physiol 8:278 calibrated against endocardial recordings and the")
print("gate's protocol line says endo; these are printed to show the size of the spread.")

# ---------------------------------------------------------------------------
# 3. IKs block: the number, and how tight 15 ms is
# ---------------------------------------------------------------------------
rule(f"3. {int(IKS_BLOCK * 100)}% IKs BLOCK, dAPD90  (gate t2_iks_block, bound < {IKS_BOUND} ms)")
print("ORd's sentence behind this bound reads: 'In ORd, the role of IKs was validated using")
print("small tissue preparations, where selective IKs block prolonged APD, but only very")
print("modestly under basal conditions (no beta-adrenergic stimulation, <15 milliseconds in")
print("experiments and simulations at CL = 1000 ms, Figure 8).'  SMALL TISSUE PREPARATIONS.")
print("What this layer runs is one isolated myocyte. That is the comparison to check.\n")
print(f"{'celltype':>10} {'control apd90':>14} {'IKs-block apd90':>16} {'dAPD90 (ms)':>12} "
      f"{'vs bound':>9}")
for ct in ("endo", "epi", "M"):
    ctrl = run(celltype=ct)
    blk = run(celltype=ct, block={"IKs": IKS_BLOCK})
    d = blk.apd90 - ctrl.apd90
    print(f"{ct:>10} {ctrl.apd90:>14.3f} {blk.apd90:>16.3f} {d:>+12.3f} "
          f"{d - IKS_BOUND:>+9.3f}")
print("\nAgain not a menu: the gate scores endo, because the paper's own context is endocardial")
print("('Measurements of undiseased human endo APs were performed in small tissue preparations').")

rule("DONE -- no parameter, protocol or criterion was changed by this script")
