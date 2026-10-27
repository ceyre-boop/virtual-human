"""Wu, Yang, Vinnakota, Beard 2007 (J Biol Chem 282:24525) mitochondrion, cytosol clamped. Zero-tuning wrapper.

Same idea as `mitochondrion.py`: the cell sees only conditions in, fluxes out. Every state ending in `_c`
(the buffer/cytosol) and O2 is held at the value in `Conditions`; the matrix, IMS and membrane states evolve.
No model constant is changed except through `set_activity`.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.integrate import solve_ivp

from .model_wu2007 import generated as _g
from .model_wu2007 import generated_unpatched as _g_unpatched  # source CellML as published (ANT exponent defect)

_STATE = {d["name"]: i for i, d in enumerate(_g.STATE_INFO)}
_CONST = {d["name"]: i for i, d in enumerate(_g.CONSTANT_INFO)}
_ALG = {d["name"]: i for i, d in enumerate(_g.ALGEBRAIC_VARIABLE_INFO)}
_FLOOR = 1e-9  # the model's own "absent" value for metabolites


@dataclass(frozen=True)
class Conditions:
    """Buffer composition, molar. Substrates default to pyruvate + malate (protocol in MODEL_SELECTION.md)."""

    ADP: float = 1.3e-3
    ATP: float = 1e-5
    Pi: float = 1e-2
    pH: float = 7.1
    K: float = 0.15
    Mg: float = 5e-3
    O2: float = 2e-4
    substrates: dict[str, float] = field(default_factory=lambda: {"PYR_c": 5e-3, "MAL_c": 2e-3})


@dataclass
class Wu2007:
    clamp: dict[str, float] = field(default_factory=dict)
    patched: bool = True  # False = CellML exactly as published, including the J_ANT exponent theta*(F-1) defect

    def __post_init__(self) -> None:
        self._g = _g if self.patched else _g_unpatched
        self._base: dict[str, float] = {}
        self._states = self._g.create_states_array()
        self._rates = self._g.create_states_array()
        self._const = self._g.create_constants_array()
        self._comp = self._g.create_computed_constants_array()
        self._alg = self._g.create_algebraic_variables_array()
        self._g.initialise_arrays(self._states, self._rates, self._const, self._comp, self._alg)
        self._g.compute_computed_constants(0.0, self._states, self._rates, self._const, self._comp, self._alg)
        self._clamped: list[int] = []

    def _apply(self, c: Conditions) -> None:
        values = {n: _FLOOR for n in _STATE if n.endswith("_c")}
        values.update({"K_c": c.K, "Mg_c": c.Mg, "H_c": 10.0 ** -c.pH, "ATP_c": c.ATP, "ADP_c": c.ADP, "PI_c": c.Pi, "O2_x": c.O2})
        values.update(c.substrates)
        values.update(self.clamp)
        for name, v in values.items():
            self._states[_STATE[name]] = v
        self._clamped = [_STATE[n] for n in values]

    def _rhs(self, t: float, y: np.ndarray) -> np.ndarray:
        states = list(y)
        rates = [0.0] * len(states)
        try:
            self._g.compute_rates(t, states, rates, self._const, self._comp, self._alg)
        except (ValueError, OverflowError, ZeroDivisionError):
            return np.full(len(states), np.nan)
        out = np.array(rates)
        out[self._clamped] = 0.0
        return out

    def j_o2(self) -> float:
        """O2 consumption, mol s^-1 (L mito)^-1 (J_C4 / 2, as in the Beard 2005 wrapper)."""
        self._g.compute_variables(0.0, self._states, self._rates, self._const, self._comp, self._alg)
        return self._alg[_ALG["J_C4"]] / 2.0

    def probe(self, name: str) -> float:
        self._g.compute_variables(0.0, self._states, self._rates, self._const, self._comp, self._alg)
        return float(self._alg[_ALG[name]]) if name in _ALG else float(self._states[_STATE[name]])

    def set_activity(self, enzyme: str, percent: float) -> None:
        """Scale an activity constant (X_C1, X_C3, X_C4, X_F1, X_ANT, ...) to `percent` of its model value."""
        base = self._base.setdefault(enzyme, self._const[_CONST[enzyme]])
        self._const[_CONST[enzyme]] = base * percent / 100.0
        self._g.compute_computed_constants(0.0, self._states, self._rates, self._const, self._comp, self._alg)

    def steady_state(self, c: Conditions, t_max: float = 20000.0, tol: float = 1e-6) -> float:
        """Integrate until J_O2 changes < tol (relative) between chunks and all rates are small. Returns J_O2."""
        self._apply(c)
        chunk, t, last = 5.0, 0.0, None
        while t < t_max:
            sol = solve_ivp(self._rhs, (0, chunk), np.array(self._states), method="BDF", rtol=1e-8, atol=1e-13)
            if not sol.success:
                raise RuntimeError(f"ODE solve failed: {sol.message}")
            self._states[:] = sol.y[:, -1]
            t += chunk
            j = self.j_o2()
            rates = self._rhs(0.0, np.array(self._states))
            drift = np.max(np.abs(rates) / np.maximum(np.abs(self._states), 1e-6))
            if last is not None and abs(j - last) <= tol * abs(j) and drift < 1e-4:
                return j
            last = j
            chunk = min(chunk * 2, 500.0)
        raise RuntimeError(f"no steady state within {t_max}s (J_O2 {last}, drift {drift:.2e})")
