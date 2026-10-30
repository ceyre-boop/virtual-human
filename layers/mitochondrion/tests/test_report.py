"""Report safety: unconfirmed database links never appear in the main compound table, only in the appendix."""
from experiments.report import render


def _run(links):
    return {"calibration": {"stamp": "UNCALIBRATED", "detail": "d"}, "disease": {"name": "X", "source": "s", "verified": True}, "result": {"ranked": [], "baseline_fraction": 0.5, "baseline_lower95": 0.4, "evaluated": 1, "any_meets_target": False},
            "baseline": 0.5, "verify": [], "n": 10, "seconds": 1.0, "engine": "e", "headline": "h", "disease_text": "t", "healthy_in_range": 0.99, "healthy_cv": 0.15, "healthy_range": {}, "n_interventions": 1,
            "o2": {"healthy": [1.0, 2.0], "disease": [1.0, 2.0], "treated": [1.0, 2.0], "span": [0.0, 3.0]}, "positive_control": {"passed": True, "text": "ok"}, "cannot_claim": [], "emulator_check": "n/a",
            "matches": [{"name": "m", "note": "n", "checked": [], "links": links}]}


def _link(name, tier):
    return {"compound": name, "approved": True, "tier": tier, "genes": ["G"], "evidence": ["e"]}


def test_unconfirmed_links_only_in_appendix():
    html = render(_run([_link("SUPPORTEDDRUG", "supported"), _link("COLLISIONDRUG", "unconfirmed")]))
    head, _, appendix = html.partition("Unconfirmed database links (not candidates)")
    assert appendix, "appendix missing"
    assert "SUPPORTEDDRUG" in head and "COLLISIONDRUG" not in head
    assert "COLLISIONDRUG" in appendix and "SUPPORTEDDRUG" not in appendix


def test_no_appendix_when_all_supported():
    assert "Unconfirmed database links" not in render(_run([_link("A", "supported")]))
