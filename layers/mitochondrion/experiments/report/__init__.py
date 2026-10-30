"""One self-contained HTML report per run. It leads with the calibration status and lists what the run cannot claim."""
from __future__ import annotations

import html
from datetime import date

import numpy as np

CSS = """body{font:15px/1.5 system-ui,sans-serif;max-width:920px;margin:2rem auto;padding:0 1rem;color:#1a1a1a;background:#fff}
h1{margin:.2rem 0}h2{margin-top:2rem;border-bottom:1px solid #ddd;padding-bottom:.2rem}table{border-collapse:collapse;width:100%;margin:.5rem 0}
th,td{border-bottom:1px solid #e5e5e5;padding:6px 8px;text-align:left;vertical-align:top}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.stamp{background:#b00020;color:#fff;padding:.6rem 1rem;border-radius:6px;font-weight:600}.ok{color:#0a6b2d;font-weight:600}.bad{color:#b00020;font-weight:600}
.warn{background:#fff4e5;border-left:4px solid #e08600;padding:.5rem 1rem;margin:.6rem 0}small,.muted{color:#666}
@media(prefers-color-scheme:dark){body{background:#121212;color:#e8e8e8}th,td{border-color:#333}h2{border-color:#333}.muted,small{color:#aaa}.warn{background:#2b2110}}"""


def _e(x) -> str:
    return html.escape(str(x))


def _hist(series: dict[str, np.ndarray], lo: float, hi: float, unit: str) -> str:
    bins = np.linspace(lo, hi, 31)
    cols = {"healthy": "#2a7de1", "disease": "#b00020", "treated": "#0a6b2d"}
    w, h = 640, 130
    out = [f'<svg viewBox="0 0 {w} {h + 24}" role="img" aria-label="distribution of O2 use" width="100%">']
    for name, v in series.items():
        c, _ = np.histogram(np.clip(v, lo, hi), bins=bins, density=True)
        pts = " ".join(f"{(i + .5) / 30 * w:.1f},{h - c[i] / max(c.max(), 1e-12) * (h - 10):.1f}" for i in range(30))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{cols[name]}" stroke-width="2"/>')
    out.append(f'<text x="0" y="{h + 16}" font-size="11" fill="currentColor">{lo:.2f}</text><text x="{w}" y="{h + 16}" font-size="11" text-anchor="end" fill="currentColor">{hi:.2f} {unit}</text></svg>')
    legend = " ".join(f'<span style="color:{cols[k]}">&#9632;</span> {k}' for k in series)
    return "".join(out) + f"<small>{legend}</small>"


_LINK_HEAD = "<tr><th>Compound</th><th>Status</th><th>Evidence tier</th><th>Genes</th><th>Evidence</th></tr>"


def _link_rows(links: list[dict]) -> str:
    return "".join(f"<tr><td>{_e(l['compound'])}</td><td>{'approved' if l['approved'] else 'not approved'}</td><td>{_e(l['tier'])}</td><td>{_e(', '.join(sorted(set(l['genes']))))}</td><td><small>{_e(l['evidence'][0])}</small></td></tr>" for l in links)


def render(run: dict) -> str:
    cal, d, r = run["calibration"], run["disease"], run["result"]
    top = r["ranked"]
    rows = "".join(
        f"<tr><td>{i + 1}</td><td>{'<br>'.join(_e(x) for x in t['labels'])}</td><td class='n'>{100 * t['fraction']:.1f}% ({100 * (t['fraction'] - run['baseline']):+.1f})</td><td class='n'>{100 * t['lower95']:.1f}%</td>"
        f"<td class='{'ok' if t['meets_target'] else 'bad'}'>{'meets' if t['meets_target'] else 'below target'}</td><td>{_e(run['verify'][i]) if i < len(run['verify']) else ''}</td></tr>"
        for i, t in enumerate(top))
    comp, appendix = "", ""
    for m in run["matches"]:
        supported = [l for l in m["links"] if l["tier"] == "supported"]
        links = _link_rows(supported[:8])
        checked = "".join(f"<li><small>{_e(c['gene'])} ({_e(c['uniprot'])}): ChEMBL {_e(','.join(c['chembl_targets']))}, {c['chembl_curated_mechanisms']} curated mechanisms; DGIdb {_e(c.get('dgidb', ''))}</small></li>" for c in m["checked"])
        comp += f"<h3>{_e(m['name'])}</h3><p class='muted'>{_e(m['note'])}</p>" + (f"<table>{_LINK_HEAD}{links}</table><ul>{checked}</ul>" if supported or m["checked"] else "")
        unconfirmed = [l for l in m["links"] if l["tier"] != "supported"]
        if unconfirmed:
            appendix += f"<h3>{_e(m['name'])}</h3><table>{_LINK_HEAD}{_link_rows(unconfirmed)}</table>"
    if appendix:
        appendix = f"<h2>Unconfirmed database links (not candidates)</h2><p class='muted'>Single untyped database hits, often name collisions. Listed so they can be checked, not as compounds to consider.</p>{appendix}"
    pc = run["positive_control"]
    pc_html = f"<p class='{'ok' if pc['passed'] and 'WEAK' not in pc['text'] else 'bad'}'>{'PASS' if pc['passed'] and 'WEAK' not in pc['text'] else ('WEAK PASS' if pc['passed'] else 'FAIL')}: {_e(pc['text'])}</p>"
    cant = "".join(f"<li>{_e(x)}</li>" for x in run["cannot_claim"])
    h = run["healthy_range"]
    hr = "".join(f"<tr><td>{_e(k)}</td><td class='n'>{v[0]:.5g}</td><td class='n'>{v[1]:.5g}</td></tr>" for k, v in h.items())
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>mito solve: {_e(d['name'])}</title><style>{CSS}</style></head><body>
<div class="stamp">{_e(cal['stamp'])}</div>
<h1>{_e(d['name'])}</h1><p class="muted">Run {date.today().isoformat()} &middot; engine {_e(run['engine'])} &middot; N={run['n']} patients, N={run['n']} healthy &middot; {run['seconds']:.0f} s</p>
<p class="warn"><b>{_e(run['headline'])}</b></p>
<p><b>{_e(cal['detail'])}</b> Predictions only, no cure claims.</p>
<h2>Positive control</h2>{pc_html}
<h2>Disease and population</h2>
<p>{_e(d['name'])}: {_e(run['disease_text'])} Source: {_e(d['source'])}{'' if d.get('verified') else ' <span class="bad">(unverified assumption)</span>'}.</p>
<p>Untreated patients in the healthy range: <b>{100 * r['baseline_fraction']:.1f}%</b> (lower 95% bound {100 * r['baseline_lower95']:.1f}%). Healthy reference population in its own range: {100 * run['healthy_in_range']:.1f}%.
Healthy variation is lognormal with CV {run['healthy_cv']:.0%} on every activity: <b>an assumption</b>, not measured; it sets the width of the healthy range.</p>
{_hist({'healthy': run['o2']['healthy'], 'disease': run['o2']['disease'], 'treated': run['o2']['treated']}, *run['o2']['span'], 'mol O2 s&#8315;&#185; (L mito)&#8315;&#185;')}
<table><tr><th>Healthy range (central 99% of {run['n']})</th><th class="n">low</th><th class="n">high</th></tr>{hr}</table>
<h2>Top interventions</h2>
<p>Target: lower 95% bound of patients in the healthy range &ge; 95%. Searched {r['evaluated']} dose combinations of {run['n_interventions']} interventions; {'at least one combination meets the target.' if r['any_meets_target'] else '<b class="bad">no combination meets the target</b>; rows are the best found.'}</p>
<table><tr><th>#</th><th>Target profile</th><th class="n">In range (vs untreated)</th><th class="n">Lower 95%</th><th>Verdict</th><th>Re-check on the full ODE model</th></tr>{rows}</table>
<h2>Matched compounds</h2>{comp}
<h2>What this run cannot claim</h2><ul>{cant}</ul>
<p class="muted">Emulator held-out error (RMSE as a fraction of the output's SD over the design): {_e(run['emulator_check'])}.</p>
{appendix}
</body></html>"""
