from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path('/mnt/data/CLR_V4_3_CS_PHASE_C2_2026-08-01')
SRC=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/CLR_V4_3_CS_PHASE_A_FINALIZED_2026-08-01/analysis')
dist=pd.read_csv(SRC/'06_WITHIN_SERIES_LABEL_SHUFFLE_JOINT_DISTRIBUTION.csv')
res=pd.read_csv(SRC/'06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv').set_index('profile')
dist.to_csv(ROOT/'source_data/FigureS4_label_shuffle_joint_distribution.csv',index=False)
res.reset_index().to_csv(ROOT/'source_data/FigureS4_label_shuffle_results.csv',index=False)

C={'ink':'#1F2937','muted':'#5B6472','grid':'#E8EDF3','navy':'#355C7D','teal':'#2A9D8F','rose':'#C8553D'}
plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':'white','axes.facecolor':'white','axes.titlesize':12,'axes.labelsize':10,'xtick.labelsize':9,'ytick.labelsize':9})
fig,axes=plt.subplots(1,2,figsize=(12.8,4.8),dpi=300,sharey=True)
for ax,profile,color,title in zip(axes,['A0','A10'],[C['navy'],C['teal']],['A  Neutral no-tie baseline (A0)','B  Conservative tie-margin audit (A10)']):
    d=dist[dist.profile==profile].sort_values('score')
    r=res.loc[profile]
    ax.plot(d['score'],d['probability'],color=color,lw=1.8)
    ax.fill_between(d['score'],d['probability'],color=color,alpha=0.16)
    ax.axvline(float(r['null_mean']),color=C['muted'],lw=1.1,ls=(0,(4,3)))
    ax.axvline(float(r['observed_equal_series_score']),color=C['rose'],lw=2.0)
    ax.axvspan(float(r['null_q025']),float(r['null_q975']),color=C['muted'],alpha=0.10)
    ax.set_title(title,loc='left',fontweight='bold',pad=8)
    ax.set_xlabel('Equal-series primitive score')
    ax.grid(axis='y',color=C['grid'],lw=0.8)
    ax.set_axisbelow(True)
    ax.text(0.02,0.96,f"Observed = {r['observed_equal_series_score']:.3f}\nNull 95% range = {r['null_q025']:.3f}-{r['null_q975']:.3f}\nUpper-tail p = {r['upper_tail_p_plus1']:.3f}",transform=ax.transAxes,ha='left',va='top',fontsize=8.4,color=C['ink'],bbox=dict(boxstyle='round,pad=0.3',facecolor='white',edgecolor='#CBD5E1',alpha=0.95))
    for s in ['top','right']: ax.spines[s].set_visible(False)
axes[0].set_ylabel('Exact label-assignment probability')
fig.suptitle('Exact within-series label-shuffle reference distributions',fontsize=14.5,fontweight='bold',y=0.98,color=C['ink'])
fig.text(0.5,0.015,'Shaded bands denote the exact central 95% reference ranges. Red lines mark the observed scores; dashed lines mark the null means.',ha='center',fontsize=8.5,color=C['muted'])
fig.subplots_adjust(left=0.075,right=0.985,top=0.86,bottom=0.17,wspace=0.18)
for ext in ['png','pdf','svg']:
    fig.savefig(ROOT/'figures'/f'FigureS4_exact_label_shuffle_reference_FINAL.{ext}',dpi=600,bbox_inches='tight',facecolor='white')
plt.close(fig)
print('FIGURE_S4=PASS')
