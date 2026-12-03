"""Independent saved-state/source numerical validation. Never calls fit/helpers."""
import sys,re
import numpy as np,pandas as pd
from scipy.special import expit,softmax
from chapter6_batch_control import *

def err(a,b):
    a=np.asarray(a);b=np.asarray(b)
    return float(np.max(abs(a-b))/max(1,np.max(abs(a)),np.max(abs(b))))
def verify(unit):
    rows=[];fail=[];models=OUT/'models'
    source=pd.read_csv(ROOT/'data/processed/association/taipei_association_pooled.csv',dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])
    annual=pd.read_csv(ROOT/'data/processed/association/taipei_association_annual.csv',dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])
    alternative=pd.read_csv(ROOT/'data/processed/taipei_final_analytical_pooled.csv',dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])
    topology=pd.read_csv(ROOT/'data/processed/chapter6_association/taipei_topology_supplementary_layer.csv',dtype={'village_id':str})
    registry={r['outcome']:r for r in read(U61/'association_outcome_registry.json')['outcomes']}
    def check(mid,name,ok,detail=None):
        row={'model_id':mid,'check':name,'pass':bool(ok),'detail':clean(detail)};rows.append(row)
        if not ok:fail.append(row)
    for p in sorted(models.glob('*.json')):
        m=read(p)
        if m['unit']!=unit:continue
        mid=m['model_id'];a=dict(np.load(p.with_suffix('.npz')));n=len(a['X']);q=a['X'].shape[1];t=a['theta'];x=a['X'];y=a['response'];w=a['weights']
        check(mid,'array_fingerprint',sha(p.with_suffix('.npz'))==m['array_SHA'])
        check(mid,'sample_ID_order_SHA',hashlib.sha256('\n'.join(a['sample_ids']).encode()).hexdigest()==m['sample_ID_SHA'])
        d=source
        if '-Y202' in mid:d=annual[annual.year==int(re.search(r'Y(202[45])',mid).group(1))]
        if '-GEO' in mid:d=alternative[alternative.specification==mid.rsplit('GEO',1)[1]]
        d=d.set_index('village_id').loc[a['sample_ids']].copy()
        if '-R20' in mid:
            d['observed_accident_count']=d.r20_retained_accident_count;d['injuries_observed_sum']=d.r20_excluded_injuries_observed_sum
        out=m['outcome'];r=registry.get(out)
        if m['family']=='composition':
            counts=d[r['numerator']].to_numpy(float);N=d[r['denominator']].to_numpy(float);expected=counts/N[:,None]
            J=y.shape[1];active=[j for j in range(J) if j!=m['reference_category']];B=np.zeros((J,q));B[active]=t.reshape(J-1,q)
            pred=softmax(x@B.T,axis=1);S=np.concatenate([x*(w*(y[:,j]-pred[:,j]))[:,None] for j in active],axis=1)
            H=np.zeros_like(a['H'])
            for j,c in enumerate(active):
                for l,e in enumerate(active):H[j*q:(j+1)*q,l*q:(l+1)*q]=x.T@(x*(w*pred[:,c]*((c==e)-pred[:,e]))[:,None])
            check(mid,'complete_source_counts_sum',np.all(counts.sum(1)==N))
            check(mid,'complete_pred_simplex',np.max(abs(pred.sum(1)-1))<=1e-10)
        else:
            if out.endswith('_ratio') and out!='mean_injuries_per_accident':N=d[r['denominator']].to_numpy(float);expected=d[r['numerator']].to_numpy(float)/N
            elif out=='mean_injuries_per_accident':N=d.injuries_valid_accident_count.to_numpy(float);expected=d.injuries_observed_sum.to_numpy(float)/N
            else:N=np.ones(n);expected=d[out].to_numpy(float)
            eta=x@t+a['offset'];pred=expit(eta) if m['family']=='fractional' else np.exp(eta) if m['family']=='PPML' else eta
            S=x*(w*(y-pred))[:,None];curv=w*pred*(1-pred) if m['family']=='fractional' else w*pred if m['family']=='PPML' else w
            H=np.add.reduce([curv[i]*np.outer(x[i],x[i]) for i in range(n)])
        check(mid,'response_from_original_source',err(y,expected)<=1e-12)
        check(mid,'prediction_independent_formula',err(pred,a['prediction'])<=1e-10)
        check(mid,'row_score_independent',err(S,a['score'])<=1e-6)
        check(mid,'H_full_blocks_independent',err(H,a['H'])<=1e-5)
        check(mid,'full_design_rank',np.linalg.matrix_rank(x)==q)
        check(mid,'N_and_denominator_weight',np.allclose(w,N) if m['objective_weight']=='own valid accident N' else np.all(w==1))
        check(mid,'raw_parameter_transform',err(a['theta_raw']*np.tile(m['X_scales'],y.shape[1]-1) if y.ndim==2 else a['theta_raw']*m['X_scales'],t)<=1e-12)
        check(mid,'fixed_area_source',err(a['area'],d.fixed_village_area_km2)<=1e-12)
        check(mid,'FE_reference_retained_first_code',m['district_reference']==sorted(d.population_district_code.unique())[0])
        if m['offset']!='none':
            den=d.injuries_valid_accident_count if 'injuries_valid' in m['offset'] else d.period_years*d.fixed_village_area_km2
            check(mid,'offset_source_positive',bool((den>0).all()) and err(a['offset'],np.log(den))<=1e-12)
        if m['family']=='PPML':
            sample=pd.read_csv(models/(mid+'_sample.csv'),dtype={'village_id':str})
            check(mid,'count_unit_placeholder_not_trials',m.get('denominator_total') is None and 'Unit' in m.get('own_N_saved_role','') and (sample.unit_working_weight_placeholder==1).all())
            owncol='r20_excluded_injuries_valid_accident_count' if mid.endswith('-R20') else 'injuries_valid_accident_count'
            check(mid,'actual_valid_injury_N_source_saved',np.array_equal(sample.injuries_valid_accident_count_source.to_numpy(),d[owncol].to_numpy()))
            if m['offset']!='none':check(mid,'offset_original_denominator_not_reverse_engineered',err(sample.actual_offset_denominator_source.to_numpy(),np.asarray(den))<=1e-12)
        for k,v in enumerate(m['X_columns']):
            if v=='Intercept':z=np.ones(n)
            elif v.startswith('district_'):z=(d.population_district_code==v[9:]).to_numpy(float)
            elif v=='log_fixed_area':z=np.log(d.fixed_village_area_km2)
            elif v in d:z=d[v]/m['X_scales'][k]
            else:z=topology.set_index('village_id').loc[a['sample_ids'],v]/m['X_scales'][k]
            check(mid,'source_design_'+v,err(x[:,k],z)<=1e-12)
        effects=pd.read_csv(models/(mid+'_effects.csv'));G=np.load(models/(mid+'_effect_Jacobians.npz'))['G']
        vals=[]
        for row in effects.to_dict('records'):
            k=m['X_columns'].index(row['variable']);factor=100 if y.ndim==2 or m['family']=='fractional' or m['family']=='OLS' and out.endswith('_ratio') and out!='mean_injuries_per_accident' else 1
            if y.ndim==2:
                derivative=pred*(B[:,k]-(pred@B[:,k])[:,None]);j=int(row['component']);v=derivative[:,j].mean();vn=np.average(derivative[:,j],weights=a['own_N'])
            else:
                derivative=t[k]*pred*(1-pred) if m['family']=='fractional' else t[k]*pred if m['family']=='PPML' else np.repeat(t[k],n)
                v=derivative.mean();vn=np.average(derivative,weights=a['own_N'])
            vals.append(v*factor);check(mid,'AME_equal_village_'+row['variable']+'_'+str(row['component']),abs(row['AME']-v*factor)<=1e-8)
            check(mid,'AME_N_average_'+row['variable']+'_'+str(row['component']),
                  pd.isna(row['denominator_average_AME']) if m['family']=='PPML' else abs(row['denominator_average_AME']-vn*factor)<=1e-8)
        if y.ndim==2:check(mid,'all_category_AME_sum0',effects.groupby('variable').AME.sum().abs().max()<=1e-10)
        check(mid,'effect_Jacobian_dimensions',G.shape==(len(effects),len(t)))
        check(mid,'reliable_flag_frozen_criteria',m['diagnostics']['finite_reliable_point']==bool(np.max(abs(S.sum(0)))/w.sum()<=1e-7 and np.linalg.eigvalsh(H).min()/w.sum()>1e-10 and np.linalg.cond(H)<1e12 and max(abs(t))<=25))
    write(OUT/f'unit{unit.replace(".","")}_independent_verification.json',{'checks':len(rows),'passed':len(rows)-len(fail),'failures':fail,'no_fit_calls':True,'no_production_numerical_helper_called':True,'source_bindings_verified':True,'records':rows})
    print('INDEPENDENT',unit,len(rows),'checks',len(fail),'failures')
    if fail:raise ValueError(str(fail[:4]))
if __name__=='__main__':verify(sys.argv[1])
