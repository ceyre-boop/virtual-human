"""Virtual populations: N independent mitochondria, each with its own enzyme levels.

Healthy variation is lognormal around 1.0 with CV HEALTHY_CV on every activity. That CV is an ASSUMPTION (no measured
inter-individual variability is in the repo yet), and it sets the width of the healthy range, so every downstream answer
inherits it. A disease patient = healthy variation x the disease's sampled change.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
HEALTHY_CV = 0.15
ACTIVITIES = ("C1", "C3", "C4", "F1", "ANT", "Hle", "sdh", "pdh")
PHENOTYPE_RANGE_PCT = (0.5, 99.5)  # healthy range = central 99% (a central-95% range would reject 5% of healthy by construction)


def load_disease(name: str) -> dict:
    return yaml.safe_load((ROOT / "diseases" / f"{name}.yaml").read_text())


def sample(n: int, seed: int, disease: dict | None = None, names=ACTIVITIES) -> dict[str, np.ndarray]:
    rng = np.random.default_rng(seed)
    sigma = np.sqrt(np.log(1 + HEALTHY_CV**2))
    pop = {k: rng.lognormal(-sigma**2 / 2, sigma, n) for k in names}
    for ch in (disease or {}).get("changes", []):
        r = ch["residual_activity"]
        pop[ch["parameter"]] = pop[ch["parameter"]] * (r["low"] + (r["high"] - r["low"]) * rng.beta(r["a"], r["b"], n))
    return pop


def healthy_range(pheno: dict[str, np.ndarray]) -> dict[str, tuple[float, float]]:
    lo, hi = PHENOTYPE_RANGE_PCT
    return {k: (float(np.percentile(v, lo)), float(np.percentile(v, hi))) for k, v in pheno.items()}


def in_range(pheno: dict[str, np.ndarray], rng_: dict[str, tuple[float, float]]) -> np.ndarray:
    ok = np.ones(len(next(iter(pheno.values()))), bool)
    for k, (lo, hi) in rng_.items():
        ok &= (pheno[k] >= lo) & (pheno[k] <= hi)
    return ok
