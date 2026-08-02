#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, hashlib, itertools, math, json, xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
from fractions import Fraction
import pandas as pd
import numpy as np
from PIL import Image

PRIM=['E_HOMO_eV','E_LUMO_eV','dipole_D']
ORDER=['E_HOMO_eV','E_LUMO_eV','homo_lumo_gap_eV','hardness_eta_eV','softness_S_eV_inv','electronegativity_chi_eV','electrophilicity_omega_eV','deltaN_PhiFe4p82','dipole_D']

def sha(p):
 h=hashlib.sha256();
 with open(p,'rb') as f:
  for c in iter(lambda:f.read(1<<20),b''): h.update(c)
 return h.hexdigest()

def pred(row):
 if row.better_direction_rule=='higher': return row.compound_i if row.value_i>row.value_j else row.compound_j
 return row.compound_i if row.value_i<row.value_j else row.compound_j

def qtile(hist,q):
 tot=sum(hist.values()); need=Fraction(q[0],q[1])*tot; cum=0
 for s,n in sorted(hist.items()):
  cum+=n
  if Fraction(cum,1)>=need:return s
 raise AssertionError

def series_hist_independent(compounds,calls,profile):
 # Rank labels are sufficient because only pair order is used.
 pairs=[]
 for pid,g in calls.groupby('pair_id',sort=True):
  ci=g.iloc[0].compound_i; cj=g.iloc[0].compound_j
  entries=[]
  for r in g.itertuples(index=False): entries.append((pred(r), bool(getattr(r,profile+'_tie'))))
  pairs.append((ci,cj,entries))
 out=Counter(); denom=3*len(pairs)
 for rank_tuple in itertools.permutations(range(len(compounds))):
  ranks=dict(zip(compounds,rank_tuple)); num=Fraction(0,1)
  for ci,cj,entries in pairs:
   w=ci if ranks[ci]>ranks[cj] else cj
   for nominee,tie in entries:
    num += Fraction(1,2) if (profile=='A10' and tie) else int(nominee==w)
  out[num/denom]+=1
 return out

def convolve(a,b):
 out=Counter()
 for x,nx in a.items():
  for y,ny in b.items(): out[x+y]+=nx*ny
 return out

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input-root',type=Path,required=True); ap.add_argument('--output-root',type=Path,required=True)
 a=ap.parse_args(); inp=a.input_root; out=a.output_root
 checks=[]
 def check(name,cond,detail=''):
  if not cond: raise AssertionError(f'{name}: {detail}')
  checks.append((name,'PASS',detail))

 # Immutable source manifest.
 man=pd.read_csv(inp/'SHA256SUMS.tsv',sep='\t')
 bad=[]
 for r in man.itertuples(index=False):
  p=inp/r.relative_path
  if (not p.exists()) or p.stat().st_size!=int(r.bytes) or sha(p)!=r.sha256: bad.append(r.relative_path)
 check('starter_bundle_manifest_45_files',len(bad)==0,f'failed={len(bad)}')
 check('manuscript_v4_2_immutable_hash',sha(inp/'current_submission/Gunes_CLR_Manuscript_v4_2.docx')=='75c5d9505d3d280766d0a3465d1d77463d5bb19e173340d54bd42b65ead4f66d')
 check('repository_rc2_immutable_hash',sha(inp/'current_repository/CLR_CANONICAL_REPOSITORY_v2.0.0-rc2.zip')=='72fddd645f96a2dc183dd68d148d73edea4c2d5dd8cef91edc38f87818d04b89')

 canonical=pd.read_csv(inp/'analysis_inputs/canonical/canonical_pair_state_registry_v2.csv')
 endpoints=pd.read_csv(inp/'analysis_inputs/experimental/02_COMPOUND_ENDPOINT_PROVENANCE.csv')
 source=pd.read_csv(inp/'analysis_inputs/source_inputs/descriptor_direction_audit_matrix_all_pairs_v03.csv')
 margin=pd.read_csv(inp/'analysis_inputs/tie_margin/02_DESCRIPTOR_MARGIN_REGISTRY.csv')
 eligible=source[source.cliff_eligible.astype(bool)&source.mmp_tier.isin(['tier1_strict_MMP','tier2_congeneric_analog'])].copy()
 check('counts_7_27_45_90_810',(canonical.series_id.nunique(),endpoints.compound_id.nunique(),canonical.pair_id.nunique(),len(canonical),len(eligible))==(7,27,45,90,810),str((canonical.series_id.nunique(),endpoints.compound_id.nunique(),canonical.pair_id.nunique(),len(canonical),len(eligible))))

 # Independent identity calculation from raw values/rules rather than output prediction column.
 eligible['pair_id']=eligible.series_id+'::'+eligible.compound_i+'::'+eligible.compound_j
 eligible['nominee']=[pred(r) for r in eligible.itertuples(index=False)]
 piv=eligible.pivot(index=['pair_id','descriptor_state'],columns='descriptor',values='nominee').loc[:,ORDER]
 recalc=np.zeros((9,9))
 for i,x in enumerate(ORDER):
  for j,y in enumerate(ORDER): recalc[i,j]=np.mean(piv[x].to_numpy()==piv[y].to_numpy())
 reported=pd.read_csv(out/'analysis/02_CALL_IDENTITY_MATRIX_A0_ALL_STATES.csv').set_index('descriptor').loc[ORDER,ORDER].to_numpy(float)
 check('call_identity_90_unit_matrix',np.allclose(recalc,reported,atol=1e-15,rtol=0),f'max_abs={np.max(np.abs(recalc-reported))}')
 check('gap_eta_softness_exact_block',np.all(recalc[2:5,2:5]==1.0))
 check('identity_matrix_symmetric_diagonal',np.allclose(recalc,recalc.T) and np.all(np.diag(recalc)==1))

 # Score decomposition independently from pair-state and tie series files.
 neutral=canonical[canonical.descriptor_state=='neutral']
 vals={
  'RAW9_A0':neutral.groupby('series_id').raw9_score_legacy_comparator.mean().mean(),
  'FAMILY_BALANCED_A0':neutral.groupby('series_id').family_balanced_score.mean().mean(),
  'PRIMITIVE_A0':neutral.groupby('series_id').primitive_score.mean().mean(),
 }
 ser=pd.read_csv(inp/'analysis_inputs/tie_margin/05_SERIES_LEVEL_TIE_SENSITIVITY.csv')
 vals['PRIMITIVE_A10']=ser.query("profile_type=='absolute' and profile_code=='A10' and tie_rule=='neutral_credit' and descriptor_state=='neutral' and endpoint=='primitive_score'").series_overall_score.mean()
 dec=pd.read_csv(out/'analysis/04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv')
 got=dec[dec.scope=='overall'].set_index('summary_code').score.to_dict()
 check('equal_series_score_decomposition',all(abs(vals[k]-got[k])<1e-14 for k in vals),str(vals))
 check('raw9_minus_primitive_contrast',abs((vals['RAW9_A0']-vals['PRIMITIVE_A0'])-0.0559334845049132)<1e-12,f"{vals['RAW9_A0']-vals['PRIMITIVE_A0']:.15f}")

 # Protocol freeze/hash chain.
 prot=out/'analysis/05_WITHIN_SERIES_LABEL_SHUFFLE_PROTOCOL.md'; freeze=out/'audits/PHASE_A_LABEL_SHUFFLE_PROTOCOL_FREEZE_RECORD.txt'
 psha=sha(prot); ftxt=freeze.read_text(encoding='utf-8')
 check('label_shuffle_protocol_hash_frozen',f'protocol_sha256={psha}' in ftxt and 'PROTOCOL_FREEZE=PASS' in ftxt)
 check('label_shuffle_execution_after_freeze_recorded','execution_status=NOT_YET_RUN' in ftxt and 'execution_status=COMPLETE' in ftxt)

 # Independent exact rank-permutation distributions.
 prim=margin[(margin.descriptor_state=='neutral')&margin.descriptor.isin(PRIM)].copy()
 results=pd.read_csv(out/'analysis/06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv').set_index('profile')
 for profile in ['A0','A10']:
  total=Counter({Fraction(0,1):1}); obs_sum=Fraction(0,1); joint=1
  for sid in sorted(endpoints.series_id.unique()):
   eg=endpoints[endpoints.series_id==sid].sort_values('compound_id'); comps=eg.compound_id.tolist(); labels=dict(zip(eg.compound_id,eg.repository_IE))
   cg=prim[prim.series_id==sid]
   h=series_hist_independent(comps,cg,profile); total=convolve(total,h); joint*=math.factorial(len(comps))
   num=Fraction(0,1)
   for r in cg.itertuples(index=False):
    w=r.compound_i if labels[r.compound_i]>labels[r.compound_j] else r.compound_j
    num += Fraction(1,2) if (profile=='A10' and bool(r.A10_tie)) else int(pred(r)==w)
   obs_sum += num/len(cg)
  overall=Counter({s/Fraction(7,1):n for s,n in total.items()}); nall=sum(overall.values()); obs=obs_sum/Fraction(7,1)
  mean=sum(s*n for s,n in overall.items())/nall; lo=qtile(overall,(25,1000)); hi=qtile(overall,(975,1000)); nge=sum(n for s,n in overall.items() if s>=obs); pp=Fraction(nge+1,nall+1)
  r=results.loc[profile]
  cond=(joint==int(r.n_joint_label_assignments) and abs(float(obs)-r.observed_equal_series_score)<1e-14 and abs(float(mean)-r.null_mean)<1e-14 and abs(float(lo)-r.null_q025)<1e-14 and abs(float(hi)-r.null_q975)<1e-14 and nge==int(r.n_score_ge_observed) and abs(float(pp)-r.upper_tail_p_plus1)<1e-14)
  check(f'label_shuffle_exact_{profile}',cond,f'obs={float(obs):.12f} mean={float(mean):.12f} p={float(pp):.12f} N={joint}')

 # Checklist coverage independently classified.
 cond=pd.read_csv(inp/'analysis_inputs/experimental/01_SERIES_CONDITION_AUDIT.csv')
 ccounts=pd.read_csv(out/'analysis/08_CORPUS_CHECKLIST_COVERAGE_COUNTS.csv').set_index('item_id')
 rep_pass=sum(not str(x).lower().startswith('not reported') for x in cond.replicate_statement_for_selected_endpoint)
 unc_pass=sum(('mean' in str(x).lower() and 'sd' in str(x).lower() and 'not reported' not in str(x).lower()) for x in cond.uncertainty_for_selected_endpoint)
 formal_series=margin.merge(pd.read_csv(inp/'analysis_inputs/experimental/07_PAIR_UNCERTAINTY_EVIDENCE_TIERS.csv')[['pair_id','formal_uncertainty_assessable']].drop_duplicates(),on='pair_id').groupby('series_id').formal_uncertainty_assessable.any().sum()
 check('checklist_traceability_full',int(ccounts.loc['EXP01'].n_pass)==7 and int(ccounts.loc['EXP06'].n_pass)==7)
 check('checklist_replicates_2_of_7',rep_pass==2 and int(ccounts.loc['EXP07'].n_pass)==2)
 check('checklist_uncertainty_1_of_7',unc_pass==1 and int(ccounts.loc['EXP08'].n_pass)==1)
 check('checklist_formal_assessment_1_of_7',formal_series==1 and int(ccounts.loc['EXP10'].n_pass)==1)

 # Figure 3 data and file integrity.
 fsrc=pd.read_csv(out/'figures/source_data/Figure3_panelC_equal_series_scores.csv').set_index('summary_code').score.to_dict()
 check('figure3_panelC_numeric_crosswalk',all(abs(fsrc[k]-vals[k])<1e-14 for k in vals))
 png=out/'figures/Figure3_algebraic_redundancy_FINAL.png'; pdf=out/'figures/Figure3_algebraic_redundancy_FINAL.pdf'; svg=out/'figures/Figure3_algebraic_redundancy_FINAL.svg'
 im=Image.open(png); check('figure3_png_integrity',im.width>=6000 and im.height>=2000,f'{im.width}x{im.height}')
 check('figure3_pdf_nonempty',pdf.stat().st_size>50000,f'bytes={pdf.stat().st_size}')
 ET.parse(svg); check('figure3_svg_parse',svg.stat().st_size>100000,f'bytes={svg.stat().st_size}')
 caption=(out/'figures/Figure3_algebraic_redundancy_CAPTION.md').read_text(encoding='utf-8')
 check('figure3_caption_guardrails','not universal inflation' in caption and 'not universal inflation or independent chemical support' in caption and 'descriptive only' in caption)

 # Guardrail scan: generated narrative must not restore invalidated Fe claims.
 narrative='\n'.join(p.read_text(encoding='utf-8',errors='ignore') for p in list((out/'analysis').glob('*.md'))+list((out/'figures').glob('*.md')))
 prohibited=['active Fe interaction-energy result','adsorption-rate result','validated predictive accuracy','the 810 calls are independent observations','representative field-prevalence estimate']
 hits=[x for x in prohibited if x.lower() in narrative.lower()]
 check('phase_a_claim_guardrail_scan',not hits,f'hits={hits}')

 report=['CLR v4.3-CS PHASE A INDEPENDENT REPRODUCTION AUDIT','']+[f'[{s}] {n} {d}'.rstrip() for n,s,d in checks]
 report += ['',f'AUDIT_RESULT=PASS checks={len(checks)} failed=0',
            'Audit type: separate-script independent reproduction and file-integrity audit; not an external human peer review.',
            'Manuscript/SI rewriting remains blocked by the Phase A scope.']
 (out/'audits/V4_3_CS_PHASE_A_INDEPENDENT_REPRODUCTION_AUDIT.txt').write_text('\n'.join(report)+'\n',encoding='utf-8')
 (out/'validation/PHASE_A_INDEPENDENT_AUDIT.json').write_text(json.dumps({'status':'PASS','checks':[{'name':n,'status':s,'detail':d} for n,s,d in checks]},indent=2),encoding='utf-8')
 print(f'PHASE_A_INDEPENDENT_AUDIT=PASS checks={len(checks)} failed=0')
if __name__=='__main__': main()
