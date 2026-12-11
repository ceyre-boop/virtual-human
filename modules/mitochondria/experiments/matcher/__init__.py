"""Target profile -> candidate compounds, from free drug-target data only (ChEMBL curated mechanisms, DGIdb).

Every link carries its evidence (source, id, URL, interaction type). Nothing is inferred: an intervention with no protein
target (substrate supply, membrane effects) gets an explicit "no database link" entry, not a guessed compound. Responses
are cached in matcher/cache/ (committed), so a run is offline and repeatable; delete the folder to refresh.
"""
from __future__ import annotations

import hashlib
import json
import urllib.request
from pathlib import Path

CACHE = Path(__file__).parent / "cache"
CHEMBL = "https://www.ebi.ac.uk/chembl/api/data"
DGIDB = "https://dgidb.org/api/graphql"


def _get(url: str, body: dict | None = None) -> dict:
    CACHE.mkdir(exist_ok=True)
    key = CACHE / (hashlib.sha1((url + json.dumps(body, sort_keys=True)).encode()).hexdigest()[:16] + ".json")
    if key.exists():
        return json.loads(key.read_text())
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers={"Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read())
    key.write_text(json.dumps(data))
    return data


def _chembl_target(uniprot: str) -> list[dict]:
    d = _get(f"{CHEMBL}/target.json?target_components__accession={uniprot}&target_type=SINGLE%20PROTEIN")
    return d["targets"]


def _chembl_mechanisms(target_id: str, want: str) -> list[dict]:
    d = _get(f"{CHEMBL}/mechanism.json?target_chembl_id={target_id}&limit=100")
    return [m for m in d["mechanisms"] if (m.get("action_type") or "").lower() == want]


def _dgidb(genes: list[str]) -> dict:
    q = "query($n:[String!]!){ genes(names:$n){ nodes{ name longName conceptId interactions{ drug{ name approved conceptId } interactionTypes{ type directionality } sources{ sourceDbName } } } } }"
    d = _get(DGIDB, {"query": q, "variables": {"n": genes}})
    return {g["name"]: g for g in d["data"]["genes"]["nodes"]}


def match(intervention: dict) -> dict:
    """Compounds for one intervention. Returns {intervention, links: [...], note}."""
    targets = intervention.get("targets") or []
    out = {"intervention": intervention["id"], "name": intervention["name"], "links": [], "checked": [], "note": ""}
    if not targets:
        out["note"] = f"No protein target ({intervention['mechanism']}). No compound is claimed from ChEMBL or DGIdb; literature source: {intervention['source']}."
        return out
    dg = _dgidb([t["gene"] for t in targets])
    for t in targets:
        cands = _chembl_target(t["uniprot"])
        single = [c for c in cands if c["target_type"] == "SINGLE PROTEIN"]
        mechs = [m for c in single for m in _chembl_mechanisms(c["target_chembl_id"], t["action"])]
        out["checked"].append({"gene": t["gene"], "uniprot": t["uniprot"], "chembl_targets": [c["target_chembl_id"] for c in single], "chembl_curated_mechanisms": len(mechs)})
        for m in mechs:
            out["links"].append({"compound": m["molecule_chembl_id"], "gene": t["gene"], "approved": None, "evidence": f"ChEMBL curated mechanism ({m['action_type']}): {m['mechanism_of_action']}", "url": f"https://www.ebi.ac.uk/chembl/compound_report_card/{m['molecule_chembl_id']}/"})
        g = dg.get(t["gene"])
        if not g or "pyruvate dehydrogenase kinase" not in (g.get("longName") or "").lower() and t["gene"].startswith("PDK"):
            out["checked"][-1]["dgidb"] = "gene symbol did not resolve to the intended gene; hits discarded"
            continue
        out["checked"][-1]["dgidb"] = f"{g['conceptId']} {g['longName']}: {len(g['interactions'])} interactions"
        for i in g["interactions"]:
            types = [x["type"] for x in i["interactionTypes"]]
            out["links"].append({"compound": i["drug"]["name"], "gene": t["gene"], "approved": i["drug"]["approved"], "typed": t["action"] in [x.lower() for x in types], "evidence": "DGIdb interaction" + (f" ({', '.join(types)})" if types else " (type not recorded)") + " from " + ", ".join(s["sourceDbName"] for s in i["sources"]), "url": f"https://dgidb.org/genes/{t['gene']}"})
    merged: dict[str, dict] = {}
    for l in out["links"]:  # one row per compound, all its genes and evidence kept
        r = merged.setdefault(l["compound"], {"compound": l["compound"], "approved": l["approved"], "typed": False, "genes": [], "evidence": [], "urls": []})
        r["genes"].append(l["gene"]); r["evidence"].append(l["evidence"]); r["urls"].append(l["url"])
        r["approved"] = r["approved"] or l["approved"]; r["typed"] = r["typed"] or l.get("typed", False)
    for r in merged.values():
        # supported = the database records the intended action, or the compound hits >= 2 of the intended isoforms (a symbol collision on one gene
        # would not repeat across isoforms). A single untyped hit is listed last as unconfirmed (e.g. DGIdb lists celecoxib under PDK1, a PDPK1 alias collision).
        r["tier"] = "supported" if r["typed"] or len(set(r["genes"])) >= 2 else "unconfirmed"
    out["links"] = sorted(merged.values(), key=lambda r: (r["tier"] != "supported", not r["approved"], -len(set(r["genes"])), r["compound"]))
    out["note"] = "Links are database associations, not evidence that the compound produces the modelled effect at the modelled size."
    return out
