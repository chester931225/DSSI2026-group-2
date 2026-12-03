"""Clarify count working-weight placeholders versus actual offset denominators.

No array payload is changed and no optimizer is called. Source counts are read
directly, never recovered from a rounded ratio or exp(log denominator).
"""
import re
import pandas as pd,numpy as np
from chapter6_batch_control import *

def run():
    frames={rel:pd.read_csv(ROOT/rel,dtype={'village_id':str},na_values=['__MISSING__']) for rel in [
      'data/processed/association/taipei_association_pooled.csv','data/processed/association/taipei_association_annual.csv','data/processed/taipei_final_analytical_pooled.csv']}
    history=OUT/'count_provenance_history';history.mkdir(exist_ok=True);changes=[];ledger=read(OUT/'fit_attempt_ledger.json')
    for p in sorted((OUT/'models').glob('*.json')):
        m=read(p)
        if m['family']!='PPML':continue
        mid=m['model_id'];a=dict(np.load(p.with_suffix('.npz')));before=sha(p.with_suffix('.npz'))
        rel='data/processed/association/taipei_association_pooled.csv';d=frames[rel]
        if '-Y202' in mid:
            rel='data/processed/association/taipei_association_annual.csv';d=frames[rel];d=d[d.year==int(re.search(r'Y(202[45])',mid).group(1))]
        if '-GEO' in mid:
            rel='data/processed/taipei_final_analytical_pooled.csv';d=frames[rel];d=d[d.specification==mid.rsplit('GEO',1)[1]]
        d=d.set_index('village_id').loc[a['sample_ids']]
        owncol='r20_excluded_injuries_valid_accident_count' if mid.endswith('-R20') else 'injuries_valid_accident_count'
        sample=p.with_name(mid+'_sample.csv');eff=p.with_name(mid+'_effects.csv')
        for file in [p,sample,eff]:
            backup=history/file.name
            if not backup.exists():backup.write_bytes(file.read_bytes())
        m.update(denominator_total=None,own_denominator_min=None,
          own_N_saved_role='Unit working-weight placeholder for count response, NOT binomial trials or valid accident N',
          denominator_average_AME_applicable=False,
          offset_denominator_source={'path':rel,'sha256':sha(ROOT/rel),'village_ID_order':m['sample_ID_SHA'],
             'column':owncol if 'injuries_valid' in m['offset'] else 'period_years * fixed_village_area_km2' if m['offset']!='none' else None},
          provenance_correction='Count response has no trial denominator; equal objective weights were always1. Actual offsets remain exactly as fitted; no parameter/score/H/prediction change.')
        s=pd.read_csv(sample,dtype={'village_id':str,'district_code':str})
        s=s.rename(columns={'own_N':'unit_working_weight_placeholder'})
        s['period_years']=d.period_years.to_numpy();s['injuries_valid_accident_count_source']=d[owncol].to_numpy()
        if 'injuries_valid' in m['offset']:den=d[owncol].to_numpy(float);units='valid accident records'
        elif m['offset']!='none':den=(d.period_years*d.fixed_village_area_km2).to_numpy(float);units='km2-years'
        else:den=None;units='Not applicable; no offset'
        if den is not None:
            np.testing.assert_allclose(np.log(den),a['offset'],rtol=1e-12,atol=1e-12)
            s['actual_offset_denominator_source']=den;m['offset_denominator_sum']=float(den.sum());m['offset_denominator_min']=float(den.min())
        else:m['offset_denominator_sum']=None;m['offset_denominator_min']=None
        m['offset_denominator_units']=units
        s.to_csv(sample,index=False);e=pd.read_csv(eff);e['denominator_average_AME']=np.nan;e['denominator_average_AME_applicable']=False;e.to_csv(eff,index=False)
        m['effects_SHA']=sha(eff);write(p,m)
        assert sha(p.with_suffix('.npz'))==before
        row=next(r for r in ledger if r['model_id']==mid);row['metadata_SHA']=sha(p);row['nonfit_provenance_update_UTC']=now()
        changes.append({'model_id':mid,'array_SHA_before':before,'array_SHA_after':sha(p.with_suffix('.npz')),'parameters_scores_H_predictions_bitwise_unchanged':True,'offset_source_sum':m['offset_denominator_sum'],'offset_source_units':units,'fit_calls':0})
    write(OUT/'fit_attempt_ledger.json',ledger)
    for unit in ['6.4','6.5']:
        mids=[read(p) for p in (OUT/'models').glob('*.json') if read(p)['unit']==unit]
        write(OUT/f'unit{unit.replace(".","")}_model_status.json',mids)
        pd.concat([pd.read_csv(OUT/'models'/(m['model_id']+'_effects.csv')) for m in mids],ignore_index=True).to_csv(OUT/f'unit{unit.replace(".","")}_effects.csv',index=False)
    write(OUT/'count_offset_provenance_correction.json',{'models':changes,'fit_calls':0,'original_unit_working_weights_preserved':True,'raw_offset_denominators_read_directly_from_pinned_sources':True})
    print('Clarified count provenance',len(changes),'model payloads unchanged; fits0')
if __name__=='__main__':run()
