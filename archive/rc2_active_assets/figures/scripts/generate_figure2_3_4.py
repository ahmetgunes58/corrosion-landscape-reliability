#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate final CLR Figures 2, 3, 4 and S1 from bundled CSV inputs."""

from pathlib import Path
import html
import re
import textwrap

import cairosvg
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import pandas as pd
from rdkit import Chem
from rdkit.Chem import Draw, rdDepictor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT
for sub in ["png", "pdf", "svg"]:
    (OUT / sub).mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------------------------
# Generate final Figure 2, Figure 3, Figure 4, and Figure S1.
# ----------------------------------------------------------------------
C = {
    "ink": "#1F2937",
    "muted": "#5B6472",
    "line": "#CBD5E1",
    "panel": "#F7F9FC",
    "panel2": "#EEF2F6",
    "navy": "#355C7D",
    "navy_soft": "#E7EEF7",
    "teal": "#2A9D8F",
    "teal_soft": "#DFF3EE",
    "gold": "#D89B00",
    "gold_soft": "#FDEBD3",
    "rose": "#C8553D",
    "rose_soft": "#F9E1DD",
    "blue": "#3B82B6",
}

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "axes.titlesize": 13.5,
        "axes.labelsize": 11.5,
        "xtick.labelsize": 10.5,
        "ytick.labelsize": 10.5,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    }
)

def svg_text(x, y, value, size=20, weight="normal", anchor="start", fill=None):
    fill = fill or C["ink"]
    return (
        f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
        f'fill="{fill}">{html.escape(str(value))}</text>'
    )

def svg_multiline(x, y, lines, size=18, line_height=25, weight="normal", fill=None):
    fill = fill or C["ink"]
    parts = [
        f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial" '
        f'font-size="{size}" font-weight="{weight}" fill="{fill}">'
    ]
    for index, line in enumerate(lines):
        dy = 0 if index == 0 else line_height
        parts.append(f'<tspan x="{x}" dy="{dy}">{html.escape(str(line))}</tspan>')
    parts.append("</text>")
    return "".join(parts)

def save_svg(svg_text_value, stem, width, height):
    (OUT / "svg" / f"{stem}.svg").write_text(svg_text_value, encoding="utf-8")
    cairosvg.svg2pdf(
        bytestring=svg_text_value.encode(),
        write_to=str(OUT / "pdf" / f"{stem}.pdf"),
    )
    cairosvg.svg2png(
        bytestring=svg_text_value.encode(),
        write_to=str(OUT / "png" / f"{stem}.png"),
        output_width=width,
        output_height=height,
    )

# Figure 2
workflow = pd.read_csv(OUT / "source_data/figure2_workflow.csv", encoding="utf-8-sig")
W2, H2 = 1800, 760
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}">',
    '<rect width="100%" height="100%" fill="white"/>',
]
card_x = [35, 475, 915, 1355]
header_colors = [C["navy"], C["gold"], C["teal"], C["blue"]]
titles = [
    "Condition-matched corpus",
    "Experimental target",
    "Descriptor audit",
    "Reliability output",
]
bullets = [
    ["7 source series", "27 compounds", "45 eligible pairs", "No cross-source IE pooling"],
    ["Higher source-reported IE", "Evidence tiers A–D", "A/B/C/D = 9/1/13/22", "Uncertainty stated explicitly"],
    ["Neutral primary; protonated exploratory", "Primitive score", "Four family-balanced axes", "Series is the cluster unit"],
    ["Equal-series summaries", "Whole-series resampling", "LOSO and |ΔIE| sensitivity", "Bounded MC02; Fe layers excluded"],
]
for i, x in enumerate(card_x):
    parts.append(
        f'<rect x="{x}" y="45" width="410" height="610" rx="22" '
        f'fill="white" stroke="{C["line"]}" stroke-width="2"/>'
    )
    parts.append(
        f'<rect x="{x}" y="45" width="410" height="78" rx="22" '
        f'fill="{header_colors[i]}" stroke="none"/>'
    )
    parts.append(
        f'<rect x="{x}" y="100" width="410" height="23" '
        f'fill="{header_colors[i]}" stroke="none"/>'
    )
    parts.append(f'<circle cx="{x+36}" cy="84" r="18" fill="white"/>')
    parts.append(svg_text(x + 36, 91, str(i + 1), 18, "bold", "middle", header_colors[i]))
    parts.append(svg_text(x + 65, 92, f"{chr(65+i)}  {titles[i]}", 19, "bold", fill="white"))

    for j, line in enumerate(bullets[i]):
        yy = 205 + j * 105
        parts.append(f'<circle cx="{x+42}" cy="{yy-7}" r="5" fill="{header_colors[i]}"/>')
        wrapped = textwrap.wrap(line, width=31, break_long_words=False)
        parts.append(svg_multiline(x + 62, yy, wrapped, size=17, line_height=23))

    if i < 3:
        arrow_y = 350
        parts.append(
            f'<line x1="{x+410}" y1="{arrow_y}" x2="{x+440}" y2="{arrow_y}" '
            f'stroke="{C["muted"]}" stroke-width="4"/>'
        )
        parts.append(
            f'<polygon points="{x+440},{arrow_y} {x+423},{arrow_y-11} '
            f'{x+423},{arrow_y+11}" fill="{C["muted"]}"/>'
        )

parts.append(
    f'<rect x="110" y="690" width="1580" height="48" rx="14" '
    f'fill="{C["panel2"]}" stroke="{C["line"]}"/>'
)
parts.append(
    svg_text(
        900,
        720,
        "Local concordance audit — not a global predictive QSAR or a surface-mechanism study.",
        18,
        "bold",
        "middle",
    )
)
parts.append("</svg>")
save_svg("".join(parts), "Figure2_audit_workflow_FINAL", 3600, 1520)

# Figure 3
summary = pd.read_csv(OUT / "source_data/figure3_summary.csv")
series = pd.read_csv(OUT / "source_data/figure3_series.csv")

fig = plt.figure(figsize=(15.5, 5.8), dpi=300)
grid = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.15], wspace=0.28)
ax1 = fig.add_subplot(grid[0, 0])
ax2 = fig.add_subplot(grid[0, 1])

bar_colors = [C["line"], C["line"], C["navy"], C["teal"]]
bars = ax1.bar(
    np.arange(len(summary)),
    summary["score"],
    color=bar_colors,
    edgecolor=C["ink"],
    linewidth=1.0,
)
ax1.axhline(0.5, color=C["muted"], linewidth=1.3, linestyle=(0, (4, 3)))
ax1.text(3.47, 0.504, "0.5 reference", ha="right", va="bottom", fontsize=9.5, color=C["muted"])
ax1.set_ylim(0.35, 0.72)
ax1.set_ylabel("Directional concordance score")
ax1.set_xticks(np.arange(len(summary)))
ax1.set_xticklabels(
    ["Pooled\nraw-9", "Equal-series\nraw-9", "Equal-series\nprimitive", "A10-adjusted\nprimitive"]
)
ax1.set_title("A  Legacy and audited neutral summaries", loc="left", fontweight="bold")
for bar, value in zip(bars, summary["score"]):
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        value + 0.010,
        f"{value:.3f}",
        ha="center",
        va="bottom",
        fontsize=10.8,
        fontweight="bold",
        color=C["ink"],
    )
ax1.plot([], [], color=C["line"], linewidth=9, label="Legacy raw-9 summaries")
ax1.plot([], [], color=C["navy"], linewidth=9, label="Retained primitive summaries")
ax1.legend(frameon=False, loc="upper left", fontsize=9.5)
ax1.grid(axis="y", color=C["panel2"], linewidth=0.9)
ax1.set_axisbelow(True)
for spine in ["top", "right"]:
    ax1.spines[spine].set_visible(False)

pivot = series.pivot(index="series_id", columns="profile_code", values="series_overall_score")
pivot = pivot[["A0", "A10"]].reset_index()
pivot["series"] = pivot["series_id"].str.replace("S_", "", regex=False)
pivot = pivot.sort_values("A0", ascending=False).reset_index(drop=True)
y = np.arange(len(pivot))
for i, row in pivot.iterrows():
    ax2.plot(
        [row["A0"], row["A10"]],
        [i, i],
        color=C["line"],
        linewidth=3,
        solid_capstyle="round",
        zorder=1,
    )
ax2.scatter(
    pivot["A0"], y, s=85, color=C["navy"], edgecolor="white", linewidth=0.8,
    label="A0 no tie margin", zorder=3
)
ax2.scatter(
    pivot["A10"], y, s=85, marker="s", color=C["gold"], edgecolor="white",
    linewidth=0.8, label="A10 neutral-credit", zorder=3
)
ax2.axvline(0.5, color=C["muted"], linewidth=1.3, linestyle=(0, (4, 3)))
ax2.set_xlim(0.25, 0.85)
ax2.set_yticks(y)
ax2.set_yticklabels(pivot["series"])
ax2.invert_yaxis()
ax2.set_xlabel("Series-level primitive score")
ax2.set_title("B  Series heterogeneity after tie handling", loc="left", fontweight="bold")
ax2.legend(frameon=False, loc="upper left", fontsize=9.5)
ax2.grid(axis="x", color=C["panel2"], linewidth=0.9)
ax2.set_axisbelow(True)
for spine in ["top", "right"]:
    ax2.spines[spine].set_visible(False)

fig.subplots_adjust(left=0.065, right=0.985, top=0.92, bottom=0.19, wspace=0.30)
for ext in ["png", "pdf", "svg"]:
    fig.savefig(OUT / ext / f"Figure3_naive_vs_audited_FINAL.{ext}", dpi=400, bbox_inches="tight")
plt.close(fig)

# Figure 4
sensitivity = pd.read_csv(OUT / "source_data/figure4_sensitivity.csv")
profiles = ["A0", "A1", "A5", "A10"]
tie_counts = {"A0": "0/810", "A1": "59/810", "A5": "154/810", "A10": "274/810"}

fig = plt.figure(figsize=(15.5, 5.8), dpi=300)
grid = fig.add_gridspec(1, 2, wspace=0.25)
ax1 = fig.add_subplot(grid[0, 0])
ax2 = fig.add_subplot(grid[0, 1])

for endpoint_name, label, color, marker in [
    ("primitive_score", "Primitive (primary)", C["navy"], "o"),
    ("family_balanced_score", "Family-balanced (secondary)", C["gold"], "s"),
]:
    subset = sensitivity[sensitivity["endpoint"] == endpoint_name].set_index("profile_code").loc[profiles]
    x = np.arange(len(profiles))
    ax1.plot(
        x, subset["equal_series_overall_score"], marker=marker, markersize=7,
        linewidth=2.4, color=color, label=label
    )
    ax2.plot(
        x, subset["upper_minus_lower_contrast"], marker=marker, markersize=7,
        linewidth=2.4, color=color, label=label.split(" (")[0]
    )

xlabels = [f"{profile}\n{tie_counts[profile]} ties" for profile in profiles]
ax1.axhline(0.5, color=C["muted"], linewidth=1.3, linestyle=(0, (4, 3)))
ax1.set_ylim(0.48, 0.63)
ax1.set_xticks(np.arange(len(profiles)))
ax1.set_xticklabels(xlabels)
ax1.set_ylabel("Equal-series score")
ax1.set_title("A  Overall neutral scores", loc="left", fontweight="bold")
ax1.legend(frameon=False, loc="upper right", fontsize=9.5)
ax1.grid(axis="y", color=C["panel2"], linewidth=0.9)
ax1.set_axisbelow(True)
for spine in ["top", "right"]:
    ax1.spines[spine].set_visible(False)

ax2.axhline(0, color=C["muted"], linewidth=1.2)
ax2.set_ylim(-0.06, 0.12)
ax2.set_xticks(np.arange(len(profiles)))
ax2.set_xticklabels(xlabels)
ax2.set_ylabel("Upper-minus-lower contrast")
ax2.set_title("B  Exploratory contrast sensitivity", loc="left", fontweight="bold")
ax2.legend(frameon=False, loc="upper right", fontsize=9.5)
ax2.grid(axis="y", color=C["panel2"], linewidth=0.9)
ax2.set_axisbelow(True)
for spine in ["top", "right"]:
    ax2.spines[spine].set_visible(False)

fig.subplots_adjust(left=0.065, right=0.985, top=0.92, bottom=0.20, wspace=0.27)
for ext in ["png", "pdf", "svg"]:
    fig.savefig(OUT / ext / f"Figure4_tie_margin_sensitivity_FINAL.{ext}", dpi=400, bbox_inches="tight")
plt.close(fig)


print("Figures 2, 3 and 4 regenerated successfully.")
