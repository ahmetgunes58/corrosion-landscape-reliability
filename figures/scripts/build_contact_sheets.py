#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT=Path('/mnt/data/CLR_V4_3_CS_Q1_FIGURE_POLISH_2026-08-01')
PNG=ROOT/'figures/png'
OUT=ROOT/'render_qa'
OUT.mkdir(exist_ok=True)

try:
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
    small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
except Exception:
    font=ImageFont.load_default(); small=font


def fit(im, box):
    im=im.convert('RGB')
    im.thumbnail(box, Image.Resampling.LANCZOS)
    canvas=Image.new('RGB',box,'white')
    x=(box[0]-im.width)//2; y=(box[1]-im.height)//2
    canvas.paste(im,(x,y))
    return canvas


def sheet(items, path, cols=2, cell=(1800,1150), margin=50):
    rows=(len(items)+cols-1)//cols
    W=cols*cell[0]+(cols+1)*margin
    H=rows*(cell[1]+70)+(rows+1)*margin
    canvas=Image.new('RGB',(W,H),'white')
    d=ImageDraw.Draw(canvas)
    for idx,(label,p) in enumerate(items):
        r=idx//cols; c=idx%cols
        x=margin+c*cell[0]+c*margin
        y=margin+r*(cell[1]+70)+r*margin
        d.text((x,y),label,font=font,fill='#1F2937')
        im=Image.open(p)
        fitted=fit(im,cell)
        canvas.paste(fitted,(x,y+55))
        d.rectangle((x,y+55,x+cell[0],y+55+cell[1]),outline='#CBD5E1',width=2)
    canvas.save(path,dpi=(200,200))
    canvas.save(path.with_suffix('.pdf'),'PDF',resolution=200.0)

main=[
 ('Figure 1 — retained',PNG/'Figure1_chemical_context_FINAL.png'),
 ('Figure 2 — Q1 polished',PNG/'Figure2_audit_workflow_v43_Q1_FINAL.png'),
 ('Figure 3 — Q1 polished',PNG/'Figure3_algebraic_redundancy_Q1_FINAL.png'),
 ('Figure 4 — Q1 polished',PNG/'Figure4_robustness_heterogeneity_Q1_FINAL.png'),
 ('Figure 5 — retained',PNG/'Figure5_bounded_MC02_FINAL.png'),
]
supp=[
 ('Figure S1a — retained',PNG/'FigureS1a_structure_atlas_FINAL.png'),
 ('Figure S1b — retained',PNG/'FigureS1b_structure_atlas_FINAL.png'),
 ('Figure S2 — Q1 polished',PNG/'FigureS2_reporting_coverage_matrix_Q1_FINAL.png'),
 ('Figure S3 — Q1 polished',PNG/'FigureS3_state_specific_call_identity_Q1_FINAL.png'),
]
sheet(main,OUT/'CONTACT_SHEET_MAIN_FIGURES_Q1.png',cols=2)
sheet(supp,OUT/'CONTACT_SHEET_SUPPLEMENTARY_FIGURES_Q1.png',cols=2)
print('CONTACT_SHEETS=PASS')
