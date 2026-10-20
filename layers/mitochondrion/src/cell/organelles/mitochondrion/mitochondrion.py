"""One mitochondrion (Beard 2005, corrected parameters). The cell sees only Ports in, Outputs out."""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.integrate import solve_ivp

from .model import generated as _g

_STATE = {d["name"]: i for i, d in enumerate(_g.STATE_INFO)}
_CONST = {d["name"]: i for i, d in enumerate(_g.CONSTANT_INFO)}
_ALG = {d["name"]: i for i, d in enumerate(_g.ALGEBRAIC_VARIABLE_INFO)}


@dataclass(frozen=True)
class Ports:
    """Cytosolic conditions. Concentrations in molar; pH dimensionless."""

    ADP: float = 1e-4
    ATP: float = 0.0
    Pi: float = 1e-2
    pH: float = 7.1
    K: float = 0.15
    O2: float = 2.6e-5


@dataclass(frozen=True)
class Outputs:
    atp_export_flux: float  # ANT flux, mol s^-1 (L mito)^-1
    o2_consumption: float  # mol O2 s^-1 (L mito)^-1 (= J_C4 / 2, see README)
    membrane_potential: float  # mV
    matrix_nadh: float  # molar
    # Measurement probes (what experiments report); not coupling ports.
    nadh_fraction: float  # NADH / NAD_tot
    cytc_reduced_fraction: float  # cyt c(red) / cyt c_tot
    matrix_ph: float
    atp_synthesis_flux: float  # F1F0 flux J_F1, mol s^-1 (L mito)^-1


@dataclass
class Mitochondrion:
    param_overrides: dict[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self._time = 0.0
        self._base: dict[str, float] = {}
        self._states = _g.create_states_array()
        self._rates = _g.create_states_array()
        self._const = _g.create_constants_array()
        self._comp = _g.create_computed_constants_array()
        self._alg = _g.create_algebraic_variables_array()
        _g.initialise_arrays(self._states, self._rates, self._const, self._comp, self._alg)
        for name, value in self.param_overrides.items():
            self._const[_CONST[name]] = value
        self._apply(Ports())

    def _apply(self, p: Ports) -> None:
        c = self._const
        c[_CONST["ADP_e"]], c[_CONST["ATP_e"]], c[_CONST["Pi_e"]] = p.ADP, p.ATP, p.Pi
        c[_CONST["pH_e"]], c[_CONST["K_e"]] = p.pH, p.K
        self._states[_STATE["O2"]] = p.O2  # dO2/dt = 0 in the model: O2 is a clamped input
        _g.compute_computed_constants(self._time, self._states, self._rates, c, self._comp, self._alg)

    def _rhs(self, t: float, y: np.ndarray) -> np.ndarray:
        states = list(y)
        rates = [0.0] * len(states)
        try:
            _g.compute_rates(t, states, rates, self._const, self._comp, self._alg)
        except (ValueError, OverflowError):  # trial step left the model's domain: make the solver shrink the step
            return np.full(len(states), np.nan)
        return np.array(rates)

    def _outputs(self) -> Outputs:
        _g.compute_variables(self._time, self._states, self._rates, self._const, self._comp, self._alg)
        return Outputs(
            atp_export_flux=self._alg[_ALG["J_ANT"]],
            o2_consumption=self._alg[_ALG["J_C4"]] / 2.0,
            membrane_potential=self._states[_STATE["dPsi"]],
            matrix_nadh=self._states[_STATE["NADH_x"]],
            nadh_fraction=self._states[_STATE["NADH_x"]] / self._const[_CONST["NADtot"]],
            cytc_reduced_fraction=self._states[_STATE["Cred"]] / self._const[_CONST["Ctot"]],
            matrix_ph=-float(np.log10(self._states[_STATE["H_x"]])),
            atp_synthesis_flux=self._alg[_ALG["J_F1"]],
        )

    def set_activity(self, enzyme: str, percent: float) -> None:
        """Scale an enzyme/transporter activity (x_C1, x_C3, x_C4, x_F1, x_ANT, ...) to `percent` of its parameter value.
        Models partial inhibition; state is kept so a titration can be run as a continuation."""
        if not enzyme.startswith("x_"):
            raise ValueError("only activity parameters (x_*) can be scaled")
        base = self._base.setdefault(enzyme, self._const[_CONST[enzyme]])
        self._const[_CONST[enzyme]] = base * percent / 100.0

    def step(self, ports: Ports, dt: float) -> Outputs:
        self._apply(ports)
        sol = solve_ivp(self._rhs, (0, dt), np.array(self._states), method="BDF", rtol=1e-8, atol=1e-12)
        if not sol.success:
            raise RuntimeError(f"ODE solve failed: {sol.message}")
        self._states[:] = sol.y[:, -1]
        self._time += dt
        return self._outputs()

    def steady_state(self, ports: Ports, t_max: float = 5000.0, tol: float = 1e-6) -> Outputs:
        """Advance until relative drift of every state is below tol per second."""
        self._apply(ports)
        t = 0.0
        chunk = 1.0
        while t < t_max:
            self.step(ports, chunk)
            t += chunk
            rates = self._rhs(0.0, np.array(self._states))
            scale = np.maximum(np.abs(self._states), 1e-9)
            if np.max(np.abs(rates) / scale) < tol:
                return self._outputs()
            chunk = min(chunk * 2, 200.0)
        raise RuntimeError(f"no steady state within {t_max}s")
