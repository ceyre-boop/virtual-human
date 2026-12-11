"""Diagnose gate t2_ik1_block: 90% IK1 block gave a MORE negative v_rest (-89.1 vs -88.0 mV).

Diagnosis only. This script changes no model parameter and writes nothing into the model. It
answers four questions and prints the numbers that answer them:

  1. does set_block("IK1", 0.90) scale GK1_b and nothing else?
  2. what is the resting potential of a QUIESCENT, unpaced cell (the paced number the gate scores
     is the voltage entering the next stimulus, which is a diastolic potential, not a resting one)?
  3. do [K+]i / [Na+]i / E_K move between the two paced steady states, which would make the paced
     result a consequence of a new ionic steady state rather than of IK1 itself?
  4. (answered elsewhere, from the paper, not here.)

Run:  uv run python scripts/diagnose_ik1.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

LAYER = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAYER / "scripts"))
sys.path.insert(0, str(LAYER / "src"))

from fetch_sources import ensure_sources  # noqa: E402

ensure_sources()

from human.cardiomyocyte.cardiomyocyte import (  # noqa: E402
    _ALG, _CONST, _STATE, BLOCK_TARGETS, Cardiomyocyte, Ports,
)
from human.cardiomyocyte.model import generated as _g  # noqa: E402

R, T, F = 8314.0, 310.0, 96485.0  # ORd's own constants (J/kmol/K, K, C/mol)
BLOCK = 0.90
REST_MS = 60_000.0  # one minute of quiescence


def rule(title: str) -> None:
    print(f"\n{'=' * 78}\n{title}\n{'=' * 78}")


def ek(ko: float, ki: float) -> float:
    return (R * T / F) * np.log(ko / ki)


# ---------------------------------------------------------------- question 1
rule("1. Which constants does set_block('IK1', 0.90) touch?")
print(f"BLOCK_TARGETS['IK1'] = {BLOCK_TARGETS['IK1']!r}")
control = Cardiomyocyte(celltype="endo")
before = np.array(control._const, dtype=float).copy()
blocked = Cardiomyocyte(celltype="endo", block={"IK1": BLOCK})
after = np.array(blocked._const, dtype=float).copy()

names = [d["name"] for d in _g.CONSTANT_INFO]
moved = [(names[i], before[i], after[i]) for i in range(len(names))
         if not np.array_equal(before[i], after[i])]
for name, b, a in moved:
    print(f"  {name:<10} {b!r:>24}  ->  {a!r:<24} (x{a / b if b else float('nan'):.6f})")
print(f"constants that moved: {len(moved)} of {len(names)}")
gk1 = _CONST["GK1_b"]
print(f"GK1_b: {before[gk1]!r} -> {after[gk1]!r}  (expected x{1 - BLOCK})")
assert len(moved) == 1 and moved[0][0] == "GK1_b", "block touched something other than GK1_b"
print("OK: exactly one published constant is scaled, and it is the IK1 conductance.")


# ---------------------------------------------------------------- question 3
rule("3. The two PACED steady states, at CL = 1000 ms, endo")
ports = Ports(cycle_length=1000.0)
rows = []
for label, cell in (("control", control), (f"IK1 {int(BLOCK * 100)}% block", blocked)):
    out = cell.steady_state(ports)
    st = cell.states()
    ki, nai = float(st[_STATE["ki"]]), float(st[_STATE["nai"]])
    ko = float(cell._const[_CONST["ko"]])
    rows.append((label, out, ki, nai, ko, ek(ko, ki)))
    print(f"\n{label}")
    print(f"  beats to steady state   {out.beats}")
    print(f"  APD90                   {out.apd90:9.3f} ms")
    print(f"  v_rest (pre-stimulus)   {out.v_rest:9.3f} mV")
    print(f"  v_peak                  {out.v_peak:9.3f} mV")
    print(f"  [K+]i                   {ki:9.4f} mM")
    print(f"  [Na+]i                  {nai:9.4f} mM")
    print(f"  [K+]o                   {ko:9.4f} mM  (fixed port)")
    print(f"  E_K = RT/F ln(ko/ki)    {ek(ko, ki):9.3f} mV")

(_, c_out, c_ki, c_nai, _, c_ek) = rows[0]
(_, b_out, b_ki, b_nai, _, b_ek) = rows[1]
print("\ndeltas, block minus control:")
print(f"  APD90    {b_out.apd90 - c_out.apd90:+8.3f} ms")
print(f"  v_rest   {b_out.v_rest - c_out.v_rest:+8.3f} mV   (gate wanted this POSITIVE)")
print(f"  [K+]i    {b_ki - c_ki:+8.4f} mM")
print(f"  [Na+]i   {b_nai - c_nai:+8.4f} mM")
print(f"  E_K      {b_ek - c_ek:+8.3f} mV")
print(f"  v_rest - E_K:  control {c_out.v_rest - c_ek:+7.3f} mV, "
      f"block {b_out.v_rest - b_ek:+7.3f} mV")


# ---------------------------------------------------------------- question 2
rule(f"2. QUIESCENT resting potential: stop pacing, rest {REST_MS / 1000:.0f} s")
print("Starting from each cell's own paced steady state, with the stimulus switched off by setting")
print("amp = 0 (an override of the protocol, not an edit to a published model parameter).\n")


def quiescent(cell: Cardiomyocyte, label: str) -> tuple[float, float, float]:
    y = cell.states()
    amp_i = _CONST["amp"]
    saved = cell._const[amp_i]
    cell._const[amp_i] = 0.0
    try:
        checkpoints = [1_000.0, 10_000.0, REST_MS]
        t0, v_at = 0.0, {}
        for t1 in checkpoints:
            _, ys = cell._solve(t0, t1, y, 64)
            y = ys[:, -1]
            v_at[t1] = float(y[_STATE["v"]])
            t0 = t1
        ki, nai = float(y[_STATE["ki"]]), float(y[_STATE["nai"]])
        ko = float(cell._const[_CONST["ko"]])
        print(f"{label}")
        for t1 in checkpoints:
            print(f"  v after {t1 / 1000:5.0f} s rest   {v_at[t1]:9.3f} mV")
        print(f"  [K+]i after rest      {ki:9.4f} mM")
        print(f"  [Na+]i after rest     {nai:9.4f} mM")
        print(f"  E_K after rest        {ek(ko, ki):9.3f} mV")
        return v_at[REST_MS], ki, ek(ko, ki)
    finally:
        cell._const[amp_i] = saved


c_v, c_ki_q, c_ek_q = quiescent(control, "control")
print()
b_v, b_ki_q, b_ek_q = quiescent(blocked, f"IK1 {int(BLOCK * 100)}% block")
print(f"\nquiescent resting potential, block minus control: {b_v - c_v:+.3f} mV")
print(f"  (positive = depolarized = what blocking an inward rectifier should do)")


# ---------------------------------------------------------------- same start
rule("2b. Same, but both cells rested from the SAME (control) ionic state")
print("Removes the ionic-steady-state difference, leaving only the conductance change.\n")
y_control_ss = control.states()
fresh = Cardiomyocyte(celltype="endo", block={"IK1": BLOCK})
fresh._states[:] = y_control_ss
b2_v, _, _ = quiescent(fresh, f"IK1 {int(BLOCK * 100)}% block, from the control ionic state")
print(f"\nfrom the identical starting state: {b2_v - c_v:+.3f} mV vs control")

# ---------------------------------------------------------------- currents
rule("2c. Which currents hold the quiescent cell where it sits?")
print("Membrane currents (uA/uF) at the resting potential of each quiescent cell. Outward is")
print("positive, so a positive sum would be driving the cell more negative.\n")

CURRENTS = ("IK1", "INaK", "INab", "IKb", "INaCa_i", "INaCa_ss", "IpCa", "ICab",
            "IKr", "IKs", "INa", "INaL", "Ito", "ICaL")


def resting_currents(cell: Cardiomyocyte, label: str) -> None:
    amp_i = _CONST["amp"]
    saved = cell._const[amp_i]
    cell._const[amp_i] = 0.0
    try:
        y = list(cell.states())
        rates = [0.0] * len(y)
        _g.compute_rates(0.0, y, rates, cell._const, cell._comp, cell._alg)
        _g.compute_variables(0.0, y, rates, cell._const, cell._comp, cell._alg)
        vals = {n: float(cell._alg[_ALG[n]]) for n in CURRENTS if n in _ALG}
        print(label)
        for n, v in sorted(vals.items(), key=lambda kv: -abs(kv[1])):
            if abs(v) > 1e-6:
                print(f"  {n:<9} {v:+10.5f}")
        print(f"  {'SUM':<9} {sum(vals.values()):+10.5f}")
        print(f"  dV/dt     {rates[_STATE['v']]:+10.6f} mV/ms")
    finally:
        cell._const[amp_i] = saved


resting_currents(control, "control, at rest")
print()
resting_currents(blocked, f"IK1 {int(BLOCK * 100)}% block, at rest")

rule("summary")
print(f"paced v_rest      block - control = {b_out.v_rest - c_out.v_rest:+.3f} mV  "
      f"(this is what the gate scored)")
print(f"quiescent v_rest  block - control = {b_v - c_v:+.3f} mV  "
      f"(each from its own paced steady state)")
print(f"quiescent v_rest  block - control = {b2_v - c_v:+.3f} mV  "
      f"(both from the control ionic state)")
print(f"E_K               block - control = {b_ek - c_ek:+.3f} mV")
