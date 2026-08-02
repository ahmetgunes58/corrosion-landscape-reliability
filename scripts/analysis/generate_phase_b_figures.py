#!/usr/bin/env python3
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import FancyBboxPatch

C={
 'ink':'#1F2937','muted':'#5B6472','line':'#CBD5E1','grid':'#E8EDF3','panel':'#F7F9FC','panel2':'#EEF2F6',
 'navy':'#355C7D','navy_soft':'#E7EEF7','teal':'#2A9D8F','teal_soft':'#DFF3EE',
 'gold':'#D89B00','gold_soft':'#FDEBD3','rose':'#C8553D','rose_soft':'#F9E1DD', 'grey':'#AEB9C8','grey_soft':'#EEF2F6',
 'blue':'#3B82B6','blue_soft':'#DBEAFE'
}
SERIES_COLORS=['#355C7D','#2A9D8F','#D89B00','#C8553D','#7C3AED','#059669','#334155']
PROFILE_ORDER=['A0','A1','A5','A10']
PROFILE_LABELS=['A0\n0 ties','A1\n59 ties','A5\n154 ties','A10\n274 ties']


def add_card(ax,xy,w,h,title,body,header_color,step=None):
    p=FancyBboxPatch(xy,w,h,boxstyle='round,pad=0.01,rounding_size=0.02',facecolor='white',edgecolor=C['line'],linewidth=1.3)
    ax.add_patch(p)
    ax.add_patch(FancyBboxPatch((xy[0],xy[1]+h-0.105),w,0.105,boxstyle='round,pad=0.01,rounding_size=0.02',facecolor=header_color,edgecolor=header_color,linewidth=1.0))
    ax.text(xy[0]+0.03,xy[1]+h-0.055,(f'{step}  ' if step else '')+title,ha='left',va='center',fontsize=11.3,fontweight='bold',color='white')
    ax.text(xy[0]+0.03,xy[1]+h-0.14,body,ha='left',va='top',fontsize=9.6,color=C['ink'],wrap=True)


def save(fig, figdir, stem):
    for ext in ['png','pdf','svg']:
        fig.savefig(figdir/f'{stem}.{ext}', dpi=400, bbox_inches='tight', facecolor='white')
    plt.close(fig)


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output-root', required=True, type=Path)
    a=ap.parse_args(); out=a.output_root
    figdir=out/'figures'; src=figdir/'source_data'; src.mkdir(parents=True, exist_ok=True)

    # ---------- Figure 4 ----------
    panelA=pd.read_csv(out/'analysis/11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv')
    panelBC=pd.read_csv(out/'analysis/12_FIGURE4_PANELBC_OVERALL_AND_CONTRAST.csv')
    panelA.to_csv(src/'Figure4_panelA_series_primitive.csv', index=False)
    panelBC.to_csv(src/'Figure4_panelBC_overall_and_contrast.csv', index=False)

    plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':'white','axes.facecolor':'white','axes.titlesize':12.5,'axes.labelsize':10.5,'xtick.labelsize':9,'ytick.labelsize':9})
    fig=plt.figure(figsize=(17.5,6.2), dpi=300)
    gs=fig.add_gridspec(1,3,width_ratios=[1.35,0.95,0.95], wspace=0.28, left=0.05, right=0.985, top=0.90, bottom=0.20)
    axA=fig.add_subplot(gs[0,0]); axB=fig.add_subplot(gs[0,1]); axC=fig.add_subplot(gs[0,2])

    # Panel A: seven series
    series_order=panelA[['series_id','series_short','series_order']].drop_duplicates().sort_values('series_order')
    x=np.arange(len(PROFILE_ORDER))
    for idx,row in series_order.reset_index(drop=True).iterrows():
        sub=panelA[panelA['series_id']==row['series_id']].set_index('profile_code').loc[PROFILE_ORDER]
        axA.plot(x, sub['series_overall_score'].to_numpy(), marker='o', linewidth=2.0, markersize=5.8,
                 color=SERIES_COLORS[idx], label=row['series_short'])
    axA.axhline(0.5,color=C['muted'],lw=1.1,ls=(0,(4,3)))
    axA.set_xticks(x, PROFILE_LABELS)
    axA.set_ylim(0.28,0.82)
    axA.set_ylabel('Series-level primitive score')
    axA.set_title('A  Seven series-level primitive scores across tie policies', loc='left', fontweight='bold', pad=10)
    axA.grid(axis='y', color=C['grid'], linewidth=0.8)
    axA.set_axisbelow(True)
    for s in ['top','right']: axA.spines[s].set_visible(False)
    axA.legend(frameon=False, ncol=2, fontsize=8.6, loc='upper center', bbox_to_anchor=(0.5,-0.17))

    # Panel B: overall scores with descriptive intervals
    for endpoint, color, marker, label in [('primitive_score',C['navy'],'o','Primitive'),('family_balanced_score',C['gold'],'s','Family-balanced')]:
        sub=panelBC[panelBC['endpoint']==endpoint].set_index('profile_code').loc[PROFILE_ORDER]
        y=sub['equal_series_overall_score'].to_numpy(float)
        lo=sub['overall_resampling_95_low'].to_numpy(float)
        hi=sub['overall_resampling_95_high'].to_numpy(float)
        axB.plot(x, y, marker=marker, color=color, linewidth=2.3, markersize=6.5, label=label)
        axB.errorbar(x, y, yerr=np.vstack([y-lo, hi-y]), fmt='none', ecolor=color, elinewidth=1.2, capsize=3)
    axB.axhline(0.5,color=C['muted'],lw=1.1,ls=(0,(4,3)))
    axB.set_xticks(x, PROFILE_LABELS)
    axB.set_ylim(0.45,0.70)
    axB.set_ylabel('Equal-series overall score')
    axB.set_title('B  Overall primitive and family-balanced scores', loc='left', fontweight='bold', pad=10)
    axB.grid(axis='y', color=C['grid'], linewidth=0.8)
    axB.set_axisbelow(True)
    for s in ['top','right']: axB.spines[s].set_visible(False)
    axB.legend(frameon=False, fontsize=8.8, loc='upper right')
    axB.text(0.01,0.02,'Vertical bars: seven-series resampling sensitivity intervals\n(descriptive; not calibrated population confidence intervals).', transform=axB.transAxes, ha='left', va='bottom', fontsize=7.5, color=C['muted'])

    # Panel C: upper-minus-lower contrast, exploratory and unstable
    for endpoint, color, marker, label in [('primitive_score',C['navy'],'o','Primitive'),('family_balanced_score',C['gold'],'s','Family-balanced')]:
        sub=panelBC[panelBC['endpoint']==endpoint].set_index('profile_code').loc[PROFILE_ORDER]
        y=sub['upper_minus_lower_contrast'].to_numpy(float)
        lo=sub['contrast_resampling_95_low'].to_numpy(float)
        hi=sub['contrast_resampling_95_high'].to_numpy(float)
        axC.plot(x, y, marker=marker, color=color, linewidth=2.3, markersize=6.5, label=label)
        axC.errorbar(x, y, yerr=np.vstack([y-lo, hi-y]), fmt='none', ecolor=color, elinewidth=1.2, capsize=3)
    axC.axhline(0,color=C['muted'],lw=1.1)
    axC.set_xticks(x, PROFILE_LABELS)
    axC.set_ylim(-0.20,0.20)
    axC.set_ylabel('Upper-minus-lower response separation')
    axC.set_title('C  Exploratory contrast across tie policies', loc='left', fontweight='bold', pad=10)
    axC.grid(axis='y', color=C['grid'], linewidth=0.8)
    axC.set_axisbelow(True)
    for s in ['top','right']: axC.spines[s].set_visible(False)
    axC.legend(frameon=False, fontsize=8.8, loc='upper right')
    axC.text(0.01,0.02,'Exploratory only. Several ranges cross zero and only 5 of 7 series\ncontribute to the contrast because two series lack upper/lower splits.', transform=axC.transAxes, ha='left', va='bottom', fontsize=7.4, color=C['rose'])

    fig.suptitle('Robustness to tie handling and heterogeneity across the seven-series corpus', fontsize=15.0, fontweight='bold', y=0.985, color=C['ink'])
    save(fig, figdir, 'Figure4_robustness_heterogeneity_FINAL')
    (figdir/'Figure4_robustness_heterogeneity_CAPTION.md').write_text(
        '# Figure 4 caption\n\n'
        '**Figure 4. Robustness to tie handling and heterogeneity across the seven-series corpus.** '
        '(A) Seven series-level primitive scores are shown across the absolute tie profiles A0, A1, A5 and A10 under the frozen neutral-credit rule. '
        '(B) Equal-series overall primitive and family-balanced scores are shown across the same profiles; vertical bars are seven-series resampling sensitivity intervals and are descriptive rather than calibrated population confidence intervals. '
        '(C) Upper-minus-lower response-separation contrasts are shown across the same profiles for the primitive and family-balanced summaries. '
        'These contrast summaries are exploratory and unstable: only five series contribute because two series do not support upper/lower splits, and several descriptive ranges cross zero.\n', encoding='utf-8')

    # ---------- Figure S2 ----------
    s2=pd.read_csv(out/'analysis/13_FIGURES2_REPORTING_COVERAGE_LONG.csv')
    wide=pd.read_csv(out/'analysis/13_FIGURES2_REPORTING_COVERAGE_WIDE.csv').set_index('series_short')
    s2.to_csv(src/'FigureS2_reporting_coverage_long.csv', index=False)
    wide.to_csv(src/'FigureS2_reporting_coverage_matrix.csv')
    fig,ax=plt.subplots(figsize=(15.2,4.8), dpi=300)
    cmap=ListedColormap([C['grey_soft'], C['rose_soft'], C['gold_soft'], C['teal_soft']])
    norm=BoundaryNorm([-0.5,0.5,1.5,2.5,3.5], cmap.N)
    arr=wide.to_numpy(float)
    im=ax.imshow(arr, cmap=cmap, norm=norm, aspect='auto')
    ax.set_title('Figure S2  Proposed minimum reporting checklist coverage across the seven literature series', loc='left', fontweight='bold', pad=10)
    ax.set_xticks(np.arange(wide.shape[1]), wide.columns, rotation=45, ha='right')
    ax.set_yticks(np.arange(wide.shape[0]), wide.index)
    labels={3:'PASS',2:'PARTIAL',1:'ABSENT',0:'N/A'}
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            code=int(arr[i,j])
            ax.text(j,i,labels[code],ha='center',va='center',fontsize=7.8,color=C['ink'],fontweight='bold' if code==3 else 'normal')
    ax.set_xticks(np.arange(-0.5,wide.shape[1],1), minor=True)
    ax.set_yticks(np.arange(-0.5,wide.shape[0],1), minor=True)
    ax.grid(which='minor', color='white', linewidth=1.5)
    ax.tick_params(which='minor', bottom=False, left=False)
    ax.text(0.0,-0.34,'Checklist highlights: traceability items are largely complete, replicate counts are present in 2/7 series,\nselected-endpoint uncertainty is adequate for formal pair assessment in 1/7 series, and EXP10 is often not assessable because uncertainty is missing.', transform=ax.transAxes, ha='left', va='top', fontsize=8.2, color=C['muted'])
    save(fig, figdir, 'FigureS2_reporting_coverage_matrix_FINAL')
    (figdir/'FigureS2_reporting_coverage_matrix_CAPTION.md').write_text(
        '# Figure S2 caption\n\n'
        '**Figure S2. Proposed minimum reporting checklist coverage across the seven literature series.** '
        'Rows correspond to the seven source series and columns correspond to the auditable checklist items EXP01–EXP10. '
        'PASS, PARTIAL, ABSENT and N/A statuses are derived from the frozen Phase A checklist audit. '
        'The matrix is intended to summarize endpoint-level reporting coverage rather than to rank studies globally.\n', encoding='utf-8')

    # ---------- Figure S3 ----------
    neutral=pd.read_csv(out/'analysis/14_FIGURES3_STATE_SPECIFIC_IDENTITY_NEUTRAL.csv').set_index('descriptor')
    proton=pd.read_csv(out/'analysis/14_FIGURES3_STATE_SPECIFIC_IDENTITY_PROTONATED_LOWEST.csv').set_index('descriptor')
    neutral.to_csv(src/'FigureS3_state_specific_identity_neutral.csv')
    proton.to_csv(src/'FigureS3_state_specific_identity_protonated_lowest.csv')
    fig=plt.figure(figsize=(12.8,5.8), dpi=300)
    gs=fig.add_gridspec(1,2,wspace=0.28,left=0.06,right=0.96,top=0.88,bottom=0.18)
    axes=[fig.add_subplot(gs[0,0]), fig.add_subplot(gs[0,1])]
    mats=[neutral, proton]
    titles=['A  Neutral state (45 pair units)','B  Protonated-lowest state (45 pair units)']
    ims=[]
    for ax,mat,title in zip(axes,mats,titles):
        arr=mat.to_numpy(float)
        im=ax.imshow(arr, vmin=0, vmax=1, cmap='cividis', aspect='equal')
        ims.append(im)
        ax.set_title(title, loc='left', fontweight='bold', pad=10)
        ax.set_xticks(range(mat.shape[1]), mat.columns, rotation=45, ha='right')
        ax.set_yticks(range(mat.shape[0]), mat.index)
        for i in range(arr.shape[0]):
            for j in range(arr.shape[1]):
                v=arr[i,j]
                ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=6.9,color='white' if v<0.45 else C['ink'],fontweight='bold' if abs(v-1.0)<1e-12 else 'normal')
        for s in ['top','right','left','bottom']:
            ax.spines[s].set_visible(False)
    cb=fig.colorbar(ims[1], ax=axes, fraction=0.028, pad=0.02)
    cb.set_label('Same-compound nomination', fontsize=9)
    fig.suptitle('State-specific call identity matrices underlying the combined 90-unit Figure 3 matrix', fontsize=14.5, fontweight='bold', y=0.97, color=C['ink'])
    save(fig, figdir, 'FigureS3_state_specific_call_identity_FINAL')
    (figdir/'FigureS3_state_specific_call_identity_CAPTION.md').write_text(
        '# Figure S3 caption\n\n'
        '**Figure S3. State-specific call identity matrices underlying the combined 90-unit Figure 3 matrix.** '
        'Separate matrices are shown for the neutral and protonated-lowest descriptor states, each containing 45 eligible pair units. '
        'The exact gap/hardness/softness identity block is preserved in both states, while the broader shared-information structure differs by state.\n', encoding='utf-8')

    # ---------- Figure 2 update ----------
    cards=pd.read_csv(out/'analysis/15_FIGURE2_WORKFLOW_CARDS.csv')
    checks=pd.read_csv(out/'analysis/15_FIGURE2_CHECKPOINTS.csv')
    cards.to_csv(src/'Figure2_workflow_cards_v43.csv', index=False)
    checks.to_csv(src/'Figure2_workflow_checkpoints_v43.csv', index=False)
    fig=plt.figure(figsize=(16.2,6.5), dpi=300)
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
    xs=[0.03,0.275,0.52,0.765]
    colors=[C['navy'],C['gold'],C['teal'],C['blue']]
    for i,row in cards.iterrows():
        add_card(ax,(xs[i],0.38),0.205,0.47,row['title'],row['body'],colors[i],step=int(row['step']))
        if i<3:
            ax.annotate('',xy=(xs[i+1]-0.01,0.61),xytext=(xs[i]+0.205,0.61),arrowprops=dict(arrowstyle='-|>',color=C['muted'],lw=1.7))
    cx=[0.15,0.5,0.85]
    ccolors=[C['rose'],C['blue'],C['teal']]
    for i,row in checks.iterrows():
        add_card(ax,(cx[i]-0.13,0.07),0.26,0.22,row['checkpoint_title'],row['checkpoint_text'],ccolors[i])
    ax.text(0.5,0.95,'Updated audit workflow with explicit lineage, null-reference and reporting checkpoints',ha='center',va='center',fontsize=15,fontweight='bold',color=C['ink'])
    ax.text(0.5,0.32,'Three explicit checkpoints added for v4.3-CS: descriptor information lineage, within-series label-shuffle reference, and the proposed minimum reporting checklist.',ha='center',va='center',fontsize=9.5,color=C['muted'])
    ax.text(0.5,0.02,'Local concordance audit only — not a global predictive QSAR, prevalence estimate or restored Fe-layer mechanism study.',ha='center',va='bottom',fontsize=9.1,color=C['muted'])
    save(fig, figdir, 'Figure2_audit_workflow_v43_FINAL')
    (figdir/'Figure2_audit_workflow_v43_CAPTION.md').write_text(
        '# Figure 2 caption\n\n'
        '**Figure 2. Updated audit workflow with explicit lineage, null-reference and reporting checkpoints.** '
        'The condition-matched corpus, experimental target, descriptor audit and reliability-output stages are retained from v4.2. '
        'Three explicit checkpoints are added for v4.3-CS: descriptor information lineage, the within-series label-shuffle reference and the proposed minimum reporting checklist.\n', encoding='utf-8')

    print('PHASE_B_FIGURES=PASS')

if __name__=='__main__':
    main()
