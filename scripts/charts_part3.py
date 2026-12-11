#!/usr/bin/env python3
"""Generate high-DPI PNG and SVG charts for Slides 7, 8, and 9."""

import numpy as np
import matplotlib.pyplot as plt
from chart_style import (
    COLORS, setup_rc, load_data, to_decimal_year,
    build_split_series, plot_split, style_time_axis,
    add_yoy_bracket, save_chart,
)


def make_slide7_b1_b2(data):
    setup_rc()
    ts = data["timeseries"]

    # Left chart: B1 & C
    fig, ax = plt.subplots(figsize=(5.35, 3.80))
    fig.subplots_adjust(left=0.08, right=0.87, top=0.92, bottom=0.22)
    s_b1_out = build_split_series(ts, "b1_out")
    s_b1_in = build_split_series(ts, "b1_in")
    x_c = np.array([to_decimal_year(r["year"], r["month"]) for r in ts if r["ix_c"] is not None])
    y_c = np.array([r["ix_c"] / 1000.0 for r in ts if r["ix_c"] is not None])

    plot_split(ax, *s_b1_out, COLORS["red"], "^", ms=3.8, lw=1.4,
               label="Traffic Exchanged with Major Domestic IXs [B1,Out]")
    plot_split(ax, *s_b1_in, COLORS["blue"], "s", ms=3.5, lw=1.4,
               label="Traffic Exchanged with Major Domestic IXs [B1,In]")
    ax.plot(x_c, y_c, color=COLORS["green"], marker="D", markersize=3.4, linewidth=1.4,
            label="Traffic at Major Domestic IXs [C]", zorder=4)

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=5.3)
    ax.set_ylim(0, 16)
    ax.set_yticks(range(0, 17, 2))
    ax.text(-0.08, 1.02, "(Tbps)", transform=ax.transAxes, fontsize=8.0, color="#222222")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none", fontsize=6.6)

    x25, x25n, x26 = s_b1_in[2][-3], s_b1_in[2][-2], s_b1_in[2][-1]
    # C labels
    ax.annotate("13.0", xy=(x25, y_c[-3]), xytext=(x25 - 3.6, 12.6),
                fontsize=7.6, color=COLORS["green"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("13.1", xy=(x25n, y_c[-2]), xytext=(x25n - 3.0, 14.3),
                fontsize=7.6, color=COLORS["green"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("14.2", xy=(x26, y_c[-1]), xytext=(x26 - 2.3, 15.0),
                fontsize=7.6, color=COLORS["green"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    # B1_in labels
    ax.annotate("4.09", xy=(x25, s_b1_in[3][-3]), xytext=(x25 - 3.4, 4.7),
                fontsize=7.3, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("4.13", xy=(x25n, s_b1_in[3][-2]), xytext=(x25n - 2.6, 5.4),
                fontsize=7.3, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("4.56", xy=(x26, s_b1_in[3][-1]), xytext=(x26 - 1.6, 6.1),
                fontsize=7.3, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    # B1_out labels
    ax.annotate("0.98", xy=(x25, s_b1_out[3][-3]), xytext=(x25 - 3.6, 1.5),
                fontsize=7.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("0.96", xy=(x25n, s_b1_out[3][-2]), xytext=(x25n - 2.1, 2.0),
                fontsize=7.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("0.97", xy=(x26, s_b1_out[3][-1]), xytext=(x26 - 1.3, 2.6),
                fontsize=7.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.text(2020.4, 9.6, "C", fontsize=9.0, fontweight="bold", color=COLORS["green"])
    ax.text(2019.0, 3.2, "B1,In (*2)(*3)", fontsize=7.6, fontweight="bold", color=COLORS["blue"])
    ax.text(2017.0, 1.35, "B1,Out (*2)(*3)", fontsize=7.4, fontweight="bold", color=COLORS["red"])

    add_yoy_bracket(ax, x25, y_c[-3], x26, y_c[-1], "+9.3%", COLORS["green"],
                    x_bar_offset=0.25, text_dx=0.45, fontsize=8.0)
    add_yoy_bracket(ax, x25, s_b1_in[3][-3], x26, s_b1_in[3][-1], "+11.4%", COLORS["blue"],
                    x_bar_offset=0.25, text_dx=0.45, fontsize=8.0)
    ax.text(x26 + 0.45, 0.95, "-0.8%", color=COLORS["red"], fontsize=8.0, fontweight="bold", clip_on=False)
    save_chart(fig, "s7_b1_c")

    # Right chart: B2
    fig, ax = plt.subplots(figsize=(5.35, 3.80))
    fig.subplots_adjust(left=0.08, right=0.87, top=0.92, bottom=0.22)
    s_b2_out = build_split_series(ts, "b2_out")
    s_b2_in = build_split_series(ts, "b2_in")

    plot_split(ax, *s_b2_out, COLORS["red"], "^", ms=3.8, lw=1.4,
               label="Domestic Non-Major-IX Traffic [B2,Out]")
    plot_split(ax, *s_b2_in, COLORS["blue"], "s", ms=3.5, lw=1.4,
               label="Domestic Non-Major-IX Traffic [B2,In]")

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=5.3)
    ax.set_ylim(0, 25)
    ax.set_yticks(range(0, 26, 5))
    ax.text(-0.08, 1.02, "(Tbps)", transform=ax.transAxes, fontsize=8.0, color="#222222")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none", fontsize=6.8)

    ax.annotate("19.7", xy=(x25, s_b2_in[3][-3]), xytext=(x25 - 3.3, 19.6),
                fontsize=7.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("21.0", xy=(x25n, s_b2_in[3][-2]), xytext=(x25n - 2.9, 22.0),
                fontsize=7.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("24.1", xy=(x26, s_b2_in[3][-1]), xytext=(x26 - 2.7, 23.9),
                fontsize=7.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.annotate("2.9", xy=(x25, s_b2_out[3][-3]), xytext=(x25 - 2.9, 3.6),
                fontsize=7.5, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("3.3", xy=(x25n, s_b2_out[3][-2]), xytext=(x25n - 2.2, 4.9),
                fontsize=7.5, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("3.6", xy=(x26, s_b2_out[3][-1]), xytext=(x26 - 1.5, 5.9),
                fontsize=7.5, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.text(2016.2, 13.0, "B2,In (*2)(*3)", fontsize=8.0, fontweight="bold", color=COLORS["blue"])
    ax.text(2017.2, 2.7, "B2,Out (*2)(*3)", fontsize=8.0, fontweight="bold", color=COLORS["red"])

    add_yoy_bracket(ax, x25, s_b2_in[3][-3], x26, s_b2_in[3][-1], "+22.5%", COLORS["blue"],
                    x_bar_offset=0.25, text_dx=0.45, fontsize=8.2)
    add_yoy_bracket(ax, x25, s_b2_out[3][-3], x26, s_b2_out[3][-1], "+22.5%", COLORS["red"],
                    x_bar_offset=0.25, text_dx=0.45, fontsize=8.2)
    save_chart(fig, "s7_b2")


def make_slide8_b3(data):
    setup_rc()
    ts = data["timeseries"]
    fig, ax = plt.subplots(figsize=(10.2, 4.35))
    fig.subplots_adjust(left=0.07, right=0.95, top=0.92, bottom=0.19)

    s_out = build_split_series(ts, "b3_out")
    s_in = build_split_series(ts, "b3_in")

    plot_split(ax, *s_out, COLORS["red"], "^", ms=4.8, lw=1.6,
               label="Traffic Exchanged with Overseas ISPs [B3,Out]")
    plot_split(ax, *s_in, COLORS["blue"], "s", ms=4.5, lw=1.6,
               label="Traffic Exchanged with Overseas ISPs [B3,In]")

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=6.5)
    ax.set_ylim(0, 4.0)
    ax.set_yticks(np.arange(0, 4.01, 0.5))
    ax.text(-0.06, 1.02, "(Tbps)", transform=ax.transAxes, fontsize=8.5, color="#222222")
    ax.legend(loc="upper left", bbox_to_anchor=(0.04, 0.96), ncol=2,
              frameon=True, facecolor="white", edgecolor="none", fontsize=8.5)

    x25, x25n, x26 = s_in[2][-3], s_in[2][-2], s_in[2][-1]
    ax.annotate("3.0", xy=(x25, s_in[3][-3]), xytext=(x25 - 1.4, 3.45),
                fontsize=8.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#555", lw=0.7))
    ax.annotate("3.2", xy=(x25n, s_in[3][-2]), xytext=(x25n - 0.9, 3.62),
                fontsize=8.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#555", lw=0.7))
    ax.annotate("3.5", xy=(x26, s_in[3][-1]), xytext=(x26 - 0.5, 3.74),
                fontsize=8.6, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#555", lw=0.7))

    ax.annotate("1.04", xy=(x25, s_out[3][-3]), xytext=(x25 - 1.7, 1.24),
                fontsize=8.4, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#555", lw=0.7))
    ax.annotate("1.06", xy=(x25n, s_out[3][-2]), xytext=(x25n - 1.1, 1.32),
                fontsize=8.4, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#555", lw=0.7))
    ax.annotate("1.09", xy=(x26, s_out[3][-1]), xytext=(x26 - 0.6, 1.38),
                fontsize=8.4, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#555", lw=0.7))

    ax.text(2016.9, 2.30, "B3,In (*1)(*2)", fontsize=9.2, fontweight="bold", color=COLORS["blue"])
    ax.text(2020.9, 1.10, "B3,Out (*1)(*2)", fontsize=9.2, fontweight="bold", color=COLORS["red"])

    # Slanted YoY callout arrows matching 001088242.pdf page 9
    ax.annotate("", xy=(x26 + 0.15, s_in[3][-1] - 0.25), xytext=(x25 + 0.2, s_in[3][-3] - 0.25),
                arrowprops=dict(arrowstyle="-|>", color=COLORS["blue"], ls="--", lw=1.4, mutation_scale=11))
    ax.text(2025.2, 2.28, "+13.6%\nYoY", ha="center", va="center", fontsize=8.8, fontweight="bold", color=COLORS["blue"])

    ax.annotate("", xy=(x26 + 0.15, s_out[3][-1] - 0.12), xytext=(x25 + 0.1, s_out[3][-3] - 0.12),
                arrowprops=dict(arrowstyle="-|>", color=COLORS["red"], ls="--", lw=1.4, mutation_scale=11))
    ax.text(2025.5, 0.65, "+5.2%\nYoY", ha="center", va="center", fontsize=8.8, fontweight="bold", color=COLORS["red"])

    save_chart(fig, "s8_b3")


def make_slide9_fixed_mobile(data):
    setup_rc()
    ts = data["timeseries"]
    mob = data["mobile"]

    fig, ax = plt.subplots(figsize=(10.2, 4.45))
    fig.subplots_adjust(left=0.06, right=0.76, top=0.94, bottom=0.19)

    s_f_dl = build_split_series(ts, "total_out")
    s_f_ul = build_split_series(ts, "total_in")
    xm = np.array([to_decimal_year(r["year"], r["month"]) for r in mob])
    ym_dl = np.array([r["download_tbps"] for r in mob])
    ym_ul = np.array([r["upload_tbps"] for r in mob])

    plot_split(ax, *s_f_dl, COLORS["red"], "^", ms=4.5, lw=1.6)
    plot_split(ax, *s_f_ul, COLORS["blue"], "s", ms=4.0, lw=1.5)
    ax.plot(xm, ym_dl, color=COLORS["mobile_dl"], marker="s", markersize=3.2, linewidth=1.5, zorder=4)
    ax.plot(xm, ym_ul, color=COLORS["mobile_ul"], marker="D", markersize=2.8, linewidth=1.4, zorder=4)

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=6.5)
    ax.set_ylim(0, 60)
    ax.set_yticks(range(0, 61, 10))
    ax.text(-0.072, 1.02, "(Tbps)", transform=ax.transAxes, fontsize=8.5, color="#222222")

    x25, x25n, x26 = s_f_dl[2][-3], s_f_dl[2][-2], s_f_dl[2][-1]
    # Fixed DL labels
    ax.annotate("41.6", xy=(x25, s_f_dl[3][-3]), xytext=(x25 - 2.3, 43.0),
                fontsize=8.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("44.6", xy=(x25n, s_f_dl[3][-2]), xytext=(x25n - 2.1, 47.6),
                fontsize=8.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("48.0", xy=(x26, s_f_dl[3][-1]), xytext=(x26 - 1.8, 51.5),
                fontsize=8.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    # Mobile DL labels (Mar 2025=idx -5, Sep 2025=idx -3, Mar 2026=idx -1)
    ax.annotate("8.5", xy=(xm[-5], ym_dl[-5]), xytext=(xm[-5] - 2.0, 10.6),
                fontsize=8.0, color="#D9820B", fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))
    ax.annotate("9.5", xy=(xm[-3], ym_dl[-3]), xytext=(xm[-3] - 1.5, 12.2),
                fontsize=8.0, color="#D9820B", fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))
    ax.annotate("10.2", xy=(xm[-1], ym_dl[-1]), xytext=(xm[-1] - 0.9, 13.6),
                fontsize=8.0, color="#D9820B", fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))
    ax.text(2023.4, 17.5, "+20.6% YoY", fontsize=8.0, fontweight="bold", color="#D9820B",
            bbox=dict(boxstyle="square,pad=0.2", fc="#FFF7DC", ec="none"))

    # Fixed UL labels
    ax.annotate("4.5", xy=(x25, s_f_ul[3][-3]), xytext=(x25 - 0.6, 6.2),
                fontsize=7.8, color=COLORS["blue"], fontweight="bold")
    ax.annotate("4.9", xy=(x25n, s_f_ul[3][-2]), xytext=(x25n - 0.2, 6.7),
                fontsize=7.8, color=COLORS["blue"], fontweight="bold")
    ax.annotate("5.2", xy=(x26, s_f_ul[3][-1]), xytext=(x26 + 0.3, 6.4),
                fontsize=7.8, color=COLORS["blue"], fontweight="bold")

    # Mobile UL labels
    ax.text(xm[-5] - 1.4, 2.0, "0.83", fontsize=7.4, color=COLORS["mobile_ul"], fontweight="bold")
    ax.text(xm[-3] - 0.3, 2.0, "0.90", fontsize=7.4, color=COLORS["mobile_ul"], fontweight="bold")
    ax.text(xm[-1] + 0.35, 1.5, "0.92", fontsize=7.4, color=COLORS["mobile_ul"], fontweight="bold")

    # YoY brackets
    add_yoy_bracket(ax, x25, s_f_dl[3][-3], x26, s_f_dl[3][-1], "+15.5%", COLORS["red"],
                    x_bar_offset=0.25, text_dx=0.40, fontsize=8.5)
    add_yoy_bracket(ax, x25, s_f_ul[3][-3], x26, s_f_ul[3][-1], "+15.1%", COLORS["blue"],
                    x_bar_offset=0.25, text_dx=0.45, text_dy=-1.0, fontsize=8.2)
    ax.annotate("", xy=(x26 + 0.85, 2.3), xytext=(x26 + 0.85, 0.2),
                arrowprops=dict(arrowstyle="-|>", color=COLORS["mobile_ul"], lw=1.4, mutation_scale=10),
                annotation_clip=False)
    ax.text(x26 + 1.05, 0.7, "+10.4%", color=COLORS["mobile_ul"], fontsize=8.2, fontweight="bold", clip_on=False)

    # Right-side series descriptions
    ax.annotate(
        "Japan Fixed Broadband\nSubscriber Download Traffic\n(*3)(*5)(*7)\n48.0 Tbps (Est.)",
        xy=(x26, s_f_dl[3][-1]), xytext=(2030.2, 51.0),
        ha="center", va="center", fontsize=8.2, fontweight="bold", color=COLORS["red"],
        arrowprops=dict(arrowstyle="->", color=COLORS["red"], ls="--", lw=1.0),
        annotation_clip=False,
    )
    ax.annotate(
        "Japan Mobile\nDownload Traffic (*4)\n10.2 Tbps",
        xy=(xm[-1], ym_dl[-1]), xytext=(2030.2, 28.5),
        ha="center", va="center", fontsize=8.2, fontweight="bold", color="#D9820B",
        arrowprops=dict(arrowstyle="->", color="#D9820B", lw=1.1, connectionstyle="arc3,rad=0.08"),
        annotation_clip=False,
    )
    ax.annotate(
        "Japan Fixed Broadband\nSubscriber Upload Traffic\n(*3)(*5)(*6)(*7)\n5.2 Tbps (Est.)",
        xy=(x26, s_f_ul[3][-1]), xytext=(2030.2, 13.8),
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=COLORS["blue"],
        arrowprops=dict(arrowstyle="->", color=COLORS["blue"], ls="--", lw=1.0, connectionstyle="arc3,rad=-0.06"),
        annotation_clip=False,
    )
    ax.annotate(
        "Japan Mobile\nUpload Traffic (*4)\n0.9 Tbps",
        xy=(xm[-1], ym_ul[-1]), xytext=(2030.2, -5.5),
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=COLORS["mobile_ul"],
        arrowprops=dict(arrowstyle="->", color=COLORS["mobile_ul"], lw=1.1, connectionstyle="arc3,rad=-0.12"),
        annotation_clip=False,
    )

    save_chart(fig, "s9_fixed_mobile")


def main():
    data = load_data()
    make_slide7_b1_b2(data)
    make_slide8_b3(data)
    make_slide9_fixed_mobile(data)


if __name__ == "__main__":
    main()
