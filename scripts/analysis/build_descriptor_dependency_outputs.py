#!/usr/bin/env python3
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import pandas as pd
import numpy as np

DESCRIPTORS = [
    'E_HOMO_eV','E_LUMO_eV','homo_lumo_gap_eV','hardness_eta_eV',
    'softness_S_eV_inv','electronegativity_chi_eV',
    'electrophilicity_omega_eV','deltaN_PhiFe4p82','dipole_D'
]
LABELS = {
    'E_HOMO_eV':'HOMO','E_LUMO_eV':'LUMO','homo_lumo_gap_eV':'Gap',
    'hardness_eta_eV':'Hardness eta','softness_S_eV_inv':'Softness S',
    'electronegativity_chi_eV':'Electronegativity chi',
    'electrophilicity_omega_eV':'Electrophilicity omega',
    'deltaN_PhiFe4p82':'deltaN (Phi=4.82 eV)','dipole_D':'Dipole'
}
ELIGIBLE_TIERS={'tier1_strict_MMP','tier2_congeneric_analog'}

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''): h.update(chunk)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input-root', required=True, type=Path)
    ap.add_argument('--output-root', required=True, type=Path)
    args=ap.parse_args()
    inp=args.input_root; out=args.output_root
    (out/'analysis').mkdir(parents=True,exist_ok=True)
    (out/'validation').mkdir(parents=True,exist_ok=True)

    canonical=pd.read_csv(inp/'analysis_inputs/canonical/canonical_pair_state_registry_v2.csv')
    source=pd.read_csv(inp/'analysis_inputs/source_inputs/descriptor_direction_audit_matrix_all_pairs_v03.csv')
    margin=pd.read_csv(inp/'analysis_inputs/tie_margin/02_DESCRIPTOR_MARGIN_REGISTRY.csv')
    headline=pd.read_csv(inp/'analysis_inputs/tie_margin/06_HEADLINE_TIE_SENSITIVITY_SUMMARY.csv')
    endpoint=pd.read_csv(inp/'analysis_inputs/experimental/02_COMPOUND_ENDPOINT_PROVENANCE.csv')
    evidence=pd.read_csv(inp/'analysis_inputs/experimental/07_PAIR_UNCERTAINTY_EVIDENCE_TIERS.csv')

    eligible=source[source['cliff_eligible'].astype(bool) & source['mmp_tier'].isin(ELIGIBLE_TIERS)].copy()
    eligible['pair_id']=eligible['series_id']+'::'+eligible['compound_i']+'::'+eligible['compound_j']

    counts={
        'series_count':int(canonical.series_id.nunique()),
        'compound_count':int(endpoint.compound_id.nunique()),
        'eligible_pair_count':int(canonical.pair_id.nunique()),
        'pair_state_count':int(len(canonical)),
        'eligible_call_count_filtered_historical':int(len(eligible)),
        'eligible_call_count_margin_registry':int(len(margin)),
        'historical_pair_count_all_tiers':int(source[['series_id','compound_i','compound_j']].drop_duplicates().shape[0]),
        'historical_call_count_all_tiers':int(len(source)),
    }
    expected={'series_count':7,'compound_count':27,'eligible_pair_count':45,'pair_state_count':90,
              'eligible_call_count_filtered_historical':810,'eligible_call_count_margin_registry':810,
              'historical_pair_count_all_tiers':48,'historical_call_count_all_tiers':864}
    for k,v in expected.items():
        if counts[k]!=v: raise AssertionError(f'{k}: {counts[k]} != {v}')

    neutral=canonical[canonical.descriptor_state=='neutral'].copy()
    raw9_pooled=float(neutral.raw9_score_legacy_comparator.mean())
    raw9_equal=float(neutral.groupby('series_id').raw9_score_legacy_comparator.mean().mean())
    primitive_a0=float(neutral.groupby('series_id').primitive_score.mean().mean())
    family_a0=float(neutral.groupby('series_id').family_balanced_score.mean().mean())
    def headline_score(endpoint_name):
        row=headline[(headline.profile_type=='absolute')&(headline.profile_code=='A10')&
                     (headline.tie_rule=='neutral_credit')&(headline.descriptor_state=='neutral')&
                     (headline.endpoint==endpoint_name)]
        if len(row)!=1: raise AssertionError(endpoint_name)
        return float(row.iloc[0].equal_series_overall_score)
    primitive_a10=headline_score('primitive_score')
    family_a10=headline_score('family_balanced_score')
    tie_counts={p:int(margin[f'{p}_tie'].astype(str).str.lower().eq('true').sum()) for p in ['A1','A5','A10']}
    reproduction=[
        ('series_count',counts['series_count'],'count'),('compound_count',counts['compound_count'],'count'),
        ('eligible_pair_count',counts['eligible_pair_count'],'count'),('pair_state_count',counts['pair_state_count'],'count'),
        ('eligible_call_count',counts['eligible_call_count_margin_registry'],'count'),
        ('pooled_neutral_raw9',raw9_pooled,'score'),('equal_series_neutral_raw9',raw9_equal,'score'),
        ('equal_series_neutral_primitive_A0',primitive_a0,'score'),
        ('equal_series_neutral_family_A0',family_a0,'score'),
        ('equal_series_neutral_primitive_A10',primitive_a10,'score'),
        ('equal_series_neutral_family_A10',family_a10,'score'),
        ('A1_indeterminate_calls',tie_counts['A1'],'count'),
        ('A5_indeterminate_calls',tie_counts['A5'],'count'),
        ('A10_indeterminate_calls',tie_counts['A10'],'count'),
    ]
    rep_df=pd.DataFrame(reproduction,columns=['metric','value','value_type'])
    rep_df.to_csv(out/'analysis/00_PHASE_A_REPRODUCTION_SUMMARY.csv',index=False)
    (out/'analysis/00_PHASE_A_REPRODUCTION_SUMMARY.json').write_text(json.dumps({**counts,
        'pooled_neutral_raw9':raw9_pooled,'equal_series_neutral_raw9':raw9_equal,
        'equal_series_neutral_primitive_A0':primitive_a0,'equal_series_neutral_family_A0':family_a0,
        'equal_series_neutral_primitive_A10':primitive_a10,'equal_series_neutral_family_A10':family_a10,
        **{f'{k}_indeterminate_calls':v for k,v in tie_counts.items()}},indent=2),encoding='utf-8')

    classification=[
      dict(descriptor='E_HOMO_eV',label='HOMO',dependence_level=1,dependence_class='primitive_input',
           formula_or_definition='Direct frontier-orbital input',lineage_parents='',favourable_direction='higher',
           A0_directional_relation='primitive nomination',tie_margin_note='Descriptor-specific margins apply at A1/A5/A10',analysis_role='primary primitive'),
      dict(descriptor='E_LUMO_eV',label='LUMO',dependence_level=1,dependence_class='primitive_input',
           formula_or_definition='Direct frontier-orbital input',lineage_parents='',favourable_direction='lower',
           A0_directional_relation='primitive nomination',tie_margin_note='Descriptor-specific margins apply at A1/A5/A10',analysis_role='primary primitive'),
      dict(descriptor='dipole_D',label='Dipole',dependence_level=1,dependence_class='primitive_independent_formula_branch',
           formula_or_definition='Molecular dipole magnitude',lineage_parents='',favourable_direction='higher',
           A0_directional_relation='not algebraically derived from HOMO/LUMO in the frozen architecture',tie_margin_note='Descriptor-specific margins apply at A1/A5/A10',analysis_role='primary primitive'),
      dict(descriptor='homo_lumo_gap_eV',label='Gap',dependence_level=2,dependence_class='algebraically_identical_direction_family_A0',
           formula_or_definition='Gap = LUMO - HOMO',lineage_parents='E_HOMO_eV;E_LUMO_eV',favourable_direction='lower',
           A0_directional_relation='identical to hardness eta and softness S under frozen directions',tie_margin_note='A1/A5/A10 tie flags may differ because units and thresholds are descriptor-specific',analysis_role='derived; one representative in family score'),
      dict(descriptor='hardness_eta_eV',label='Hardness eta',dependence_level=2,dependence_class='algebraically_identical_direction_family_A0',
           formula_or_definition='eta = Gap / 2',lineage_parents='homo_lumo_gap_eV',favourable_direction='lower',
           A0_directional_relation='identical to gap and softness S under frozen directions',tie_margin_note='A1/A5/A10 tie flags may differ because units and thresholds are descriptor-specific',analysis_role='derived; not an independent vote'),
      dict(descriptor='softness_S_eV_inv',label='Softness S',dependence_level=2,dependence_class='algebraically_identical_direction_family_A0',
           formula_or_definition='S = 1 / eta',lineage_parents='hardness_eta_eV',favourable_direction='higher',
           A0_directional_relation='identical to gap and hardness eta under frozen directions',tie_margin_note='A1/A5/A10 tie flags may differ because units and thresholds are descriptor-specific',analysis_role='derived; not an independent vote'),
      dict(descriptor='electronegativity_chi_eV',label='Electronegativity chi',dependence_level=3,dependence_class='shared_information_functionally_nonidentical',
           formula_or_definition='chi = -(HOMO + LUMO) / 2',lineage_parents='E_HOMO_eV;E_LUMO_eV',favourable_direction='lower',
           A0_directional_relation='reuses frontier information but can nominate a different compound',tie_margin_note='Descriptor-specific margins apply at A1/A5/A10',analysis_role='derived interpretive descriptor'),
      dict(descriptor='electrophilicity_omega_eV',label='Electrophilicity omega',dependence_level=3,dependence_class='shared_information_functionally_nonidentical',
           formula_or_definition='omega = chi^2 / (2 eta)',lineage_parents='electronegativity_chi_eV;hardness_eta_eV',favourable_direction='higher',
           A0_directional_relation='reuses frontier/gap information but can nominate a different compound',tie_margin_note='Descriptor-specific margins apply at A1/A5/A10',analysis_role='derived interpretive descriptor'),
      dict(descriptor='deltaN_PhiFe4p82',label='deltaN (Phi=4.82 eV)',dependence_level=3,dependence_class='shared_information_functionally_nonidentical',
           formula_or_definition='deltaN = (4.82 - chi) / (2 eta)',lineage_parents='electronegativity_chi_eV;hardness_eta_eV',favourable_direction='higher',
           A0_directional_relation='reuses frontier/gap information but can nominate a different compound',tie_margin_note='Descriptor-specific margins apply at A1/A5/A10',analysis_role='derived molecular heuristic; not a surface calculation'),
    ]
    class_df=pd.DataFrame(classification)
    class_df.to_csv(out/'analysis/01_DESCRIPTOR_DEPENDENCE_CLASSIFICATION.csv',index=False)

    # Formula validation and exact A0 identity guard.
    piv=eligible.pivot(index=['pair_id','descriptor_state'],columns='descriptor',values='predicted_higher_by_descriptor')[DESCRIPTORS]
    if piv.shape!=(90,9): raise AssertionError(piv.shape)
    for a,b in [('homo_lumo_gap_eV','hardness_eta_eV'),('homo_lumo_gap_eV','softness_S_eV_inv'),('hardness_eta_eV','softness_S_eV_inv')]:
        if not (piv[a]==piv[b]).all(): raise AssertionError(f'expected exact A0 identity failed {a} {b}')

    def matrix_for(x: pd.DataFrame):
        m=pd.DataFrame(index=DESCRIPTORS,columns=DESCRIPTORS,dtype=float)
        n=pd.DataFrame(index=DESCRIPTORS,columns=DESCRIPTORS,dtype=int)
        for a in DESCRIPTORS:
            for b in DESCRIPTORS:
                same=(x[a]==x[b])
                m.loc[a,b]=float(same.mean())
                n.loc[a,b]=int(same.sum())
        return m,n
    all_m,all_n=matrix_for(piv)
    all_out=all_m.copy(); all_out.insert(0,'descriptor',all_out.index)
    all_out.to_csv(out/'analysis/02_CALL_IDENTITY_MATRIX_A0_ALL_STATES.csv',index=False)
    long=[]
    for a in DESCRIPTORS:
        for b in DESCRIPTORS:
            long.append(dict(scope='all_states',descriptor_a=a,descriptor_b=b,n_pair_state_units=90,
                             n_identical_calls=int(all_n.loc[a,b]),call_identity_fraction=float(all_m.loc[a,b])))
    pd.DataFrame(long).to_csv(out/'analysis/02_CALL_IDENTITY_MATRIX_A0_ALL_STATES_LONG.csv',index=False)
    by=[]
    for state in ['neutral','protonated_lowest']:
        sub=piv[piv.index.get_level_values('descriptor_state')==state]
        m,n=matrix_for(sub)
        for a in DESCRIPTORS:
            for b in DESCRIPTORS:
                by.append(dict(descriptor_state=state,descriptor_a=a,descriptor_b=b,n_pair_state_units=len(sub),
                               n_identical_calls=int(n.loc[a,b]),call_identity_fraction=float(m.loc[a,b])))
    pd.DataFrame(by).to_csv(out/'analysis/03_CALL_IDENTITY_MATRIX_A0_BY_STATE.csv',index=False)

    # Canonical 90-unit descriptor concordance table (upper triangle only) rebuilt directly from the
    # canonical eligible pair-state registry. This file is designed to be the auditable source for Figure 3B.
    def phi_binary(x, y):
        x=np.asarray(x, dtype=int)
        y=np.asarray(y, dtype=int)
        mx=x.mean(); my=y.mean()
        vx=((x-mx)**2).mean(); vy=((y-my)**2).mean()
        if vx==0.0 or vy==0.0:
            return 1.0 if np.array_equal(x,y) else np.nan
        return float(((x-mx)*(y-my)).mean()/np.sqrt(vx*vy))

    conc=[]
    for i,a in enumerate(DESCRIPTORS):
        for j,b in enumerate(DESCRIPTORS):
            if j<=i:
                continue
            xa=(piv[a].to_numpy()=='j').astype(int)
            xb=(piv[b].to_numpy()=='j').astype(int)
            conc.append(dict(
                descriptor_a=a,
                descriptor_b=b,
                n_pair_state_units=int(len(piv)),
                n_identical_calls=int((piv[a].to_numpy()==piv[b].to_numpy()).sum()),
                call_concordance_fraction=float((piv[a].to_numpy()==piv[b].to_numpy()).mean()),
                pearson_phi_on_binary_calls=phi_binary(xa, xb),
                source_registry='canonical_pair_state_registry_v2.csv',
                freeze_status='FROZEN_CANONICAL_90'
            ))
    pd.DataFrame(conc).to_csv(out/'analysis/03_DESCRIPTOR_CALL_CONCORDANCE.csv', index=False)

    # Equal-series decomposition with the same seven-series weighting for every retained comparison.
    a10_series=(pd.read_csv(inp/'analysis_inputs/tie_margin/05_SERIES_LEVEL_TIE_SENSITIVITY.csv')
       .query("profile_type=='absolute' and profile_code=='A10' and tie_rule=='neutral_credit' and descriptor_state=='neutral' and endpoint=='primitive_score'")
       .set_index('series_id')['series_overall_score'])
    records=[]
    definitions=[
        ('RAW9_A0','raw9_score_legacy_comparator','nine separately averaged descriptor calls','A0',neutral.groupby('series_id').raw9_score_legacy_comparator.mean()),
        ('FAMILY_BALANCED_A0','family_balanced_score','four equal interpretive families','A0',neutral.groupby('series_id').family_balanced_score.mean()),
        ('PRIMITIVE_A0','primitive_score','HOMO, LUMO and dipole','A0',neutral.groupby('series_id').primitive_score.mean()),
        ('PRIMITIVE_A10','primitive_score','HOMO, LUMO and dipole','A10 neutral-credit',a10_series),
    ]
    for code,endpoint_name,weighting,tie_profile,scores in definitions:
        scores=scores.sort_index()
        overall=float(scores.mean())
        for sid,score in scores.items():
            records.append(dict(scope='series',summary_code=code,endpoint=endpoint_name,descriptor_weighting=weighting,
                                tie_profile=tie_profile,series_id=sid,series_weight=1/7,score=float(score),
                                equal_series_contribution=float(score)/7,equal_series_overall_score=overall))
        records.append(dict(scope='overall',summary_code=code,endpoint=endpoint_name,descriptor_weighting=weighting,
                            tie_profile=tie_profile,series_id='ALL_7_SERIES',series_weight=1.0,score=overall,
                            equal_series_contribution=overall,equal_series_overall_score=overall))
    dec=pd.DataFrame(records)
    dec.to_csv(out/'analysis/04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv',index=False)
    vals={r.summary_code:r.score for r in dec.itertuples() if r.scope=='overall'}
    contrasts=pd.DataFrame([
        dict(contrast='RAW9_A0_minus_PRIMITIVE_A0',minuend='RAW9_A0',subtrahend='PRIMITIVE_A0',difference=vals['RAW9_A0']-vals['PRIMITIVE_A0'],interpretation='apparent concordance increase under redundant weighting; same equal-series weighting'),
        dict(contrast='RAW9_A0_minus_FAMILY_BALANCED_A0',minuend='RAW9_A0',subtrahend='FAMILY_BALANCED_A0',difference=vals['RAW9_A0']-vals['FAMILY_BALANCED_A0'],interpretation='aggregation effect under same equal-series weighting'),
        dict(contrast='FAMILY_BALANCED_A0_minus_PRIMITIVE_A0',minuend='FAMILY_BALANCED_A0',subtrahend='PRIMITIVE_A0',difference=vals['FAMILY_BALANCED_A0']-vals['PRIMITIVE_A0'],interpretation='remaining effect of shared-information family aggregation'),
        dict(contrast='PRIMITIVE_A0_minus_PRIMITIVE_A10',minuend='PRIMITIVE_A0',subtrahend='PRIMITIVE_A10',difference=vals['PRIMITIVE_A0']-vals['PRIMITIVE_A10'],interpretation='A10 neutral-credit margin sensitivity'),
    ])
    contrasts.to_csv(out/'analysis/04_EQUAL_SERIES_SCORE_CONTRASTS.csv',index=False)

    # Descriptive seven-series resampling intervals carried forward exactly from the frozen tie-sensitivity
    # headline summary. Guardrail: these are sensitivity intervals, not population confidence intervals.
    interval_src=pd.read_csv(inp/'analysis_inputs/tie_margin/06_HEADLINE_TIE_SENSITIVITY_SUMMARY.csv')
    interval_map={'RAW9_A0':None,'FAMILY_BALANCED_A0':'family_balanced_score','PRIMITIVE_A0':'primitive_score','PRIMITIVE_A10':'primitive_score'}
    interval_rows=[]
    for code, endpoint_name in interval_map.items():
        if endpoint_name is None:
            interval_rows.append(dict(summary_code=code, interval_label='not_applicable', lower=np.nan, upper=np.nan,
                                      note='No frozen series-resampling interval tracked for the raw-nine legacy comparator.'))
            continue
        profile='A10' if code.endswith('A10') else 'A0'
        row=interval_src[(interval_src['profile_type']=='absolute') &
                         (interval_src['profile_code']==profile) &
                         (interval_src['tie_rule']=='neutral_credit') &
                         (interval_src['descriptor_state']=='neutral') &
                         (interval_src['endpoint']==endpoint_name)]
        if len(row)!=1:
            raise AssertionError(f'interval lookup failed for {code}')
        r=row.iloc[0]
        interval_rows.append(dict(summary_code=code,
                                  interval_label='series_resampling_sensitivity_interval',
                                  lower=float(r['overall_resampling_95_low']),
                                  upper=float(r['overall_resampling_95_high']),
                                  note=str(r['interpretation'])))
    pd.DataFrame(interval_rows).to_csv(out/'analysis/04_EQUAL_SERIES_SCORE_INTERVALS.csv', index=False)

    numeric=pd.DataFrame([
        dict(item='7 series',value=counts['series_count'],source='canonical pair-state registry'),
        dict(item='27 compounds',value=counts['compound_count'],source='compound endpoint provenance'),
        dict(item='45 eligible pairs',value=counts['eligible_pair_count'],source='canonical pair-state registry'),
        dict(item='90 pair-state units',value=counts['pair_state_count'],source='canonical pair-state registry'),
        dict(item='810 eligible calls',value=counts['eligible_call_count_margin_registry'],source='filtered historical call matrix and margin registry'),
        dict(item='equal-series raw-nine A0',value=raw9_equal,source='canonical pair-state registry'),
        dict(item='equal-series family-balanced A0',value=family_a0,source='canonical pair-state registry'),
        dict(item='equal-series primitive A0',value=primitive_a0,source='canonical pair-state registry'),
        dict(item='equal-series primitive A10',value=primitive_a10,source='headline tie-sensitivity summary'),
        dict(item='raw-nine minus primitive A0',value=raw9_equal-primitive_a0,source='same-weighting decomposition'),
    ])
    numeric.to_csv(out/'analysis/10_V4_3_NUMERIC_CROSSWALK.csv',index=False)

    log={
      'status':'PASS','counts':counts,'scores':{
       'raw9_pooled':raw9_pooled,'raw9_equal_series':raw9_equal,'family_A0_equal_series':family_a0,
       'primitive_A0_equal_series':primitive_a0,'primitive_A10_equal_series':primitive_a10,
       'raw9_minus_primitive':raw9_equal-primitive_a0},
      'input_hashes':{
       'canonical_pair_state_registry_v2.csv':sha256(inp/'analysis_inputs/canonical/canonical_pair_state_registry_v2.csv'),
       'descriptor_direction_audit_matrix_all_pairs_v03.csv':sha256(inp/'analysis_inputs/source_inputs/descriptor_direction_audit_matrix_all_pairs_v03.csv'),
       '02_DESCRIPTOR_MARGIN_REGISTRY.csv':sha256(inp/'analysis_inputs/tie_margin/02_DESCRIPTOR_MARGIN_REGISTRY.csv')}
    }
    (out/'validation/PHASE_A_DEPENDENCY_BUILD_LOG.json').write_text(json.dumps(log,indent=2),encoding='utf-8')
    print('PHASE_A_DEPENDENCY_BUILD=PASS series=7 compounds=27 pairs=45 pair_states=90 calls=810')

if __name__=='__main__': main()
