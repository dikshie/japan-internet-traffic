#!/usr/bin/env python3
"""Generate high-DPI PNG and SVG charts for Slides 2, 3, and 4."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from chart_style import (
    COLORS, setup_rc, load_data, to_decimal_year,
    build_split_series, plot_split, style_time_axis,
    add_yoy_bracket, save_chart,
)


def make_slide2_linear(data):
    setup_rc()
    ts = data["timeseries"]
    fig, ax = plt.subplots(figsize=(10.2, 4.45))
    fig.subplots_adjust(left=0.06, right=0.73, top=0.94, bottom=0.19)

    s_tot_dl = build_split_series(ts, "total_out")
    s_a1_dl = build_split_series(ts, "a1_out")
    s_tot_ul = build_split_series(ts, "total_in")
    s_a1_ul = build_split_series(ts, "a1_in")

    plot_split(ax, *s_tot_dl, COLORS["red"], "^", ms=4.8, lw=1.7)
    plot_split(ax, *s_a1_dl, COLORS["orange"], "o", ms=4.5, lw=1.6)
    plot_split(ax, *s_tot_ul, COLORS["blue"], "s", ms=4.3, lw=1.6)
    plot_split(ax, *s_a1_ul, COLORS["brown"], "D", ms=4.0, lw=1.5)

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=6.5)
    ax.set_ylim(0, 60)
    ax.set_yticks(range(0, 61, 10))
    ax.text(-0.055, 1.01, "(Tbps)", transform=ax.transAxes, fontsize=8.5, ha="left", va="bottom", color="#222222")

    # Last 3 points: 2025-05, 2025-11, 2026-05
    x25, x25n, x26 = s_tot_dl[2][-3], s_tot_dl[2][-2], s_tot_dl[2][-1]
    # Value labels with clean leader lines matching 001088242.pdf
    # Total DL
    ax.annotate("41.6", xy=(x25, s_tot_dl[3][-3]), xytext=(x25 - 1.9, 43.2),
                fontsize=8.5, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#444", lw=0.7))
    ax.annotate("44.6", xy=(x25n, s_tot_dl[3][-2]), xytext=(x25n - 1.8, 48.0),
                fontsize=8.5, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#444", lw=0.7))
    ax.annotate("48.0", xy=(x26, s_tot_dl[3][-1]), xytext=(x26 - 1.8, 52.8),
                fontsize=8.5, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#444", lw=0.7))

    # A1 Out
    ax.annotate("23.2", xy=(x25, s_a1_dl[3][-3]), xytext=(x25 - 2.3, 23.0),
                fontsize=8.2, color=COLORS["orange"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))
    ax.annotate("24.8", xy=(x25n, s_a1_dl[3][-2]), xytext=(x25n - 1.7, 27.6),
                fontsize=8.2, color=COLORS["orange"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))
    ax.annotate("26.5", xy=(x26, s_a1_dl[3][-1]), xytext=(x26 - 1.4, 31.8),
                fontsize=8.2, color=COLORS["orange"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))

    # Total UL
    ax.annotate("4.5", xy=(x25, s_tot_ul[3][-3]), xytext=(x25 - 0.8, 7.6),
                fontsize=8.0, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#444", lw=0.7))
    ax.annotate("4.9", xy=(x25n, s_tot_ul[3][-2]), xytext=(x25n - 0.4, 8.2),
                fontsize=8.0, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#444", lw=0.7))
    ax.annotate("5.2", xy=(x26, s_tot_ul[3][-1]), xytext=(x26 + 0.5, 7.3),
                fontsize=8.0, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#444", lw=0.7))

    # A1 In
    ax.annotate("2.5", xy=(x25, s_a1_ul[3][-3]), xytext=(x25 - 2.1, 0.8),
                fontsize=7.8, color=COLORS["brown"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("2.7", xy=(x25n, s_a1_ul[3][-2]), xytext=(x25n - 1.1, 0.8),
                fontsize=7.8, color=COLORS["brown"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("2.9", xy=(x26, s_a1_ul[3][-1]), xytext=(x26 - 0.1, 0.7),
                fontsize=7.8, color=COLORS["brown"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    # YoY growth arrows
    add_yoy_bracket(ax, x25, s_tot_dl[3][-3], x26, s_tot_dl[3][-1], "+15.5%", COLORS["red"],
                    x_bar_offset=0.22, text_dx=0.35, fontsize=8.8)
    add_yoy_bracket(ax, x25, s_a1_dl[3][-3], x26, s_a1_dl[3][-1], "+14.2%", COLORS["orange"],
                    x_bar_offset=0.22, text_dx=0.35, fontsize=8.5)
    add_yoy_bracket(ax, x25, s_tot_ul[3][-3], x26, s_tot_ul[3][-1], "", COLORS["blue"],
                    x_bar_offset=0.22, text_dx=0.35, fontsize=8.2)
    ax.text(x25 - 1.2, 10.6, "+15.1%", color=COLORS["blue"], fontsize=8.5, fontweight="bold")
    add_yoy_bracket(ax, x25, s_a1_ul[3][-3], x26, s_a1_ul[3][-1], "+13.9%", COLORS["brown"],
                    x_bar_offset=0.22, text_dx=0.32, text_dy=1.6, fontsize=8.1)

    # Right-side callout cards (in figure coordinates)
    ax.annotate(
        "Estimated Fixed Broadband\nSubscriber Download Traffic\n(*3)(*4)(*6)\n48.0 Tbps (Est.)",
        xy=(x26, s_tot_dl[3][-1]), xytext=(2029.8, 52.0),
        ha="center", va="center", fontsize=8.6, fontweight="bold", color="#B71C1C",
        bbox=dict(boxstyle="round,pad=0.55", fc="#FFF799", ec="#7A7A00", lw=1.2),
        arrowprops=dict(arrowstyle="->", color="#7A7A00", lw=1.3, connectionstyle="arc3,rad=0.05"),
        annotation_clip=False,
    )
    ax.annotate(
        "Cooperative ISPs'\nFixed Broadband Subscriber\nDownload Traffic [A1,Out](*3)(*4)(*6)",
        xy=(x26, s_a1_dl[3][-1]), xytext=(2029.8, 34.0),
        ha="center", va="center", fontsize=8.0, fontweight="bold", color="#D97706",
        arrowprops=dict(arrowstyle="->", color="#D97706", lw=1.1, connectionstyle="arc3,rad=-0.06"),
        annotation_clip=False,
    )
    ax.annotate(
        "Estimated Fixed Broadband\nSubscriber Upload Traffic\n(*3)(*4)(*5)(*6)\n5.2 Tbps (Est.)",
        xy=(x26, s_tot_ul[3][-1]), xytext=(2029.8, 17.5),
        ha="center", va="center", fontsize=8.5, fontweight="bold", color="#155E75",
        bbox=dict(boxstyle="round,pad=0.55", fc="#E8FBA0", ec="#3F7A1C", lw=1.2),
        arrowprops=dict(arrowstyle="->", color="#3F7A1C", lw=1.3, connectionstyle="arc3,rad=-0.08"),
        annotation_clip=False,
    )
    ax.annotate(
        "Cooperative ISPs'\nFixed Broadband Subscriber\nUpload Traffic [A1,In](*3)(*4)(*5)(*6)",
        xy=(x26, s_a1_ul[3][-1]), xytext=(2029.8, 1.8),
        ha="center", va="center", fontsize=7.8, fontweight="bold", color=COLORS["brown"],
        arrowprops=dict(arrowstyle="->", color=COLORS["brown"], lw=1.1, connectionstyle="arc3,rad=-0.05"),
        annotation_clip=False,
    )

    save_chart(fig, "s2_total_linear")


def make_slide3_semilog(data):
    setup_rc()
    ts = data["timeseries"]
    fig, ax = plt.subplots(figsize=(10.2, 4.45))
    fig.subplots_adjust(left=0.07, right=0.73, top=0.94, bottom=0.19)

    s_tot_dl = build_split_series(ts, "total_out")
    s_a1_dl = build_split_series(ts, "a1_out")
    s_tot_ul = build_split_series(ts, "total_in")
    s_a1_ul = build_split_series(ts, "a1_in")

    plot_split(ax, *s_tot_dl, COLORS["red"], "^", ms=4.6, lw=1.6)
    plot_split(ax, *s_a1_dl, COLORS["orange"], "o", ms=4.3, lw=1.5)
    plot_split(ax, *s_tot_ul, COLORS["blue"], "s", ms=4.1, lw=1.5)
    plot_split(ax, *s_a1_ul, COLORS["brown"], "D", ms=3.8, lw=1.4)

    # Exponential reference trendlines (straight lines on semi-log axis)
    x_line = np.linspace(2004.7, 2026.5, 50)
    for (x1, y1, x2, y2), col in [
        (s_tot_dl, "#333333"),
        (s_a1_dl, "#888888"),
        (s_tot_ul, "#4A7BB7"),
    ]:
        x_all = np.concatenate([x1, x2])
        y_all = np.concatenate([y1, y2])
        slope, intercept = np.polyfit(x_all, np.log10(y_all), 1)
        ax.plot(x_line, 10 ** (slope * x_line + intercept), linestyle="--",
                color=col, linewidth=0.95, alpha=0.75, zorder=2)

    ax.set_yscale("log")
    ax.set_ylim(0.01, 100.0)
    ax.set_yticks([0.01, 0.1, 1.0, 10.0, 100.0])
    ax.set_yticklabels(["0.01", "0.1", "1.0", "10.0", "100.0"])
    ax.yaxis.grid(True, which="major", linestyle="--", color="#888888", linewidth=0.65)
    ax.yaxis.grid(False, which="minor")
    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=6.5)
    ax.text(-0.065, 1.01, "(Tbps)", transform=ax.transAxes, fontsize=8.5, ha="left", va="bottom", color="#222222")

    x25, x25n, x26 = s_tot_dl[2][-3], s_tot_dl[2][-2], s_tot_dl[2][-1]
    # Last 3 values
    ax.annotate("41.6", xy=(x25, s_tot_dl[3][-3]), xytext=(x25 - 1.6, 63),
                fontsize=8.0, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("44.6", xy=(x25n, s_tot_dl[3][-2]), xytext=(x25n - 1.3, 66),
                fontsize=8.0, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("48.0", xy=(x26, s_tot_dl[3][-1]), xytext=(x26 - 0.2, 78),
                fontsize=8.0, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.annotate("23.2", xy=(x25, s_a1_dl[3][-3]), xytext=(x25 - 2.3, 11.2),
                fontsize=7.8, color=COLORS["orange"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))
    ax.annotate("24.8", xy=(x25n, s_a1_dl[3][-2]), xytext=(x25n - 1.4, 11.2),
                fontsize=7.8, color=COLORS["orange"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))
    ax.annotate("26.5", xy=(x26, s_a1_dl[3][-1]), xytext=(x26 - 0.5, 14.5),
                fontsize=7.8, color=COLORS["orange"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))

    ax.annotate("4.5", xy=(x25, s_tot_ul[3][-3]), xytext=(x25 - 1.5, 7.2),
                fontsize=7.8, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("4.9", xy=(x25n, s_tot_ul[3][-2]), xytext=(x25n - 0.8, 7.6),
                fontsize=7.8, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))
    ax.annotate("5.2", xy=(x26, s_tot_ul[3][-1]), xytext=(x26 - 0.3, 8.8),
                fontsize=7.8, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.6))

    ax.annotate("2.5", xy=(x25, s_a1_ul[3][-3]), xytext=(x25 - 2.0, 1.30),
                fontsize=7.6, color=COLORS["brown"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))
    ax.annotate("2.7", xy=(x25n, s_a1_ul[3][-2]), xytext=(x25n - 1.1, 1.25),
                fontsize=7.6, color=COLORS["brown"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))
    ax.annotate("2.9", xy=(x26, s_a1_ul[3][-1]), xytext=(x26 - 0.4, 1.75),
                fontsize=7.6, color=COLORS["brown"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#888", lw=0.6))

    # Right-side callout cards
    ax.annotate(
        "Estimated Fixed Broadband\nSubscriber Download Traffic\n(*3)(*4)(*6)\n48.0 Tbps (Est.)",
        xy=(x26, s_tot_dl[3][-1]), xytext=(2029.8, 42.0),
        ha="center", va="center", fontsize=8.5, fontweight="bold", color="#B71C1C",
        bbox=dict(boxstyle="round,pad=0.55", fc="#FFF799", ec="#7A7A00", lw=1.2),
        arrowprops=dict(arrowstyle="->", color="#7A7A00", lw=1.3),
        annotation_clip=False,
    )
    ax.annotate(
        "Cooperative ISPs'\nFixed Broadband Subscriber\nDownload Traffic [A1,Out](*3)(*4)(*6)",
        xy=(x26, s_a1_dl[3][-1]), xytext=(2029.8, 6.2),
        ha="center", va="center", fontsize=7.9, fontweight="bold", color="#D97706",
        arrowprops=dict(arrowstyle="->", color="#D97706", lw=1.1, connectionstyle="arc3,rad=-0.1"),
        annotation_clip=False,
    )
    ax.annotate(
        "Estimated Fixed Broadband\nSubscriber Upload Traffic\n(*3)(*4)(*5)(*6)\n5.2 Tbps (Est.)",
        xy=(x26, s_tot_ul[3][-1]), xytext=(2029.8, 0.72),
        ha="center", va="center", fontsize=8.4, fontweight="bold", color="#155E75",
        bbox=dict(boxstyle="round,pad=0.55", fc="#E8FBA0", ec="#3F7A1C", lw=1.2),
        arrowprops=dict(arrowstyle="->", color="#3F7A1C", lw=1.3, connectionstyle="arc3,rad=-0.08"),
        annotation_clip=False,
    )
    ax.annotate(
        "Cooperative ISPs'\nFixed Broadband Subscriber\nUpload Traffic [A1,In](*3)(*4)(*5)(*6)",
        xy=(x26, s_a1_ul[3][-1]), xytext=(2029.8, 0.08),
        ha="center", va="center", fontsize=7.8, fontweight="bold", color=COLORS["brown"],
        arrowprops=dict(arrowstyle="->", color=COLORS["brown"], lw=1.1, connectionstyle="arc3,rad=-0.12"),
        annotation_clip=False,
    )

    save_chart(fig, "s3_total_semilog")


def make_slide4_per_sub(data):
    setup_rc()
    ts = data["timeseries"]
    fig, ax = plt.subplots(figsize=(10.2, 4.45))
    fig.subplots_adjust(left=0.07, right=0.67, top=0.92, bottom=0.20)

    s_dl = build_split_series(ts, "per_sub_out", scale=1.0)
    s_ul = build_split_series(ts, "per_sub_in", scale=1.0)
    x_sub = np.array([to_decimal_year(r["year"], r["month"]) for r in ts if r["subscriptions_k"] is not None])
    y_sub = np.array([r["subscriptions_k"] / 1000.0 for r in ts if r["subscriptions_k"] is not None])

    plot_split(ax, *s_dl, COLORS["red"], "^", ms=4.5, lw=1.6)
    plot_split(ax, *s_ul, COLORS["blue"], "s", ms=4.0, lw=1.5)

    style_time_axis(ax, xmin=2004.15, xmax=2026.75, fontsize=6.4)
    ax.set_ylim(0, 1200)
    ax.set_yticks(range(0, 1201, 200))
    ax.set_yticklabels(["0", "200", "400", "600", "800", "1,000", "1,200"])
    ax.text(-0.075, 1.02, "(kbps/sub.)", transform=ax.transAxes, fontsize=8.3, ha="left", va="bottom", color="#222222")

    # Right axis: subscriptions in millions
    ax2 = ax.twinx()
    ax2.plot(x_sub, y_sub, color="#16A34A", linewidth=3.4, zorder=3)
    ax2.plot(x_sub, y_sub, color="#111111", linestyle="None", marker="+", markersize=4.5, markeredgewidth=1.0, zorder=4)
    ax2.set_ylim(0, 50)
    ax2.set_yticks(range(0, 51, 5))
    ax2.grid(False)
    ax2.tick_params(axis="y", labelsize=8.3, length=0, colors="#222222")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_color("#888888")
    ax2.text(1.01, 1.02, "(Million subs.)", transform=ax2.transAxes, fontsize=8.3, ha="left", va="bottom", color="#222222")

    # Subscriptions badge inside plot
    ax2.annotate(
        "(Ref.) Fixed Broadband\nSubscriptions in Japan\n(+ = linear interpolation est.)",
        xy=(2010.8, 34.5), xytext=(2009.5, 44.5),
        ha="center", va="center", fontsize=8.0, fontweight="bold", color="#15803D",
        bbox=dict(boxstyle="square,pad=0.45", fc="#E8F8E8", ec="#16A34A", ls="--", lw=1.1),
        arrowprops=dict(arrowstyle="->", color="#15803D", ls="--", lw=1.2),
    )
    ax2.text(x_sub[-1] + 0.35, y_sub[-1] - 0.3, "47.4", fontsize=8.2, fontweight="bold", color="#111111", va="center")

    # Data labels for last 3 points (DL & UL)
    x25, x25n, x26 = s_dl[2][-3], s_dl[2][-2], s_dl[2][-1]
    ax.annotate("882.7", xy=(x25, s_dl[3][-3]), xytext=(x25 - 3.3, 882),
                fontsize=8.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))
    ax.annotate("938.3", xy=(x25n, s_dl[3][-2]), xytext=(x25n - 2.9, 965),
                fontsize=8.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))
    ax.annotate("1,012.3", xy=(x26, s_dl[3][-1]), xytext=(x26 - 2.8, 1055),
                fontsize=8.2, color=COLORS["red"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))

    ax.annotate("96.4", xy=(x25, s_ul[3][-3]), xytext=(x25 - 3.3, 125),
                fontsize=8.0, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))
    ax.annotate("103.2", xy=(x25n, s_ul[3][-2]), xytext=(x25n - 2.5, 175),
                fontsize=8.0, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))
    ax.annotate("110.3", xy=(x26, s_ul[3][-1]), xytext=(x26 - 2.2, 245),
                fontsize=8.0, color=COLORS["blue"], fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#666", lw=0.7))

    # YoY brackets
    add_yoy_bracket(ax, x25, s_dl[3][-3], x26, s_dl[3][-1], "+14.7%", COLORS["red"],
                    x_bar_offset=0.22, text_dx=0.72, text_dy=-15, fontsize=8.4)
    ax.plot([x25, x26 + 0.25], [s_ul[3][-3], s_ul[3][-3]], color=COLORS["blue"], ls="--", lw=1.0, clip_on=False)
    ax.text(x25 - 1.5, 35, "+14.4%", color=COLORS["blue"], fontsize=8.4, fontweight="bold")

    # Right-side callouts & formula (axis fraction coordinates so placement is clean)
    ax.annotate(
        "Download Traffic per\nFixed Broadband Subscription\n(Est.)(*3)(*4)(*6)",
        xy=(x26, s_dl[3][-1]), xytext=(2032.3, 1060),
        ha="center", va="center", fontsize=8.3, fontweight="bold", color="#B71C1C",
        bbox=dict(boxstyle="square,pad=0.5", fc="#FDE8E8", ec="#D9534F", ls="--", lw=1.1),
        arrowprops=dict(arrowstyle="->", color="#D9534F", ls="--", lw=1.2),
        annotation_clip=False,
    )

    # Formula box
    fig.text(
        0.793, 0.54,
        "Traffic per\nSubscription =\n(Estimated)",
        ha="right", va="center", fontsize=7.4, fontweight="bold", color="#222222",
        bbox=dict(boxstyle="square,pad=0.38", fc="#FFFFFF", ec="#444444", ls="--", lw=1.0),
    )
    fig.text(0.892, 0.575, "Est. Fixed BB Subscriber Traffic", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#222222")
    fig.text(0.892, 0.545, "────────────────────────────", ha="center", va="center", fontsize=6.4, color="#222222")
    fig.text(0.892, 0.520, "Fixed BB Subscriptions\n(linear interpolation est.)", ha="center", va="top", fontsize=6.9, color="#222222")

    ax.annotate(
        "Upload Traffic per\nFixed Broadband Subscription\n(Est.)(*3)(*4)(*5)(*6)",
        xy=(x26, s_ul[3][-1]), xytext=(2032.3, 250),
        ha="center", va="center", fontsize=8.1, fontweight="bold", color="#1D4ED8",
        bbox=dict(boxstyle="square,pad=0.5", fc="#E8F1FD", ec="#2563EB", ls="--", lw=1.1),
        arrowprops=dict(arrowstyle="->", color="#2563EB", ls="--", lw=1.2),
        annotation_clip=False,
    )

    save_chart(fig, "s4_per_sub")


def main():
    data = load_data()
    make_slide2_linear(data)
    make_slide3_semilog(data)
    make_slide4_per_sub(data)


if __name__ == "__main__":
    main()
