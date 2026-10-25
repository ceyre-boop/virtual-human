"""Build catalog/mito_disease_genes.csv, catalog/COVERAGE.md and catalog/SOURCES.md.

Sources (downloaded into catalog/raw/ on first run, not committed):
  - MitoCarta3.0 (Broad): 1,136 human mitochondrial genes, MitoPathways
  - Schlieben & Prokisch 2020 (Front Cell Dev Biol 8:600079) Tables 1-2: mitochondrial disease gene lists
  - Orphadata en_product6 (Orphanet, CC-BY 4.0): gene-disease links. No OMIM data is used.
Run: uv run python scripts/build_catalog.py
"""
import collections
import csv
import hashlib
import io
import re
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import openpyxl
import xlrd
import yaml

ROOT = Path(__file__).resolve().parents[1]
CAT = ROOT / "catalog"
RAW = CAT / "raw"

URLS = {
    "Human.MitoCarta3.0.xls": "https://personal.broadinstitute.org/scalvo/MitoCarta3.0/Human.MitoCarta3.0.xls",
    "orphadata_product6.xml": "https://www.orphadata.com/data/xml/en_product6.xml",
    "schlieben2020_supp.zip": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7726223/supplementaryFiles",
}
CAUSAL = "Disease-causing germline mutation(s)"
RANK = {"simulatable_now": 0, "after_Wu2007": 1, "needs_module": 2, "out_of_scope": 3}
COLUMNS = ["gene", "mtDNA_or_nuclear", "diseases", "mechanism_class", "model_component", "status", "source", "source_lists"]


def fetch() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    for name, url in URLS.items():
        path = RAW / name
        if path.exists():
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "mitochondria-catalog/1.0"})
        path.write_bytes(urllib.request.urlopen(req, timeout=300).read())
    with zipfile.ZipFile(RAW / "schlieben2020_supp.zip") as z:
        for member in ("Table_1.XLSX", "Table_2.XLSX"):
            if not (RAW / member).exists():
                (RAW / member).write_bytes(z.read(member))


def sha(name: str) -> str:
    return hashlib.sha256((RAW / name).read_bytes()).hexdigest()


def load_schlieben() -> dict[str, dict]:
    """Table 2 = all 413 genes of the compared lists; Table 1 = the subset without an OMIM phenotype."""
    ws = openpyxl.load_workbook(RAW / "Table_2.XLSX", read_only=True).active
    genes = {}
    for r in ws.iter_rows(min_row=2, max_col=17, values_only=True):
        if not r[1]:
            continue
        lists = [n for n, v in zip(("Stenton2020", "Rahman2020", "Frazier2019", "Falk2020"), r[13:17]) if str(v).strip().lower() == "yes"]
        genes[r[1].strip()] = {"category": (r[2] or "").strip(), "function": (r[3] or "").strip(), "lists": lists, "core272": str(r[6]).split(".")[0] == "272"}
    ws = openpyxl.load_workbook(RAW / "Table_1.XLSX", read_only=True).active
    for r in ws.iter_rows(min_row=2, max_col=2, values_only=True):
        if r[1] and r[1].strip() in genes:
            genes[r[1].strip()]["no_omim_phenotype"] = True
    return genes


def load_mitocarta() -> dict[str, dict]:
    sheet = xlrd.open_workbook(RAW / "Human.MitoCarta3.0.xls").sheet_by_name("A Human MitoCarta3.0")
    head = sheet.row_values(0)
    col = {n: i for i, n in enumerate(head)}
    genes = {}
    for i in range(1, sheet.nrows):
        r = sheet.row_values(i)
        rec = {"pathways": r[col["MitoCarta3.0_MitoPathways"]], "synonyms": [s for s in str(r[col["Synonyms"]]).split("|") if s]}
        genes[r[col["Symbol"]]] = rec
    return genes


def load_orphanet() -> tuple[dict[str, set], str]:
    diseases = collections.defaultdict(set)
    date = ""
    for _, el in ET.iterparse(RAW / "orphadata_product6.xml", events=("end",)):
        if el.tag == "JDBOR":
            date = el.get("date", "")
        if el.tag != "Disorder":
            continue
        name, code = el.findtext("Name"), el.findtext("OrphaCode")
        for a in el.iter("DisorderGeneAssociation"):
            kind = a.findtext("DisorderGeneAssociationType/Name") or ""
            sym = a.findtext("Gene/Symbol")
            if sym and kind.startswith(CAUSAL):
                diseases[sym].add(f"{name} (ORPHA:{code})")
        el.clear()
    return diseases, date


def classify(gene: str, sch: dict | None, mc: dict | None, rules: dict) -> tuple[str, str, str]:
    """Return (mechanism_class, model_component, status). Best-ranked status among a gene's functions wins."""
    if gene in rules["gene_overrides"]:
        r = rules["gene_overrides"][gene]
        return r["cls"], r["component"], r["status"]
    hits = []
    if sch is not None:
        parts = [sch["function"]] if sch["function"] in rules["function_rules"] else re.split(r"\s+/\s+", sch["function"])
        for part in parts:
            r = rules["function_rules"].get(part.strip())
            hits.append(r or {"cls": part.strip() or "unmapped", "component": "unclassified", "status": "needs_module:unclassified"})
    elif mc is not None:
        for pw in str(mc["pathways"]).split("|"):
            pw = pw.strip()
            r = next((x for x in rules["pathway_rules"] if x["match"] in pw), None)
            if r:
                hits.append(r)
        if not hits:
            hits.append({"cls": "Mitochondrial protein, no MitoPathway", "component": "unclassified", "status": "needs_module:unclassified"})
    best = min(hits, key=lambda h: RANK[h["status"].split(":")[0]])
    cls = " / ".join(dict.fromkeys(h["cls"] for h in hits))
    return cls, best["component"], best["status"]


def main() -> None:
    fetch()
    rules = yaml.safe_load((CAT / "component_map.yaml").read_text())
    sch, mc = load_schlieben(), load_mitocarta()
    orpha, orpha_date = load_orphanet()
    mc_alias = {s: g for g, rec in mc.items() for s in rec["synonyms"]}

    names = set(sch) | {g for g in mc if g in orpha}
    rows = []
    for g in sorted(names):
        in_mc = g in mc or mc_alias.get(g) in mc
        mcrec = mc.get(g) or mc.get(mc_alias.get(g, ""))
        s = sch.get(g)
        cls, comp, status = classify(g, s, mcrec if mcrec else None, rules)
        lists = (s["lists"] if s else []) + (["Schlieben2020:all413"] if s else [])
        if s and s["core272"]:
            lists.append("Schlieben2020:core272")
        if in_mc:
            lists.append("MitoCarta3.0")
        if g in orpha:
            lists.append("Orphanet")
        rows.append({
            "gene": g,
            "mtDNA_or_nuclear": "mtDNA" if g.startswith("MT-") else "nuclear",
            "diseases": " | ".join(sorted(orpha.get(g, []))),
            "mechanism_class": cls,
            "model_component": comp,
            "status": status,
            "source": "Schlieben&Prokisch2020 Table2" if s else "MitoCarta3.0 + Orphanet (not in Schlieben&Prokisch2020)",
            "source_lists": ";".join(lists),
        })

    with (CAT / "mito_disease_genes.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    write_coverage(rows, sch, mc, orpha)
    write_sources(orpha_date)
    print(f"{len(rows)} genes written")


def kind(status: str) -> str:
    return status.split(":")[0]


def counts(rows: list[dict]) -> collections.Counter:
    return collections.Counter(kind(r["status"]) for r in rows)


def module_table(rows: list[dict]) -> list[tuple[str, int]]:
    c = collections.Counter(r["status"].split(":", 1)[1] for r in rows if r["status"].startswith("needs_module"))
    return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))


def write_coverage(rows, sch, mc, orpha) -> None:
    core = [r for r in rows if r["source"].startswith("Schlieben")]
    ext = [r for r in rows if not r["source"].startswith("Schlieben")]
    order = ["simulatable_now", "after_Wu2007", "needs_module", "out_of_scope"]
    out = ["# Coverage report", "",
           "Generated by `scripts/build_catalog.py`; do not edit by hand. A gene is `simulatable_now` only if it maps to a parameter that exists in the model today.",
           "Mapping rules are in `catalog/component_map.yaml` and are judgments, not measurements: for example, assembly-factor defects are treated as a lower complex activity and assembly intermediates are not modeled.", ""]
    out += ["## Gene counts", "", "| Status | Schlieben & Prokisch 2020 list (n=%d) | Extension: MitoCarta3.0 genes with an Orphanet disease-causing link, not in that list (n=%d) | All (n=%d) |" % (len(core), len(ext), len(rows)), "|---|---|---|---|"]
    cc, ce, ca = counts(core), counts(ext), counts(rows)
    for k in order:
        out.append(f"| {k} | {cc[k]} ({cc[k]/len(core):.0%}) | {ce[k]} | {ca[k]} |")
    out += ["", "The Schlieben list is the union of four published gene lists (Stenton 2020, Rahman 2020, Frazier 2019, Falk 2020); `source_lists` in the CSV records which lists include each gene. "
            "The extension rows are mitochondrial proteins with any Orphanet disease-causing germline link, many of which cause non-mitochondrial diseases; they are classified from MitoCarta pathways only and mostly land in `needs_module:unclassified`.", ""]
    n_mc_core = sum(1 for r in core if "MitoCarta3.0" in r["source_lists"])
    n_mt = sum(1 for r in core if r["mtDNA_or_nuclear"] == "mtDNA")
    n_orph = sum(1 for r in core if "Orphanet" in r["source_lists"])
    out += ["## Overlap checks", "",
            f"- Schlieben list genes: {len(core)} ({n_mt} mtDNA, {len(core) - n_mt} nuclear).",
            f"- Of those, in MitoCarta3.0 ({len(mc)} genes, nuclear-encoded only): {n_mc_core}.",
            f"- Of those, with an Orphanet disease-causing germline link: {n_orph}. The rest have an empty `diseases` field; OMIM is deliberately not used.", ""]
    out += ["## Modules that would unlock the most genes", "", "Ranked on the Schlieben list (the disease genes), then the extension as context. The Wu 2007 port is counted as a module.", "",
            "| Rank | Module | Genes unlocked (Schlieben list) | Genes unlocked (extension) |", "|---|---|---|---|"]
    mods = collections.Counter({"Wu2007 port (TCA cycle + Complex II)": cc["after_Wu2007"]})
    mods.update({m: n for m, n in module_table(core)})
    ext_mods = {m: n for m, n in module_table(ext)}
    ext_mods["Wu2007 port (TCA cycle + Complex II)"] = ce["after_Wu2007"]
    ranked = sorted(mods.items(), key=lambda kv: (-kv[1], kv[0]))
    ranked = [(m, n) for m, n in ranked if m != "unclassified"]
    for i, (m, n) in enumerate(ranked, 1):
        out.append(f"| {i} | `{m}` | {n} | {ext_mods.get(m, 0)} |")
    out += ["", f"`unclassified` (Schlieben list: {mods.get('unclassified', 0)}) is a to-do bucket, not a module, and is left out of the ranking.", ""]
    out += ["## Simulatable now, by model parameter", "", "| Component | Genes (Schlieben list) |", "|---|---|"]
    comp = collections.Counter(r["model_component"] for r in core if r["status"] == "simulatable_now")
    for k, v in sorted(comp.items(), key=lambda kv: (-kv[1], kv[0])):
        out.append(f"| {k} | {v} |")
    out += ["", "Caveat: P0 found that Complexes I and IV carry almost no flux control in the current model (`PREDICTIONS.md`). `simulatable_now` means the parameter exists, not that the model reproduces the phenotype.", ""]
    (CAT / "COVERAGE.md").write_text("\n".join(out))


def write_sources(orpha_date: str) -> None:
    out = ["# Sources", "", "Generated by `scripts/build_catalog.py`. Raw files live in `catalog/raw/` (not committed; fetched on first run).", "",
           "| File | URL | sha256 |", "|---|---|---|"]
    for name, url in URLS.items():
        out.append(f"| `{name}` | {url} | `{sha(name)}` |")
    out += ["", f"- Orphadata en_product6 build date: {orpha_date}. Licence CC-BY 4.0 (Orphanet). Only associations of type \"{CAUSAL}...\" are used.",
            "- MitoCarta3.0: Rath et al. 2021, Nucleic Acids Res 49:D1541. Broad Institute, free download.",
            "- Schlieben LS, Prokisch H. Front Cell Dev Biol 2020; 8:600079 (Tables 1-2 from the supplement, via Europe PMC PMC7726223).", ""]
    (CAT / "SOURCES.md").write_text("\n".join(out))


if __name__ == "__main__":
    main()
