#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image

PROFILES=['A0','A1','A5','A10']


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input-root', required=True, type=Path); ap.add_argument('--output-root', required=True, type=Path)
    a=ap.parse_args(); inp=a.input_root; out=a.output_root
    checks=[]
    def check(name, cond, detail=''):
        checks.append((name,cond,detail))
        if not cond:
            raise AssertionError(f'{name}: {detail}')

    # Source inputs
    series_src=pd.read_csv(inp/'analysis_inputs/tie_margin/05_SERIES_LEVEL_TIE_SENSITIVITY.csv')
    headline=pd.read_csv(inp/'analysis_inputs/tie_margin/06_HEADLINE_TIE_SENSITIVITY_SUMMARY.csv')
    check_cov=pd.read_csv(out/'analysis/08_CORPUS_CHECKLIST_COVERAGE.csv')
    check_counts=pd.read_csv(out/'analysis/08_CORPUS_CHECKLIST_COVERAGE_COUNTS.csv').set_index('item_id')
    call_state=pd.read_csv(out/'analysis/03_CALL_IDENTITY_MATRIX_A0_BY_STATE.csv')

    # Figure 4A
    pA=pd.read_csv(out/'analysis/11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv')
    refA=series_src[(series_src['profile_type']=='absolute')&(series_src['tie_rule']=='neutral_credit')&(series_src['descriptor_state']=='neutral')&(series_src['endpoint']=='primitive_score')&(series_src['profile_code'].isin(PROFILES))].copy()
    mrg=pA.merge(refA, on=['profile_type','profile_code','tie_rule','descriptor_state','endpoint','series_id','series_overall_score','series_upper_minus_lower_contrast'], how='outer', indicator=True)
    check('figure4_panelA_crosswalk', (mrg['_merge']=='both').all() and len(mrg)==28, f'rows={len(mrg)} merge={mrg["_merge"].value_counts().to_dict()}')

    # Figure 4B/C
    pBC=pd.read_csv(out/'analysis/12_FIGURE4_PANELBC_OVERALL_AND_CONTRAST.csv')
    refBC=headline[(headline['profile_type']=='absolute')&(headline['tie_rule']=='neutral_credit')&(headline['descriptor_state']=='neutral')&(headline['endpoint'].isin(['primitive_score','family_balanced_score']))&(headline['profile_code'].isin(PROFILES))].copy()
    cols=['profile_type','profile_code','profile_label','profile_value','tie_rule','descriptor_state','endpoint','equal_series_overall_score','overall_resampling_95_low','overall_resampling_95_high','upper_minus_lower_contrast','contrast_resampling_95_low','contrast_resampling_95_high','n_overall_series','n_contrast_series','contrast_series_positive','contrast_series_zero','contrast_series_negative','interpretation']
    pBC_ref=pBC[cols].copy()
    mrg=pBC_ref.merge(refBC[cols], how='outer', indicator=True)
    check('figure4_panelBC_crosswalk', (mrg['_merge']=='both').all() and len(mrg)==8, f'rows={len(mrg)} merge={mrg["_merge"].value_counts().to_dict()}')

    # Figure S2 counts
    s2=pd.read_csv(out/'analysis/13_FIGURES2_REPORTING_COVERAGE_LONG.csv')
    recomputed=s2.groupby(['item_id','status']).size().unstack(fill_value=0)
    for item in check_counts.index:
        row=check_counts.loc[item]
        vals=recomputed.loc[item] if item in recomputed.index else pd.Series(dtype=int)
        check(f'figS2_{item}_counts', int(vals.get('PASS',0))==int(row['n_pass']) and int(vals.get('PARTIAL',0))==int(row['n_partial']) and int(vals.get('ABSENT',0))==int(row['n_absent']) and int(vals.get('NOT_ASSESSABLE',0))==int(row['n_not_assessable']), str(vals.to_dict()))

    # Figure S3 matrices
    for state,suffix in [('neutral','NEUTRAL'),('protonated_lowest','PROTONATED_LOWEST')]:
        mat=pd.read_csv(out/f'analysis/14_FIGURES3_STATE_SPECIFIC_IDENTITY_{suffix}.csv').set_index('descriptor')
        ref=call_state[call_state['descriptor_state']==state].pivot(index='descriptor_a', columns='descriptor_b', values='call_identity_fraction')
        ref.index=['HOMO' if x=='E_HOMO_eV' else 'LUMO' if x=='E_LUMO_eV' else 'Gap' if x=='homo_lumo_gap_eV' else 'η' if x=='hardness_eta_eV' else 'S' if x=='softness_S_eV_inv' else 'χ' if x=='electronegativity_chi_eV' else 'ω' if x=='electrophilicity_omega_eV' else 'ΔN' if x=='deltaN_PhiFe4p82' else 'μ' for x in ref.index]
        ref.columns=['HOMO' if x=='E_HOMO_eV' else 'LUMO' if x=='E_LUMO_eV' else 'Gap' if x=='homo_lumo_gap_eV' else 'η' if x=='hardness_eta_eV' else 'S' if x=='softness_S_eV_inv' else 'χ' if x=='electronegativity_chi_eV' else 'ω' if x=='electrophilicity_omega_eV' else 'ΔN' if x=='deltaN_PhiFe4p82' else 'μ' for x in ref.columns]
        ref=ref.loc[mat.index, mat.columns]
        check(f'figS3_{state}_matrix', np.allclose(mat.to_numpy(float), ref.to_numpy(float), atol=1e-15), '')

    # Figure 2 checkpoints
    checkpoints=pd.read_csv(out/'analysis/15_FIGURE2_CHECKPOINTS.csv')
    expected={'Descriptor information lineage','Within-series label-shuffle reference','Proposed minimum reporting checklist'}
    check('figure2_checkpoint_titles', set(checkpoints['checkpoint_title'])==expected, str(checkpoints['checkpoint_title'].tolist()))

    # File integrity basic checks
    required=[
        'figures/Figure4_robustness_heterogeneity_FINAL.png',
        'figures/FigureS2_reporting_coverage_matrix_FINAL.png',
        'figures/FigureS3_state_specific_call_identity_FINAL.png',
        'figures/Figure2_audit_workflow_v43_FINAL.png'
    ]
    for rel in required:
        p=out/rel
        check(f'file_exists_{Path(rel).name}', p.is_file() and p.stat().st_size>50000, f'bytes={p.stat().st_size if p.exists() else -1}')
        im=Image.open(p)
        check(f'png_integrity_{Path(rel).name}', im.width>1500 and im.height>600, f'{im.width}x{im.height}')

    lines=['CLR v4.3-CS PHASE B FIGURE AUDIT','']
    for n,c,d in checks:
        lines.append(f"[{'PASS' if c else 'FAIL'}] {n} {d}".rstrip())
    lines += ['', f'PHASE_B_AUDIT_RESULT=PASS checks={len(checks)} failed=0', 'Audit scope: Figure 4, Figure S2, Figure S3 and Figure 2 light-update outputs only. Manuscript rewriting remains blocked.']
    (out/'audits/V4_3_CS_PHASE_B_FIGURE_AUDIT.txt').write_text('\n'.join(lines)+'\n', encoding='utf-8')
    (out/'validation/PHASE_B_FIGURE_AUDIT.json').write_text(json.dumps({'status':'PASS','checks':[{'name':n,'status':'PASS' if c else 'FAIL','detail':d} for n,c,d in checks]}, indent=2), encoding='utf-8')
    print(f'PHASE_B_AUDIT=PASS checks={len(checks)} failed=0')

if __name__=='__main__':
    main()
