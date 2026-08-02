#!/usr/bin/env python3
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Patch

C={
 'ink':'#1F2937','muted':'#5B6472','line':'#CBD5E1','grid':'#E8EDF3',
 'navy':'#355C7D','navy_soft':'#E7EEF7','teal':'#2A9D8F','teal_soft':'#DFF3EE',
 'gold':'#D89B00','gold_soft':'#FDEBD3','rose':'#C8553D','rose_soft':'#F9E1DD',
 'grey':'#AEB9C8','grey_soft':'#EEF2F6'
}
ORDER=['E_HOMO_eV','E_LUMO_eV','homo_lumo_gap_eV','hardness_eta_eV','softness_S_eV_inv',
       'electronegativity_chi_eV','electrophilicity_omega_eV','deltaN_PhiFe4p82','dipole_D']
SHORT=['HOMO','LUMO','Gap','η','S','χ','ω','ΔN','μ']


def box(ax,xy,w,h,text,fc,ec,fontsize=9.2,weight='normal'):
    p=FancyBboxPatch(xy,w,h,boxstyle='round,pad=0.012,rounding_size=0.018',facecolor=fc,edgecolor=ec,linewidth=1.4)
    ax.add_patch(p); ax.text(xy[0]+w/2,xy[1]+h/2,text,ha='center',va='center',fontsize=fontsize,color=C['ink'],fontweight=weight)
    return p

def arrow(ax,p1,p2,style='-',color=None,lw=1.2):
    ax.annotate('',xy=p2,xytext=p1,arrowprops=dict(arrowstyle='-|>',color=color or C['muted'],lw=lw,linestyle=style,shrinkA=2,shrinkB=2))


def build_matrix_from_upper_triangle(conc: pd.DataFrame) -> pd.DataFrame:
    mat=pd.DataFrame(np.eye(len(ORDER),dtype=float),index=ORDER,columns=ORDER)
    for r in conc.itertuples(index=False):
        mat.loc[r.descriptor_a,r.descriptor_b]=float(r.call_concordance_fraction)
        mat.loc[r.descriptor_b,r.descriptor_a]=float(r.call_concordance_fraction)
    return mat.loc[ORDER,ORDER]


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output-root',required=True,type=Path)
    a=ap.parse_args(); out=a.output_root
    figdir=out/'figures'; src=figdir/'source_data'; src.mkdir(parents=True,exist_ok=True)
    cls=pd.read_csv(out/'analysis/01_DESCRIPTOR_DEPENDENCE_CLASSIFICATION.csv')
    conc=pd.read_csv(out/'analysis/03_DESCRIPTOR_CALL_CONCORDANCE.csv')
    mat=build_matrix_from_upper_triangle(conc)
    dec=pd.read_csv(out/'analysis/04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv')
    intervals=pd.read_csv(out/'analysis/04_EQUAL_SERIES_SCORE_INTERVALS.csv').set_index('summary_code')
    overall=dec[dec.scope=='overall'].set_index('summary_code').score
    scores=pd.DataFrame({
      'summary_code':['RAW9_A0','FAMILY_BALANCED_A0','PRIMITIVE_A0','PRIMITIVE_A10'],
      'label':['Raw nine\nneutral (A0)','Family-balanced\nneutral (A0)','Primitive\nneutral (A0)','Primitive\nmargin-audited (A10)'],
      'score':[overall['RAW9_A0'],overall['FAMILY_BALANCED_A0'],overall['PRIMITIVE_A0'],overall['PRIMITIVE_A10']]
    })
    scores=scores.merge(intervals[['interval_label','lower','upper','note']],how='left',left_on='summary_code',right_index=True)
    cls.to_csv(src/'Figure3_panelA_descriptor_lineage.csv',index=False)
    conc.to_csv(src/'Figure3_panelB_descriptor_concordance_canonical90.csv',index=False)
    msave=mat.copy(); msave.insert(0,'descriptor',msave.index); msave.to_csv(src/'Figure3_panelB_call_identity_90_units.csv',index=False)
    scores.to_csv(src/'Figure3_panelC_equal_series_scores.csv',index=False)

    plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':'white','axes.facecolor':'white',
                         'axes.titlesize':12.5,'axes.labelsize':10.5,'xtick.labelsize':9,'ytick.labelsize':9})
    fig=plt.figure(figsize=(18.2,6.9),dpi=300)
    gs=fig.add_gridspec(1,3,width_ratios=[1.25,1.20,1.02],wspace=0.31,left=0.035,right=0.985,top=0.90,bottom=0.18)
    axA=fig.add_subplot(gs[0,0]); axB=fig.add_subplot(gs[0,1]); axC=fig.add_subplot(gs[0,2])

    # Panel A: formula lineage/dependence map
    axA.set_xlim(0,1); axA.set_ylim(0,1); axA.axis('off')
    axA.set_title('A  Formula lineage and dependence class',loc='left',fontweight='bold',pad=10)
    axA.text(0.02,0.94,'Level 1: primitive inputs',fontsize=9.5,fontweight='bold',color=C['navy'])
    axA.text(0.39,0.94,'Level 2: identical A0 direction',fontsize=9.5,fontweight='bold',color=C['gold'])
    axA.text(0.39,0.44,'Level 3: shared information',fontsize=9.5,fontweight='bold',color=C['teal'])
    box(axA,(0.02,0.72),0.26,0.12,'HOMO',C['navy_soft'],C['navy'],10,'bold')
    box(axA,(0.02,0.54),0.26,0.12,'LUMO',C['navy_soft'],C['navy'],10,'bold')
    box(axA,(0.02,0.14),0.26,0.12,'Dipole μ',C['grey_soft'],C['muted'],10,'bold')
    axA.text(0.15,0.095,'independent-formula branch',ha='center',fontsize=8.5,color=C['muted'])
    box(axA,(0.39,0.72),0.18,0.12,'Gap\nLUMO − HOMO',C['gold_soft'],C['gold'],8.8,'bold')
    box(axA,(0.62,0.72),0.15,0.12,'η = Gap/2',C['gold_soft'],C['gold'],8.8,'bold')
    box(axA,(0.82,0.72),0.15,0.12,'S = 1/η',C['gold_soft'],C['gold'],8.8,'bold')
    box(axA,(0.39,0.26),0.22,0.12,'χ = −(HOMO+LUMO)/2',C['teal_soft'],C['teal'],8.3,'bold')
    box(axA,(0.70,0.34),0.25,0.12,'ω = χ²/(2η)',C['teal_soft'],C['teal'],8.8,'bold')
    box(axA,(0.70,0.14),0.25,0.12,'ΔN = (4.82−χ)/(2η)',C['teal_soft'],C['teal'],8.3,'bold')
    arrow(axA,(0.28,0.78),(0.39,0.78)); arrow(axA,(0.28,0.60),(0.39,0.78))
    arrow(axA,(0.57,0.78),(0.62,0.78)); arrow(axA,(0.77,0.78),(0.82,0.78))
    arrow(axA,(0.28,0.78),(0.39,0.34),style='--',color=C['teal']); arrow(axA,(0.28,0.60),(0.39,0.34),style='--',color=C['teal'])
    arrow(axA,(0.61,0.32),(0.70,0.40),style='--',color=C['teal']); arrow(axA,(0.69,0.72),(0.78,0.46),style='--',color=C['teal'])
    arrow(axA,(0.61,0.30),(0.70,0.20),style='--',color=C['teal']); arrow(axA,(0.69,0.72),(0.78,0.26),style='--',color=C['teal'])
    axA.text(0.68,0.655,'Gap, η and S nominate the same compound at A0',ha='center',fontsize=8.6,color=C['gold'],fontweight='bold')
    axA.text(0.67,0.505,'Dashed arrows: reused frontier/gap information;\nnot necessarily identical pair directions',ha='center',fontsize=8.2,color=C['muted'])

    # Panel B: 90-unit identity matrix, sourced from the canonical upper-triangle concordance table.
    arr=mat.to_numpy(float)
    im=axB.imshow(arr,vmin=0,vmax=1,cmap='cividis',aspect='equal')
    axB.set_title('B  A0 call identity across 90 pair-state units',loc='left',fontweight='bold',pad=10)
    axB.set_xticks(range(9),SHORT,rotation=45,ha='right'); axB.set_yticks(range(9),SHORT)
    for i in range(9):
        for j in range(9):
            v=arr[i,j]
            axB.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=7.4,color='white' if v<0.45 else C['ink'],fontweight='bold' if v==1 else 'normal')
    axB.add_patch(Rectangle((-0.47,-0.47),7.94,7.94,fill=False,edgecolor=C['teal'],linewidth=2.0,linestyle=(0,(4,3))))
    axB.add_patch(Rectangle((1.53,1.53),2.94,2.94,fill=False,edgecolor=C['rose'],linewidth=2.6))
    axB.add_patch(Rectangle((7.53,-0.47),0.94,8.94,fill=False,edgecolor=C['muted'],linewidth=1.6))
    axB.add_patch(Rectangle((-0.47,7.53),8.94,0.94,fill=False,edgecolor=C['muted'],linewidth=1.6))
    axB.set_xlim(-0.5,8.5); axB.set_ylim(8.5,-0.5)
    cb=fig.colorbar(im,ax=axB,fraction=0.046,pad=0.03); cb.set_label('Same-compound nomination',fontsize=9); cb.ax.tick_params(labelsize=8)
    handles=[Patch(facecolor='none',edgecolor=C['rose'],linewidth=2,label='Exact A0 identity: Gap/η/S'),
             Patch(facecolor='none',edgecolor=C['teal'],linewidth=2,linestyle='--',label='Frontier-derived/shared information')]
    axB.legend(handles=handles,frameon=False,loc='upper center',bbox_to_anchor=(0.5,-0.15),fontsize=8.4,ncol=1)

    # Panel C: same-weighting score decomposition with descriptive primitive-score intervals.
    colors=[C['grey'],C['gold'],C['navy'],C['teal']]
    x=np.arange(4); bars=axC.bar(x,scores.score,color=colors,edgecolor=C['ink'],linewidth=1.0,width=0.72)
    axC.set_title('C  Aggregation consequence under\nidentical equal-series weighting',loc='left',fontweight='bold',pad=10)
    axC.set_ylim(0.45,0.67); axC.axhline(0.5,color=C['muted'],lw=1.1,ls=(0,(4,3)))
    axC.text(3.45,0.502,'descriptive 0.5 reference',ha='right',va='bottom',fontsize=7.7,color=C['muted'])
    axC.set_ylabel('Directional concordance score'); axC.set_xticks(x,scores.label)
    axC.grid(axis='y',color=C['grid'],linewidth=0.8); axC.set_axisbelow(True)
    for spine in ['top','right']: axC.spines[spine].set_visible(False)
    for idx,(b,v) in enumerate(zip(bars,scores.score)):
        axC.text(b.get_x()+b.get_width()/2,v+0.004,f'{v:.3f}',ha='center',va='bottom',fontsize=9.5,fontweight='bold',color=C['ink'])
        code=scores.iloc[idx].summary_code
        lower=scores.iloc[idx].lower
        upper=scores.iloc[idx].upper
        if pd.notna(lower) and pd.notna(upper) and code.startswith('PRIMITIVE'):
            axC.errorbar(b.get_x()+b.get_width()/2,v,
                         yerr=np.array([[v-lower],[upper-v]]), fmt='none',
                         ecolor=C['rose'], elinewidth=1.6, capsize=4, capthick=1.6, zorder=5)
    diff=float(overall['RAW9_A0']-overall['PRIMITIVE_A0'])
    y=0.654; axC.plot([0,0,2,2],[y-0.004,y,y,y-0.004],color=C['rose'],lw=1.7)
    axC.text(1,y+0.002,f'raw-nine − primitive = +{diff:.4f}',ha='center',va='bottom',fontsize=8.9,fontweight='bold',color=C['rose'])
    prim_a0=scores[scores.summary_code=='PRIMITIVE_A0'].iloc[0]
    prim_a10=scores[scores.summary_code=='PRIMITIVE_A10'].iloc[0]
    note=(
        f'Primitive A0 interval: {prim_a0.lower:.3f}–{prim_a0.upper:.3f}; includes 0.5\n'
        f'Primitive A10 interval: {prim_a10.lower:.3f}–{prim_a10.upper:.3f}; includes 0.5\n'
        'Intervals are seven-series resampling sensitivity ranges, not calibrated population CIs.'
    )
    axC.text(0.99,0.95,note,transform=axC.transAxes,ha='right',va='top',fontsize=7.3,color=C['muted'],bbox=dict(boxstyle='round,pad=0.28',facecolor='white',edgecolor=C['line'],alpha=0.95))
    axC.text(0.5,-0.29,'Repeated weighting changes the summary; when redundancy is removed, the primitive score is not cleanly separated from 0.5 by the descriptive seven-series interval.\nA0 denotes the neutral no-tie baseline; A10 denotes the conservative tie-margin audit. Null calibration against the frozen within-series label-shuffle reference is reported separately.',transform=axC.transAxes,ha='center',fontsize=8.1,color=C['muted'])

    fig.suptitle('Algebraic information reuse and its effect on apparent descriptor concordance',fontsize=15.5,fontweight='bold',y=0.985,color=C['ink'])
    for ext in ['png','pdf','svg']:
        fig.savefig(figdir/f'Figure3_algebraic_redundancy_FINAL.{ext}',dpi=400,bbox_inches='tight',facecolor='white')
    plt.close(fig)
    caption=(
      '# Figure 3 caption - Phase A candidate\n\n'
      '**Figure 3. Algebraic information reuse and its effect on apparent descriptor concordance.** '
      '(A) The frozen descriptor architecture separates primitive inputs, an algebraically identical A0 directional block '
      '(gap, hardness and softness), and shared-information derivatives that reuse frontier-orbital and gap information without necessarily producing identical pair nominations. '
      'Dipole is retained as a separate formula branch. '
      '(B) The call-identity matrix reports the proportion of the 90 eligible pair-state units on which two descriptors nominate the same compound; '
      'the matrix is rendered from the canonical 90-unit concordance table rebuilt directly from the frozen registry. '
      'The solid outline marks the exact gap/hardness/softness A0 block; the dashed outline marks the broader frontier-derived/shared-information branch. '
      '(C) Under the same equal-series weighting, the neutral raw-nine score is 0.6253, the family-balanced neutral score is 0.5868, the primitive neutral score is 0.5694, and the margin-audited primitive A10 score is 0.5641. Here A0 denotes the neutral no-tie baseline and A10 denotes the conservative tie-margin audit. '
      'The raw-nine minus primitive contrast is +0.0559 and is interpreted as an aggregation effect or apparent concordance increase under redundant weighting, not universal inflation or independent chemical support. '
      'For the primitive summaries, the seven-series resampling sensitivity intervals include the descriptive 0.5 reference (A0: 0.4705-0.6610; A10: 0.4802-0.6315), so once redundancy is removed the residual signal is not cleanly separated from 0.5 by this descriptive interval alone. '
      'The 0.5 line is descriptive only. These ranges are sensitivity intervals rather than calibrated population confidence intervals or equivalence tests; null calibration against the frozen within-series label-shuffle reference is reported separately.\n'
    )
    (figdir/'Figure3_algebraic_redundancy_CAPTION.md').write_text(caption,encoding='utf-8')
    print('FIGURE3_GENERATION=PASS')
if __name__=='__main__': main()
