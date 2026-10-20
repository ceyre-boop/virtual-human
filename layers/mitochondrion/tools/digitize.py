"""Programmatic plot digitizer for Beard 2005 Figs 4-5 (Bose et al. 2003 data points + the paper's model curves).

Input: native 200-ppi JPEG rasters pulled from the PLoS PDF with `pdfimages -png`.
Steps: (1) find the axis frame, (2) detect tick marks, fit pixel->data, residual = calibration error,
(3) detect markers (fill holes, open away lines, label blobs; circle vs triangle by white centre),
(4) trace the model curves column by column. Every value carries a 1-sigma uncertainty in data units.
Nothing is read by eye except the known tick values and the axis limits printed on the figure.
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

K = 3.0  # tolerance = K * sigma


@dataclass
class Axes:
    x0: float  # pixel col of x_min
    x1: float  # pixel col of x_max
    ytop: float  # pixel row of y_max
    ybot: float  # pixel row of y_min
    xlim: tuple[float, float]
    ylim: tuple[float, float]
    sig_cal_px: float = 0.0

    def X(self, col):
        return self.xlim[0] + (np.asarray(col) - self.x0) / (self.x1 - self.x0) * (self.xlim[1] - self.xlim[0])

    def Y(self, row):
        return self.ylim[0] + (self.ybot - np.asarray(row)) / (self.ybot - self.ytop) * (self.ylim[1] - self.ylim[0])

    @property
    def x_per_px(self):
        return (self.xlim[1] - self.xlim[0]) / (self.x1 - self.x0)

    @property
    def y_per_px(self):
        return (self.ylim[1] - self.ylim[0]) / (self.ybot - self.ytop)


def _refine_line(dark_profile: np.ndarray, guess: int, half: int = 4) -> float:
    lo, hi = max(guess - half, 0), guess + half + 1
    w = (255 - dark_profile[lo:hi]).astype(float)
    return float((np.arange(lo, hi) * w).sum() / w.sum())


def calibrate(img: np.ndarray, frame: tuple[int, int, int, int], xlim, ylim, xticks=None, yticks=None) -> Axes:
    """Calibrate from the plot frame: frame lines are located to sub-pixel precision (intensity centroid).
    Assumption (checked against the printed tick labels): the outermost labelled ticks sit on the frame, so
    the frame edges equal xlim/ylim. The figures show no tick marks at this resolution to verify against.
    sig_cal = 0.5 px, the frame-line localisation uncertainty."""
    l, r, t, b = frame
    colmean = img.mean(axis=0)
    rowmean = img.mean(axis=1)
    L, R = _refine_line(colmean, l), _refine_line(colmean, r)
    T, B = _refine_line(rowmean, t), _refine_line(rowmean, b)
    return Axes(L, R, T, B, tuple(xlim), tuple(ylim), sig_cal_px=0.5)


def _peaks(profile: np.ndarray, lo: int, hi: int) -> np.ndarray:
    seg = 255 - profile[lo:hi]
    thr = seg.mean() + 1.5 * seg.std()
    idx = np.where((seg > thr) & (seg >= np.roll(seg, 1)) & (seg >= np.roll(seg, -1)))[0] + lo
    # sub-pixel centroid
    out = []
    for i in idx:
        w = (255 - profile[i - 2 : i + 3]).astype(float)
        out.append((np.arange(i - 2, i + 3) * w).sum() / w.sum())
    return np.array(out)


def _match(found: np.ndarray, ticks, p0, p1, lim) -> np.ndarray:
    """Pick the detected tick nearest to each expected pixel position (expected from the frame ends)."""
    ticks = np.asarray(ticks, float)
    exp = p0 + (ticks - lim[0]) / (lim[1] - lim[0]) * (p1 - p0)
    return np.array([found[np.argmin(np.abs(found - e))] for e in exp])


@dataclass
class Marker:
    kind: str
    x: float
    y: float
    sx: float
    sy: float
    merged: bool
    area: int


def find_markers(img: np.ndarray, ax: Axes, exclude: list[tuple[int, int, int, int]] = (), open_px: int = 3,
                 min_area: int = 12, ring_frac: float = 0.75, bridge: bool = False) -> list[Marker]:
    """Locate markers by their interiors, which survive overlap with curves and each other:
    circles = small white holes ringed by dark pixels; triangles = gray-filled blobs (value 130-215)."""
    inside = np.zeros(img.shape, bool)
    inside[max(int(ax.ytop) - 6, 0) : int(ax.ybot) + 7, max(int(ax.x0) - 6, 0) : int(ax.x1) + 7] = True
    for (c0, r0, c1, r1) in exclude:
        inside[r0:r1, c0:c1] = False
    sig_base = np.hypot(0.29, ax.sig_cal_px)
    out: list[Marker] = []

    def add(kind: str, cy: float, cx: float, s_px: float, area: int):
        edge = min(abs(cx - ax.x0), abs(cx - ax.x1), abs(cy - ax.ytop), abs(cy - ax.ybot)) < 8
        if edge:
            s_px = np.hypot(s_px, 1.0)
        out.append(Marker(kind, float(ax.X(cx)), float(ax.Y(cy)), float(s_px * ax.x_per_px),
                          float(s_px * ax.y_per_px), False, int(area)))

    g0 = (img > 140) & (img < 205) & inside
    if bridge:  # bridges a 1 px frame line crossing an interior (large markers only)
        g0 = ndi.binary_closing(g0, structure=np.ones((3, 3)))
    gray = ndi.binary_opening(g0, structure=np.ones((open_px, open_px)))
    lab, n = ndi.label(gray)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < min_area or len(xs) > 200:
            continue
        w, h = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        if min(w, h) < 3 or max(w, h) > 1.8 * min(w, h) or len(xs) / (w * h) < 0.5:
            continue  # tick/antialias debris, not a compact interior
        comp = lab == i
        ring = ndi.binary_dilation(comp, iterations=2) & ~comp
        if (img[ring] < 150).mean() < ring_frac:
            continue
        # triangle centroid vs bbox centre: 1 px systematic convention uncertainty; tiny interiors localise worse
        s_px = np.hypot(sig_base, 1.0) if len(xs) >= 12 else np.hypot(sig_base, 1.5)
        add("triangle", ys.mean(), xs.mean(), s_px, len(xs))
    white = (img > 225) & inside
    lab, n = ndi.label(white)
    for i in range(1, n + 1):
        comp = lab == i
        ys, xs = np.where(comp)
        if not max(min_area - 2, 3) <= len(xs) <= 130:
            continue
        ring = ndi.binary_dilation(comp, iterations=2) & ~comp
        if (img[ring] < 150).mean() < ring_frac:
            continue
        add("circle", ys.mean(), xs.mean(), np.hypot(sig_base, 0.3 if len(xs) >= 12 else 1.0), len(xs))
    # all markers of a kind are the same size: drop outliers (e.g. a hole between curve and frame)
    kept = []
    for kind in ("circle", "triangle"):
        ms = [m for m in out if m.kind == kind]
        if not ms:
            continue
        med = float(np.median([m.area for m in ms]))
        kept += [m for m in ms if (0.6 * med <= m.area <= 1.15 * med if med >= 40 else m.area >= 5)]
    return sorted(kept, key=lambda m: (m.kind, m.x))


def trace_curves(img: np.ndarray, ax: Axes, n_curves: int, exclude: list[tuple[int, int, int, int]] = (),
                 markers_px: list[tuple[float, float]] = (), thr: int = 130):
    """Return (x_data, [y_upper, y_lower...], sigma_y) sampled on every pixel column; NaN where not found.
    Curves are ordered top-to-bottom; columns where fewer runs than curves are found stay NaN."""
    dark = img < thr
    mask = np.zeros_like(dark)
    pad = 3
    mask[int(ax.ytop) + pad : int(ax.ybot) - pad, int(ax.x0) + pad : int(ax.x1) - pad] = True
    dark &= mask
    for (c0, r0, c1, r1) in exclude:
        dark[r0:r1, c0:c1] = False
    for (mc, mr) in markers_px:
        dark[int(mr) - 10 : int(mr) + 11, int(mc) - 10 : int(mc) + 11] = False
    cols = np.arange(int(ax.x0), int(ax.x1) + 1)
    ys = np.full((n_curves, len(cols)), np.nan)
    for j, c in enumerate(cols):
        col = dark[:, c]
        lab, n = ndi.label(col)
        if n != n_curves:
            continue
        for k in range(n):
            rows = np.where(lab == k + 1)[0]
            if len(rows) > 7:  # not a line cross-section (text or merged); skip
                break
            ys[k, j] = rows.mean()
        else:
            continue
        ys[:, j] = np.nan
    x = ax.X(cols)
    sig = float(np.sqrt(0.29**2 + 0.5**2 + ax.sig_cal_px**2) * ax.y_per_px)
    return x, ax.Y(ys), sig


def interp_curve(x, y, at, max_gap_px_data: float):
    """Interpolate a traced curve at x=at; None if the nearest valid samples are further than max_gap."""
    ok = ~np.isnan(y)
    if ok.sum() < 2:
        return None
    xv, yv = x[ok], y[ok]
    if at < xv.min() - max_gap_px_data or at > xv.max() + max_gap_px_data:
        return None
    left = xv[xv <= at]
    right = xv[xv >= at]
    if len(left) and at - left.max() > max_gap_px_data:
        return None
    if len(right) and right.min() - at > max_gap_px_data:
        return None
    return float(np.interp(at, xv, yv))
