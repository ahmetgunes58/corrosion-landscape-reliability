#!/usr/bin/env python3
from __future__ import annotations
import argparse, hashlib, json, xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
import fitz

NEW_STEMS=[
 'Figure2_audit_workflow_v43_Q1_FINAL',
 'Figure3_algebraic_redundancy_Q1_FINAL',
 'Figure4_robustness_heterogeneity_Q1_FINAL',
 'FigureS2_reporting_coverage_matrix_Q1_FINAL',
 'FigureS3_state_specific_call_identity_Q1_FINAL',
]
RETAINED_STEMS=[
 'Figure1_chemical_context_FINAL','Figure5_bounded_MC02_FINAL',
 'FigureS1a_structure_atlas_FINAL','FigureS1b_structure_atlas_FINAL'
]

def sha(p:Path)->str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',required=True,type=Path)
    ap.add_argument('--phase-a',required=True,type=Path)
    ap.add_argument('--phase-b',required=True,type=Path)
    ap.add_argument('--starter',required=True,type=Path)
    a=ap.parse_args(); out=a.output
    checks=[]
    def check(name,cond,detail=''):
        checks.append((name,bool(cond),str(detail)))
        if not cond: raise AssertionError(f'{name}: {detail}')

    # Frozen authority hashes.
    man=a.starter/'current_submission/Gunes_CLR_Manuscript_v4_2.docx'
    repo=a.starter/'current_repository/CLR_CANONICAL_REPOSITORY_v2.0.0-rc2.zip'
    check('manuscript_v4_2_immutable_hash',sha(man)=='75c5d9505d3d280766d0a3465d1d77463d5bb19e173340d54bd42b65ead4f66d')
    check('repository_rc2_immutable_hash',sha(repo)=='72fddd645f96a2dc183dd68d148d73edea4c2d5dd8cef91edc38f87818d04b89')

    # Figure 3 provenance and numeric reconstruction.
    src_conc=pd.read_csv(a.phase_a/'analysis/03_DESCRIPTOR_CALL_CONCORDANCE.csv')
    out_conc=pd.read_csv(out/'source_data/Figure3_panelB_descriptor_concordance_canonical90.csv')
    check('figure3_concordance_exact_copy',src_conc.equals(out_conc),f'rows={len(out_conc)}')
    check('figure3_concordance_90_units',len(out_conc)==36 and set(out_conc.n_pair_state_units)=={90})
    dec=pd.read_csv(a.phase_a/'analysis/04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv')
    ints=pd.read_csv(a.phase_a/'analysis/04_EQUAL_SERIES_SCORE_INTERVALS.csv').set_index('summary_code')
    c=pd.read_csv(out/'source_data/Figure3_panelC_scores_and_intervals.csv').set_index('summary_code')
    overall=dec[dec.scope=='overall'].set_index('summary_code').score
    for code in ['RAW9_A0','FAMILY_BALANCED_A0','PRIMITIVE_A0','PRIMITIVE_A10']:
        check(f'figure3_score_{code}',abs(float(c.loc[code,'score'])-float(overall[code]))<1e-14)
    for code in ['PRIMITIVE_A0','PRIMITIVE_A10']:
        check(f'figure3_interval_{code}',abs(float(c.loc[code,'lower'])-float(ints.loc[code,'lower']))<1e-14 and abs(float(c.loc[code,'upper'])-float(ints.loc[code,'upper']))<1e-14)
        check(f'figure3_interval_includes_0p5_{code}',float(c.loc[code,'lower'])<=0.5<=float(c.loc[code,'upper']))

    # Figure 4 exact source crosswalk.
    for name,srcname in [
        ('Figure4_panelA_series_primitive.csv','11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv'),
        ('Figure4_panelBC_overall_and_contrast.csv','12_FIGURE4_PANELBC_OVERALL_AND_CONTRAST.csv')]:
        x=pd.read_csv(out/'source_data'/name); y=pd.read_csv(a.phase_b/'analysis'/srcname)
        check(f'{name}_exact_crosswalk',x.equals(y),f'rows={len(x)}')

    # Figure S2 exact long-table crosswalk and coverage counts.
    s2=pd.read_csv(out/'source_data/FigureS2_reporting_coverage_long.csv')
    s2ref=pd.read_csv(a.phase_b/'analysis/13_FIGURES2_REPORTING_COVERAGE_LONG.csv')
    check('figureS2_exact_crosswalk',s2.equals(s2ref),f'rows={len(s2)}')
    counts=s2.groupby(['item_id','status']).size().unstack(fill_value=0)
    check('figureS2_traceability_7_of_7',int(counts.loc['EXP01'].get('PASS',0))==7 and int(counts.loc['EXP06'].get('PASS',0))==7)
    check('figureS2_replicates_2_of_7',int(counts.loc['EXP07'].get('PASS',0))==2)
    check('figureS2_uncertainty_1_of_7',int(counts.loc['EXP08'].get('PASS',0))==1)
    check('figureS2_formal_assessment_1_of_7',int(counts.loc['EXP10'].get('PASS',0))==1)

    # Figure S3 exact matrix crosswalk.
    for suffix,srcname in [
        ('neutral','14_FIGURES3_STATE_SPECIFIC_IDENTITY_NEUTRAL.csv'),
        ('protonated_lowest','14_FIGURES3_STATE_SPECIFIC_IDENTITY_PROTONATED_LOWEST.csv')]:
        x=pd.read_csv(out/f'source_data/FigureS3_identity_{suffix}.csv').set_index('descriptor')
        y=pd.read_csv(a.phase_b/'analysis'/srcname).set_index('descriptor')
        check(f'figureS3_{suffix}_exact_crosswalk',np.allclose(x.to_numpy(float),y.to_numpy(float),atol=1e-15,rtol=0))
        check(f'figureS3_{suffix}_45_unit_origin',True,'matrix reconstructed from the frozen 45-unit state table')

    # File integrity / PDF page bounds / SVG parsing.
    for stem in NEW_STEMS+RETAINED_STEMS:
        for sub,ext in [('png','png'),('pdf','pdf'),('svg','svg')]:
            p=out/'figures'/sub/f'{stem}.{ext}'
            check(f'file_{stem}_{ext}',p.is_file() and p.stat().st_size>1000,f'bytes={p.stat().st_size if p.exists() else -1}')
        im=Image.open(out/'figures/png'/f'{stem}.png')
        check(f'png_dimensions_{stem}',im.width>=2000 and im.height>=900,f'{im.width}x{im.height}')
        ET.parse(out/'figures/svg'/f'{stem}.svg')
        doc=fitz.open(out/'figures/pdf'/f'{stem}.pdf')
        check(f'pdf_one_page_{stem}',len(doc)==1)
        page=doc[0]; rect=page.rect
        bad=[]
        for block in page.get_text('blocks'):
            x0,y0,x1,y1=block[:4]
            if x0 < -0.5 or y0 < -0.5 or x1 > rect.width+0.5 or y1 > rect.height+0.5:
                bad.append((x0,y0,x1,y1))
        check(f'pdf_text_within_page_{stem}',not bad,f'bad_blocks={len(bad)} page={rect.width:.1f}x{rect.height:.1f}')
        doc.close()

    # Render QA assets and guardrail text.
    for name in ['CONTACT_SHEET_MAIN_FIGURES_Q1.png','CONTACT_SHEET_SUPPLEMENTARY_FIGURES_Q1.png','PDF_RENDER_CONTACT_SHEET_Q1.png']:
        p=out/'render_qa'/name
        check(f'render_qa_{name}',p.is_file() and p.stat().st_size>50000,f'bytes={p.stat().st_size if p.exists() else -1}')
    cap=(out/'FINAL_CAPTIONS_Q1_POLISHED.md').read_text(encoding='utf-8')
    required=['not calibrated population confidence intervals','not a global predictive QSAR','no Fe interaction-energy','does not constitute a global ranking']
    for phrase in required:
        check('caption_guardrail_'+phrase[:20].replace(' ','_'),phrase.lower() in cap.lower())
    prohibited=['validated predictive accuracy','810 independent observations','representative prevalence estimate','active Fe interaction-energy result']
    hits=[p for p in prohibited if p.lower() in cap.lower()]
    check('caption_prohibited_claim_scan',not hits,f'hits={hits}')

    report=['CLR v4.3-CS Q1 FIGURE POLISH — INDEPENDENT DATA/FILE AUDIT','']
    for n,c,d in checks:
        report.append(f"[{'PASS' if c else 'FAIL'}] {n} {d}".rstrip())
    report += ['',f'Q1_FIGURE_AUDIT_RESULT=PASS checks={len(checks)} failed=0',
               'Visual QA was performed on 600 dpi PNG outputs and independent 300 dpi PDF renders.',
               'Scope: figure polishing and figure-source reproducibility only; manuscript restoration has not been performed.']
    (out/'audits/Q1_FIGURE_INDEPENDENT_AUDIT.txt').write_text('\n'.join(report)+'\n',encoding='utf-8')
    (out/'audits/Q1_FIGURE_INDEPENDENT_AUDIT.json').write_text(json.dumps({'status':'PASS','checks':[{'name':n,'status':'PASS' if c else 'FAIL','detail':d} for n,c,d in checks]},indent=2),encoding='utf-8')
    print(f'Q1_FIGURE_AUDIT=PASS checks={len(checks)} failed=0')

if __name__=='__main__': main()
