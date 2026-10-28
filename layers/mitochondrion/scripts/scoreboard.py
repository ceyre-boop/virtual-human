"""Run every experiment, write plots, and rewrite the scoreboard block in README.md."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model.gates import runner

README = Path(__file__).resolve().parents[1] / "README.md"
START, END = "<!-- SCOREBOARD:START -->", "<!-- SCOREBOARD:END -->"


def main() -> None:
    rows = []
    for exp in runner.load_all():
        if "points" in exp:
            code, data = runner.run_points(exp)
            runner.plot_points(exp, code, data)
            fmt = lambda r: "n/a" if not r.ok else f"{sum(r.ok)}/{len(r.ok)}"
            res = "no testable points" if not code.ok and not data.ok else ("PASS" if code.passed and data.passed else "**FAIL**")
            skipped = sum(1 for p in exp["points"] if p.get("paper_model") is None)
            rows.append(f"| 1 | `{exp['id']}` | {exp['figure']} | code {fmt(code)}, data {fmt(data)} | {skipped} of {len(exp['points'])} | {res} | ![](model/gates/plots/{exp['id']}.png) |")
        else:
            r = runner.run(exp)
            runner.plot(exp, r)
            rows.append(f"| {r.tier} | `{r.id}` | {exp['figure']} | {sum(r.ok)}/{len(r.ok)} within ±{r.tolerance:g} | 0 | {'PASS' if r.passed else '**FAIL**'} | ![](model/gates/plots/{r.id}.png) |")
    table = "\n".join(["| Tier | Experiment | Source | Points passed | Skipped | Result | Plot |", "|---|---|---|---|---|---|---|", *rows])
    text = README.read_text()
    block = f"{START}\n{table}\n{END}"
    README.write_text(re.sub(f"{START}.*{END}", lambda _: block, text, flags=re.S))
    print(table)


if __name__ == "__main__":
    main()
