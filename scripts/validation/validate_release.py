#!/usr/bin/env python
from pathlib import Path
import csv, hashlib, json, re, sys
import pandas as pd
from rdkit import Chem
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
checks=[]
def add(name,ok,obs,exp): checks.append({'check':name,'status':'PASS' if ok else 'FAIL','observed':str(obs),'expected':str(exp)})
series=pd.read_csv(root/'data/canonical/canonical_series_registry_v2.csv')
comp=pd.read_csv(root/'data/canonical/canonical_compound_endpoint_registry_v2.csv')
pair=pd.read_csv(root/'data/canonical/canonical_pair_state_registry_v2.csv')
margin=pd.read_csv(root/'data/tie_margin/02_DESCRIPTOR_MARGIN_REGISTRY.csv')
evid=pd.read_csv(root/'data/experimental/07_PAIR_UNCERTAINTY_EVIDENCE_TIERS.csv')
add('release_version',(root/'VERSION.txt').read_text().strip()=='2.0.0-rc2',(root/'VERSION.txt').read_text().strip(),'2.0.0-rc2')
add('series_count',series.series_id.nunique()==7,series.series_id.nunique(),7)
add('compound_count',comp.compound_id.nunique()==27,comp.compound_id.nunique(),27)
add('pair_count',pair.pair_id.nunique()==45,pair.pair_id.nunique(),45)
add('pair_state_count',len(pair)==90,len(pair),90)
add('call_count',len(margin)==810,len(margin),810)
add('states',set(pair.descriptor_state)=={'neutral','protonated_lowest'},sorted(pair.descriptor_state.unique()),['neutral','protonated_lowest'])
add('tier3_absent',not pair.mmp_tier.astype(str).str.contains('tier3').any(),pair.mmp_tier.astype(str).str.contains('tier3').sum(),0)
add('fe110_excluded',(pair.Fe110_layer_status=='EXCLUDED_INVALIDATED').all(),pair.Fe110_layer_status.value_counts().to_dict(),'EXCLUDED_INVALIDATED')
add('fe4_excluded',(pair.Fe4_layer_status=='EXCLUDED_INVALIDATED').all(),pair.Fe4_layer_status.value_counts().to_dict(),'EXCLUDED_INVALIDATED')
tiers=evid.uncertainty_evidence_tier.str[0].value_counts().to_dict(); add('evidence_tiers',tiers=={'A':9,'B':1,'C':13,'D':22},tiers,{'A':9,'B':1,'C':13,'D':22})
for p,n in [('A1',59),('A5',154),('A10',274)]:
 obs=int((margin[f'{p}_tie'].astype(str).str.lower()=='true').sum()); add(f'{p}_tie_count',obs==n,obs,n)
add('no_active_adsorption_data',not (root/'data/adsorption_proxy').exists(),(root/'data/adsorption_proxy').exists(),False)
cross=pd.read_csv(root/'validation/MANUSCRIPT_SI_NUMERIC_CROSSWALK.csv'); add('manuscript_numeric_crosswalk',len(cross)==21 and cross.status.eq('PASS').all(),{'rows':len(cross),'status':cross.status.value_counts().to_dict()},'21 PASS')
fcross=pd.read_csv(root/'validation/MANUSCRIPT_SI_FIGURE_CROSSWALK_RC2.csv'); add('figure_integration_crosswalk',len(fcross)==31 and fcross.status.eq('PASS').all(),{'rows':len(fcross),'status':fcross.status.value_counts().to_dict()},'31 PASS')
# recorded external manuscript hashes
hash_lines=(root/'manuscript_crosswalk/MANUSCRIPT_V4_2_SHA256.txt').read_text().splitlines()
add('manuscript_hash_record',len(hash_lines)==2 and all(re.match(r'^[0-9a-f]{64}  .+\.docx$',x) for x in hash_lines),hash_lines,'two SHA-256 DOCX records')
add('figure_package_hash_record',bool(re.match(r'^[0-9a-f]{64}  CLR_Q1_FINAL_FIGURES_v1_1_fix1\.zip$',(root/'manuscript_crosswalk/FIGURE_PACKAGE_SHA256.txt').read_text().strip())),(root/'manuscript_crosswalk/FIGURE_PACKAGE_SHA256.txt').read_text().strip(),'valid figure package record')
# figure-level manifest integrity and coverage
fm=pd.read_csv(root/'figures/MANIFEST_SHA256.csv')
fm_fail=[]
fm_listed=set(fm.relative_path.astype(str))
for row in fm.itertuples():
 p=root/'figures'/row.relative_path
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=row.sha256: fm_fail.append(str(row.relative_path))
fm_all={p.relative_to(root/'figures').as_posix() for p in (root/'figures').rglob('*') if p.is_file() and p.name!='MANIFEST_SHA256.csv'}
add('figure_manifest_integrity',not fm_fail and fm_listed==fm_all,{'rows':len(fm),'bad':fm_fail,'coverage_delta':sorted(fm_all.symmetric_difference(fm_listed))},'all figure files hash-covered')
# structure registry validation
sreg=pd.read_csv(root/'figures/source_data/compound_structure_registry_v01.csv')
valid=int(sreg.canonical_SMILES.map(lambda x: Chem.MolFromSmiles(str(x)) is not None).sum())
add('figure_structure_registry',len(sreg)==27 and valid==27 and sreg.compound_id.nunique()==27,{'rows':len(sreg),'valid':valid,'unique':sreg.compound_id.nunique()},'27/27 valid unique')
praj=pd.read_csv(root/'figures/source_data/figure1_selected_structures.csv').set_index('compound_id')
order=[float(praj.loc[x,'IE']) for x in ['PRA_HATD','PRA_MATD','PRA_DMATD']]
add('prajila_order',order[0]<order[1]<order[2],order,'HATD < MATD < DMATD')
script=(root/'figures/scripts/generate_figure1_5_S1.py').read_text(errors='ignore')
add('figure1_chevron_direction','M {x+7} 585 L {x-6} 595 L {x+7} 605' in script,'corrected' if 'M {x+7} 585 L {x-6} 595 L {x+7} 605' in script else 'not found','left-pointing chevrons')
cap=(root/'figures/FINAL_CAPTIONS_v4_2.md').read_text(errors='ignore')
add('figure1_caption_order','HATD < MATD < DMATD' in cap,'present' if 'HATD < MATD < DMATD' in cap else 'absent','present')
add('figure5_nonzero_margin','Only descriptor axes with a nonzero absolute pair margin are shown.' in cap,'present' if 'Only descriptor axes with a nonzero absolute pair margin are shown.' in cap else 'absent','present')
# final figure assets
names=['Figure1_chemical_context_FINAL','Figure2_audit_workflow_FINAL','Figure3_naive_vs_audited_FINAL','Figure4_tie_margin_sensitivity_FINAL','Figure5_bounded_MC02_FINAL','FigureS1a_structure_atlas_FINAL','FigureS1b_structure_atlas_FINAL']
for name in names:
 for ext in ['pdf','svg','png']:
  p=root/f'figures/{ext}/{name}.{ext}'
  add(f'{name}_{ext}',p.is_file() and p.stat().st_size>1000,p.stat().st_size if p.exists() else 0,'>1000 bytes')
add('legacy_single_S1_absent',not any((root/'figures'/ext/f'FigureS1_structure_atlas_FINAL.{ext}').exists() for ext in ['pdf','svg','png']),'absent','absent')
add('r2scan_inputs',len(list((root/'raw_calculations/r2scan3c/inputs').glob('*.inp')))==8,len(list((root/'raw_calculations/r2scan3c/inputs').glob('*.inp'))),8)
add('r2scan_outputs',len(list((root/'raw_calculations/r2scan3c/outputs').glob('*.out')))==8,len(list((root/'raw_calculations/r2scan3c/outputs').glob('*.out'))),8)
scan_paths=[root/'README.md',root/'data/canonical/canonical_series_registry_v2.csv',root/'data/canonical/canonical_compound_endpoint_registry_v2.csv',root/'data/canonical/canonical_pair_state_registry_v2.csv',root/'data/canonical/canonical_series_state_results_v2.csv',root/'data/canonical/frozen_headline_results_v2.csv',root/'data/canonical/mc02_bounded_case_freeze_v2.csv',root/'figures/source_data',root/'figures/FINAL_CAPTIONS_v4_2.md']
patterns={
 'fe4_success_claim':r'Fe.?4 proxy correctly ranked',
 'fe110_success_claim':r'Fe\(110\).*scored [0-9]',
 'independent_validation_claim':r'r2SCAN[^\n]{0,80}(?<!not )independent(?:ly)? validat',
 'protonation_improves_claim':r'protonation improves (?:descriptor )?reliability',
 'cliff_enrichment_claim':r'cliff-enriched descriptor failure|failure enrichment in activity cliffs',
}
for label,pat in patterns.items():
 hits=[]
 for base in scan_paths:
  files=[base] if base.is_file() else list(base.rglob('*'))
  for p in files:
   if p.is_file() and p.suffix.lower() in {'.md','.csv','.txt','.json','.yaml','.yml'}:
    t=p.read_text(errors='ignore')
    if re.search(pat,t,re.I): hits.append(str(p.relative_to(root)))
 add(label,len(hits)==0,hits,[])
out=root/'validation/RELEASE_VALIDATION_RESULTS.csv'
with out.open('w',newline='',encoding='utf-8-sig') as fh:
 w=csv.DictWriter(fh,fieldnames=['check','status','observed','expected']); w.writeheader(); w.writerows(checks)
failed=[c for c in checks if c['status']=='FAIL']
summary={'status':'PASS_RC2' if not failed else 'FAIL','checks':len(checks),'failed':len(failed)}
(root/'validation/RELEASE_VALIDATION_SUMMARY.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(f"RELEASE_VALIDATION={summary['status']} checks={len(checks)} failed={len(failed)}")
if failed:
 for c in failed: print(c)
 raise SystemExit(1)
