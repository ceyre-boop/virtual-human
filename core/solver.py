"""Integrating a :class:`core.module.Module`.

A thin wrapper over ``scipy.integrate.solve_ivp``. It exists so that every layer is integrated the
same way, with the same stiff solver and the same default tolerances, and so that a layer's own
published solver settings are recorded next to it rather than hidden in a script.

Stiffness is not optional here: cardiac and mitochondrial models both have time constants spread
over five or six orders of magnitude, so the default is BDF, not RK45.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence

import numpy as np
from scipy.integrate import solve_ivp

from .module import Module


@dataclass(frozen=True, slots=True)
class Solution:
    t: np.ndarray
    y: np.ndarray  #: shape (n_states, n_times)
    success: bool
    message: str

    def final(self) -> np.ndarray:
        return self.y[:, -1]


def integrate(
    module: Module,
    t_end: float,
    inputs: Mapping[str, float] | None = None,
    y0: Sequence[float] | None = None,
    *,
    method: str = "BDF",
    rtol: float = 1e-8,
    atol: float = 1e-10,
    t_eval: Sequence[float] | None = None,
    max_step: float | None = None,
) -> Solution:
    """Integrate ``module`` from 0 to ``t_end`` in the module's own time unit."""
    ins = dict(inputs or {})
    module.check_inputs(ins)
    start = np.asarray(module.initial_state() if y0 is None else y0, dtype=float)
    if start.shape != (len(module.states()),):
        raise ValueError(
            f"{module.name}: initial state has {start.shape} values, "
            f"the module declares {len(module.states())} states"
        )

    def f(t: float, y: np.ndarray) -> np.ndarray:
        return np.asarray(module.rhs(t, y, ins), dtype=float)

    kw = {"max_step": max_step} if max_step is not None else {}
    sol = solve_ivp(f, (0.0, float(t_end)), start, method=method, rtol=rtol, atol=atol, t_eval=t_eval, **kw)
    return Solution(t=sol.t, y=sol.y, success=bool(sol.success), message=str(sol.message))


def to_steady_state(
    module: Module,
    inputs: Mapping[str, float] | None = None,
    y0: Sequence[float] | None = None,
    *,
    t_chunk: float,
    tol: float = 1e-6,
    max_chunks: int = 50,
    **kw,
) -> Solution:
    """Integrate in chunks of ``t_chunk`` until the state stops moving, or give up.

    "Stops moving" means every state changed by less than ``tol`` in relative terms over a whole
    chunk. Giving up raises, rather than returning a state that is still drifting: a layer that
    silently hands a half-settled state to the layer above it is how a wrong number becomes a
    published number.
    """
    y = np.asarray(module.initial_state() if y0 is None else y0, dtype=float)
    last: Solution | None = None
    for _ in range(max_chunks):
        last = integrate(module, t_chunk, inputs, y, **kw)
        if not last.success:
            raise RuntimeError(f"{module.name}: solver failed: {last.message}")
        end = last.final()
        scale = np.maximum(np.abs(y), np.abs(end))
        moved = np.abs(end - y) / np.where(scale > 0, scale, 1.0)
        y = end
        if float(np.max(moved)) < tol:
            return last
    raise RuntimeError(
        f"{module.name}: no steady state after {max_chunks} chunks of {t_chunk}; "
        f"largest relative movement in the last chunk was {float(np.max(moved)):.3g}"
    )
