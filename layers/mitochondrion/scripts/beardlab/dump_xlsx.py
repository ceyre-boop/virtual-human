"""Dump every sheet of the Beard-lab spreadsheets to CSV (empty cell = empty field) so Octave can read them without the io package.
Run: uv run --with openpyxl python scripts/beardlab/dump_xlsx.py <repo dir> <out dir>"""
import csv, sys
from pathlib import Path
import openpyxl

src, out = Path(sys.argv[1]).expanduser(), Path(sys.argv[2]).expanduser()
out.mkdir(parents=True, exist_ok=True)
for f in src.glob("*.xlsx"):
    wb = openpyxl.load_workbook(f, data_only=True, read_only=True)
    for ws in wb.worksheets:
        name = f"{f.stem}__{ws.title}".replace("/", "_") + ".csv"
        with open(out / name, "w", newline="") as fh:
            w = csv.writer(fh, delimiter="\t", quoting=csv.QUOTE_NONE, escapechar="\\")
            for row in ws.iter_rows(values_only=True):
                w.writerow(["" if v is None else str(v).replace("\t", " ").replace("\n", " ") for v in row])
        print(name)
