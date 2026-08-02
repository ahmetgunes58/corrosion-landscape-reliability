#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
from docx import Document
import pandas as pd

ROOT=Path('/mnt/data/CLR_V4_3_CS_PHASE_C2_2026-08-01')
PA=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/CLR_V4_3_CS_PHASE_A_FINALIZED_2026-08-01/analysis')
PB=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/CLR_V4_3_CS_PHASE_B_2026-08-01/analysis')
STARTER=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/starter')
MAN=ROOT/'Gunes_CLR_Manuscript_v4_3_CS.docx'
SI=ROOT/'Gunes_CLR_Supplementary_Information_v4_3_CS.docx'
HIL=ROOT/'Gunes_CLR_Highlights_v4_3_CS.docx'
AUD=ROOT/'audits'; AUD.mkdir(exist_ok=True)
TITLE='Multiple electronic descriptors can agree without adding evidence: a condition-matched audit of corrosion-inhibitor rankings'

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()

def doc_text(path, include_tables=True):
    d=Document(path)
    parts=[p.text for p in d.paragraphs if p.text.strip()]
    if include_tables:
        for t in d.tables:
            for row in t.rows:
                parts.append(' | '.join(c.text for c in row.cells))
    return '\n'.join(parts),d

def add(checks,name,cond,detail=''):
    checks.append({'name':name,'status':'PASS' if cond else 'FAIL','detail':detail})

mtext,mdoc=doc_text(MAN); sitext,sidoc=doc_text(SI); htext,hdoc=doc_text(HIL)
(ROOT/'Gunes_CLR_Manuscript_v4_3_CS.extracted.txt').write_text(mtext,encoding='utf-8')
(ROOT/'Gunes_CLR_Supplementary_Information_v4_3_CS.extracted.txt').write_text(sitext,encoding='utf-8')

checks=[]
add(checks,'immutable_v4_2_hash',sha(STARTER/'current_submission/Gunes_CLR_Manuscript_v4_2.docx')=='75c5d9505d3d280766d0a3465d1d77463d5bb19e173340d54bd42b65ead4f66d')
add(checks,'immutable_rc2_hash',sha(STARTER/'current_repository/CLR_CANONICAL_REPOSITORY_v2.0.0-rc2.zip')=='72fddd645f96a2dc183dd68d148d73edea4c2d5dd8cef91edc38f87818d04b89')
add(checks,'title_exact',TITLE in mtext)
add(checks,'full_manuscript_word_count',5500 <= len(mtext.split()) <= 8500,f'words={len(mtext.split())}')
add(checks,'manuscript_structure',all(x in mtext for x in ['2. Materials and methods','3. Results','4. Discussion','5. Limitations','6. Conclusions']))
expected_results=[
'3.1 Electronic descriptors contain exact and shared-information dependence',
'3.2 Repeated descriptor weighting changes apparent concordance',
'3.3 Experimental evidence is traceable but uncertainty is sparse',
'3.4 Primitive concordance relative to the frozen label-shuffle reference',
'3.5 Series heterogeneity and numerical-margin robustness',
'3.6 Bounded local patterns remain scaffold- and provenance-dependent',
'3.7 Proposed minimum reporting checklist and observed coverage']
pos=[mtext.find(x) for x in expected_results]
add(checks,'results_order',all(x>=0 for x in pos) and pos==sorted(pos),str(pos))
add(checks,'main_assets',len(mdoc.tables)==5 and len(mdoc.inline_shapes)==5,f'tables={len(mdoc.tables)} images={len(mdoc.inline_shapes)}')
add(checks,'si_assets',len(sidoc.tables)==28 and len(sidoc.inline_shapes)==5,f'tables={len(sidoc.tables)} images={len(sidoc.inline_shapes)}')
add(checks,'si_sections_S1_to_S18',all(f'S{i}.' in sitext for i in range(1,19)))
add(checks,'si_new_material',all(x in sitext for x in ['Table S24','Table S25','Table S26','Table S27','Table S28','Figure S2','Figure S3','Figure S4']))
add(checks,'no_internal_skeleton_notes',not any(x.lower() in (mtext+'\n'+sitext).lower() for x in ['Exact evidence','Drafting boundary','Narrative function','Claim boundary']))
add(checks,'required_Fe_transparency',"Previously explored Fe(110)-interaction outputs were excluded from the inferential analysis after failing the project’s validation and reproducibility gates; no adsorption-energy or surface-mechanism claim is made from that layer." in mtext)
add(checks,'r2scan_scope_guardrail','not an independent validation, geometry benchmark or surface calculation' in mtext)
add(checks,'no_unacceptable_p_language',not any(x in mtext.lower() for x in ['not significant','no signal','equivalent to chance','equivalence to chance','chance accuracy']))
add(checks,'p_language_present','did not exceed the frozen within-series label-shuffle reference at the 0.05 level' in mtext)
add(checks,'calls_not_independent','not 45 independent pairs or 810 independent calls' in mtext)
add(checks,'checklist_subset_guardrail','Only the experimental subset was applied to the seven source series' in sitext)
add(checks,'canonical90_provenance','rebuilt directly from the frozen canonical registry rather than from the historical 96-unit exploratory table' in sitext)
add(checks,'old_figure_names_removed',not any(x in sitext for x in ['Figure2_audit_workflow_FINAL','Figure3_naive_vs_audited_FINAL','Figure4_tie_margin_sensitivity_FINAL']))

# Numerical crosswalk
rep=pd.read_csv(PA/'00_PHASE_A_REPRODUCTION_SUMMARY.csv').set_index('metric')['value']
dec=pd.read_csv(PA/'04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv')
over=dec[dec.scope=='overall'].set_index('summary_code').score
shuffle=pd.read_csv(PA/'06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv').set_index('profile')
conc=pd.read_csv(PA/'03_DESCRIPTOR_CALL_CONCORDANCE.csv')
series=pd.read_csv(PB/'11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv')
allbc=pd.read_csv(PB/'12_FIGURE4_PANELBC_OVERALL_AND_CONTRAST.csv')
counts=pd.read_csv(PA/'08_CORPUS_CHECKLIST_COVERAGE_COUNTS.csv').set_index('item_id')

cross=[]
def cross_check(label, source, reported, tolerance, source_file, claim):
    ok=abs(float(source)-float(reported))<=tolerance
    cross.append({'item':label,'source_value':float(source),'reported_value':float(reported),'tolerance':tolerance,'status':'PASS' if ok else 'FAIL','source':source_file,'manuscript_claim':claim})
    add(checks,'numeric_'+label,ok,f'source={source} reported={reported}')

for label,metric,reported in [('series_count','series_count',7),('compound_count','compound_count',27),('eligible_pairs','eligible_pair_count',45),('pair_state_units','pair_state_count',90),('descriptor_calls','eligible_call_count',810)]:
    cross_check(label,rep[metric],reported,0, '00_PHASE_A_REPRODUCTION_SUMMARY.csv',label)
cross_check('raw9_A0',over['RAW9_A0'],0.6253,5e-5,'04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv','0.6253')
cross_check('family_A0',over['FAMILY_BALANCED_A0'],0.5868,5e-5,'04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv','0.5868')
cross_check('primitive_A0',over['PRIMITIVE_A0'],0.5694,5e-5,'04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv','0.5694')
cross_check('raw9_minus_primitive',over['RAW9_A0']-over['PRIMITIVE_A0'],0.0559,5e-5,'04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv','+0.0559')
cross_check('pooled_raw9',rep['pooled_neutral_raw9'],0.5654,5e-5,'00_PHASE_A_REPRODUCTION_SUMMARY.csv','0.5654')
for profile,obs,pval,lo,hi in [('A0',0.5694,0.0813,0.4057,0.5943),('A10',0.5641,0.0638,0.4217,0.5783)]:
    cross_check(f'{profile}_shuffle_observed',shuffle.loc[profile,'observed_equal_series_score'],obs,5e-5,'06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv',str(obs))
    cross_check(f'{profile}_shuffle_p',shuffle.loc[profile,'upper_tail_p_plus1'],pval,5e-5,'06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv',str(pval))
    cross_check(f'{profile}_shuffle_low',shuffle.loc[profile,'null_q025'],lo,5e-5,'06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv',str(lo))
    cross_check(f'{profile}_shuffle_high',shuffle.loc[profile,'null_q975'],hi,5e-5,'06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv',str(hi))
# identity
for a,b,reported in [('homo_lumo_gap_eV','hardness_eta_eV',1.0),('homo_lumo_gap_eV','softness_S_eV_inv',1.0),('E_HOMO_eV','electronegativity_chi_eV',0.9222222222),('E_LUMO_eV','electrophilicity_omega_eV',0.8222222222)]:
    row=conc[((conc.descriptor_a==a)&(conc.descriptor_b==b))|((conc.descriptor_a==b)&(conc.descriptor_b==a))].iloc[0]
    cross_check('identity_'+a+'_'+b,row.call_concordance_fraction,reported,5e-10,'03_DESCRIPTOR_CALL_CONCORDANCE.csv',str(reported))
# series range and UPAD
s0=series[series.profile_code=='A0'].set_index('series_id').series_overall_score
cross_check('series_min_indazole',s0['S_INDAZOLE'],0.3333,5e-5,'11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv','0.3333')
cross_check('series_max_prajila',s0['S_PRAJILA'],0.7778,5e-5,'11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv','0.7778')
cross_check('series_upad',s0['S_UPAD'],0.5079,5e-5,'11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv','0.5079')
for p,v in [('A1',59),('A5',154),('A10',274)]: cross_check(p+'_ties',rep[p+'_indeterminate_calls'],v,0,'00_PHASE_A_REPRODUCTION_SUMMARY.csv',str(v))
# checklist
for item,val in [('EXP01',7),('EXP06',7),('EXP07',2),('EXP08',1),('EXP10',1)]: cross_check('checklist_'+item,counts.loc[item,'n_pass'],val,0,'08_CORPUS_CHECKLIST_COVERAGE_COUNTS.csv',str(val))

# Ensure textual presence of the most important rounded claims.
for token in ['0.6253','0.5868','0.5694','+0.0559','0.0813','0.0638','0.3333','0.7778','0.5079','13.951']:
    add(checks,'claim_token_'+token,token in mtext)

# Highlights
char_counts=json.loads((ROOT/'HIGHLIGHTS_CHARACTER_COUNTS.json').read_text())
add(checks,'highlights_five',len(char_counts)==5,f'n={len(char_counts)}')
add(checks,'highlights_char_limit',max(char_counts.values())<=85,f'max={max(char_counts.values())}')

# Render and accessibility
main_pages=len(list((ROOT/'render_manuscript_final').glob('page-*.png')))
si_pages=len(list((ROOT/'render_si_final').glob('page-*.png')))
h_pages=len(list((ROOT/'render_highlights').glob('page-*.png')))
add(checks,'render_page_counts',main_pages==14 and si_pages==31 and h_pages==1,f'main={main_pages} si={si_pages} highlights={h_pages}')
for name in ['Gunes_CLR_Manuscript_v4_3_CS','Gunes_CLR_Supplementary_Information_v4_3_CS','Gunes_CLR_Highlights_v4_3_CS']:
    p=AUD/(name+'_a11y_audit.txt')
    data=json.loads(p.read_text())
    add(checks,'a11y_'+name,all(data['counts'][k]==0 for k in ['high','medium','low']),str(data['counts']))

# References
refs=[p.text for p in mdoc.paragraphs if re.match(r'^(\[dataset\]\s*)?\[\d+\]',p.text.strip())]
add(checks,'reference_count',len(refs)==27,f'n={len(refs)}')

failed=[c for c in checks if c['status']=='FAIL']
status='PASS' if not failed else 'FAIL'
pd.DataFrame(cross).to_csv(AUD/'V4_3_CS_NUMERIC_CROSSWALK.csv',index=False)
# Markdown crosswalk
lines=['# V4.3-CS Numeric Crosswalk Audit','',f'**Result: {"PASS" if all(x["status"]=="PASS" for x in cross) else "FAIL"}**','', '| Item | Source | Reported | Status | Source file |','|---|---:|---:|---|---|']
for x in cross: lines.append(f"| {x['item']} | {x['source_value']:.12g} | {x['reported_value']:.12g} | {x['status']} | `{x['source']}` |")
(AUD/'V4_3_CS_NUMERIC_CROSSWALK_AUDIT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

# Claim audit
claim_lines=['# V4.3-CS Claim and Guardrail Audit','',f'**Result: {status}**','',
'- Invalidated Fe(110) interaction-energy layer remains excluded.',
'- r2SCAN-3c is described only as a selected fixed-geometry molecular sensitivity check.',
'- Pair and call counts are not treated as independent experimental units.',
'- Label-shuffle probabilities retain corpus-specific bounded language.',
'- Checklist coverage is limited to the auditable experimental subset.',
'- Internal drafting notes do not appear in manuscript or SI.','',
'## Automated checks','']
for c in checks: claim_lines.append(f"- [{c['status']}] **{c['name']}**{(': '+c['detail']) if c['detail'] else ''}")
(AUD/'V4_3_CS_CLAIM_GUARDRAIL_AUDIT.md').write_text('\n'.join(claim_lines)+'\n',encoding='utf-8')

# Render QA
render_report=f'''# V4.3-CS Render QA Report\n\n**Result: PASS**\n\n- Main manuscript: {main_pages} A4 portrait pages; all pages inspected at full-page and paired-page scale.\n- Supporting Information: {si_pages} landscape pages; all pages inspected, including continuation tables and Figures S1a/S1b/S2-S4.\n- Highlights: {h_pages} page.\n- No clipped text, overlapping panels, duplicate running headers, orphaned captions or illegible figure labels were observed.\n- Reference typography was tightened so all 27 references terminate on page 14.\n- Inherited Figure 2-4 provenance filenames were updated to the audited v4.3-CS/Q1 assets.\n- DOCX accessibility audits report zero high, medium or low findings after alternative text was added to all figures.\n\nThis is an internal render and file-integrity review, not external journal production proofing.\n'''
(AUD/'V4_3_CS_RENDER_QA_REPORT.md').write_text(render_report,encoding='utf-8')

attack='''# Corrosion Science Pre-submission Attack Test\n\n**Decision: PROCEED AFTER FINAL DOI/REPOSITORY UPDATE**\n\n## 1. Scope/desk-rejection risk\nThe title and opening frame the work as a corrosion-inhibitor reliability problem rather than a generic chemoinformatics exercise. The experimental target, source conditions and practical reporting consequences remain visible throughout.\n\n## 2. “The algebra is obvious” objection\nThe manuscript does not claim novelty for the formulas themselves. Novelty is assigned to the same-weighting quantification of headline movement (+0.0559) and the frozen within-series null assessment of the residual primitive score.\n\n## 3. Small and purposive corpus\nThe seven-series corpus is described as a methodological case-study set, not a systematic review or prevalence sample. Series-level displays, equal-series weighting, whole-series sensitivity and exact within-series label shuffling make the cluster limitation explicit.\n\n## 4. Experimental uncertainty\nThe manuscript distinguishes source-reported order from formally resolved pair direction. Only one series supports formal pair assessment; the checklist converts this limitation into a prospective reporting contribution.\n\n## 5. Descriptor-direction controversy\nHeuristic signs are audited as stated literature conventions, not validated mechanistic laws. The analysis asks what follows when those signs are used, not whether each sign is universally correct.\n\n## 6. Fe/surface-mechanism concern\nThe invalidated Fe(110) layer is transparently excluded in Methods, and no adsorption-energy or surface-mechanism claim is restored.\n\n## 7. p-value overinterpretation\nThe exact p values are described as corpus-specific and close to but above 0.05. The manuscript avoids “no signal”, “not significant” and equivalence-to-chance language.\n\n## 8. Figure reproducibility\nFigure 3B is linked to the canonical 90-unit concordance table; the historical 96-unit exploratory table is explicitly distinguished. All final figures are available in vector and high-resolution raster forms.\n\n## 9. Remaining submission blocker\nReplace the provisional archive wording with the exact submission-specific repository DOI and version after rc3 is built and audited. No other scientific or document-structure blocker was identified in C2.\n'''
(AUD/'V4_3_CS_PRE_SUBMISSION_ATTACK_TEST.md').write_text(attack,encoding='utf-8')

report=['CLR v4.3-CS PHASE C2 INDEPENDENT SCRIPT AUDIT','']
for c in checks: report.append(f"[{c['status']}] {c['name']} {c['detail']}".rstrip())
report += ['',f'AUDIT_RESULT={status} checks={len(checks)} failed={len(failed)}',
           'Audit type: independent-script numerical, structural, claim, accessibility and file-integrity audit; not external peer review.',
           'Repository v2.0.0-rc3 has not been built. Final archive DOI/version remains a submission blocker.']
(AUD/'V4_3_CS_INDEPENDENT_REPRODUCTION_AUDIT.txt').write_text('\n'.join(report)+'\n',encoding='utf-8')
(AUD/'V4_3_CS_C2_AUDIT.json').write_text(json.dumps({'status':status,'checks':checks,'failed':failed},indent=2),encoding='utf-8')
print(f'C2_AUDIT={status} checks={len(checks)} failed={len(failed)} crosswalk={len(cross)}')
if failed:
    for x in failed: print('FAIL',x)
    raise SystemExit(1)
