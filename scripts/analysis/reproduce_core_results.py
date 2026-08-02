#!/usr/bin/env python
from pathlib import Path
import json, random, sys
import pandas as pd

root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
pair=pd.read_csv(root/'data/canonical/canonical_pair_state_registry_v2.csv')
margin=pd.read_csv(root/'data/tie_margin/02_DESCRIPTOR_MARGIN_REGISTRY.csv')
head=pd.read_csv(root/'data/tie_margin/06_HEADLINE_TIE_SENSITIVITY_SUMMARY.csv')
evid=pd.read_csv(root/'data/experimental/07_PAIR_UNCERTAINTY_EVIDENCE_TIERS.csv')

checks={}
checks['series_count']=int(pair.series_id.nunique())
checks['pair_count']=int(pair.pair_id.nunique())
checks['pair_state_count']=int(len(pair))
checks['raw_call_count']=int(len(margin))
checks['tier_counts']=evid.uncertainty_evidence_tier.str[0].value_counts().sort_index().to_dict()

neutral=pair[pair.descriptor_state=='neutral']
checks['neutral_primitive_equal_series']=float(neutral.groupby('series_id').primitive_score.mean().mean())
checks['neutral_family_equal_series']=float(neutral.groupby('series_id').family_balanced_score.mean().mean())
checks['neutral_raw9_pooled']=float(neutral.raw9_score_legacy_comparator.mean())
checks['neutral_raw9_equal_series']=float(neutral.groupby('series_id').raw9_score_legacy_comparator.mean().mean())

for profile in ['A1','A5','A10']:
    checks[f'{profile}_ties']=int((margin[f'{profile}_tie'].astype(str).str.lower()=='true').sum())

for endpoint in ['primitive_score','family_balanced_score']:
    row=head[(head.profile_type=='absolute')&(head.profile_code=='A10')&(head.tie_rule=='neutral_credit')&(head.descriptor_state=='neutral')&(head.endpoint==endpoint)].iloc[0]
    checks[f'A10_neutral_{endpoint}']=float(row.equal_series_overall_score)

expected={
 'series_count':7,'pair_count':45,'pair_state_count':90,'raw_call_count':810,
 'tier_counts':{'A':9,'B':1,'C':13,'D':22},
 'A1_ties':59,'A5_ties':154,'A10_ties':274,
}
fail=[]
for k,v in expected.items():
    if checks[k]!=v: fail.append(f'{k}: observed={checks[k]} expected={v}')
for k,v in {
 'neutral_primitive_equal_series':0.5693877551020408,
 'neutral_family_equal_series':0.5867913832199546,
 'neutral_raw9_pooled':0.5654320987654321,
 'neutral_raw9_equal_series':0.625321239606954,
 'A10_neutral_primitive_score':0.5640589569160998,
 'A10_neutral_family_balanced_score':0.559155328798186,
}.items():
    if abs(checks[k]-v)>1e-9: fail.append(f'{k}: observed={checks[k]} expected={v}')

out=root/'validation/CORE_REPRODUCTION_RESULTS.json'; out.write_text(json.dumps(checks,indent=2),encoding='utf-8')
if fail:
 print('CORE_REPRODUCTION=FAIL')
 print('\n'.join(fail)); raise SystemExit(1)
print('CORE_REPRODUCTION=PASS series=7 pairs=45 pair_states=90 calls=810')
