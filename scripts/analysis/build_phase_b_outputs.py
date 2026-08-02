#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd
import numpy as np

PROFILES=['A0','A1','A5','A10']
PROFILE_LABELS={'A0':'A0','A1':'A1','A5':'A5','A10':'A10'}
TIE_COUNTS={'A0':0,'A1':59,'A5':154,'A10':274}
SERIES_ORDER=['S_PRAJILA','S_ODEW','S_OKEY','S_GOPI','S_DUTTA','S_UPAD','S_INDAZOLE']
SERIES_SHORT={'S_UPAD':'UPAD','S_PRAJILA':'PRAJILA','S_DUTTA':'DUTTA','S_GOPI':'GOPI','S_INDAZOLE':'INDAZOLE','S_ODEW':'ODEW','S_OKEY':'OKEY'}
DESC_ORDER=['E_HOMO_eV','E_LUMO_eV','homo_lumo_gap_eV','hardness_eta_eV','softness_S_eV_inv','electronegativity_chi_eV','electrophilicity_omega_eV','deltaN_PhiFe4p82','dipole_D']
DESC_SHORT={'E_HOMO_eV':'HOMO','E_LUMO_eV':'LUMO','homo_lumo_gap_eV':'Gap','hardness_eta_eV':'η','softness_S_eV_inv':'S','electronegativity_chi_eV':'χ','electrophilicity_omega_eV':'ω','deltaN_PhiFe4p82':'ΔN','dipole_D':'μ'}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input-root', required=True, type=Path)
    ap.add_argument('--output-root', required=True, type=Path)
    args=ap.parse_args()
    inp=args.input_root; out=args.output_root
    (out/'analysis').mkdir(parents=True, exist_ok=True)
    (out/'validation').mkdir(parents=True, exist_ok=True)

    series=pd.read_csv(inp/'analysis_inputs/tie_margin/05_SERIES_LEVEL_TIE_SENSITIVITY.csv')
    headline=pd.read_csv(inp/'analysis_inputs/tie_margin/06_HEADLINE_TIE_SENSITIVITY_SUMMARY.csv')
    checklist=pd.read_csv(out/'analysis/08_CORPUS_CHECKLIST_COVERAGE.csv')
    checklist_def=pd.read_csv(out/'analysis/07_REPORTING_CHECKLIST_DEFINITION.csv')
    call_state=pd.read_csv(out/'analysis/03_CALL_IDENTITY_MATRIX_A0_BY_STATE.csv')

    # Figure 4 panel A: seven-series primitive scores across A0/A1/A5/A10.
    panelA=(series[(series['profile_type']=='absolute') &
                   (series['tie_rule']=='neutral_credit') &
                   (series['descriptor_state']=='neutral') &
                   (series['endpoint']=='primitive_score') &
                   (series['profile_code'].isin(PROFILES))]
              .copy())
    panelA['series_short']=panelA['series_id'].map(SERIES_SHORT)
    panelA['profile_order']=panelA['profile_code'].map({p:i for i,p in enumerate(PROFILES)})
    panelA['series_order']=panelA['series_id'].map({s:i for i,s in enumerate(SERIES_ORDER)})
    panelA['tie_count']=panelA['profile_code'].map(TIE_COUNTS)
    panelA=panelA.sort_values(['series_order','profile_order']).reset_index(drop=True)
    panelA.to_csv(out/'analysis/11_FIGURE4_PANELA_SERIES_PRIMITIVE.csv', index=False)

    # Figure 4 panels B and C: overall scores and exploratory contrasts.
    panelBC=(headline[(headline['profile_type']=='absolute') &
                      (headline['tie_rule']=='neutral_credit') &
                      (headline['descriptor_state']=='neutral') &
                      (headline['endpoint'].isin(['primitive_score','family_balanced_score'])) &
                      (headline['profile_code'].isin(PROFILES))]
               .copy())
    panelBC['endpoint_label']=panelBC['endpoint'].map({'primitive_score':'Primitive','family_balanced_score':'Family-balanced'})
    panelBC['profile_order']=panelBC['profile_code'].map({p:i for i,p in enumerate(PROFILES)})
    panelBC['tie_count']=panelBC['profile_code'].map(TIE_COUNTS)
    panelBC=panelBC.sort_values(['endpoint','profile_order']).reset_index(drop=True)
    panelBC.to_csv(out/'analysis/12_FIGURE4_PANELBC_OVERALL_AND_CONTRAST.csv', index=False)

    # Figure S2: reporting coverage matrix in plot-ready wide and long forms.
    s2=checklist.merge(checklist_def[['item_id','item_name']], on='item_id', how='left')
    s2['series_short']=s2['series_id'].map(SERIES_SHORT)
    s2['status_code']=s2['status'].map({'PASS':3,'PARTIAL':2,'ABSENT':1,'NOT_ASSESSABLE':0})
    s2['item_short']=s2['item_id'] + ': ' + s2['item_name'].str.replace('_',' ', regex=False)
    s2.to_csv(out/'analysis/13_FIGURES2_REPORTING_COVERAGE_LONG.csv', index=False)
    exp_items=checklist_def[checklist_def['item_id'].str.startswith('EXP')]['item_id'].tolist()
    wide=s2.pivot(index='series_short', columns='item_id', values='status_code').loc[[SERIES_SHORT[s] for s in SERIES_ORDER], exp_items]
    wide.to_csv(out/'analysis/13_FIGURES2_REPORTING_COVERAGE_WIDE.csv')

    # Figure S3: state-specific matrices, plus plot-ready square matrices.
    s3=call_state.copy()
    s3['descriptor_a_short']=s3['descriptor_a'].map(DESC_SHORT)
    s3['descriptor_b_short']=s3['descriptor_b'].map(DESC_SHORT)
    s3.to_csv(out/'analysis/14_FIGURES3_STATE_SPECIFIC_IDENTITY_LONG.csv', index=False)
    for state in ['neutral','protonated_lowest']:
        sub=s3[s3['descriptor_state']==state].copy()
        mat=sub.pivot(index='descriptor_a', columns='descriptor_b', values='call_identity_fraction').loc[DESC_ORDER, DESC_ORDER]
        mat.index=[DESC_SHORT[x] for x in mat.index]
        mat.columns=[DESC_SHORT[x] for x in mat.columns]
        mat.insert(0,'descriptor', mat.index)
        suffix='neutral' if state=='neutral' else 'protonated_lowest'
        mat.to_csv(out/f'analysis/14_FIGURES3_STATE_SPECIFIC_IDENTITY_{suffix.upper()}.csv', index=False)

    # Light Figure 2 update specification.
    fig2_cards=pd.DataFrame([
        {'step':1,'title':'Condition-matched corpus','body':'7 source series; 27 compounds; 45 eligible pairs; no cross-source IE pooling.'},
        {'step':2,'title':'Experimental target','body':'Higher source-reported IE at the selected condition; evidence tiers and uncertainty guardrails retained.'},
        {'step':3,'title':'Descriptor audit','body':'Neutral primary, protonated exploratory; primitive and family-balanced summaries; series is the cluster unit.'},
        {'step':4,'title':'Reliability outputs','body':'Equal-series summaries, tie robustness, label-shuffle reference, checklist coverage, bounded MC02 sensitivity.'},
    ])
    fig2_checks=pd.DataFrame([
        {'checkpoint_code':'CP1','checkpoint_title':'Descriptor information lineage','checkpoint_text':'Primitive, exact-identity and shared-information branches are separated before summary.'},
        {'checkpoint_code':'CP2','checkpoint_title':'Within-series label-shuffle reference','checkpoint_text':'Primitive score is calibrated against the frozen within-series label-shuffle reference, not a universal chance claim.'},
        {'checkpoint_code':'CP3','checkpoint_title':'Proposed minimum reporting checklist','checkpoint_text':'Checklist coverage is audited across all seven literature series.'},
    ])
    fig2_cards.to_csv(out/'analysis/15_FIGURE2_WORKFLOW_CARDS.csv', index=False)
    fig2_checks.to_csv(out/'analysis/15_FIGURE2_CHECKPOINTS.csv', index=False)

    summary={
        'status':'PASS',
        'figure4_panelA_rows':int(len(panelA)),
        'figure4_panelBC_rows':int(len(panelBC)),
        'figureS2_rows':int(len(s2)),
        'figureS3_rows':int(len(s3)),
        'profiles':PROFILES,
    }
    (out/'validation/PHASE_B_BUILD_LOG.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print('PHASE_B_BUILD=PASS panelA_rows=%d panelBC_rows=%d S2_rows=%d S3_rows=%d' % (len(panelA), len(panelBC), len(s2), len(s3)))

if __name__=='__main__':
    main()
