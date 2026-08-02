#!/usr/bin/env python3
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

OUT=Path('/mnt/data/CLR_V4_3_CS_FINAL_INTEGRATION_WORK/final_figures')
for sub in ['png','pdf','svg']:
    (OUT/sub).mkdir(parents=True, exist_ok=True)

C={
 'ink':'#1F2937','muted':'#5B6472','border':'#BFCDE0','dash':'#2B5B91',
 'navy':'#173E6A','amber':'#E2A400','teal':'#0E9A89','blue':'#1976B8','red':'#D8391E',
 'white':'#FFFFFF','body':'#FFFFFF'
}
plt.rcParams.update({
 'font.family':'DejaVu Sans','pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'none',
 'figure.facecolor':'white'
})

fig=plt.figure(figsize=(7.2,4.0),dpi=300)
ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')

def card(x,y,w,h,color,number,title,bullets):
    body=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.004,rounding_size=0.018',
                        fc='white',ec=C['border'],lw=1.05,zorder=1)
    ax.add_patch(body)
    hh=0.105
    head=FancyBboxPatch((x,y+h-hh),w,hh,boxstyle='round,pad=0.004,rounding_size=0.018',
                        fc=color,ec=color,lw=1,zorder=2)
    ax.add_patch(head)
    # square off bottom of header while retaining rounded top corners
    ax.add_patch(plt.Rectangle((x,y+h-hh),w,hh*0.54,fc=color,ec='none',zorder=2))
    cx=x+0.028; cy=y+h-hh/2
    ax.add_patch(Circle((cx,cy),0.0145,fc='white',ec='none',zorder=3))
    ax.text(cx,cy,str(number),ha='center',va='center',fontsize=7.6,fontweight='bold',color=color,zorder=4)
    tfs = 5.95 if len(title) > 23 else 7.35
    ax.text(x+0.050,cy,title,ha='left',va='center',fontsize=tfs,fontweight='bold',color='white',zorder=4)
    yy=y+h-hh-0.050
    for b in bullets:
        ax.text(x+0.022,yy,'•',ha='left',va='center',fontsize=8.9,fontweight='bold',color=color)
        ax.text(x+0.039,yy,b,ha='left',va='center',fontsize=6.9,color=C['ink'])
        yy-=0.057

def checkpoint(x,y,w,h,color,title,lines):
    body=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.004,rounding_size=0.014',fc='white',ec=C['border'],lw=1.0,zorder=1)
    ax.add_patch(body)
    hh=0.070
    head=FancyBboxPatch((x,y+h-hh),w,hh,boxstyle='round,pad=0.004,rounding_size=0.014',fc=color,ec=color,lw=1,zorder=2)
    ax.add_patch(head)
    ax.add_patch(plt.Rectangle((x,y+h-hh),w,hh*0.52,fc=color,ec='none',zorder=2))
    tfs = 6.15 if len(title) > 35 else (6.55 if len(title) > 28 else 7.0)
    ax.text(x+w/2,y+h-hh/2,title,ha='center',va='center',fontsize=tfs,fontweight='bold',color='white',zorder=3)
    yy=y+h-hh-0.040
    for line in lines:
        ax.text(x+w/2,yy,line,ha='center',va='center',fontsize=6.55,color=C['ink'])
        yy-=0.031

def solid_arrow(x1,x2,y=0.745):
    ax.add_patch(FancyArrowPatch((x1,y),(x2,y),arrowstyle='-|>',mutation_scale=8.5,lw=1.15,color=C['dash'],connectionstyle='arc3,rad=0',zorder=5))

def dashed_arrow(start,end,rad):
    ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=8.0,lw=1.0,
                                 linestyle=(0,(4,3)),color=C['dash'],
                                 connectionstyle=f'arc3,rad={rad}',zorder=3))

# Top workflow
x=[0.015,0.265,0.515,0.765]; y=0.525; w=0.225; h=0.405
card(x[0],y,w,h,C['navy'],1,'Condition-matched corpus',[
 '7 source series','27 compounds','45 eligible pairs','No cross-source IE pooling'])
card(x[1],y,w,h,C['amber'],2,'Experimental target',[
 'Higher source-reported IE','Condition-matched target','Evidence tiers A-D','Uncertainty stated explicitly'])
card(x[2],y,w,h,C['teal'],3,'Descriptor audit',[
 'Neutral state is primary','Protonated state is exploratory','Primitive + family summaries','Series is the cluster unit'])
card(x[3],y,w,h,C['blue'],4,'Reliability outputs',[
 'Equal-series summaries','Tie-margin robustness','Label-shuffle reference','Checklist + bounded sensitivity'])
solid_arrow(x[0]+w+0.003,x[1]-0.005)
solid_arrow(x[1]+w+0.003,x[2]-0.005)
solid_arrow(x[2]+w+0.003,x[3]-0.005)

# Bottom checkpoints
by=0.135; bh=0.205; bw=0.285
bx=[0.045,0.3575,0.670]
checkpoint(bx[0],by,bw,bh,C['red'],'Descriptor information lineage',[
 'Primitive, exact-identity and','shared-information branches are','separated before aggregation.'])
checkpoint(bx[1],by,bw,bh,C['blue'],'Within-series label-shuffle reference',[
 'Frozen compound-label shuffle;','corpus-specific null reference;','not universal chance accuracy.'])
checkpoint(bx[2],by,bw,bh,C['teal'],'Proposed minimum reporting checklist',[
 'Seven-series audit of endpoint','traceability, replicates and','selected-endpoint uncertainty.'])

# Scientifically correct mappings only
# Descriptor audit -> descriptor lineage
# Reliability outputs -> label-shuffle reference
# Reliability outputs -> reporting checklist
dashed_arrow((x[2]+w*0.48,y),(bx[0]+bw*0.62,by+bh),0.24)
dashed_arrow((x[3]+w*0.45,y),(bx[1]+bw*0.67,by+bh),0.22)
dashed_arrow((x[3]+w*0.72,y),(bx[2]+bw*0.60,by+bh),-0.08)

ax.text(0.5,0.050,'Local concordance audit only - not a global predictive QSAR, prevalence estimate or restored Fe-layer mechanism study.',
        ha='center',va='center',fontsize=6.3,color=C['muted'])

stem='Figure2_audit_workflow_v43_Q1_FINAL_ACCEPTED'
for ext,sub,kw in [('png','png',{'dpi':600}),('pdf','pdf',{}),('svg','svg',{})]:
    fig.savefig(OUT/sub/f'{stem}.{ext}',bbox_inches='tight',facecolor='white',**kw)
plt.close(fig)
print('Figure2 final generated')
