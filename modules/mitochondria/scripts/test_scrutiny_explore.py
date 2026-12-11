"""Exploratory (NOT in TEST_SCRUTINY_PLAN.md; labelled as such): does the titration test regain power if Kd is not free?
(i) paired data: the enzyme's own fraction of activity left is measured at each dose, so candidates are compared at the
    measured a with nothing fitted; (ii) tight binding with the site concentration E known (E/K* = 10, 100), K fitted.
Noise-free, model-vs-model, same curves and designs as scripts/test_scrutiny.py. Writes predictions/test_scrutiny/explore.json."""
import importlib.util, json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("S", ROOT / "scripts" / "test_scrutiny.py")
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
C = S.load_curves()
simple = lambda I: S.a_simple(I, 1.0)
out = {"note": "exploratory, outside the committed plan", "paired_a": {}, "known_E": {}}
for s in S.STEPS:
    engs = [e for e in S.ENGINES if (e, s) in C]
    cands = {e: C[(e, s)]["curve"] for e in engs} | {"proportional": S.proportional}
    for d in ("L", "G"):
        tag = f"{s}/{d}"
        out["paired_a"][tag] = {}
        for t in engs:
            tc = C[(t, s)]["curve"]; I = S.doses(S.i_max(tc, simple), d); a = simple(I); y = tc(a)
            out["paired_a"][tag][t] = {c: float(np.sqrt(np.mean((cf(a) - y) ** 2))) for c, cf in cands.items()}
        for r in (10.0, 100.0):
            k = f"{tag}/r={r:g}"; out["known_E"][k] = {}
            for t in engs:
                tc = C[(t, s)]["curve"]; law = lambda I: S.a_morrison(I, 1.0, r)
                I = S.doses(S.i_max(tc, law), d); y = tc(law(I)); row = {}
                for c, cf in cands.items():
                    f = lambda lk: float(np.sqrt(np.mean((cf(S.a_morrison(I, 10 ** lk, r)) - y) ** 2)))
                    kg = S.T.kd_grid(I, S.floor_of(cf))  # same K range as the protocol fit (review 2026-11-23: was capped at 1e3)
                    g = np.linspace(np.log10(kg[0]), np.log10(kg[-1]), len(kg)); j = int(np.argmin([f(x) for x in g]))
                    row[c] = float(minimize_scalar(f, bounds=(g[max(j-1,0)], g[min(j+1,len(g)-1)]), method="bounded").fun)
                out["known_E"][k][t] = row
(ROOT / "predictions" / "test_scrutiny" / "explore.json").write_text(json.dumps(out, indent=1))

ab = {"beard2005": "B05", "wu2007": "W07", "beardlab": "BLm", "collins2016": "C16", "proportional": "prop"}
def summ(m):
    engs = list(m); pairs = []
    for i, a in enumerate(engs):
        for b in engs[i+1:]:
            fa, fb = m[a][b] > 0.1, m[b][a] > 0.1
            pairs.append("sep" if fa and fb else "1way" if fa or fb else "-")
    return f"sep {pairs.count('sep')}, 1way {pairs.count('1way')}, none {pairs.count('-')} | null passes: {[ab[t] for t in engs if m[t]['proportional'] <= 0.1]}"
for tag in out["paired_a"]:
    print(f"{tag:6s} paired a      ", summ(out["paired_a"][tag]))
    for r in ("10", "100"):
        print(f"{'':6s} known E r={r:3s}", summ(out["known_E"][f"{tag}/r={r}"]))
