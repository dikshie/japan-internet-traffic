#!/usr/bin/env python3
"""Generate high-DPI PNG and SVG charts for Slides 5 and 6."""

import numpy as np
import matplotlib.pyplot as plt
from chart_style import (
    COLORS, setup_rc, load_data, build_split_series,
    plot_split, style_time_axis, add_yoy_bracket, save_chart,
)


def make_slide5_weekly(data):
    setup_rc()
    wk = data["weekly"]
    x = np.arange(len(wk["slots"]))
    year_styles = [
        ("2026", "May 2026", "#E52421", 1.55),
        ("2025", "May 2025", "#22B8CF", 1.25),
        ("2024", "May 2024", "#3B6CB7", 1.15),
        ("2023", "May 2023", "#2E9E4F", 1.10),
        ("2022", "May 2022", "#D96B7C", 1.05),
        ("2021", "May 2021", "#F2C94C", 1.05),
    ]
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    tick_pos = list(range(0, 84, 2))
    tick_labels = []
    for idx in tick_pos:
        d = days[idx // 12]
        h = (idx % 12) * 2
        tick_labels.append(f"({d}){h}h" if h == 0 else f"{h}h")

    for kind, ymax, ystep, stem in [
        ("download_tbps", 45, 5, "s5_weekly_dl"),
        ("upload_tbps", 4.5, 0.5, "s5_weekly_ul"),
    ]:
        fig, ax = plt.subplots(figsize=(5.35, 3.65))
        fig.subplots_adjust(left=0.09, right=0.98, top=0.84, bottom=0.22)
        for yk, lbl, col, lw in year_styles:
            ax.plot(x, wk[kind][yk], color=col, linewidth=lw, label=lbl)

        ax.set_xlim(0, 83)
        ax.set_ylim(0, ymax)
        ax.set_yticks(np.arange(0, ymax + 1e-6, ystep))
        ax.set_xticks(tick_pos)
        ax.set_xticklabels(tick_labels, rotation=90, fontsize=5.6, ha="center")
        ax.tick_params(axis="x", length=2, pad=1.5)
        ax.tick_params(axis="y", labelsize=8.0, length=0)
        ax.spines["top"].set_color("#888888")
        ax.spines["right"].set_color("#888888")
        ax.text(-0.08, 1.03, "(Tbps)", transform=ax.transAxes, fontsize=8.0, color="#222222")

        # Day group markers below tick labels
        for i, d in enumerate(days):
            ax.text(i * 12 + 5.5, -ymax * 0.23, d, ha="center", va="top",
                    fontsize=7.8, fontweight="bold", color="#222222")

        ax.legend(
            loc="upper center", bbox_to_anchor=(0.5, 1.18), ncol=6,
            frameon=False, fontsize=6.5, handlelength=1.4, columnspacing=0.8, handletextpad=0.35,
        )
        save_chart(fig, stem)


def make_slide6_a1_a2(data):
    setup_rc()
    ts = data["timeseries"]

    # Left chart: A1 (Coop ISPs Fixed BB)
    fig, ax = plt.subplots(figsize=(5.35, 3.85))
    fig.subplots_adjust(left=0.09, right=0.88, top=0.92, bottom=0.21)
    s_out = build_split_series(ts, "a1_out")
    s_in = build_split_series(ts, "a1_in")

    plot_split(ax, *s_in, COLORS["blue"], "s", ms=3.5, lw=1.4,
               label="Fixed BB Subscriber Upload Traffic [A1,In]")
    plot_split(ax, *s_out, COLORS["red"], "^", ms=4.0, lw=1.5,
               label="Fixed BB Subscriber Download Traffic [A1,Out]")

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=5.3)
    ax.set_ylim(0, 30)
    ax.set_yticks(range(0, 31, 5))
    ax.text(-0.105, 1.03, "(Tbps)", transform=ax.transAxes, fontsize=8.0, color="#222222")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none", fontsize=7.0)

    x25, x25n, x26 = s_out[2][-3], s_out[2][-2], s_out[2][-1]
    ax.annotate("23.2", xy=(x25, s_out[3][-3]), xytext=(x25 - 2.6, 23.0),
                fontsize=7.6, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("24.8", xy=(x25n, s_out[3][-2]), xytext=(x25n - 2.3, 25.4),
                fontsize=7.6, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("26.5", xy=(x26, s_out[3][-1]), xytext=(x26 - 2.0, 27.6),
                fontsize=7.6, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.annotate("2.5", xy=(x25, s_in[3][-3]), xytext=(x25 - 2.4, 3.2),
                fontsize=7.4, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("2.7", xy=(x25n, s_in[3][-2]), xytext=(x25n - 1.5, 4.4),
                fontsize=7.4, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("2.9", xy=(x26, s_in[3][-1]), xytext=(x26 - 0.6, 4.7),
                fontsize=7.4, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.text(2017.5, 16.5, "A1,Out (*3)(*4)(*10)", fontsize=8.0, fontweight="bold", color=COLORS["red"])
    ax.text(2020.2, 5.8, "A1,In (*3)(*4)(*5)(*10)", fontsize=7.6, fontweight="bold", color=COLORS["blue"])

    add_yoy_bracket(ax, x25, s_out[3][-3], x26, s_out[3][-1], "+14.2%", COLORS["red"],
                    x_bar_offset=0.25, text_dx=0.45, fontsize=8.2)
    add_yoy_bracket(ax, x25, s_in[3][-3], x26, s_in[3][-1], "+13.9%", COLORS["blue"],
                    x_bar_offset=0.25, text_dx=0.45, text_dy=-1.0, fontsize=8.0)
    save_chart(fig, "s6_a1")

    # Right chart: A2 (Other Leased Line / DC)
    fig, ax = plt.subplots(figsize=(5.35, 3.85))
    fig.subplots_adjust(left=0.08, right=0.88, top=0.92, bottom=0.21)
    s_a2_in = build_split_series(ts, "a2_in")
    s_a2_out = build_split_series(ts, "a2_out")

    plot_split(ax, *s_a2_in, COLORS["blue"], "s", ms=3.5, lw=1.4,
               label="Other Subscribers (Leased Line, DC, etc.) [A2,In]")
    plot_split(ax, *s_a2_out, COLORS["red"], "^", ms=4.0, lw=1.5,
               label="Other Subscribers (Leased Line, DC, etc.) [A2,Out]")

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=5.3)
    ax.set_ylim(0, 8)
    ax.set_yticks(range(0, 9, 1))
    ax.text(-0.08, 1.02, "(Tbps)", transform=ax.transAxes, fontsize=8.0, color="#222222")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none", fontsize=6.9)

    ax.annotate("6.0", xy=(x25, s_a2_in[3][-3]), xytext=(x25 - 4.1, 5.95),
                fontsize=7.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("6.5", xy=(x25n, s_a2_in[3][-2]), xytext=(x25n - 2.3, 6.75),
                fontsize=7.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("7.5", xy=(x26, s_a2_in[3][-1]), xytext=(x26 - 2.0, 7.65),
                fontsize=7.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.annotate("5.6", xy=(x25, s_a2_out[3][-3]), xytext=(x25 + 0.5, 4.9),
                fontsize=7.6, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("6.1", xy=(x25n, s_a2_out[3][-2]), xytext=(x25n + 0.6, 5.7),
                fontsize=7.6, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("7.0", xy=(x26, s_a2_out[3][-1]), xytext=(x26 + 0.4, 6.55),
                fontsize=7.6, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.text(2012.2, 2.55, "A2,In (*6)(*7)(*8)(*10)", fontsize=7.8, fontweight="bold", color=COLORS["blue"])
    ax.text(2018.8, 0.52, "A2,Out (*6)(*7)(*8)(*9)(*10)", fontsize=7.4, fontweight="bold", color=COLORS["red"])

    # Blue YoY bracket on left side of A2_in jump to avoid overlap with 6.5 and A2_out
    ax.plot([x25 - 2.3, x25], [s_a2_in[3][-3], s_a2_in[3][-3]], color=COLORS["blue"], ls="--", lw=1.0)
    ax.plot([x25 - 2.3, x26], [s_a2_in[3][-1], s_a2_in[3][-1]], color=COLORS["blue"], ls="--", lw=1.0)
    ax.annotate("", xy=(x25 - 2.2, s_a2_in[3][-1]), xytext=(x25 - 2.2, s_a2_in[3][-3]),
                arrowprops=dict(arrowstyle="-|>", color=COLORS["blue"], lw=1.4, mutation_scale=10))
    ax.text(x25 - 5.6, 6.75, "+25.7%", color=COLORS["blue"], fontsize=8.0, fontweight="bold")

    add_yoy_bracket(ax, x25, s_a2_out[3][-3], x26, s_a2_out[3][-1], "+24.7%", COLORS["red"],
                    x_bar_offset=1.35, text_dx=1.55, text_dy=-0.2, fontsize=8.0)
    save_chart(fig, "s6_a2")


def main():
    data = load_data()
    make_slide5_weekly(data)
    make_slide6_a1_a2(data)


if __name__ == "__main__":
    main()
