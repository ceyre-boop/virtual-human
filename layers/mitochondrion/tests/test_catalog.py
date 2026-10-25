import csv
import re
from pathlib import Path

import yaml

from cell.organelles.mitochondrion.model import generated

CAT = Path(__file__).resolve().parents[1] / "catalog"
COLUMNS = ["gene", "mtDNA_or_nuclear", "diseases", "mechanism_class", "model_component", "status", "source", "source_lists"]
PARAMS = {c["name"] for c in generated.CONSTANT_INFO}


def rows():
    with (CAT / "mito_disease_genes.csv").open() as f:
        return list(csv.DictReader(f))


def test_columns_and_unique_genes():
    r = rows()
    assert list(r[0]) == COLUMNS
    genes = [x["gene"] for x in r]
    assert len(genes) == len(set(genes))


def test_status_values_allowed():
    for x in rows():
        assert re.fullmatch(r"simulatable_now|after_Wu2007|out_of_scope|needs_module:\w+", x["status"]), x


def test_simulatable_now_maps_to_existing_model_parameter():
    rules = yaml.safe_load((CAT / "component_map.yaml").read_text())
    entries = [*rules["function_rules"].values(), *rules["pathway_rules"], *rules["gene_overrides"].values()]
    for e in entries:
        if e["status"] == "simulatable_now":
            assert e["parameter"] in PARAMS, e
        else:
            assert "parameter" not in e, e
    assert any(x["status"] == "simulatable_now" for x in rows())


def test_coverage_counts_match_csv():
    text = (CAT / "COVERAGE.md").read_text()
    all_rows = rows()
    for status in ("simulatable_now", "after_Wu2007", "out_of_scope"):
        n = sum(1 for x in all_rows if x["status"] == status)
        assert re.search(rf"\| {status} \|[^\n]*\| {n} \|\n", text), status
    n = sum(1 for x in all_rows if x["status"].startswith("needs_module"))
    assert re.search(rf"\| needs_module \|[^\n]*\| {n} \|\n", text)


def test_mtdna_genes_flagged():
    for x in rows():
        assert (x["mtDNA_or_nuclear"] == "mtDNA") == x["gene"].startswith("MT-")
