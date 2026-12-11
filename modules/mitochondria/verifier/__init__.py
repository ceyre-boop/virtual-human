"""System 3, the verifier. Separate code, separate data. The experiment system must never import it or read its data
(tests/test_separation.py enforces that). It scores only predictions that were committed to git before scoring, and
answers PASS, FAIL or CANNOT_VERIFY. CANNOT_VERIFY (no data, or data already used for that model) is the answer that
stops the machine from fooling you.

Standard library plus yaml only: it imports nothing from model/ or experiments/.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(__file__).parent / "data" / "heldout.yaml"
PASS, FAIL, CANNOT = "PASS", "FAIL", "CANNOT_VERIFY"


class NotCommitted(Exception):
    """The prediction file is not in git history, or has uncommitted edits: it cannot count as committed before scoring."""


def observables(data_path: Path = DATA) -> dict:
    return yaml.safe_load(data_path.read_text())["observables"]


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def committed_at(path: Path) -> tuple[str, str]:
    """(commit hash, ISO time) of the last commit touching the file. Raises NotCommitted unless tracked and unmodified."""
    rel = str(path.resolve().relative_to(ROOT))
    if _git("ls-files", "--error-unmatch", rel).returncode != 0:
        raise NotCommitted(f"{rel} is not tracked by git")
    if _git("diff", "--quiet", "HEAD", "--", rel).returncode != 0:
        raise NotCommitted(f"{rel} has changes since its last commit")
    out = _git("log", "-1", "--format=%H %cI", "--", rel).stdout.split()
    if not out:
        raise NotCommitted(f"{rel} has no commit")
    return out[0], out[1]


def score(prediction_path: Path, data_path: Path = DATA) -> dict:
    pred = json.loads(Path(prediction_path).read_text())
    commit, when = committed_at(Path(prediction_path))
    base = {"prediction": pred["id"], "observable": pred["observable"], "engine": pred.get("engine"), "predicted": pred["predicted"], "prediction_commit": commit, "committed_at": when}
    obs = observables(data_path).get(pred["observable"])
    if obs is None:
        return {**base, "verdict": CANNOT, "reason": "no held-out data for this observable"}
    if obs["status"] != "clean":
        return {**base, "verdict": CANNOT, "reason": f"held-out data is {obs['status']}: {obs['note']}"}
    if pred.get("engine") in obs.get("already_scored_for", []):
        return {**base, "verdict": CANNOT, "reason": f"this data was already scored for {pred['engine']}; a second look would not be held-out"}
    ok = abs(pred["predicted"] - obs["value"]) <= obs["tolerance"]
    return {**base, "verdict": PASS if ok else FAIL, "reason": f"predicted {pred['predicted']:g}, measured {obs['value']:g} +/- {obs['tolerance']:g} ({obs['source']})"}
