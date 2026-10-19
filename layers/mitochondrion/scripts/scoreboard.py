"""Run every experiment, write plots, and rewrite the scoreboard block in README.md."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from validation import runner

README = Path(__file__).resolve().parents[1] / "README.md"
START, END = "<!-- SCOREBOARD:START -->", "<!-- SCOREBOARD:END -->"


def main() -> None:
    rows = []
    for exp in runner.load_all():
        r = runner.run(exp)
        runner.plot(exp, r)
        worst = max(abs(m - d) for m, d in zip(r.model, r.measured))
        status = ("XFAIL (documented in paper)" if r.expected_failure and not r.passed
                  else "PASS" if r.passed else "FAIL")
        rows.append(f"| {r.tier} | `{r.id}` | {exp['figure']} | ±{r.tolerance:g} | {worst:.3g} | **{status}** | ![](validation/plots/{r.id}.png) |")
    table = "\n".join(["| Tier | Experiment | Source | Tol | Worst err | Result | Plot |", "|---|---|---|---|---|---|---|", *rows])
    text = README.read_text()
    block = f"{START}\n{table}\n{END}"
    README.write_text(re.sub(f"{START}.*{END}", lambda _: block, text, flags=re.S))
    print(table)


if __name__ == "__main__":
    main()
