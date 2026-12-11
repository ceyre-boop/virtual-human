"""Digitize Beard 2005 Figs 4 and 5. Usage: uv run python tools/run_digitize.py FIG4_PNG FIG5_PNG OUT_JSON [DEBUG_DIR]"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import digitize as D

fig4, fig5, out = sys.argv[1:4]
dbg = Path(sys.argv[4]) if len(sys.argv) > 4 else None
I4 = np.array(Image.open(fig4).convert("L")).astype(float)
I5 = np.array(Image.open(fig5).convert("L")).astype(float)

# (name, image, frame (l,r,t,b), xlim, ylim, xticks, yticks, label-exclusion boxes (c0,r0,c1,r1), ncurves, curve order)
PANELS = [
    ("fig5_dpsi", I5, (82, 657, 10, 459), (0, 10), (140, 200), [0, 2, 4, 6, 8, 10], [140, 150, 160, 170, 180, 190, 200],
     [(270, 85, 430, 118), (260, 308, 520, 345)]),
    ("fig4a_nadh", I4, (59, 446, 6, 307), (0, 10), (0, 1), [0, 2, 4, 6, 8, 10], [0, 0.2, 0.4, 0.6, 0.8, 1],
     [(70, 20, 110, 55), (180, 25, 360, 60), (180, 160, 360, 200)]),
    ("fig4b_mvo2", I4, (551, 922, 6, 307), (0, 10), (0, 350), [0, 2, 4, 6, 8, 10], [0, 50, 100, 150, 200, 250, 300, 350],
     [(560, 20, 600, 55), (680, 55, 900, 100), (680, 235, 900, 275)]),
    ("fig4c_cytc", I4, (59, 446, 375, 676), (0, 10), (0, 0.3), [0, 2, 4, 6, 8, 10], [0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3],
     [(70, 390, 110, 430), (150, 440, 340, 480), (150, 520, 340, 560)]),
    ("fig4d_ph", I4, (536, 922, 375, 676), (0, 10), (6.5, 7.5), [0, 2, 4, 6, 8, 10], [6.5, 6.75, 7.0, 7.25, 7.5],
     [(560, 390, 600, 430), (690, 455, 880, 490), (690, 505, 880, 545)]),
]
MK = {"fig5_dpsi": dict(ring_frac=0.6, bridge=True)}
MK.update({n: dict(open_px=2, min_area=5, ring_frac=0.6) for n in ("fig4a_nadh", "fig4b_mvo2", "fig4c_cytc")})
MK["fig4d_ph"] = dict(open_px=2, min_area=3, ring_frac=0.45)
result = {}
for name, img, frame, xlim, ylim, xt, yt, excl in PANELS:
    ax = D.calibrate(img, frame, xlim, ylim, xt, yt)
    mk = D.find_markers(img, ax, exclude=excl, **MK[name])
    markers_px = [((m.x - ax.xlim[0]) / ax.x_per_px + ax.x0, ax.ybot - (m.y - ax.ylim[0]) / ax.y_per_px) for m in mk]
    x, ys, sig = D.trace_curves(img, ax, 2, exclude=excl, markers_px=markers_px)
    result[name] = dict(
        axes=dict(x0=ax.x0, x1=ax.x1, ytop=ax.ytop, ybot=ax.ybot, sig_cal_px=ax.sig_cal_px,
                  x_per_px=ax.x_per_px, y_per_px=ax.y_per_px),
        markers=[m.__dict__ for m in mk], curve_sigma=sig,
        curve_x=[round(float(v), 4) for v in x],
        curve_upper=[None if np.isnan(v) else round(float(v), 5) for v in ys[0]],
        curve_lower=[None if np.isnan(v) else round(float(v), 5) for v in ys[1]],
    )
    print(f"\n{name}: cal sigma {ax.sig_cal_px:.2f}px  curve sigma {sig:.4g}  markers {len(mk)}")
    for m in mk:
        print(f"  {m.kind:8s} x={m.x:7.3f}±{m.sx:.3f} y={m.y:9.4f}±{m.sy:.4f} merged={m.merged} area={m.area}")
    if dbg:
        dbg.mkdir(parents=True, exist_ok=True)
        im = Image.fromarray(img.astype("uint8")).convert("RGB")
        d = ImageDraw.Draw(im)
        for (c, r) in markers_px:
            d.ellipse([c - 9, r - 9, c + 9, r + 9], outline=(255, 0, 0))
        for k, colr in ((0, (0, 160, 0)), (1, (0, 0, 255))):
            for xv, yv in zip(range(int(ax.x0), int(ax.x1) + 1), ys[k]):
                pass
            cols = np.arange(int(ax.x0), int(ax.x1) + 1)
            rows = ax.ybot - (ys[k] - ax.ylim[0]) / ax.y_per_px
            for c, r in zip(cols, rows):
                if not np.isnan(r):
                    d.point((c, r), fill=colr)
        im.save(dbg / f"{name}.png")
Path(out).write_text(json.dumps(result))
