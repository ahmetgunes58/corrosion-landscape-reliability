#!/usr/bin/env python3
from __future__ import annotations
import csv, hashlib, json, subprocess, sys, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def check(name,cond,detail=''):
    checks.append({'name':name,'status':'PASS' if cond else 'FAIL','detail':detail})
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")
    if not cond: raise SystemExit(1)
check('version',(ROOT/'VERSION.txt').read_text().strip()=='2.0.0')
# active concordance must be canonical 90
with (ROOT/'data/descriptor/03_DESCRIPTOR_CALL_CONCORDANCE.csv').open(newline='',encoding='utf-8-sig') as f: c=list(csv.DictReader(f))
check('active concordance row count',len(c)==36,str(len(c)))
check('active concordance all 90',all(int(x['n_pair_state_units'])==90 for x in c))
check('active concordance provenance',all(x.get('source_registry')=='canonical_pair_state_registry_v2.csv' for x in c))
# active figures
expected=['Figure1_chemical_context_FINAL','Figure2_audit_workflow_v43_Q1_FINAL','Figure3_algebraic_redundancy_Q1_FINAL','Figure4_robustness_heterogeneity_Q1_FINAL','Figure5_bounded_MC02_FINAL','FigureS1a_structure_atlas_FINAL','FigureS1b_structure_atlas_FINAL','FigureS2_reporting_coverage_matrix_Q1_FINAL','FigureS3_state_specific_call_identity_Q1_FINAL','FigureS4_exact_label_shuffle_reference_FINAL']
for ext in ['png','pdf','svg']:
    for stem in expected: check(f'figure {ext}/{stem}',(ROOT/f'figures/{ext}/{stem}.{ext}').is_file())
# manuscript files and audits
for name in ['Gunes_CLR_Manuscript_v4_3_CS.docx','Gunes_CLR_Supplementary_Information_v4_3_CS.docx','Gunes_CLR_Highlights_v4_3_CS.docx']:
    check(f'manuscript file {name}',(ROOT/'manuscript'/name).is_file())

# Final figure freeze binding checks
import zipfile
f2=ROOT/'figures/png/Figure2_audit_workflow_v43_Q1_FINAL.png'
f3=ROOT/'figures/png/Figure3_algebraic_redundancy_Q1_FINAL.png'
check('final figure freeze note',(ROOT/'figures/FINAL_FIGURE_FREEZE_2026-08-02.md').is_file())
with zipfile.ZipFile(ROOT/'manuscript/Gunes_CLR_Manuscript_v4_3_CS.docx') as z:
    check('manuscript embedded Figure 2 equals repository Figure 2',hashlib.sha256(z.read('word/media/image11.png')).hexdigest()==hashlib.sha256(f2.read_bytes()).hexdigest())
    check('manuscript embedded Figure 3 equals repository Figure 3',hashlib.sha256(z.read('word/media/image12.png')).hexdigest()==hashlib.sha256(f3.read_bytes()).hexdigest())

# no placeholder may be mistaken for actual DOI
check('final DOI in release metadata', '10.5281/zenodo.21755325' in (ROOT/'RELEASE_METADATA.yaml').read_text())
check('no DOI placeholder in active metadata', 'V2_DOI_PENDING' not in (ROOT/'RELEASE_METADATA.yaml').read_text() and 'V2_DOI_PENDING' not in (ROOT/'README.md').read_text() and 'V2_DOI_PENDING' not in (ROOT/'CITATION.cff').read_text())
check('final version label', '2.0.0-rc4' not in (ROOT/'README.md').read_text() and 'version: 2.0.0-rc4' not in (ROOT/'CITATION.cff').read_text())
# DOI consistency across active files and DOCX XML
for rel in ['README.md','CITATION.cff','.zenodo.json','RELEASE_METADATA.yaml']:
    check('DOI consistency '+rel, '10.5281/zenodo.21755325' in (ROOT/rel).read_text(encoding='utf-8'))
for rel in ['manuscript/Gunes_CLR_Manuscript_v4_3_CS.docx','manuscript/Gunes_CLR_Supplementary_Information_v4_3_CS.docx']:
    with zipfile.ZipFile(ROOT/rel) as z: dxml=z.read('word/document.xml').decode('utf-8')
    check('DOI consistency '+rel, '10.5281/zenodo.21755325' in dxml)
# reproduce
p=subprocess.run([sys.executable,str(ROOT/'reproduce.py')],cwd=ROOT,text=True,capture_output=True)
print(p.stdout)
check('top-level reproduce.py',p.returncode==0,p.stderr[-500:])
# checksum manifest entries
with (ROOT/'SHA256SUMS.tsv').open(encoding='utf-8') as f:
    rows=[line.rstrip('\n').split('\t',1) for line in f if line.strip()]
for sha,rel in rows:
    pth=ROOT/rel
    check(f'checksum {rel}',pth.is_file() and hashlib.sha256(pth.read_bytes()).hexdigest()==sha)
summary={'status':'PASS','checks':checks,'n_checks':len(checks)}
(ROOT/'validation/V200_VALIDATION_RESULTS.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(f'V200_VALIDATION=PASS checks={len(checks)}')
