"""Independent read-back and fixed-setting refits of the eight authorized Unit 4.1 baselines."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from threadpoolctl import threadpool_limits

import validate_taipei_clustering_execution as gate

s=gate.synthesis
TOL=1e-10


def close(a,b,message):
    s.require(np.allclose(a,b,atol=TOL,rtol=TOL),message)


def verify(root):
    root=Path(root).resolve(); auth=gate.execute_gate(root,'4.1')
    s.require(auth['chapter4_execution_authorized'],'Independent refit gate closed')
    path=root/gate.OUT; models=s.read(path/'baseline_model_registry.json')['models']; centers=s.read(path/'baseline_cluster_centers.json')
    metrics=s.read(path/'baseline_clustering_diagnostics.json'); d=metrics['diagnostics']
    formal=s.read(root/s.SOURCE/'candidate_pipeline_registry.json'); params=s.read(root/s.SOURCE/'candidate_preprocessing_parameters.json')['parameters']
    mat_meta={r['matrix_key']:r for r in formal['manifest']}; features=formal['feature_sets']['A1']
    data=pd.read_csv(root/s.SOURCE/'candidate_feature_matrices.csv.gz',usecols=['matrix_key','village_id','feature','value'],
                     dtype={'village_id':str},converters={'value':float})
    data=data[data.matrix_key.isin(gate.MATRIX_SHA)]
    asign=pd.read_csv(path/'baseline_cluster_assignments.csv',dtype={'village_id':str,'period':str})
    forms={f:(f.removesuffix('_ratio')+'_numerator',f.removesuffix('_ratio')+'_denominator') for f in features}
    used={'specification','year','village_id','observed_accident_count'}|set(features)|{k for p in forms.values() for k in p}
    official={}
    for period in ('2024','Pooled'):
        stem='annual' if period=='2024' else 'pooled'
        source=pd.read_csv(root/f'data/processed/taipei_final_analytical_{stem}.csv',usecols=lambda k:k in used,na_values=['__MISSING__'],dtype={'village_id':str,'year':str})
        keep=source.specification.eq('S0') & (source.year.eq('2024') if stem=='annual' else True)
        official[period]=source[keep].set_index('village_id').sort_index()
    s.require(len(models)==len(centers)==len(d)==8 and len(asign)==8*456 and not asign.duplicated(['model_id','village_id']).any(),'Saved shapes')
    results=[]
    for mid,v in models.items():
        r,m,k_text=mid.split('-'); period={'A':'Pooled','B':'2024'}[r]; key=f'{r}:S0:{period}:{m}:fit'; p=params[v['parameter_id']]
        s.require(v['route']==r and v['period']==period and v['specification']=='S0' and v['matrix_key']==key and v['k']==2 and k_text=='K2' and
                   p['fit_route']==r and p['fit_period']==period and p['feature_names_in']==features and v['feature_order']==features,'Input route/order')
        s.require(v['matrix_sha256']==mat_meta[key]['matrix_sha256']==gate.MATRIX_SHA[key] and p['parameter_id']==mat_meta[key]['parameter_id'], 'Input/parameter fingerprints')
        ids=v['fitting_village_ids']; g=data[data.matrix_key==key].pivot(index='village_id',columns='feature',values='value').loc[ids,features]
        actual_hash=hashlib.sha256(g.to_csv(float_format='%.17g',lineterminator='\n').encode()).hexdigest()
        s.require(actual_hash==v['matrix_sha256'] and g.shape==(456,8) and np.isfinite(g).to_numpy().all() and len(set(ids))==456, 'Reconstruct and hash model matrix')
        values=g.to_numpy(); a=asign[asign.model_id==mid].set_index('village_id').loc[ids]; rec=d[mid]; c=np.array(centers[mid]['space_model']); labels=a.assigned_label.to_numpy(int)
        s.require(set(labels)=={0,1} and a.eligible.all() and a.period.eq(period).all(),'Assign coverage')
        origin=np.array([math.fsum(column)/len(values) for column in values.T]); tss=math.fsum(math.dist(x,origin)**2 for x in values)
        close(origin,rec['null']['center'],'K=1 recorded center'); close(tss,rec['null']['tss'],'K=1 TSS')
        close([math.dist(x,origin) for x in values],rec['null']['distances'],'K=1 village distances')
        a_sq=np.array([[math.dist(row,center)**2 for center in c] for row in values]); minima=a_sq.min(1); maxima=a_sq.max(1)
        assigned=a_sq[np.arange(len(values)),labels]; close(assigned,minima,'Nearest source assignment')
        close(a.assigned_centroid_sq_distance,assigned,'Saved assigned distances'); close(a.nearest_centroid_distance,np.sqrt(minima),'Saved nearest'); close(a.second_nearest_centroid_distance,np.sqrt(maxima),'Saved second-nearest'); close(a.margin,np.sqrt(maxima)-np.sqrt(minima),'Saved margin')
        inertia=math.fsum(assigned); close(inertia,v['inertia'],'Recompute inertia')
        n0,n1=np.bincount(labels,minlength=2); s.require([n0,n1]==rec['cluster_sizes'],'Group counts')
        member=np.array([[math.fsum(column)/len(column) for column in values[labels==k].T] for k in (0,1)])
        close(member,centers[mid]['member_mean_model_space'],'Member mean centers')
        close(member,c,'Fitted center fixed point')
        wss=math.fsum(math.dist(row,member[k])**2 for row,k in zip(values,labels)); bss=n0*math.dist(member[0],origin)**2+n1*math.dist(member[1],origin)**2
        close([wss,bss,wss+bss],[rec['wss'],rec['bss'],tss],'WSS/BSS identity')
        back=np.array([[(entry/math.sqrt(w))*scale+shift for entry,w,scale,shift in zip(center,p['weights'],p['scales'],p['centers'])] for center in c]); close(back,centers[mid]['scale_proportion'],'Inverse weighted centers')
        src=official[period].loc[ids]; dn=src[[forms[f][1] for f in features]].min(axis=1)
        s.require((dn.to_numpy()==a.minimum_valid_denominator.to_numpy()).all() and
                  np.array_equal(dn.to_numpy()<5,a.denominator_lt5) and np.array_equal(dn.to_numpy()<10,a.denominator_lt10),'Independent low-denominator flags')
        for prof in rec['profile']:
            keep=labels==prof['label']
            for t in prof['feature_rows']:
                ff=t['feature']; raw=src.loc[keep,ff]; num,den=forms[ff]
                denom=int(src.loc[keep,den].sum()); numerator=int(src.loc[keep,num].sum()); s.require(denom==t['valid_denominator_sum'] and numerator==t['raw_numerator_sum'],'Cluster raw totals')
                close([raw.mean(),raw.median(),numerator/denom],[t['raw_village_mean'],t['raw_village_median'],t['raw_denominator_weighted']],'Cluster raw formulas')
        cfg=v['parameters'].copy(); s.require(cfg.pop('sample_weight') is None,'No model sample weight')
        expected={k:v for k,v in gate.BASE_PARAMS.items() if k!='sample_weight'}|{'n_clusters':2,'random_state':gate.SEEDS[r]}
        s.require(cfg==expected,'Refit restricted to approved settings')
        with threadpool_limits(limits=1),warnings.catch_warnings(record=True) as alerts:
            warnings.simplefilter('always'); re=KMeans(**cfg).fit(np.ascontiguousarray(values),sample_weight=None)
        contingency=np.zeros((2,2),int); np.add.at(contingency,(labels,re.labels_),1)
        order=[0,1] if np.trace(contingency)>=contingency[0,1]+contingency[1,0] else [1,0]
        remap=np.array(order)[re.labels_]; ari=adjusted_rand_score(labels,re.labels_)
        s.require(ari==1 and np.array_equal(labels,remap),'Fixed refit labels')
        close(re.cluster_centers_[order],c,'Fixed refit centers'); close(re.inertia_,inertia,'Fixed refit inertia')
        results.append(dict(model_id=mid,verified=True,matrix_sha256=actual_hash,parameter_id=v['parameter_id'],found_k=2,
             formula_inertia=inertia,formula_tss=tss,formula_wss=wss,formula_bss=bss,refit_inertia=float(re.inertia_),
             refit_abs_inertia_difference=abs(float(re.inertia_)-v['inertia']),refit_max_center_difference=float(np.max(abs(re.cluster_centers_[order]-c))),
             raw_label_exact=bool(np.array_equal(re.labels_,labels)),aligned_label_exact=True,ari=float(ari),refit_iterations=int(re.n_iter_),
             warning_records=[{'message':str(w.message),'category':w.category.__name__} for w in alerts]))
    return {'models':results,'independently_verified':len(results),'fixed_refits':len(results),'same_environment_only':True,
            'absolute_tolerance':TOL,'relative_tolerance':TOL,'fit_threads':1}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]); arg=parser.parse_args()
    print(json.dumps(verify(arg.root),ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
