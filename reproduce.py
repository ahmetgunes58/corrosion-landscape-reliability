#!/usr/bin/env python3
from __future__ import annotations
import csv, math, sys, zipfile, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PASS=[]
def rows(rel):
    with (ROOT/rel).open(newline='',encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def chk(name, actual, expected, tol=0.0):
    ok=abs(float(actual)-float(expected))<=tol
    PASS.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {actual} expected {expected}")
    if not ok: raise SystemExit(1)
# Corpus counts
r=rows('data/canonical/canonical_pair_state_registry_v2.csv')
elig=[x for x in r if x['cliff_eligible'].lower()=='true' and x['mmp_tier'].startswith(('tier1','tier2'))]
chk('pair-state units',len(elig),90)
chk('series',len({x['series_id'] for x in elig}),7)
chk('eligible pairs',len({x['pair_id'] for x in elig}),45)
compound_rows=rows('data/canonical/canonical_compound_endpoint_registry_v2.csv')
chk('compounds',len({x['compound_id'] for x in compound_rows}),27)
# One corpus compound has no eligible Tier-1/Tier-2 pair; it remains part of the 27-compound source corpus.
chk('descriptor calls',len(elig)*9,810)
# Equal-series scores reconstructed from seven series rows
s=rows('data/v4_3/phase_a/04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv')
def score(code):
    vals=[float(x['score']) for x in s if x['scope']=='series' and x['summary_code']==code]
    assert len(vals)==7
    return sum(vals)/len(vals)
raw=score('RAW9_A0'); fam=score('FAMILY_BALANCED_A0'); prim=score('PRIMITIVE_A0'); a10=score('PRIMITIVE_A10')
chk('raw-nine A0',raw,0.625321239606954,1e-12)
chk('family-balanced A0',fam,0.5867913832199546,1e-12)
chk('primitive A0',prim,0.5693877551020408,1e-12)
chk('primitive A10 neutral-credit',a10,0.5640589569160998,1e-12)
chk('raw-nine minus primitive',raw-prim,0.0559334845049132,1e-12)
# Exact call identities
c=rows('data/descriptor/03_DESCRIPTOR_CALL_CONCORDANCE.csv')
def ident(a,b):
    for x in c:
        if {x['descriptor_a'],x['descriptor_b']}=={a,b}: return int(x['n_pair_state_units']),int(x['n_identical_calls']),float(x['call_concordance_fraction'])
    raise KeyError((a,b))
for a,b in [('homo_lumo_gap_eV','hardness_eta_eV'),('homo_lumo_gap_eV','softness_S_eV_inv'),('hardness_eta_eV','softness_S_eV_inv')]:
    n,k,v=ident(a,b); chk(f'{a} vs {b} units',n,90); chk(f'{a} vs {b} identical',k,90); chk(f'{a} vs {b} fraction',v,1.0,1e-15)
# Label-shuffle reference
sh=rows('data/v4_3/phase_a/06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv')
for profile,p in [('A0',0.0813446709836278),('A10',0.0637649212521178)]:
    x=next(z for z in sh if z['profile']==profile)
    chk(f'{profile} upper-tail p(+1)',float(x['upper_tail_p_plus1']),p,1e-15)
    chk(f'{profile} null mean',float(x['null_mean']),0.5,1e-15)
# Checklist coverage
cc={x['item_id']:x for x in rows('data/v4_3/phase_a/08_CORPUS_CHECKLIST_COVERAGE_COUNTS.csv')}
for item,n in [('EXP01',7),('EXP06',7),('EXP07',2),('EXP08',1),('EXP10',1)]: chk(f'{item} pass count',int(cc[item]['n_pass']),n)
# Manuscript token checks from DOCX XML
m=ROOT/'manuscript/Gunes_CLR_Manuscript_v4_3_CS.docx'
with zipfile.ZipFile(m) as z: xml=z.read('word/document.xml').decode('utf-8')
text=re.sub('<[^>]+>',' ',xml)
for token in ['0.6253','0.5868','0.5694','0.5641','0.0559','0.0813','0.0638']:
    ok=token in text; PASS.append(ok); print(f"[{'PASS' if ok else 'FAIL'}] manuscript token {token}")
    if not ok: raise SystemExit(1)
print(f'REPRODUCTION_RESULT=PASS checks={len(PASS)}')
