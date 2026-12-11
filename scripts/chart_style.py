#!/usr/bin/env python3
"""Shared Matplotlib styling and data-series helpers matching 001088242.pdf."""

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "traffic_data.json"
ASSETS = ROOT / "assets"

# MIC report color palette
COLORS = {
    "red": "#E52421",
    "orange": "#F29638",
    "blue": "#1B75BC",
    "brown": "#994D1C",
    "green": "#109648",
    "mobile_dl": "#F5A623",
    "mobile_ul": "#00A651",
    "gray_grid": "#B8B8B8",
    "axis": "#333333",
}


def setup_rc():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "axes.edgecolor": "#555555",
        "axes.linewidth": 0.9,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": "#888888",
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
        "grid.alpha": 0.75,
        "xtick.color": "#222222",
        "ytick.color": "#222222",
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "svg.fonttype": "none",
    })


def load_data():
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def to_decimal_year(year: int, month: int) -> float:
    return year + (month - 1) / 12.0


def semi_annual_ticks():
    """Return (x_positions, labels) for May/Nov from May 2004 to May 2026."""
    xs, labels = [], []
    for y in range(2004, 2027):
        xs.append(to_decimal_year(y, 5))
        labels.append(f"May {y}")
        if y < 2026:
            xs.append(to_decimal_year(y, 11))
            labels.append(f"Nov {y}")
    return xs, labels


def build_split_series(ts, key, scale=1.0 / 1000.0, split_date="2017-05"):
    """Return (x_pre, y_pre, x_post, y_post) split cleanly at May 2017 (5 ISPs -> 9 ISPs)."""
    x_pre, y_pre, x_post, y_post = [], [], [], []
    for r in ts:
        d = r["date"]
        xv = to_decimal_year(r["year"], r["month"])
        if d < split_date:
            v = r["isp5"].get(key)
            if v is not None:
                x_pre.append(xv)
                y_pre.append(v * scale)
        else:
            v = r["isp9"].get(key)
            if v is not None:
                x_post.append(xv)
                y_post.append(v * scale)
    return np.array(x_pre), np.array(y_pre), np.array(x_post), np.array(y_post)


def plot_split(ax, x_pre, y_pre, x_post, y_post, color, marker, ms=4.5, lw=1.6, label=None, zorder=4):
    """Plot pre-2017 (5-ISP) and post-2017 (9-ISP) with a visual discontinuity gap."""
    ax.plot(x_pre, y_pre, color=color, marker=marker, markersize=ms, linewidth=lw,
            markeredgewidth=0.6, zorder=zorder, label=label)
    ax.plot(x_post, y_post, color=color, marker=marker, markersize=ms, linewidth=lw,
            markeredgewidth=0.6, zorder=zorder)


def style_time_axis(ax, xmin=2004.2, xmax=2026.55, fontsize=6.8):
    xs, labels = semi_annual_ticks()
    ax.set_xlim(xmin, xmax)
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, rotation=52, ha="right", fontsize=fontsize)
    ax.tick_params(axis="x", length=3, pad=1.5)
    ax.tick_params(axis="y", labelsize=8.5, length=0)
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)
    ax.spines["top"].set_color("#888888")
    ax.spines["right"].set_color("#888888")


def add_yoy_bracket(ax, x_prev, y_prev, x_curr, y_curr, text, color, x_bar_offset=0.22,
                    text_dx=0.32, text_dy=0.0, fontsize=8.5, va="center"):
    """Draw MIC-style dashed horizontal guide + vertical YoY growth arrow + label."""
    x_bar = x_curr + x_bar_offset
    ax.plot([x_prev, x_bar], [y_prev, y_prev], color=color, linestyle="--", linewidth=1.1, clip_on=False, zorder=6)
    ax.annotate(
        "", xy=(x_bar, y_curr), xytext=(x_bar, y_prev),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.5, mutation_scale=11),
        annotation_clip=False, zorder=7,
    )
    ymid = (y_prev + y_curr) / 2.0 + text_dy
    ax.text(x_curr + text_dx, ymid, text, color=color, fontsize=fontsize,
            fontweight="bold", va=va, ha="left", clip_on=False, zorder=8)


def save_chart(fig, stem: str):
    ASSETS.mkdir(parents=True, exist_ok=True)
    png_path = ASSETS / f"{stem}.png"
    svg_path = ASSETS / f"{stem}.svg"
    fig.savefig(png_path, dpi=300, bbox_inches="tight", pad_inches=0.06, facecolor="white")
    fig.savefig(svg_path, bbox_inches="tight", pad_inches=0.06, facecolor="white")
    plt.close(fig)
    print(f"Saved {png_path.name} and {svg_path.name}")
