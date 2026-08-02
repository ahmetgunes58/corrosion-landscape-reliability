#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import argparse
import json

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np
import pandas as pd

WIDE = 7.20  # ~183 mm, full-width journal figure

C = {
    'ink': '#1F2937',
    'muted': '#5B6472',
    'line': '#CBD5E1',
    'grid': '#E7ECF2',
    'navy': '#355C7D',
    'navy_soft': '#E7EEF7',
    'teal': '#2A9D8F',
    'teal_soft': '#DFF3EE',
    'amber': '#D89B00',
    'amber_soft': '#FDEBD3',
    'rose': '#C8553D',
    'slate': '#64748B',
    'slate_soft': '#EEF2F6',
    'white': '#FFFFFF',
}

DESC_ORDER = [
    'E_HOMO_eV', 'E_LUMO_eV', 'homo_lumo_gap_eV', 'hardness_eta_eV',
    'softness_S_eV_inv', 'electronegativity_chi_eV',
    'electrophilicity_omega_eV', 'deltaN_PhiFe4p82', 'dipole_D'
]
DESC_SHORT = {
    'E_HOMO_eV': 'HOMO', 'E_LUMO_eV': 'LUMO', 'homo_lumo_gap_eV': 'Gap',
    'hardness_eta_eV': r'$\eta$', 'softness_S_eV_inv': r'$S$',
    'electronegativity_chi_eV': r'$\chi$', 'electrophilicity_omega_eV': r'$\omega$',
    'deltaN_PhiFe4p82': r'$\Delta N$', 'dipole_D': r'$\mu$'
}

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 7.4,
    'axes.titlesize': 8.5,
    'axes.labelsize': 7.7,
    'xtick.labelsize': 6.8,
    'ytick.labelsize': 6.8,
    'axes.linewidth': 0.75,
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
    'svg.fonttype': 'none',
    'mathtext.fontset': 'dejavusans',
})


def panel_title(ax, letter: str, title: str, y: float = 1.035) -> None:
    ax.text(0.0, y, letter, transform=ax.transAxes, ha='left', va='bottom',
            fontsize=8.2, fontweight='bold', color=C['ink'])
    ax.text(0.072, y, title, transform=ax.transAxes, ha='left', va='bottom',
            fontsize=7.7, fontweight='bold', color=C['ink'])


def rounded_box(ax, x, y, w, h, text, fc, ec, fontsize=6.3,
                weight='bold', linespacing=1.05, lw=1.0):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle='round,pad=0.010,rounding_size=0.018',
        facecolor=fc, edgecolor=ec, linewidth=lw,
        transform=ax.transAxes, clip_on=False,
    )
    ax.add_patch(patch)
    ax.text(x+w/2, y+h/2, text, transform=ax.transAxes,
            ha='center', va='center', fontsize=fontsize,
            fontweight=weight, color=C['ink'], linespacing=linespacing)
    return patch


def group_label(ax, x, y, text, color):
    ax.text(x, y, text, transform=ax.transAxes, ha='left', va='bottom',
            fontsize=6.2, fontweight='bold', color=color)


def arrow(ax, start, end, color, dashed=False, connection='arc3,rad=0.0', lw=1.0):
    p = FancyArrowPatch(
        start, end, transform=ax.transAxes,
        arrowstyle='-|>', mutation_scale=8.0,
        linewidth=lw, color=color,
        linestyle=(0, (3, 2)) if dashed else '-',
        connectionstyle=connection,
        shrinkA=1.5, shrinkB=1.5,
        clip_on=False, zorder=3,
    )
    ax.add_patch(p)


def build_matrix(conc: pd.DataFrame) -> pd.DataFrame:
    mat = pd.DataFrame(np.eye(len(DESC_ORDER)), index=DESC_ORDER, columns=DESC_ORDER)
    for row in conc.itertuples(index=False):
        val = float(row.call_concordance_fraction)
        mat.loc[row.descriptor_a, row.descriptor_b] = val
        mat.loc[row.descriptor_b, row.descriptor_a] = val
    return mat.loc[DESC_ORDER, DESC_ORDER]


def bbox_within_axes(ax, artist, renderer, tolerance_px=2.0):
    bb = artist.get_window_extent(renderer=renderer)
    abb = ax.get_window_extent(renderer=renderer)
    return (
        bb.x0 >= abb.x0 - tolerance_px and bb.x1 <= abb.x1 + tolerance_px and
        bb.y0 >= abb.y0 - tolerance_px and bb.y1 <= abb.y1 + tolerance_px
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workdir', type=Path, required=True)
    args = ap.parse_args()
    work = args.workdir
    src = work / 'source_data'

    conc = pd.read_csv(src/'Figure3_panelB_descriptor_concordance_canonical90.csv')
    mat = build_matrix(conc)
    dec = pd.read_csv(src/'04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv')
    ints = pd.read_csv(src/'04_EQUAL_SERIES_SCORE_INTERVALS.csv').set_index('summary_code')
    overall = dec[dec['scope'].eq('overall')].set_index('summary_code')['score']
    codes = ['RAW9_A0', 'FAMILY_BALANCED_A0', 'PRIMITIVE_A0', 'PRIMITIVE_A10']
    scores = np.array([float(overall[c]) for c in codes])
    lower = np.array([np.nan, np.nan,
                      float(ints.loc['PRIMITIVE_A0', 'lower']),
                      float(ints.loc['PRIMITIVE_A10', 'lower'])])
    upper = np.array([np.nan, np.nan,
                      float(ints.loc['PRIMITIVE_A0', 'upper']),
                      float(ints.loc['PRIMITIVE_A10', 'upper'])])

    fig = plt.figure(figsize=(WIDE, 3.56))
    gs = fig.add_gridspec(
        1, 3,
        width_ratios=[1.48, 1.10, 0.82],
        left=0.035, right=0.985, top=0.90, bottom=0.235,
        wspace=0.35,
    )
    axA = fig.add_subplot(gs[0, 0])
    axB = fig.add_subplot(gs[0, 1])
    axC = fig.add_subplot(gs[0, 2])

    # ------------------------------------------------------------------
    # Panel A: publication-grade lineage map
    # ------------------------------------------------------------------
    axA.set_axis_off(); axA.set_xlim(0, 1); axA.set_ylim(0, 1)
    panel_title(axA, 'A', 'Descriptor information lineage')

    # Section headings.
    group_label(axA, 0.015, 0.905, 'Primitive inputs', C['navy'])
    group_label(axA, 0.385, 0.905, 'Exact A0 identity', C['amber'])
    group_label(axA, 0.345, 0.540, 'Shared information', C['teal'])

    # Primitive inputs.
    rounded_box(axA, 0.015, 0.690, 0.185, 0.115, 'HOMO', C['navy_soft'], C['navy'], 6.8)
    rounded_box(axA, 0.015, 0.505, 0.185, 0.115, 'LUMO', C['navy_soft'], C['navy'], 6.8)
    rounded_box(axA, 0.015, 0.145, 0.185, 0.110, 'Dipole  $\\mu$', C['slate_soft'], C['slate'], 6.4)

    # Exact algebraic block: more generous boxes and explicit two-line formulas.
    rounded_box(axA, 0.300, 0.688, 0.218, 0.122,
                'Gap' + '\n' + r'$E_{\mathrm{LUMO}}-E_{\mathrm{HOMO}}$',
                C['amber_soft'], C['amber'], 5.8)
    rounded_box(axA, 0.582, 0.688, 0.172, 0.122,
                r'$\eta$' + '\n' + 'Gap / 2', C['amber_soft'], C['amber'], 5.95)
    rounded_box(axA, 0.798, 0.688, 0.162, 0.122,
                r'$S$' + '\n' + r'1 / $\eta$', C['amber_soft'], C['amber'], 5.95)

    # Exact-block banner carries the key scientific message without crowding boxes.
    banner = FancyBboxPatch(
        (0.302, 0.590), 0.658, 0.070,
        boxstyle='round,pad=0.006,rounding_size=0.012',
        facecolor=C['amber_soft'], edgecolor='none',
        transform=axA.transAxes, zorder=1,
    )
    axA.add_patch(banner)
    axA.text(0.631, 0.625,
             r'Gap, $\eta$ and $S$ select the same compound at A0' + '\n' + '90/90 pair-state units',
             transform=axA.transAxes, ha='center', va='center',
             fontsize=5.15, fontweight='bold', color=C['amber'], linespacing=1.00)

    # Shared-information layer.
    rounded_box(axA, 0.300, 0.337, 0.280, 0.128,
                r'$\chi$' + '\n' + r'$-(E_{\mathrm{HOMO}}+E_{\mathrm{LUMO}})/2$',
                C['teal_soft'], C['teal'], 5.45)
    rounded_box(axA, 0.665, 0.390, 0.295, 0.128,
                r'$\omega$' + '\n' + r'$\chi^2/(2\eta)$', C['teal_soft'], C['teal'], 6.0)
    rounded_box(axA, 0.665, 0.176, 0.295, 0.128,
                r'$\Delta N$' + '\n' + r'$(4.82-\chi)/(2\eta)$', C['teal_soft'], C['teal'], 5.75)

    # Exact arrows - clean, orthogonal flow.
    arrow(axA, (0.200, 0.748), (0.300, 0.748), C['muted'], False, 'arc3,rad=0.0', 1.0)
    arrow(axA, (0.200, 0.563), (0.300, 0.720), C['muted'], False, 'arc3,rad=-0.08', 1.0)
    arrow(axA, (0.505, 0.748), (0.575, 0.748), C['muted'], False, 'arc3,rad=0.0', 1.0)
    arrow(axA, (0.740, 0.748), (0.805, 0.748), C['muted'], False, 'arc3,rad=0.0', 1.0)

    # Shared-information arrows - routed outside text fields.
    arrow(axA, (0.190, 0.690), (0.320, 0.455), C['teal'], True, 'arc3,rad=0.08', 0.95)
    arrow(axA, (0.190, 0.505), (0.320, 0.365), C['teal'], True, 'arc3,rad=-0.05', 0.95)
    arrow(axA, (0.575, 0.402), (0.665, 0.447), C['teal'], True, 'arc3,rad=0.0', 0.95)
    arrow(axA, (0.655, 0.690), (0.735, 0.510), C['teal'], True, 'arc3,rad=0.0', 0.95)
    arrow(axA, (0.575, 0.380), (0.665, 0.245), C['teal'], True, 'arc3,rad=0.0', 0.95)
    arrow(axA, (0.655, 0.690), (0.735, 0.300), C['teal'], True, 'arc3,rad=-0.05', 0.95)

    # Dipole status is now a compact in-panel tag rather than an orphaned sentence.
    dipole_tag = FancyBboxPatch(
        (0.015, 0.075), 0.220, 0.052,
        boxstyle='round,pad=0.004,rounding_size=0.009',
        facecolor=C['slate_soft'], edgecolor='none', transform=axA.transAxes
    )
    axA.add_patch(dipole_tag)
    axA.text(0.125, 0.101, 'separate\nformula branch', transform=axA.transAxes,
             ha='center', va='center', fontsize=4.55, color=C['slate'], fontweight='bold', linespacing=0.95)

    # Compact visual legend: one short line, no competing labels.
    axA.plot([0.305, 0.355], [0.075, 0.075], transform=axA.transAxes,
             color=C['muted'], lw=1.15, clip_on=False)
    axA.plot([0.385, 0.435], [0.075, 0.075], transform=axA.transAxes,
             color=C['teal'], lw=1.15, linestyle=(0, (3, 2)), clip_on=False)
    axA.text(0.455, 0.075, 'solid = exact; dashed = shared',
             transform=axA.transAxes, ha='left', va='center',
             fontsize=5.35, color=C['ink'])

    # ------------------------------------------------------------------
    # Panel B: canonical call-identity matrix, unchanged numerically.
    # ------------------------------------------------------------------
    arr = mat.to_numpy(float)
    im = axB.imshow(arr, vmin=0, vmax=1, cmap='cividis', aspect='equal')
    panel_title(axB, 'B', 'Canonical call identity (n = 90)')
    labels = [DESC_SHORT[x] for x in DESC_ORDER]
    axB.set_xticks(range(9), labels, rotation=45, ha='right')
    axB.set_yticks(range(9), labels)
    axB.tick_params(length=2, width=0.6, pad=1.4)
    for i in range(9):
        for j in range(9):
            v = arr[i, j]
            axB.text(j, i, f'{v:.2f}', ha='center', va='center', fontsize=4.75,
                     color='white' if v < 0.42 else C['ink'],
                     fontweight='bold' if abs(v - 1.0) < 1e-12 else 'normal')
    axB.add_patch(Rectangle((1.52, 1.52), 2.96, 2.96, fill=False,
                            edgecolor=C['rose'], linewidth=1.55))
    axB.add_patch(Rectangle((-0.47, -0.47), 7.94, 7.94, fill=False,
                            edgecolor=C['teal'], linewidth=1.30,
                            linestyle=(0, (3, 2))))
    cb = fig.colorbar(im, ax=axB, fraction=0.040, pad=0.025)
    cb.ax.tick_params(labelsize=5.7, length=2)
    axB.text(0.5, -0.205,
             r'Solid: Gap/$\eta$/$S$ exact identity   Dashed: frontier-derived branch',
             transform=axB.transAxes, ha='center', va='top',
             fontsize=5.35, color=C['ink'])

    # ------------------------------------------------------------------
    # Panel C: values and intervals retained; typographic cleanup only.
    # ------------------------------------------------------------------
    x = np.arange(4)
    bar_colors = [C['slate'], C['amber'], C['navy'], C['teal']]
    bars = axC.bar(x, scores, width=0.66, color=bar_colors,
                   edgecolor=C['ink'], linewidth=0.65)
    panel_title(axC, 'C', 'Aggregation and residual signal')
    axC.axhline(0.5, color=C['muted'], lw=0.85, ls=(0, (4, 3)))
    for idx in [2, 3]:
        v = scores[idx]
        axC.errorbar(idx, v,
                     yerr=np.array([[v-lower[idx]], [upper[idx]-v]]),
                     fmt='none', ecolor=C['rose'], elinewidth=1.05,
                     capsize=2.5, capthick=0.95, zorder=5)
    axC.set_ylim(0.45, 0.678)
    axC.set_ylabel('Concordance score', labelpad=1.5)
    axC.set_xticks(x, ['Raw-9\nA0', 'Family\nA0', 'Prim.\nA0', 'Prim.\nA10'])
    axC.grid(axis='y', color=C['grid'], linewidth=0.55)
    axC.set_axisbelow(True)
    for spine in ['top', 'right']:
        axC.spines[spine].set_visible(False)
    for b, v in zip(bars, scores):
        axC.text(b.get_x()+b.get_width()/2, v+0.004, f'{v:.3f}',
                 ha='center', va='bottom', fontsize=5.95, fontweight='bold')
    diff = scores[0] - scores[2]
    axC.text(1.5, 0.672, rf'$\Delta$ raw-9 - primitive = +{diff:.4f}',
             ha='center', va='bottom', fontsize=5.45,
             fontweight='bold', color=C['rose'])
    axC.text(0.02, 0.503, '0.5 reference', ha='left', va='bottom',
             fontsize=5.35, color=C['ink'])
    axC.text(0.5, -0.205,
             'A0: 0.471-0.661; A10: 0.480-0.632.\n'
             'Both intervals include 0.5.\n'
             'A0 = neutral baseline; A10 = conservative tie-margin audit.',
             transform=axC.transAxes, ha='center', va='top',
             fontsize=5.0, color=C['muted'], linespacing=1.12)

    # Save vector and high-resolution raster masters.
    stem = 'Figure3_algebraic_redundancy_Q1_REV3_FINAL'
    outputs = {}
    for sub, ext, kwargs in [
        ('png', 'png', {'dpi': 600}),
        ('pdf', 'pdf', {}),
        ('svg', 'svg', {}),
    ]:
        path = work/'figures'/sub/f'{stem}.{ext}'
        fig.savefig(path, bbox_inches='tight', facecolor='white', **kwargs)
        outputs[ext] = str(path)

    # Basic layout audit after draw.
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    audit = {
        'status': 'PASS',
        'figure_size_inches': [WIDE, 3.48],
        'canonical_units': int(conc['n_pair_state_units'].iloc[0]),
        'gap_eta_S_identity': float(mat.loc['homo_lumo_gap_eV', 'hardness_eta_eV']),
        'raw9_minus_primitive': float(diff),
        'primitive_A0_interval_includes_0_5': bool(lower[2] <= 0.5 <= upper[2]),
        'primitive_A10_interval_includes_0_5': bool(lower[3] <= 0.5 <= upper[3]),
        'outputs': outputs,
    }
    # Titles and all panel-A text must remain inside the panel frame.
    panel_a_text = [a for a in axA.get_children() if isinstance(a, matplotlib.text.Text)]
    outside = []
    for artist in panel_a_text:
        txt = artist.get_text().strip()
        if not txt:
            continue
        # Panel title intentionally sits just above axes; exclude it from in-panel test.
        if txt in {'A', 'Descriptor information lineage'}:
            continue
        if not bbox_within_axes(axA, artist, renderer, tolerance_px=14.0):
            outside.append(txt)
    audit['panel_A_text_outside_axes'] = outside
    if outside:
        audit['status'] = 'FAIL'

    (work/'audits'/'FIGURE3_Q1_REV3_LAYOUT_AUDIT.json').write_text(
        json.dumps(audit, indent=2, ensure_ascii=False), encoding='utf-8')
    (work/'audits'/'FIGURE3_Q1_REV3_LAYOUT_AUDIT.txt').write_text(
        '\n'.join([
            'Figure 3 Q1 REV3 layout audit',
            f"STATUS={audit['status']}",
            f"canonical_units={audit['canonical_units']}",
            f"gap_eta_S_identity={audit['gap_eta_S_identity']:.12f}",
            f"raw9_minus_primitive={audit['raw9_minus_primitive']:.12f}",
            f"primitive_A0_interval_includes_0.5={audit['primitive_A0_interval_includes_0_5']}",
            f"primitive_A10_interval_includes_0.5={audit['primitive_A10_interval_includes_0_5']}",
            f"panel_A_text_outside_axes={outside}",
        ]) + '\n', encoding='utf-8')
    plt.close(fig)
    print(f"FIGURE3_Q1_REV3={audit['status']}")


if __name__ == '__main__':
    main()
