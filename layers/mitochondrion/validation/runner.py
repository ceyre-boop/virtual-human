"""Run one experiment YAML against the Mitochondrion and judge PASS/FAIL against its tolerance."""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import numpy as np
import yaml

from cell.organelles.mitochondrion import Mitochondrion, Ports

EXPERIMENTS = Path(__file__).parent / "experiments"
PLOTS = Path(__file__).parent / "plots"
_FIELD = {
    "nadh_fraction": "nadh_fraction",
    "cytc_reduced_fraction": "cytc_reduced_fraction",
    "matrix_ph": "matrix_ph",
    "membrane_potential": "membrane_potential",
}


@dataclass
class Result:
    id: str
    tier: int
    x: list[float]
    measured: list[float]
    model: list[float]
    tolerance: float
    ok: list[bool]
    expected_failure: str | None = None

    @property
    def passed(self) -> bool:
        return all(self.ok)


def load_all() -> list[dict]:
    return [yaml.safe_load(p.read_text()) for p in sorted(EXPERIMENTS.glob("*.yaml"))]


@lru_cache(maxsize=None)
def _steady(adp_mM: float, atp_mM: float, pi_mM: float, ph: float, k_mM: float, o2_uM: float):
    ports = Ports(ADP=adp_mM * 1e-3, ATP=atp_mM * 1e-3, Pi=pi_mM * 1e-3, pH=ph, K=k_mM * 1e-3, O2=o2_uM * 1e-6)
    return Mitochondrion().steady_state(ports)


def _run(c: dict, pi_mM: float, o2_uM: float | None = None):
    return _steady(c["ADP_mM"], c["ATP_mM"], pi_mM, c["pH"], c["K_mM"], c["O2_uM"] if o2_uM is None else o2_uM)


def _p50_uM(c: dict) -> float:
    """O2 at half the maximal state-3 consumption (max = value at 26 uM, the matrix O2 used for the fit data)."""
    vmax = _run(c, c["Pi_mM"], 26.0).o2_consumption
    lo, hi = 1e-3, 26.0
    for _ in range(40):  # bisection on a monotone curve
        mid = np.sqrt(lo * hi)
        if _run(c, c["Pi_mM"], mid).o2_consumption < 0.5 * vmax:
            lo = mid
        else:
            hi = mid
    return float(np.sqrt(lo * hi))


def run(exp: dict) -> Result:
    c, q, tol = exp["conditions"], exp["quantity"], exp["tolerance_abs"]
    if q == "p50_o2_uM":
        model, measured, x = [_p50_uM(c)], [exp["measured"]["value"]], [c["ADP_mM"]]
    elif q == "cytc_reduced_fraction" and "sweep" not in exp:
        model = [_run(c, c["Pi_mM"]).cytc_reduced_fraction]
        measured, x = [exp["measured"]["value"]], [c["O2_uM"]]
    else:
        x = exp["sweep"]["values"]
        measured = exp["measured"]["values"]
        if q == "mvo2_norm":
            n = exp["normalize_to"]
            ref = _steady(n["ADP_mM"], c["ATP_mM"], n["Pi_mM"], c["pH"], c["K_mM"], c["O2_uM"]).o2_consumption
            model = [_run(c, pi).o2_consumption / ref for pi in x]
        else:
            model = [getattr(_run(c, pi), _FIELD[q]) for pi in x]
    ok = [abs(m - d) <= tol for m, d in zip(model, measured)]
    return Result(exp["id"], exp["tier"], list(map(float, x)), list(map(float, measured)),
                  list(map(float, model)), tol, ok, exp.get("expected_failure"))


def plot(exp: dict, res: Result) -> Path:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    PLOTS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(4.5, 3.2))
    ax.errorbar(res.x, res.measured, yerr=res.tolerance, fmt="o", color="k", capsize=3, label="data ± tolerance")
    ax.plot(res.x, res.model, "s-", color="tab:red", label="model")
    ax.set_title(f"{res.id} [{'PASS' if res.passed else 'FAIL'}]", fontsize=9)
    ax.set_xlabel(exp.get("sweep", {}).get("variable", "condition"))
    ax.set_ylabel(exp["measured"]["unit"])
    ax.legend(fontsize=7)
    fig.tight_layout()
    path = PLOTS / f"{res.id}.png"
    fig.savefig(path, dpi=110)
    plt.close(fig)
    return path
