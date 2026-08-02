from pathlib import Path
import shutil, zipfile, hashlib, re, html, math, textwrap
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image, ImageDraw
import cairosvg
from rdkit import Chem
from rdkit.Chem import Draw, rdDepictor

PREV = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parents[1]
ZIP = OUT.parent / 'CLR_Q1_FINAL_FIGURES_v1_1_REGENERATED.zip'

for sub in ['png','pdf','svg','scripts','source_data']:
    (OUT/sub).mkdir(parents=True, exist_ok=True)

# Figures 2–4 and source_data are bundled in the package.

C = {
    'ink':'#1F2937','muted':'#5B6472','line':'#CBD5E1','panel':'#F7F9FC','panel2':'#EEF2F6',
    'navy':'#355C7D','navy_soft':'#E6EEF7','teal':'#2A9D8F','teal_soft':'#DFF3EE',
    'blue':'#3B82B6','blue_soft':'#DCEAF6','orange':'#D97706','orange_soft':'#FBE8D0',
    'gold':'#D89B00','rose':'#C8553D'
}
plt.rcParams.update({'font.family':'DejaVu Sans','axes.titlesize':13.5,'axes.labelsize':11.5,
                     'xtick.labelsize':10.5,'ytick.labelsize':10.5,'figure.facecolor':'white','axes.facecolor':'white'})

def svg_text(x,y,value,size=20,weight='normal',anchor='start',fill=None):
    fill = fill or C['ink']
    return (f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{html.escape(str(value))}</text>')

def save_svg(svg, stem, png_width, png_height):
    (OUT/'svg'/f'{stem}.svg').write_text(svg, encoding='utf-8')
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=str(OUT/'pdf'/f'{stem}.pdf'))
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT/'png'/f'{stem}.png'),
                      output_width=png_width, output_height=png_height)

def rdkit_inner(smiles, w=360, h=220, reference=None, font_size=24, bond_length=34):
    mol = Chem.MolFromSmiles(smiles)
    if reference is None:
        rdDepictor.Compute2DCoords(mol)
    else:
        try:
            rdDepictor.GenerateDepictionMatching2DStructure(mol, reference, acceptFailure=True)
        except Exception:
            rdDepictor.Compute2DCoords(mol)
    drawer = Draw.MolDraw2DSVG(w,h)
    opts = drawer.drawOptions(); opts.clearBackground=False; opts.padding=0.01
    opts.fixedBondLength=bond_length
    drawer.DrawMolecule(mol); drawer.FinishDrawing()
    raw=drawer.GetDrawingText()
    inner=re.sub(r'^.*?<svg[^>]*>','',raw,count=1,flags=re.S).rsplit('</svg>',1)[0]
    return mol, inner

def card(parts,x,y,w,h,fill='white',stroke=None,radius=18):
    stroke = stroke or C['line']
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')

# ---------------- Figure 1 ----------------
f1 = pd.read_csv(OUT/'source_data/figure1_selected_structures.csv').set_index('compound_id')
cache={}
for cid,row in f1.iterrows():
    _,cache[cid]=rdkit_inner(row['canonical_SMILES'],w=340,h=200,font_size=24,bond_length=34)

def mol_group(cid,x,y,w,h):
    return f'<g transform="translate({x},{y}) scale({w/340},{h/200})">{cache[cid]}</g>'

W,H=1800,900
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">','<rect width="100%" height="100%" fill="white"/>']
card(parts,30,30,980,820,fill=C['panel'])
parts += [svg_text(55,72,'A',28,'bold'), svg_text(100,72,'Upadhyay anchor neighbourhood',22,'bold'),
          svg_text(100,98,'MC02 is shown within its local scaffold context.',16,fill=C['muted'])]
for cid,x in [('L1',70),('L2',365),('L5',660)]:
    card(parts,x,125,250,215); parts.append(mol_group(cid,x+18,140,214,120))
    parts.append(svg_text(x+125,286,cid,22,'bold','middle'))
    parts.append(svg_text(x+125,312,f1.loc[cid,'substituent'],17,anchor='middle',fill=C['muted']))
card(parts,65,380,910,420,fill=C['teal_soft'],stroke=C['teal'],radius=22)
parts += [svg_text(90,418,'MC02 bounded diagnostic case',22,'bold',fill=C['teal']),
          svg_text(90,444,'Within-series contrast only; no global substituent or mechanism claim.',16,fill=C['muted'])]
for cid,x in [('L3',140),('L6',590)]:
    card(parts,x,480,300,250); parts.append(mol_group(cid,x+24,500,252,135))
    accent=C['teal'] if cid=='L3' else C['rose']
    parts += [svg_text(x+150,668,cid,24,'bold','middle'),
              svg_text(x+150,695,f1.loc[cid,'substituent'],18,anchor='middle',fill=accent),
              svg_text(x+150,720,f"IE = {float(f1.loc[cid,'IE']):.2f}%",15,anchor='middle',fill=C['muted'])]
parts.append(svg_text(515,615,'vs',25,'normal','middle',C['muted']))

card(parts,1045,30,725,340,fill=C['panel'])
parts += [svg_text(1070,72,'B',28,'bold'), svg_text(1115,72,'Dutta A-class comparator',22,'bold')]
for cid,x in [('DUT_4NPBI',1090),('DUT_PBI',1450)]:
    card(parts,x,120,250,170); parts.append(mol_group(cid,x+18,135,214,95))
    label='4NPBI' if cid=='DUT_4NPBI' else 'PBI'
    parts += [svg_text(x+125,254,label,20,'bold','middle'),
              svg_text(x+125,280,f1.loc[cid,'substituent'],16,anchor='middle',fill=C['gold'] if cid=='DUT_4NPBI' else C['muted'])]
parts += [svg_text(1415,215,'vs',23,'normal','middle',C['muted']),
          svg_text(1408,325,'Formally resolved direction (evidence tier A)',16,'bold','middle',C['gold'])]

card(parts,1045,400,725,450,fill=C['panel'])
parts += [svg_text(1070,442,'C',28,'bold'), svg_text(1115,442,'Prajila progression comparator',22,'bold')]
for cid,label,x in [('PRA_HATD','HATD',1080),('PRA_MATD','MATD',1320),('PRA_DMATD','DMATD',1560)]:
    card(parts,x,485,190,235); parts.append(mol_group(cid,x+12,505,166,105))
    parts += [svg_text(x+95,648,label,19,'bold','middle'),
              svg_text(x+95,673,f1.loc[cid,'substituent'],15,anchor='middle',fill=C['blue']),
              svg_text(x+95,698,f"IE = {float(f1.loc[cid,'IE']):.2f}%",14,anchor='middle',fill=C['muted'])]
for x in [1295,1535]:
    parts.append(f'<path d="M {x+7} 585 L {x-6} 595 L {x+7} 605" fill="none" stroke="{C["muted"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
parts += [svg_text(1408,770,'Comparator for descriptor-concordance progression',16,'bold','middle',C['blue']),
          svg_text(1408,800,'Not used as pooled effect-size evidence',15,anchor='middle',fill=C['muted']),'</svg>']
save_svg(''.join(parts),'Figure1_chemical_context_FINAL',3600,1800)

# ---------------- Figure 5 ----------------
fam=pd.read_csv(OUT/'source_data/figure5_family_patterns.csv',encoding='utf-8-sig')
prov=pd.read_csv(OUT/'source_data/figure5_provenance.csv',encoding='utf-8-sig')
r2=pd.read_csv(OUT/'source_data/figure5_r2scan.csv')
fig=plt.figure(figsize=(15.5,5.8),dpi=300)
gs=fig.add_gridspec(1,3,width_ratios=[1.22,1.0,0.88],wspace=0.34)
ax1=fig.add_subplot(gs[0,0]); ax2=fig.add_subplot(gs[0,1]); ax3=fig.add_subplot(gs[0,2])
family_order=['family_donor_transfer','family_acceptor_electrophilicity','family_gap_softness','family_dipole_orientation']
family_labels=['Donor /\ntransfer','Acceptor /\nelectrophilicity','Gap /\nsoftness','Dipole /\norientation']
cases=['MC02 L3/L6','Dutta 4NPBI/PBI']; case_labels=['MC02\nL3/L6','Dutta tier-A\n4NPBI/PBI']
mat=np.array([[fam[(fam['case']==case)&(fam['family']==family)]['score'].iloc[0] for family in family_order] for case in cases])
ax1.set_xlim(-0.5,3.5); ax1.set_ylim(-0.5,1.5)
for i in range(2):
    for j in range(4):
        concord=mat[i,j]>=0.5; face=C['blue_soft'] if concord else C['orange_soft']; edge=C['blue'] if concord else C['orange']
        ax1.add_patch(Rectangle((j-0.5,0.5-i),1,1,facecolor=face,edgecolor=edge,linewidth=1.9))
        ax1.text(j,1-i+0.10,'+' if concord else '−',ha='center',va='center',fontsize=18,fontweight='bold',color=edge)
        ax1.text(j,1-i-0.12,'Concordant' if concord else 'Discordant',ha='center',va='center',fontsize=9.8,fontweight='bold',color=edge)
ax1.set_xticks(range(4)); ax1.set_xticklabels(family_labels); ax1.set_yticks([1,0]); ax1.set_yticklabels(case_labels)
ax1.set_title('A  Family-level concordance matrix',loc='left',fontweight='bold'); ax1.tick_params(length=0)
for s in ax1.spines.values(): s.set_visible(False)

ax2.axis('off'); ax2.set_title('B  Experimental provenance',loc='left',fontweight='bold',pad=10)
cards=[(0.61,'MC02 (Upadhyay)','Evidence tier D','ΔIE = 13.951 percentage points','Selected-endpoint uncertainty not reported',C['navy_soft'],C['navy']),
       (0.18,'DUT_4NPBI / DUT_PBI','Evidence tier A','ΔIE = 8.000 percentage points','Direction formally resolved',C['teal_soft'],C['teal'])]
for y,title,tier,die,note,face,edge in cards:
    ax2.add_patch(FancyBboxPatch((0.05,y),0.90,0.28,boxstyle='round,pad=0.015,rounding_size=0.02',transform=ax2.transAxes,fc=face,ec=edge,lw=1.7))
    ax2.text(0.10,y+0.22,title,transform=ax2.transAxes,fontsize=12.5,fontweight='bold',color=C['ink'])
    ax2.text(0.10,y+0.15,tier,transform=ax2.transAxes,fontsize=11.5,color=C['ink'])
    ax2.text(0.10,y+0.10,die,transform=ax2.transAxes,fontsize=11.2,color=C['ink'])
    ax2.text(0.10,y+0.045,note,transform=ax2.transAxes,fontsize=10.2,color=C['muted'])
ax2.text(0.06,0.03,'Response magnitudes are not pooled across studies.',transform=ax2.transAxes,fontsize=10,color=C['muted'],style='italic')

r2['order']=r2['metric'].map({'HOMO':0,'LUMO':1,'gap':2}); r2=r2.sort_values('order')
bar_colors=[C['blue'] if favored=='L3' else C['orange'] for favored in r2['r2scan_predicted_higher_IE']]
y=np.arange(len(r2))
ax3.barh(y,r2['absolute_r2scan_pair_margin_eV'],color=bar_colors,edgecolor=C['ink'],linewidth=1.0)
ax3.set_yticks(y); ax3.set_yticklabels(['HOMO','LUMO','Gap']); ax3.invert_yaxis(); ax3.set_xlabel('Absolute pair margin (eV)')
ax3.set_title('C  Selected r2SCAN-3c sensitivity check',loc='left',fontweight='bold')
for yi,row in zip(y,r2.itertuples()):
    ax3.text(row.absolute_r2scan_pair_margin_eV+0.035,yi,row.r2scan_predicted_higher_IE,va='center',fontsize=11,fontweight='bold',color=C['ink'])
ax3.grid(axis='x',color=C['panel2'],linewidth=0.9); ax3.set_axisbelow(True)
for s in ['top','right']: ax3.spines[s].set_visible(False)
ax3.text(0.02,-0.18,'Each bar is one L3–L6 descriptor margin;\ncolor and label identify the favored compound.',transform=ax3.transAxes,fontsize=9.3,color=C['muted'])
fig.subplots_adjust(left=0.055,right=0.985,top=0.90,bottom=0.22,wspace=0.34)
for ext in ['png','pdf','svg']:
    fig.savefig(OUT/ext/f'Figure5_bounded_MC02_FINAL.{ext}',dpi=400,bbox_inches='tight')
plt.close(fig)

# ---------------- Figure S1a / S1b ----------------
structures=pd.read_csv(OUT/'source_data/compound_structure_registry_v01.csv').set_index('compound_id')
series_groups={
'UPAD':['L1','L2','L3','L4','L5','L6','L7'],
'DUTTA':['DUT_2APBI','DUT_2NPBI','DUT_4APBI','DUT_4NPBI','DUT_PBI'],
'PRAJILA':['PRA_DMATD','PRA_HATD','PRA_MATD'],
'ODEW':['NPPABT','NPPACH'],
'OKEY':['HMAMB','HNCAMB','TMCAMB','TMCATP'],
'GOPI':['GOP_ATA','GOP_FTA','GOP_TA','GOP_VTA'],
'INDAZOLE':['AIA','NIA']}
series_titles={'UPAD':'Upadhyay anchor series','DUTTA':'Dutta nitro-control series','PRAJILA':'Prajila progression-control series','ODEW':'Odewole support series','OKEY':'Okey support series','GOPI':'Gopi support series','INDAZOLE':'Indazole support series'}

def orient_horizontal(mol):
    conf = mol.GetConformer()
    pts = np.array([[conf.GetAtomPosition(i).x, conf.GetAtomPosition(i).y] for i in range(mol.GetNumAtoms())], dtype=float)
    center = pts.mean(axis=0)
    centered = pts - center
    if mol.GetNumAtoms() > 1:
        cov = centered.T @ centered
        vals, vecs = np.linalg.eigh(cov)
        major = vecs[:, np.argmax(vals)]
        angle = np.arctan2(major[1], major[0])
        c, s = np.cos(-angle), np.sin(-angle)
        rot = np.array([[c, -s], [s, c]])
        rotated = centered @ rot.T
        for i, (x, y) in enumerate(rotated):
            conf.SetAtomPosition(i, (float(x), float(y), 0.0))
    return mol

def aligned_series_svg(ids,w=430,h=260):
    cache={}
    for cid in ids:
        mol=Chem.MolFromSmiles(structures.loc[cid,'canonical_SMILES'])
        rdDepictor.Compute2DCoords(mol)
        orient_horizontal(mol)
        d=Draw.MolDraw2DSVG(w,h); opts=d.drawOptions(); opts.clearBackground=False; opts.padding=0.008; opts.fixedBondLength=38
        d.DrawMolecule(mol); d.FinishDrawing(); raw=d.GetDrawingText()
        cache[cid]=re.sub(r'^.*?<svg[^>]*>','',raw,count=1,flags=re.S).rsplit('</svg>',1)[0]
    return cache
series_mols={k:aligned_series_svg(v) for k,v in series_groups.items()}
A4_W,A4_H=4200,2970; MARGIN=70

def add_series(parts,key,x,y,box_w,box_h,ncols):
    ids=series_groups[key]; nrows=math.ceil(len(ids)/ncols); header_h=88; gap=22; pad=28
    tile_w=(box_w-2*pad-(ncols-1)*gap)/ncols; tile_h=(box_h-header_h-2*pad-(nrows-1)*gap)/nrows
    parts.append(f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="22" fill="{C["panel"]}" stroke="{C["line"]}" stroke-width="2"/>')
    parts.append(f'<rect x="{x}" y="{y}" width="{box_w}" height="{header_h}" rx="22" fill="{C["panel2"]}" stroke="none"/>')
    parts.append(f'<rect x="{x}" y="{y+58}" width="{box_w}" height="30" fill="{C["panel2"]}" stroke="none"/>')
    parts.append(svg_text(x+28,y+46,f'{key}  {series_titles[key]}',28,'bold'))
    parts.append(svg_text(x+box_w-28,y+46,f'n = {len(ids)}',20,anchor='end',fill=C['muted']))
    for idx,cid in enumerate(ids):
        row=idx//ncols; col=idx%ncols; items=min(ncols,len(ids)-row*ncols)
        row_width=items*tile_w+(items-1)*gap; row_x=x+(box_w-row_width)/2
        tx=row_x+col*(tile_w+gap); ty=y+header_h+pad+row*(tile_h+gap)
        parts.append(f'<rect x="{tx}" y="{ty}" width="{tile_w}" height="{tile_h}" rx="18" fill="white" stroke="{C["line"]}" stroke-width="1.7"/>')
        mol_h=tile_h-82
        scale=min((tile_w-28)/430, mol_h/260)
        ox=tx+(tile_w-430*scale)/2; oy=ty+12+(mol_h-260*scale)/2
        parts.append(f'<g transform="translate({ox},{oy}) scale({scale})">{series_mols[key][cid]}</g>')
        parts.append(svg_text(tx+tile_w/2,ty+tile_h-45,cid,23,'bold','middle'))
        parts.append(svg_text(tx+tile_w/2,ty+tile_h-17,structures.loc[cid,'substituent'],19,anchor='middle',fill=C['blue']))

parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{A4_W}" height="{A4_H}" viewBox="0 0 {A4_W} {A4_H}">','<rect width="100%" height="100%" fill="white"/>']
add_series(parts,'UPAD',MARGIN,MARGIN,A4_W-2*MARGIN,1510,4)
add_series(parts,'DUTTA',MARGIN,1630,A4_W-2*MARGIN,1270,3)
parts.append('</svg>'); save_svg(''.join(parts),'FigureS1a_structure_atlas_FINAL',5040,3564)

parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{A4_W}" height="{A4_H}" viewBox="0 0 {A4_W} {A4_H}">','<rect width="100%" height="100%" fill="white"/>']
half_w=(A4_W-2*MARGIN-40)/2
add_series(parts,'OKEY',MARGIN,MARGIN,half_w,1370,2)
add_series(parts,'GOPI',MARGIN+half_w+40,MARGIN,half_w,1370,2)
bottom_y=1510; lower_h=1390; lower_gap=40
prajila_w=2440
right_x=MARGIN+prajila_w+lower_gap
right_w=A4_W-MARGIN-right_x
add_series(parts,'PRAJILA',MARGIN,bottom_y,prajila_w,lower_h,3)
small_h=(lower_h-lower_gap)/2
add_series(parts,'ODEW',right_x,bottom_y,right_w,small_h,2)
add_series(parts,'INDAZOLE',right_x,bottom_y+small_h+lower_gap,right_w,small_h,2)
parts.append('</svg>'); save_svg(''.join(parts),'FigureS1b_structure_atlas_FINAL',5040,3564)

print('Figures 1, 5, S1a and S1b regenerated successfully.')
