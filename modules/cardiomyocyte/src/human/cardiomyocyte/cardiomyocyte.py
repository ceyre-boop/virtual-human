"""One human ventricular cardiomyocyte (O'Hara-Rudy 2011). The tissue sees only Ports in, Outputs out.

Source: O'Hara T, Virag L, Varro A, Rudy Y. "Simulation of the undiseased human cardiac ventricular
action potential: model formulation and experimental validation." PLoS Comput Biol 2011;7(5):e1002061.
Equations are the published CellML, converted by libCellML (see PROVENANCE.md). Nothing is hand-typed
and no parameter is altered here; drug block and variants are applied as scale factors on the published
conductance/permeability parameters, which is how the paper itself applies them.

Port names and the step/steady_state/set_activity surface follow CONTRACT.md, so this layer and the
mitochondrion layer are interchangeable to the layer above.
"""
from __future__ import annotations

import hashlib
import json
import math
from dataclasses import dataclass, field, replace
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from .model import generated as _g

_STATE = {d["name"]: i for i, d in enumerate(_g.STATE_INFO)}
_CONST = {d["name"]: i for i, d in enumerate(_g.CONSTANT_INFO)}
_COMP = {d["name"]: i for i, d in enumerate(_g.COMPUTED_CONSTANT_INFO)}
_ALG = {d["name"]: i for i, d in enumerate(_g.ALGEBRAIC_VARIABLE_INFO)}

CACHE_DIR = Path(__file__).resolve().parents[3] / "cache/steady"

#: Drug/variant target -> the published base parameter that sets its maximum conductance or permeability.
#: Cell-type scaling (endo/epi/M) is applied by the model to these base values, so scaling the base
#: value scales every cell type consistently, exactly as the paper's own block simulations do.
BLOCK_TARGETS: dict[str, str] = {
    "INa": "GNa",        # fast sodium current
    "INaL": "GNaL_b",    # late sodium current
    "Ito": "Gto_b",      # transient outward K+
    "ICaL": "PCa_b",     # L-type calcium (scales PCa and its Na+/K+/phosphorylated variants)
    "IKr": "GKr_b",      # rapid delayed rectifier (hERG)
    "IKs": "GKs_b",      # slow delayed rectifier
    "IK1": "GK1_b",      # inward rectifier
    "IKb": "GKb_b",      # background K+
    "INaCa": "Gncx_b",   # Na+/Ca2+ exchange
    "INaK": "Pnak_b",    # Na+/K+ ATPase
    "IpCa": "GpCa",      # sarcolemmal Ca2+ pump
    "INab": "PNab",      # background Na+
    "ICab": "PCab",      # background Ca2+
}

#: Currents summed for qNet, the CiPA risk metric: net charge carried over one beat.
#: This list is CiPA's own, copied from the FDA reference implementation rather than from memory:
#: github.com/FDA/CiPA at commit 539ff80, AP_simulation/models/newordherg_qNet.c, which integrates
#:     ydot[49] = INaL+ICaL+Ito+IKr+IKs+IK1;
#: Corrected 2026-12-12. It previously omitted Ito and added INaCa_i, INaCa_ss and INaK, so the
#: field named qnet was not the published quantity it claimed to be. No gate criterion scores qnet
#: (see gates/gates.yaml), so no PASS/FAIL moved; the stored qnet values in gates/results.json
#: predate this fix and are the old definition. See tests/test_qnet_matches_cipa.py.
QNET_CURRENTS = ("INaL", "ICaL", "Ito", "IKr", "IKs", "IK1")

CELLTYPE = {"endo": 0.0, "epi": 1.0, "M": 2.0}


@dataclass(frozen=True)
class Ports:
    """What the surrounding compartment imposes on the cell. Concentrations in millimolar (the model's units)."""

    nao: float = 140.0
    cao: float = 1.8
    ko: float = 5.4
    cycle_length: float = 1000.0  # ms between stimuli
    # Supplied by the mitochondrion layer when the layers are coupled. The published ORd equations have no
    # ATP dependence, so these are carried and reported but MUST NOT change any result until an
    # ATP-dependent current is added from a cited publication (see ROADMAP.md, months 3-6).
    atp: float | None = None
    adp: float | None = None
    pi: float | None = None


@dataclass(frozen=True)
class Outputs:
    """One paced beat, measured the way the experiments report it."""

    apd90: float          # ms, time from maximum dV/dt to 90% repolarization
    apd50: float          # ms
    apd40: float          # ms
    apd30: float          # ms
    triangulation: float  # ms, APD90 - APD40 (Passini et al. 2017)
    time_to_peak: float   # ms, maximum dV/dt to peak voltage
    v_rest: float         # mV, diastolic membrane potential just before the stimulus
    v_peak: float         # mV
    dvdt_max: float       # mV/ms
    ca_diastolic: float   # mM, [Ca2+]i minimum
    ca_systolic: float    # mM, [Ca2+]i maximum
    ca_amplitude: float   # mM
    nai: float            # mM, end-of-beat intracellular Na+
    ki: float             # mM
    qnet: float           # mC/uF over one beat (QNET_CURRENTS, integrated)
    repolarized: bool     # did the cell reach 90% repolarization before the next stimulus
    ead: bool             # early afterdepolarization detected
    beats: int = 0        # beats run to reach this state (0 for a single step)


@dataclass
class Trace:
    t: np.ndarray
    v: np.ndarray
    cai: np.ndarray


class Cardiomyocyte:
    """A single myocyte. Construct, optionally block currents, then pace it."""

    def __init__(
        self,
        celltype: str = "endo",
        block: dict[str, float] | None = None,
        param_overrides: dict[str, float] | None = None,
        rtol: float = 1e-7,
        atol: float = 1e-9,
    ) -> None:
        if celltype not in CELLTYPE:
            raise ValueError(f"celltype must be one of {sorted(CELLTYPE)}")
        self.celltype = celltype
        self.rtol, self.atol = rtol, atol
        self._scale: dict[str, float] = {}   # base-parameter name -> multiplier
        self._overrides = dict(param_overrides or {})
        self._states = _g.create_states_array()
        self._rates = _g.create_states_array()
        self._const = _g.create_constants_array()
        self._comp = _g.create_computed_constants_array()
        self._alg = _g.create_algebraic_variables_array()
        _g.initialise_arrays(self._states, self._rates, self._const, self._comp, self._alg)
        self._initial = list(self._states)
        self._base = {d["name"]: self._const[i] for i, d in enumerate(_g.CONSTANT_INFO)}
        self._ports = Ports()
        for current, fraction in (block or {}).items():
            self.set_block(current, fraction)
        self._apply(self._ports)

    # ---- contract surface -------------------------------------------------
    def set_block(self, current: str, fraction: float) -> None:
        """Block `current` by `fraction` of its conductance (0 = no drug, 1 = fully blocked)."""
        if current not in BLOCK_TARGETS:
            raise ValueError(f"no published conductance parameter for {current}; "
                             f"blockable currents: {sorted(BLOCK_TARGETS)}")
        if not 0.0 <= fraction <= 1.0:
            raise ValueError("fraction must be in [0, 1]")
        self._scale[BLOCK_TARGETS[current]] = 1.0 - fraction
        self._apply(self._ports)

    def set_activity(self, parameter: str, percent: float) -> None:
        """Scale a published parameter to `percent` of its value (same meaning as the mitochondrion layer:
        partial loss of function, whether from a drug or a genetic variant)."""
        if parameter not in self._base:
            raise ValueError(f"unknown parameter {parameter}")
        self._scale[parameter] = percent / 100.0
        self._apply(self._ports)

    def states(self) -> np.ndarray:
        """A copy of the current state vector, in the generated code's order."""
        return np.asarray(self._states, dtype=float).copy()

    def state_index(self, name: str) -> int:
        """Index of a state by its published name, e.g. "nai", "cajsr", "v"."""
        if name not in _STATE:
            raise ValueError(f"unknown state {name}; have {sorted(_STATE)}")
        return _STATE[name]

    def blocks(self) -> dict[str, float]:
        inverse = {v: k for k, v in BLOCK_TARGETS.items()}
        return {inverse[p]: round(1.0 - s, 12) for p, s in self._scale.items() if p in inverse}

    # ---- internals --------------------------------------------------------
    def _apply(self, ports: Ports) -> None:
        c = self._const
        for name, value in self._base.items():
            c[_CONST[name]] = value
        c[_CONST["celltype"]] = CELLTYPE[self.celltype]
        for name, value in self._overrides.items():
            c[_CONST[name]] = value
        c[_CONST["nao"]], c[_CONST["cao"]], c[_CONST["ko"]] = ports.nao, ports.cao, ports.ko
        for name, scale in self._scale.items():
            c[_CONST[name]] *= scale
        _g.compute_computed_constants(0.0, self._states, self._rates, c, self._comp, self._alg)
        self._ports = ports

    def _rhs(self, t: float, y: np.ndarray) -> np.ndarray:
        states = list(y)
        rates = [0.0] * len(states)
        try:
            _g.compute_rates(t, states, rates, self._const, self._comp, self._alg)
        except (ValueError, OverflowError, ZeroDivisionError):
            return np.full(len(states), np.nan)  # make the solver shrink the step
        return np.array(rates)

    def _currents(self, t: float, y: np.ndarray) -> dict[str, float]:
        states = list(y)
        rates = [0.0] * len(states)
        _g.compute_rates(t, states, rates, self._const, self._comp, self._alg)
        _g.compute_variables(t, states, rates, self._const, self._comp, self._alg)
        return {n: self._alg[_ALG[n]] for n in QNET_CURRENTS}

    def _solve(self, t0: float, t1: float, y: np.ndarray, n_out: int) -> tuple[np.ndarray, np.ndarray]:
        sol = solve_ivp(
            self._rhs, (t0, t1), y, method="LSODA", rtol=self.rtol, atol=self.atol,
            t_eval=np.linspace(t0, t1, n_out),
        )
        if not sol.success:
            raise RuntimeError(f"ODE solve failed on [{t0}, {t1}]: {sol.message}")
        return sol.t, sol.y

    def beat(self, ports: Ports | None = None, samples_per_ms: float = 2.0,
             with_qnet: bool = False) -> tuple[Outputs, Trace]:
        """Run one beat: the model's own stimulus (amp uA/uF for `duration` ms) then the rest of the cycle."""
        if ports is not None:
            self._apply(ports)
        p = self._ports
        stim_end = self._const[_CONST["duration"]]
        if p.cycle_length <= stim_end:
            raise ValueError("cycle length must exceed the stimulus duration")
        # Three segments: the stimulus, then the upstroke sampled finely enough to resolve dV/dt max
        # (the experiments report it), then the rest of the cycle.
        upstroke_end = min(10.0, p.cycle_length)
        y0 = np.array(self._states)
        t_a, y_a = self._solve(0.0, stim_end, y0, max(8, int(stim_end * 100)))
        t_b, y_b = self._solve(stim_end, upstroke_end, y_a[:, -1], max(32, int((upstroke_end - stim_end) * 100)))
        pieces_t, pieces_y = [t_a, t_b[1:]], [y_a, y_b[:, 1:]]
        if p.cycle_length > upstroke_end:
            t_c, y_c = self._solve(upstroke_end, p.cycle_length, y_b[:, -1],
                                   max(32, int((p.cycle_length - upstroke_end) * samples_per_ms)))
            pieces_t.append(t_c[1:])
            pieces_y.append(y_c[:, 1:])
        t = np.concatenate(pieces_t)
        y = np.concatenate(pieces_y, axis=1)
        if not np.all(np.isfinite(y)):
            raise RuntimeError("non-finite state during the beat")
        self._states[:] = y[:, -1]
        v, cai = y[_STATE["v"]], y[_STATE["cai"]]
        return self._measure(t, v, cai, y, y0, with_qnet), Trace(t, v, cai)

    def _measure(self, t: np.ndarray, v: np.ndarray, cai: np.ndarray, y: np.ndarray,
                 y0: np.ndarray, with_qnet: bool) -> Outputs:
        dvdt = np.gradient(v, t)
        i_up = int(np.argmax(dvdt))
        i_peak = int(np.argmax(v))
        v_rest = float(y0[_STATE["v"]])
        v_peak = float(np.max(v))
        amplitude = v_peak - v_rest
        apd = {}
        for pct in (30, 40, 50, 90):
            # ORd Methods: "The start of the AP was the time of maximum dVm/dt. The time of APDX
            # occurred once membrane voltage was X% of the resting value." Crossing time is linearly
            # interpolated between samples, so APD is not quantized by the output grid.
            threshold = v_peak - 0.01 * pct * amplitude
            below = np.where((t > t[i_up]) & (v <= threshold))[0]
            if not below.size:
                apd[pct] = math.nan
                continue
            j = int(below[0])
            if j > 0 and v[j - 1] > threshold:
                frac = (v[j - 1] - threshold) / (v[j - 1] - v[j])
                crossing = t[j - 1] + frac * (t[j] - t[j - 1])
            else:
                crossing = t[j]
            apd[pct] = float(crossing - t[i_up])
        qnet = math.nan
        if with_qnet:
            summed = np.array([sum(self._currents(ti, y[:, k]).values()) for k, ti in enumerate(t)])
            qnet = float(np.trapezoid(summed, t) / 1000.0)  # uA/uF * ms -> mC/uF
        # EAD: membrane potential rising again during repolarization, above -50 mV, after the upstroke.
        post = (t > t[i_up] + 20.0) & (v > -50.0) & (v < 20.0)
        ead = bool(np.any(dvdt[post] > 0.05)) if np.any(post) else False
        return Outputs(
            apd90=apd[90], apd50=apd[50], apd40=apd[40], apd30=apd[30],
            triangulation=apd[90] - apd[40], time_to_peak=float(t[i_peak] - t[i_up]),
            v_rest=v_rest, v_peak=v_peak, dvdt_max=float(np.max(dvdt)),
            ca_diastolic=float(np.min(cai)), ca_systolic=float(np.max(cai)),
            ca_amplitude=float(np.max(cai) - np.min(cai)),
            nai=float(y[_STATE["nai"], -1]), ki=float(y[_STATE["ki"], -1]),
            qnet=qnet, repolarized=not math.isnan(apd[90]), ead=ead,
        )

    # ---- steady state -----------------------------------------------------
    def _cache_key(self, ports: Ports, tol: float, min_beats: int, max_beats: int) -> str:
        payload = {
            "model": _model_digest(), "celltype": self.celltype,
            "scale": {k: round(v, 12) for k, v in sorted(self._scale.items())},
            "overrides": {k: v for k, v in sorted(self._overrides.items())},
            "ports": {"nao": ports.nao, "cao": ports.cao, "ko": ports.ko, "cl": ports.cycle_length},
            "tol": tol, "min_beats": min_beats, "max_beats": max_beats, "rtol": self.rtol, "atol": self.atol,
        }
        return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:32]

    def steady_state(
        self,
        ports: Ports | None = None,
        tol: float = 0.01,
        min_beats: int = 200,
        max_beats: int = 1000,
        use_cache: bool = True,
    ) -> Outputs:
        """Pace to steady state and return the final beat. Converged = at least `min_beats` beats run and
        APD90 and [Na+]i both changing by less than `tol` ms and 0.01*tol mM between consecutive beats.
        [Na+]i is the slow variable in this model, so it, not APD90, decides when pacing stops."""
        if ports is not None:
            self._apply(ports)
        p = self._ports
        key = self._cache_key(p, tol, min_beats, max_beats)
        path = CACHE_DIR / f"{key}.npz"
        if use_cache and path.exists():
            blob = np.load(path, allow_pickle=False)
            self._states[:] = blob["states"]
            out, _ = self.beat(with_qnet=True)
            return replace(out, beats=int(blob["beats"]))
        self._states[:] = self._initial
        last_apd, last_nai, out = math.nan, math.nan, None
        for n in range(1, max_beats + 1):
            out, _ = self.beat()
            if (not math.isnan(out.apd90) and not math.isnan(last_apd)
                    and abs(out.apd90 - last_apd) < tol and abs(out.nai - last_nai) < 0.01 * tol
                    and n >= min_beats):
                out = replace(out, beats=n)
                break
            last_apd, last_nai = out.apd90, out.nai
        else:
            out = replace(out, beats=max_beats)
        if use_cache:
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            np.savez(path, states=np.array(self._states), beats=out.beats)
        final, _ = self.beat(with_qnet=True)
        return replace(final, beats=out.beats)

    def step(self, ports: Ports, dt: float) -> Outputs:
        """Contract surface: advance `dt` ms of pacing at the port's cycle length."""
        self._apply(ports)
        out = None
        remaining = dt
        beats = 0
        while remaining > 0:
            cl = min(ports.cycle_length, remaining)
            out, _ = self.beat(replace(ports, cycle_length=max(cl, self._const[_CONST["duration"]] + 1.0)))
            remaining -= cl
            beats += 1
        if out is None:
            raise ValueError("dt must be positive")
        return replace(out, beats=beats)


def _model_digest() -> str:
    path = Path(_g.__file__)
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]
