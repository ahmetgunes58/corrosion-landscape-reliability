#!/usr/bin/env python3
from __future__ import annotations

import argparse
import math
import shutil
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Patch
from matplotlib.colors import ListedColormap, BoundaryNorm
import numpy as np
import pandas as pd

# Final-width design: approximately 180 mm (7.09 in)
WIDE = 7.20

C = {
    'ink': '#1F2937',
    'muted': '#5B6472',
    'line': '#CBD5E1',
    'grid': '#E7ECF2',
    'panel': '#F7F9FC',
    'white': '#FFFFFF',
    'navy': '#355C7D',
    'navy_soft': '#E7EEF7',
    'teal': '#2A9D8F',
    'teal_soft': '#DFF3EE',
    'amber': '#D89B00',
    'amber_soft': '#FDEBD3',
    'rose': '#C8553D',
    'rose_soft': '#F9E1DD',
    'blue': '#3B82B6',
    'blue_soft': '#DBEAFE',
    'slate': '#64748B',
    'slate_soft': '#EEF2F6',
    'purple': '#7C3AED',
    'green': '#059669',
}

SERIES_COLOR = {
    'S_PRAJILA': '#355C7D',
    'S_ODEW': '#2A9D8F',
    'S_OKEY': '#D89B00',
    'S_GOPI': '#C8553D',
    'S_DUTTA': '#7C3AED',
    'S_UPAD': '#059669',
    'S_INDAZOLE': '#475569',
}
SERIES_LABEL = {
    'S_PRAJILA': 'Prajila',
    'S_ODEW': 'Odew',
    'S_OKEY': 'Okey',
    'S_GOPI': 'Gopi',
    'S_DUTTA': 'Dutta',
    'S_UPAD': 'Upadhyay',
    'S_INDAZOLE': 'Indazole',
}

DESC_ORDER = [
    'E_HOMO_eV', 'E_LUMO_eV', 'homo_lumo_gap_eV', 'hardness_eta_eV',
    'softness_S_eV_inv', 'electronegativity_chi_eV',
    'electrophilicity_omega_eV', 'deltaN_PhiFe4p82', 'dipole_D'
]
DESC_SHORT = {
    'E_HOMO_eV': 'HOMO', 'E_LUMO_eV': 'LUMO', 'homo_lumo_gap_eV': 'Gap',
    'hardness_eta_eV': 'η', 'softness_S_eV_inv': 'S',
    'electronegativity_chi_eV': 'χ', 'electrophilicity_omega_eV': 'ω',
    'deltaN_PhiFe4p82': 'ΔN', 'dipole_D': 'μ'
}

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 7.5,
    'axes.titlesize': 8.7,
    'axes.labelsize': 7.8,
    'xtick.labelsize': 6.8,
    'ytick.labelsize': 6.8,
    'legend.fontsize': 6.7,
    'axes.linewidth': 0.7,
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
    'svg.fonttype': 'none',
})


def panel_title(ax, letter: str, title: str, y: float = 1.03) -> None:
    ax.text(0.0, y, letter, transform=ax.transAxes, ha='left', va='bottom',
            fontsize=8.0, fontweight='bold', color=C['ink'])
    ax.text(0.075, y, title, transform=ax.transAxes, ha='left', va='bottom',
            fontsize=7.4, fontweight='bold', color=C['ink'])


def save_figure(fig: plt.Figure, out: Path, stem: str) -> None:
    for sub, ext, kwargs in [
        ('png', 'png', {'dpi': 600}),
        ('pdf', 'pdf', {}),
        ('svg', 'svg', {}),
    ]:
        path = out / 'figures' / sub / f'{stem}.{ext}'
        fig.savefig(path, bbox_inches='tight', facecolor='white', **kwargs)
    plt.close(fig)


def rounded_card(ax, x: float, y: float, w: float, h: float, header_h: float,
                 header_color: str, title: str, bullets: list[str], number: str | None = None,
                 title_size: float = 7.5, body_size: float = 6.4) -> None:
    card = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.005,rounding_size=0.018',
                          facecolor='white', edgecolor=C['line'], linewidth=1.0,
                          transform=ax.transAxes)
    ax.add_patch(card)
    header = FancyBboxPatch((x, y+h-header_h), w, header_h,
                            boxstyle='round,pad=0.005,rounding_size=0.018',
                            facecolor=header_color, edgecolor=header_color, linewidth=0,
                            transform=ax.transAxes)
    ax.add_patch(header)
    # square lower corners of header visually
    ax.add_patch(Rectangle((x, y+h-header_h), w, header_h*0.42,
                           facecolor=header_color, edgecolor='none', transform=ax.transAxes))
    if number:
        ax.add_patch(plt.Circle((x+0.022, y+h-header_h/2+0.002), 0.014, transform=ax.transAxes,
                                facecolor='white', edgecolor='none', zorder=5))
        ax.text(x+0.022, y+h-header_h/2+0.002, number, transform=ax.transAxes,
                ha='center', va='center', fontsize=6.5, fontweight='bold', color=header_color, zorder=6)
        tx = x + 0.042
        ha = 'left'
    else:
        tx = x+w/2
        ha = 'center'
    effective_title_size = min(title_size, 6.15) if len(title) > 22 else title_size
    ax.text(tx, y+h-header_h/2+0.002, title, transform=ax.transAxes,
            ha=ha, va='center', fontsize=effective_title_size, fontweight='bold', color='white')
    line_y = y+h-header_h-0.035
    for bullet in bullets:
        ax.text(x+0.020, line_y, '•', transform=ax.transAxes, ha='left', va='top',
                fontsize=body_size+0.7, fontweight='bold', color=header_color)
        ax.text(x+0.035, line_y, bullet, transform=ax.transAxes, ha='left', va='top',
                fontsize=body_size, color=C['ink'], linespacing=1.12)
        line_y -= 0.053


def checkpoint_card(ax, x: float, y: float, w: float, h: float, color: str,
                    title: str, lines: list[str]) -> None:
    card = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.005,rounding_size=0.016',
                          facecolor='white', edgecolor=C['line'], linewidth=1.0,
                          transform=ax.transAxes)
    ax.add_patch(card)
    hh = 0.055
    header = FancyBboxPatch((x, y+h-hh), w, hh, boxstyle='round,pad=0.005,rounding_size=0.016',
                            facecolor=color, edgecolor=color, linewidth=0, transform=ax.transAxes)
    ax.add_patch(header)
    ax.add_patch(Rectangle((x, y+h-hh), w, hh*0.4, facecolor=color, edgecolor='none', transform=ax.transAxes))
    ax.text(x+w/2, y+h-hh/2+0.001, title, transform=ax.transAxes, ha='center', va='center',
            fontsize=6.4 if len(title)>34 else 6.8, fontweight='bold', color='white')
    ty = y+h-hh-0.025
    for line in lines:
        ax.text(x+w/2, ty, line, transform=ax.transAxes, ha='center', va='top',
                fontsize=6.0, color=C['ink'])
        ty -= 0.031


def generate_figure2(out: Path) -> None:
    fig = plt.figure(figsize=(WIDE, 4.15))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)

    xs = [0.025, 0.268, 0.511, 0.754]
    colors = [C['navy'], C['amber'], C['teal'], C['blue']]
    titles = ['Condition-matched corpus', 'Experimental target', 'Descriptor audit', 'Reliability outputs']
    bullets = [
        ['7 source series', '27 compounds', '45 eligible pairs', 'No cross-source IE pooling'],
        ['Higher source-reported IE', 'Condition-matched target', 'Evidence tiers A–D', 'Uncertainty stated explicitly'],
        ['Neutral state is primary', 'Protonated state is exploratory', 'Primitive + family summaries', 'Series is the cluster unit'],
        ['Equal-series summaries', 'Tie-margin robustness', 'Label-shuffle reference', 'Checklist + bounded sensitivity'],
    ]
    for i, x in enumerate(xs):
        rounded_card(ax, x, 0.47, 0.218, 0.39, 0.078, colors[i], titles[i], bullets[i], str(i+1), title_size=6.8)
        if i < 3:
            ax.annotate('', xy=(xs[i+1]-0.006, 0.655), xytext=(x+0.224, 0.655),
                        xycoords=ax.transAxes, textcoords=ax.transAxes,
                        arrowprops=dict(arrowstyle='-|>', lw=1.2, color=C['muted']))

    # Checkpoint cards and dashed logical connectors.
    checkpoint_card(ax, 0.035, 0.105, 0.285, 0.205, C['rose'],
                    'Descriptor information lineage',
                    ['Primitive, exact-identity and', 'shared-information branches', 'separated before aggregation.'])
    checkpoint_card(ax, 0.3575, 0.105, 0.285, 0.205, C['blue'],
                    'Within-series label-shuffle reference',
                    ['Frozen compound-label shuffle;', 'corpus-specific null reference;', 'not universal chance accuracy.'])
    checkpoint_card(ax, 0.680, 0.105, 0.285, 0.205, C['teal'],
                    'Proposed minimum reporting checklist',
                    ['Seven-series audit of endpoint', 'traceability, replicates and', 'selected-endpoint uncertainty.'])

    connectors = [((0.1775, 0.31), (0.620, 0.47)), ((0.500, 0.31), (0.860, 0.47)), ((0.8225, 0.31), (0.860, 0.47))]
    for start, end in connectors:
        ax.annotate('', xy=end, xytext=start, xycoords=ax.transAxes, textcoords=ax.transAxes,
                    arrowprops=dict(arrowstyle='-', lw=0.85, linestyle=(0, (3, 3)), color=C['line']))

    ax.text(0.5, 0.035,
            'Local concordance audit only - not a global predictive QSAR, prevalence estimate or restored Fe-layer mechanism study.',
            transform=ax.transAxes, ha='center', va='center', fontsize=6.5, color=C['muted'])

    save_figure(fig, out, 'Figure2_audit_workflow_v43_Q1_FINAL')


def build_matrix_from_concordance(conc: pd.DataFrame) -> pd.DataFrame:
    mat = pd.DataFrame(np.eye(len(DESC_ORDER)), index=DESC_ORDER, columns=DESC_ORDER)
    for r in conc.itertuples(index=False):
        mat.loc[r.descriptor_a, r.descriptor_b] = float(r.call_concordance_fraction)
        mat.loc[r.descriptor_b, r.descriptor_a] = float(r.call_concordance_fraction)
    return mat.loc[DESC_ORDER, DESC_ORDER]


def lineage_box(ax, xy, w, h, text, fc, ec, fs=6.2, weight='normal'):
    p = FancyBboxPatch(xy, w, h, boxstyle='round,pad=0.012,rounding_size=0.02',
                       facecolor=fc, edgecolor=ec, linewidth=1.0)
    ax.add_patch(p)
    ax.text(xy[0]+w/2, xy[1]+h/2, text, ha='center', va='center', fontsize=fs,
            color=C['ink'], fontweight=weight)
    return p


def line_arrow(ax, p1, p2, color=None, dashed=False, lw=0.9):
    ax.annotate('', xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle='-|>', color=color or C['muted'], lw=lw,
                                linestyle=(0, (3, 2)) if dashed else '-'))


def generate_figure3(out: Path, phase_a: Path) -> None:
    conc = pd.read_csv(phase_a/'analysis/03_DESCRIPTOR_CALL_CONCORDANCE.csv')
    mat = build_matrix_from_concordance(conc)
    dec = pd.read_csv(phase_a/'analysis/04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv')
    ints = pd.read_csv(phase_a/'analysis/04_EQUAL_SERIES_SCORE_INTERVALS.csv').set_index('summary_code')
    overall = dec[dec.scope == 'overall'].set_index('summary_code').score
    codes = ['RAW9_A0', 'FAMILY_BALANCED_A0', 'PRIMITIVE_A0', 'PRIMITIVE_A10']
    scores = np.array([overall[c] for c in codes], dtype=float)

    # Archive exact plot source data.
    conc.to_csv(out/'source_data/Figure3_panelB_descriptor_concordance_canonical90.csv', index=False)
    source_c = pd.DataFrame({
        'summary_code': codes,
        'score': scores,
        'lower': [np.nan, np.nan, ints.loc['PRIMITIVE_A0','lower'], ints.loc['PRIMITIVE_A10','lower']],
        'upper': [np.nan, np.nan, ints.loc['PRIMITIVE_A0','upper'], ints.loc['PRIMITIVE_A10','upper']],
    })
    source_c.to_csv(out/'source_data/Figure3_panelC_scores_and_intervals.csv', index=False)

    fig = plt.figure(figsize=(WIDE, 3.35))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.18, 1.16, 0.86],
                          left=0.040, right=0.985, top=0.90, bottom=0.25, wspace=0.39)
    axA = fig.add_subplot(gs[0,0]); axB = fig.add_subplot(gs[0,1]); axC = fig.add_subplot(gs[0,2])

    # Panel A - simplified lineage.
    axA.set_xlim(0,1); axA.set_ylim(0,1); axA.axis('off')
    panel_title(axA, 'A', 'Descriptor information lineage')
    axA.text(0.01, 0.91, 'Primitive inputs', fontsize=5.8, fontweight='bold', color=C['navy'])
    lineage_box(axA, (0.01,0.70),0.20,0.11,'HOMO',C['navy_soft'],C['navy'],6.6,'bold')
    lineage_box(axA, (0.01,0.53),0.20,0.11,'LUMO',C['navy_soft'],C['navy'],6.6,'bold')
    lineage_box(axA, (0.01,0.13),0.20,0.11,'Dipole μ',C['slate_soft'],C['slate'],6.4,'bold')

    axA.text(0.40, 0.91, 'Exact A0 identity', fontsize=5.8, fontweight='bold', color=C['amber'])
    lineage_box(axA, (0.31,0.70),0.18,0.11,'Gap',C['amber_soft'],C['amber'],6.5,'bold')
    lineage_box(axA, (0.56,0.70),0.15,0.11,'η = Gap/2',C['amber_soft'],C['amber'],5.8,'bold')
    lineage_box(axA, (0.78,0.70),0.15,0.11,'S = 1/η',C['amber_soft'],C['amber'],5.8,'bold')
    line_arrow(axA,(0.21,0.755),(0.31,0.755)); line_arrow(axA,(0.21,0.585),(0.31,0.755))
    line_arrow(axA,(0.49,0.755),(0.56,0.755)); line_arrow(axA,(0.71,0.755),(0.78,0.755))
    axA.text(0.62,0.64,'Same A0 nomination',ha='center',fontsize=5.7,fontweight='bold',color=C['amber'])

    axA.text(0.34, 0.46, 'Shared information', fontsize=6.5, fontweight='bold', color=C['teal'])
    lineage_box(axA, (0.30,0.26),0.24,0.12,'χ = −(HOMO+LUMO)/2',C['teal_soft'],C['teal'],5.3,'bold')
    lineage_box(axA, (0.66,0.32),0.27,0.12,'ω = χ²/(2η)',C['teal_soft'],C['teal'],5.8,'bold')
    lineage_box(axA, (0.66,0.11),0.27,0.12,'ΔN = (4.82−χ)/(2η)',C['teal_soft'],C['teal'],5.0,'bold')
    line_arrow(axA,(0.21,0.755),(0.30,0.32),C['teal'],True); line_arrow(axA,(0.21,0.585),(0.30,0.32),C['teal'],True)
    line_arrow(axA,(0.54,0.32),(0.66,0.38),C['teal'],True); line_arrow(axA,(0.63,0.70),(0.76,0.44),C['teal'],True)
    line_arrow(axA,(0.54,0.30),(0.66,0.17),C['teal'],True); line_arrow(axA,(0.63,0.70),(0.76,0.23),C['teal'],True)
    axA.text(0.01,0.04,'Dipole remains a separate formula branch.',fontsize=5.5,color=C['muted'])

    # Panel B - matrix.
    arr = mat.to_numpy(float)
    im = axB.imshow(arr, vmin=0, vmax=1, cmap='cividis', aspect='equal')
    panel_title(axB, 'B', 'Canonical call identity (n = 90)')
    short = [DESC_SHORT[x] for x in DESC_ORDER]
    axB.set_xticks(range(9), short, rotation=45, ha='right')
    axB.set_yticks(range(9), short)
    axB.tick_params(length=2, width=0.6, pad=1.5)
    for i in range(9):
        for j in range(9):
            v = arr[i,j]
            axB.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=4.8,
                     color='white' if v<0.42 else C['ink'],
                     fontweight='bold' if abs(v-1.0)<1e-12 else 'normal')
    axB.add_patch(Rectangle((1.52,1.52),2.96,2.96,fill=False,edgecolor=C['rose'],linewidth=1.6))
    axB.add_patch(Rectangle((-0.47,-0.47),7.94,7.94,fill=False,edgecolor=C['teal'],linewidth=1.2,linestyle=(0,(3,2))))
    cb = fig.colorbar(im, ax=axB, fraction=0.040, pad=0.025)
    cb.ax.tick_params(labelsize=5.7, length=2)
    axB.text(0.5,-0.20,'Solid: Gap/η/S exact identity   Dashed: frontier-derived branch',
             transform=axB.transAxes,ha='center',va='top',fontsize=5.3,color=C['muted'])

    # Panel C - aggregation and residual signal.
    x = np.arange(4)
    colors = [C['slate'], C['amber'], C['navy'], C['teal']]
    bars = axC.bar(x, scores, width=0.68, color=colors, edgecolor=C['ink'], linewidth=0.65)
    panel_title(axC, 'C', 'Aggregation and residual signal')
    axC.axhline(0.5, color=C['muted'], lw=0.85, ls=(0,(4,3)))
    for idx in [2,3]:
        lo = float(source_c.loc[idx,'lower']); hi = float(source_c.loc[idx,'upper']); v=scores[idx]
        axC.errorbar(idx, v, yerr=np.array([[v-lo],[hi-v]]), fmt='none', ecolor=C['rose'],
                     elinewidth=1.0, capsize=2.5, capthick=0.9, zorder=5)
    axC.set_ylim(0.45,0.678)
    axC.set_ylabel('Concordance score')
    axC.set_xticks(x, ['Raw-9\nA0', 'Family\nA0', 'Prim.\nA0', 'Prim.\nA10'])
    axC.grid(axis='y',color=C['grid'],linewidth=0.55); axC.set_axisbelow(True)
    for s in ['top','right']: axC.spines[s].set_visible(False)
    for b,v in zip(bars,scores):
        axC.text(b.get_x()+b.get_width()/2,v+0.004,f'{v:.3f}',ha='center',va='bottom',fontsize=6.0,fontweight='bold')
    diff = scores[0]-scores[2]
    y=0.672
    axC.text(1.5,y,f'Δ raw-9 − primitive = +{diff:.4f}',ha='center',va='bottom',fontsize=5.5,fontweight='bold',color=C['rose'])
    axC.text(0.98,0.505,'0.5 reference',ha='right',va='bottom',fontsize=5.2,color=C['muted'])
    axC.text(0.5,-0.27,
             'A0: 0.471–0.661; A10: 0.480–0.632 (both include 0.5).\nA0 = neutral baseline; A10 = conservative tie-margin audit.',
             transform=axC.transAxes,ha='center',va='top',fontsize=5.3,color=C['muted'],linespacing=1.15)

    save_figure(fig, out, 'Figure3_algebraic_redundancy_Q1_FINAL')


def spread_label_positions(values: dict[str, float], low: float, high: float, min_gap: float) -> dict[str, float]:
    items = sorted(values.items(), key=lambda kv: kv[1])
    ys = [max(low, min(high, v)) for _,v in items]
    for i in range(1,len(ys)):
        ys[i] = max(ys[i], ys[i-1]+min_gap)
    if ys[-1] > high:
        shift = ys[-1]-high
        ys = [y-shift for y in ys]
    for i in range(len(ys)-2,-1,-1):
        ys[i] = min(ys[i], ys[i+1]-min_gap)
    if ys[0] < low:
        shift = low-ys[0]
        ys = [y+shift for y in ys]
    return {items[i][0]: ys[i] for i in range(len(items))}


def generate_figure4(out: Path, phase_b: Path) -> None:
    panelA = pd.read_csv(phase_b/'analysis/11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv')
    panelBC = pd.read_csv(phase_b/'analysis/12_FIGURE4_PANELBC_OVERALL_AND_CONTRAST.csv')
    panelA.to_csv(out/'source_data/Figure4_panelA_series_primitive.csv', index=False)
    panelBC.to_csv(out/'source_data/Figure4_panelBC_overall_and_contrast.csv', index=False)

    profiles=['A0','A1','A5','A10']
    x=np.arange(4)
    xlabels=['A0\nbaseline', 'A1\n59 ties', 'A5\n154 ties', 'A10\n274 ties']

    fig=plt.figure(figsize=(WIDE,3.25))
    gs=fig.add_gridspec(1,3,width_ratios=[1.35,0.92,0.92],left=0.055,right=0.985,top=0.90,bottom=0.24,wspace=0.31)
    axA=fig.add_subplot(gs[0,0]); axB=fig.add_subplot(gs[0,1]); axC=fig.add_subplot(gs[0,2])

    # Panel A direct labels.
    panel_title(axA,'A','Series-level heterogeneity')
    endpoints={}
    for sid in SERIES_COLOR:
        sub=panelA[panelA.series_id==sid].set_index('profile_code').loc[profiles]
        y=sub.series_overall_score.to_numpy(float)
        endpoints[sid]=float(y[-1])
        axA.plot(x,y,marker='o',markersize=3.2,linewidth=1.25,color=SERIES_COLOR[sid],zorder=3)
    label_y=spread_label_positions(endpoints,0.315,0.795,0.030)
    for sid,y0 in endpoints.items():
        yl=label_y[sid]
        axA.plot([3.02,3.18],[y0,yl],color=SERIES_COLOR[sid],lw=0.65)
        axA.text(3.21,yl,SERIES_LABEL[sid],ha='left',va='center',fontsize=5.6,color=SERIES_COLOR[sid],fontweight='bold')
    axA.axhline(0.5,color=C['muted'],lw=0.8,ls=(0,(4,3)))
    axA.text(0.03,0.505,'0.5',fontsize=5.1,color=C['muted'],va='bottom')
    axA.set_xlim(-0.12,3.83); axA.set_ylim(0.30,0.81)
    axA.set_xticks(x,xlabels); axA.set_ylabel('Primitive score')
    axA.grid(axis='y',color=C['grid'],linewidth=0.55); axA.set_axisbelow(True)
    for s in ['top','right']: axA.spines[s].set_visible(False)

    # Panel B.
    panel_title(axB,'B','Overall robustness')
    for endpoint,color,marker,label in [
        ('primitive_score',C['navy'],'o','Primitive'),
        ('family_balanced_score',C['amber'],'s','Family-balanced')]:
        sub=panelBC[panelBC.endpoint==endpoint].set_index('profile_code').loc[profiles]
        y=sub.equal_series_overall_score.to_numpy(float)
        lo=sub.overall_resampling_95_low.to_numpy(float); hi=sub.overall_resampling_95_high.to_numpy(float)
        axB.plot(x,y,marker=marker,markersize=3.2,lw=1.25,color=color,label=label,zorder=3)
        axB.errorbar(x,y,yerr=np.vstack([y-lo,hi-y]),fmt='none',ecolor=color,elinewidth=0.75,capsize=1.8,zorder=2)
    axB.axhline(0.5,color=C['muted'],lw=0.8,ls=(0,(4,3)))
    axB.set_xticks(x,xlabels); axB.set_ylim(0.445,0.705); axB.set_ylabel('Equal-series score')
    axB.grid(axis='y',color=C['grid'],linewidth=0.55); axB.set_axisbelow(True)
    axB.legend(frameon=False,loc='upper right',handlelength=1.4,borderaxespad=0.2)
    for s in ['top','right']: axB.spines[s].set_visible(False)
    axB.text(0.5,-0.23,'Bars: seven-series resampling sensitivity ranges.',transform=axB.transAxes,
             ha='center',va='top',fontsize=5.2,color=C['muted'])

    # Panel C.
    panel_title(axC,'C','Exploratory separation')
    for endpoint,color,marker,label in [
        ('primitive_score',C['navy'],'o','Primitive'),
        ('family_balanced_score',C['amber'],'s','Family-balanced')]:
        sub=panelBC[panelBC.endpoint==endpoint].set_index('profile_code').loc[profiles]
        y=sub.upper_minus_lower_contrast.to_numpy(float)
        lo=sub.contrast_resampling_95_low.to_numpy(float); hi=sub.contrast_resampling_95_high.to_numpy(float)
        axC.plot(x,y,marker=marker,markersize=3.2,lw=1.25,color=color,label=label,zorder=3)
        axC.errorbar(x,y,yerr=np.vstack([y-lo,hi-y]),fmt='none',ecolor=color,elinewidth=0.75,capsize=1.8,zorder=2)
    axC.axhline(0,color=C['muted'],lw=0.8)
    axC.set_xticks(x,xlabels); axC.set_ylim(-0.205,0.205); axC.set_ylabel('Upper-minus-lower contrast')
    axC.grid(axis='y',color=C['grid'],linewidth=0.55); axC.set_axisbelow(True)
    axC.legend(frameon=False,loc='upper right',handlelength=1.4,borderaxespad=0.2)
    for s in ['top','right']: axC.spines[s].set_visible(False)
    axC.text(0.5,-0.23,'Exploratory only; 5 of 7 series contribute.',transform=axC.transAxes,
             ha='center',va='top',fontsize=5.2,color=C['rose'])

    save_figure(fig,out,'Figure4_robustness_heterogeneity_Q1_FINAL')


def generate_figureS2(out: Path, phase_b: Path) -> None:
    long = pd.read_csv(phase_b/'analysis/13_FIGURES2_REPORTING_COVERAGE_LONG.csv')
    long.to_csv(out/'source_data/FigureS2_reporting_coverage_long.csv', index=False)
    status_code={'NOT_ASSESSABLE':0,'ABSENT':1,'PARTIAL':2,'PASS':3}
    series_order=['S_UPAD','S_DUTTA','S_PRAJILA','S_OKEY','S_ODEW','S_GOPI','S_INDAZOLE']
    item_order=[f'EXP{i:02d}' for i in range(1,11)]
    mat=long.pivot(index='series_id',columns='item_id',values='status').loc[series_order,item_order]
    arr=mat.replace(status_code).to_numpy(float)
    labels_y=['Upadhyay','Dutta','Prajila','Okey','Odew','Gopi','Indazole']
    labels_x=[
        'Substrate\nEXP01','Electrolyte\nEXP02','Temp.\nEXP03','Inhibitor\nEXP04',
        'Exposure/OCP\nEXP05','Endpoint\nEXP06','Replicates\nEXP07','Uncertainty\nEXP08',
        'Anomaly\nEXP09','Pair direction\nEXP10'
    ]

    fig=plt.figure(figsize=(WIDE,3.75))
    ax=fig.add_axes([0.08,0.22,0.89,0.56])
    cmap=ListedColormap([C['slate_soft'],C['rose_soft'],C['amber_soft'],C['teal_soft']])
    norm=BoundaryNorm([-0.5,0.5,1.5,2.5,3.5],cmap.N)
    ax.imshow(arr,cmap=cmap,norm=norm,aspect='auto')
    ax.set_title('Reporting-checklist coverage across seven source series',loc='left',fontsize=9.0,fontweight='bold',pad=8)
    ax.set_xticks(range(10),labels_x,rotation=0,ha='center')
    ax.set_yticks(range(7),labels_y)
    ax.tick_params(axis='x',length=0,pad=2,top=True,labeltop=True,bottom=False,labelbottom=False,labelsize=5.6)
    ax.tick_params(axis='y',length=0,pad=2,labelsize=6.6)
    status_text={0:'N/A',1:'ABSENT',2:'PARTIAL',3:'PASS'}
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            code=int(arr[i,j])
            ax.text(j,i,status_text[code],ha='center',va='center',fontsize=5.4,
                    color=C['ink'],fontweight='bold' if code==3 else 'normal')
    ax.set_xticks(np.arange(-0.5,10,1),minor=True); ax.set_yticks(np.arange(-0.5,7,1),minor=True)
    ax.grid(which='minor',color='white',linewidth=1.2); ax.tick_params(which='minor',bottom=False,left=False)
    for s in ax.spines.values(): s.set_linewidth(0.8); s.set_color(C['ink'])

    fig.text(0.08,0.955,
             'Traceability 7/7  |  replicate count 2/7  |  selected-endpoint uncertainty 1/7  |  formal pair-direction assessment 1/7',
             ha='left',va='center',fontsize=6.2,color=C['muted'])
    handles=[Patch(facecolor=C['teal_soft'],edgecolor=C['line'],label='PASS'),
             Patch(facecolor=C['amber_soft'],edgecolor=C['line'],label='PARTIAL'),
             Patch(facecolor=C['rose_soft'],edgecolor=C['line'],label='ABSENT'),
             Patch(facecolor=C['slate_soft'],edgecolor=C['line'],label='NOT ASSESSABLE')]
    fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(0.53,0.035),ncol=4,frameon=False,
               handlelength=1.2,columnspacing=1.6)
    fig.text(0.08,0.115,'Coverage is endpoint-specific and does not rank studies globally.',ha='left',va='center',fontsize=5.8,color=C['muted'])

    save_figure(fig,out,'FigureS2_reporting_coverage_matrix_Q1_FINAL')


def generate_figureS3(out: Path, phase_b: Path) -> None:
    nmat=pd.read_csv(phase_b/'analysis/14_FIGURES3_STATE_SPECIFIC_IDENTITY_NEUTRAL.csv').set_index('descriptor')
    pmat=pd.read_csv(phase_b/'analysis/14_FIGURES3_STATE_SPECIFIC_IDENTITY_PROTONATED_LOWEST.csv').set_index('descriptor')
    nmat.to_csv(out/'source_data/FigureS3_identity_neutral.csv')
    pmat.to_csv(out/'source_data/FigureS3_identity_protonated_lowest.csv')

    fig=plt.figure(figsize=(WIDE,3.25))
    gs=fig.add_gridspec(1,2,left=0.065,right=0.93,top=0.88,bottom=0.22,wspace=0.24)
    axes=[fig.add_subplot(gs[0,0]),fig.add_subplot(gs[0,1])]
    ims=[]
    for ax,mat,letter,title in zip(axes,[nmat,pmat],['A','B'],['Neutral state (n = 45)','Protonated-lowest state (n = 45)']):
        arr=mat.to_numpy(float)
        im=ax.imshow(arr,vmin=0,vmax=1,cmap='cividis',aspect='equal'); ims.append(im)
        panel_title(ax,letter,title)
        ax.set_xticks(range(9),mat.columns,rotation=45,ha='right')
        ax.set_yticks(range(9),mat.index)
        ax.tick_params(length=2,width=0.6,pad=1.5)
        for i in range(9):
            for j in range(9):
                v=arr[i,j]
                ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=4.8,
                        color='white' if v<0.42 else C['ink'],fontweight='bold' if abs(v-1)<1e-12 else 'normal')
        ax.add_patch(Rectangle((1.52,1.52),2.96,2.96,fill=False,edgecolor=C['rose'],linewidth=1.6))
        ax.add_patch(Rectangle((-0.47,-0.47),7.94,7.94,fill=False,edgecolor=C['teal'],linewidth=1.2,linestyle=(0,(3,2))))
    cax=fig.add_axes([0.945,0.24,0.012,0.62])
    cb=fig.colorbar(ims[1],cax=cax); cb.set_label('Same-compound nomination',fontsize=6.2); cb.ax.tick_params(labelsize=5.7,length=2)
    handles=[Patch(facecolor='none',edgecolor=C['rose'],linewidth=1.5,label='Gap/η/S exact identity'),
             Patch(facecolor='none',edgecolor=C['teal'],linewidth=1.2,linestyle='--',label='Frontier-derived/shared-information branch')]
    fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(0.50,0.045),ncol=2,frameon=False,
               handlelength=2.0,columnspacing=1.8)
    save_figure(fig,out,'FigureS3_state_specific_call_identity_Q1_FINAL')


def write_captions(out: Path) -> None:
    text = """# CLR v4.3-CS Q1-polished figure captions

## Figure 1
**Chemical context for the condition-matched audit and bounded diagnostic comparisons.** The Upadhyay anchor neighbourhood places MC02 within its local scaffold context. The Dutta comparator is the only formally resolved pair in the selected endpoint audit. The Prajila progression is shown as a within-series descriptor-concordance comparator and is not pooled as cross-study effect-size evidence.

## Figure 2
**Condition-matched reliability-audit workflow with explicit lineage, null-reference and reporting checkpoints.** The four-stage workflow separates corpus construction, the experimental target, the descriptor audit and reliability outputs. Three explicit checkpoints are added for v4.3-CS: descriptor information lineage, the frozen within-series label-shuffle reference and the proposed minimum reporting checklist. The workflow describes a local concordance audit, not a global predictive QSAR, prevalence estimate or surface-mechanism study.

## Figure 3
**Algebraic information reuse and its effect on apparent descriptor concordance.** (A) The descriptor architecture separates primitive inputs, the exact A0 directional-identity chain formed by gap, hardness and softness, and shared-information derivatives. (B) The matrix reports same-compound nomination across the 90 canonical eligible pair-state units and is rendered from the concordance table rebuilt from the frozen canonical registry. (C) Under identical equal-series weighting, the neutral raw-nine score is 0.6253, the family-balanced score is 0.5868 and the primitive score is 0.5694; the raw-nine minus primitive contrast is +0.0559. Primitive A0 and A10 series-resampling sensitivity ranges include 0.5. A0 denotes the neutral no-tie baseline and A10 the conservative tie-margin audit. These ranges are descriptive sensitivity intervals, not calibrated population confidence intervals; corpus-specific null calibration is supplied by the frozen within-series label-shuffle reference.

## Figure 4
**Robustness to tie handling and heterogeneity across the seven-series corpus.** (A) Seven series-level primitive scores are shown across A0, A1, A5 and A10 under the frozen neutral-credit rule. (B) Equal-series primitive and family-balanced scores are shown with seven-series resampling sensitivity ranges. (C) Upper-minus-lower response-separation contrasts are exploratory: only five series contribute and multiple ranges cross zero. A0 is the no-tie baseline; A1, A5 and A10 are increasingly conservative absolute tie-margin profiles. The displayed ranges are descriptive rather than population confidence intervals.

## Figure 5
**Bounded MC02 comparison and selected r2SCAN-3c sensitivity check.** The family-level concordance pattern is shown for the bounded MC02 comparison and the formally resolved Dutta pair. Experimental provenance remains explicit and response magnitudes are not pooled across studies. The r2SCAN-3c calculation is retained only as a narrow selected-pair fixed-geometry sensitivity check; no Fe interaction-energy or surface-mechanism layer is restored.

## Figure S1a/S1b
**Structure atlases for the audited compound corpus.** Compound depictions and identifiers are retained from the frozen structure registry.

## Figure S2
**Proposed minimum reporting-checklist coverage across the seven literature series.** Rows represent source series and columns represent the ten endpoint-level experimental reporting items EXP01–EXP10. PASS, PARTIAL, ABSENT and NOT ASSESSABLE states derive from the frozen Phase A checklist audit. Coverage is endpoint-specific and does not constitute a global ranking of study quality.

## Figure S3
**State-specific call-identity matrices underlying the combined 90-unit matrix in Figure 3.** Separate matrices are shown for the neutral and protonated-lowest descriptor states, each containing 45 eligible pair units. The exact gap/hardness/softness identity block is preserved in both states; the broader shared-information pattern varies by state.
"""
    (out/'FINAL_CAPTIONS_Q1_POLISHED.md').write_text(text,encoding='utf-8')


def copy_retained(out: Path, reference: Path) -> None:
    retained = [
        'Figure1_chemical_context_FINAL',
        'Figure5_bounded_MC02_FINAL',
        'FigureS1a_structure_atlas_FINAL',
        'FigureS1b_structure_atlas_FINAL',
    ]
    for stem in retained:
        for sub,ext in [('png','png'),('pdf','pdf'),('svg','svg')]:
            src=reference/sub/f'{stem}.{ext}'
            dst=out/'reference_retained'/f'{stem}.{ext}'
            shutil.copy2(src,dst)
            # Full-set compatibility copy.
            shutil.copy2(src,out/'figures'/sub/f'{stem}.{ext}')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--phase-a',required=True,type=Path)
    ap.add_argument('--phase-b',required=True,type=Path)
    ap.add_argument('--reference',required=True,type=Path)
    ap.add_argument('--output',required=True,type=Path)
    args=ap.parse_args()
    out=args.output
    for d in [out/'figures/png',out/'figures/pdf',out/'figures/svg',out/'source_data',out/'reference_retained']:
        d.mkdir(parents=True,exist_ok=True)
    generate_figure2(out)
    generate_figure3(out,args.phase_a)
    generate_figure4(out,args.phase_b)
    generate_figureS2(out,args.phase_b)
    generate_figureS3(out,args.phase_b)
    copy_retained(out,args.reference)
    write_captions(out)
    print('Q1_FIGURE_GENERATION=PASS regenerated=5 retained=4')

if __name__=='__main__':
    main()
