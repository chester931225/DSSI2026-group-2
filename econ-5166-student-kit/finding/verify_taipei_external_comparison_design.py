"""Independent numeric/contract checks for Unit5.1; never fit any estimator."""
from pathlib import Path
import argparse,hashlib
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
import taipei_external_comparison_design_explainability_support as a

def manual_checks():
    tests=[]
    def check(name,condition):
        a.s.require(bool(condition),'Manual case '+name);tests.append({'case':name,'passed':True,'research_evidence':False})
    z=np.array([[0.,0.],[2.,1.]]);c=np.array([[0.,0.],[2.,2.]])
    check('squared_centroid_distances',np.array_equal(cdist(z,c,'sqeuclidean'),[[0,8],[5,1]]))
    signed=(np.array([1.,0.])-c[1])**2-(np.array([1.,0.])-c[0])**2
    check('signed_feature_contributions',np.array_equal(signed,[0,4]) and signed.sum()==4)
    opposing=(np.array([.2,1.3])-c[1])**2-(np.array([.2,1.3])-c[0])**2
    check('positive_negative_contributions',opposing[0]>0 and opposing[1]<0)
    d=cdist([[1.,1.]],c,'sqeuclidean')[0]
    check('zero_margin_and_exact_tie',d[1]-d[0]==0 and np.argsort(d,kind='stable')[0]==0)
    constant=np.ones(4);tss=np.sum((constant-constant.mean())**2)
    check('zero_TSS_guard',tss==0 and np.isnan(np.divide(0.,tss,out=np.array(np.nan),where=tss>0)))
    weights=np.array([2/3,8/3]);q=np.array([3.,2.])
    check('sqrt_feature_weights',np.isclose(np.sum((q*np.sqrt(weights))**2),np.sum(q*q*weights)))
    frame=pd.DataFrame({'village_id':['b','a','c'],'assigned_cluster':[0,0,0],
      'distance_squared_assigned':[1.,1.,2.],'assignment_stability':[1.,1.,1.],'relative_margin':[.2,.2,.1],'squared_margin':[2.,2.,.1]})
    out=a.select_cases(frame)
    check('deterministic_case_ordering',[x['village_id'] for x in out]==['a','a','c'])
    return tests

def verify(root):
    a.gate.verify_sources(root);authorization=a.gate.authorize(root);a.frozen.no_fit_guard()
    m,source,meta,x,n,raw,arrays=a.load(root)
    read=lambda name:a.s.read(root/a.OUT/name)
    sep=read('cluster_feature_separation.json');pairs=read('pairwise_cluster_separation.json')['pairs']
    table=pd.read_csv(root/a.OUT/'village_assignment_explanations.csv.gz',dtype={'village_id':str,'district_id':str})
    ids=meta.index.tolist();a.s.require(table.village_id.tolist()==ids and len(table)==456,'Serialized456 skeleton')
    counts={}
    for mid,q in arrays.items():
        labels=np.array(m[mid]['original_labels']);z=q['z'];centers=np.asarray(m[mid]['original_centers'])
        distances=cdist(z,centers,'sqeuclidean');nearest=np.argmin(distances,axis=1)
        a.s.require(np.array_equal(nearest,labels),'Independent nearest center '+mid)
        counts[mid]={str(g):int((labels==g).sum()) for g in np.unique(labels)}
        for key,values in [('native_model_space',z),('common_unweighted_standardized_A1',z/np.array(m[mid]['preprocessing']['root_weights']))]:
            means=np.stack([values[labels==g].mean(0) for g in sorted(set(labels))]);global_mean=values.mean(0)
            tss=np.einsum('ij,ij->j',values-global_mean,values-global_mean)
            centered=values-means[labels];wss=np.einsum('ij,ij->j',centered,centered)
            bss=np.sum(np.array([(labels==g).sum() for g in sorted(set(labels))])[:,None]*(means-global_mean)**2,axis=0)
            got=sep['models'][mid][key]['features']
            a.s.require(np.allclose(tss,wss+bss,**a.NUM),'Independent variance identity')
            for j,row in enumerate(got):
                a.s.require(np.allclose([row['tss'],row['wss'],row['bss'],row['bss_tss'],row['bss_contribution']],
                    [tss[j],wss[j],bss[j],bss[j]/tss[j],bss[j]/bss.sum()],**a.NUM),'Feature separation '+row['feature'])
        if mid=='A-M03-K3':
            order=np.argsort(distances,axis=1,kind='stable');h=order[:,1];ix=np.arange(456)
            contrib=(z-centers[h])**2-(z-centers[labels])**2
            a.s.require(np.allclose(table[[f'distance_squared_cluster_{g}' for g in range(3)]],distances,**a.NUM),'All3 distances')
            a.s.require(np.array_equal(table.assigned_cluster,labels) and np.array_equal(table.second_centroid,h),'First/second labels')
            a.s.require(np.allclose(table.squared_margin,distances[ix,h]-distances[ix,labels],**a.NUM),'Squared margin')
            a.s.require(np.allclose(table[[f'margin_contribution_{f}' for f in a.F]],contrib,**a.NUM)
               and np.allclose(contrib.sum(1),table.squared_margin,**a.NUM),'Signed margin decomposition')
            euclid=np.sqrt(distances);ab=euclid[ix,h]-euclid[ix,labels];rel=np.divide(ab,euclid[ix,h],out=np.zeros(456),where=euclid[ix,h]>0)
            a.s.require(np.allclose(table.absolute_margin,ab,**a.NUM) and np.allclose(table.relative_margin,rel,**a.NUM),'Euclidean margins')
            for j,f in enumerate(a.F):
                a.s.require(np.allclose(table['raw_'+f],x[:,j]/n[:,j],**a.NUM),'Original raw feature')
                a.s.require(np.allclose(table['smooth_'+f],q['smooth'][:,j],**a.NUM),'Frozen smoothed feature')
            for column in ['reference_silhouette','reference_margin','assignment_stability','minimum_valid_denominator','max_wilson_width']:
                a.s.require(np.allclose(table[column],meta['primary_'+column],**a.NUM),'Reliability source join')
            for pair in pairs:
                g,h=pair['left'],pair['right'];part=(centers[g]-centers[h])**2
                a.s.require(np.allclose(pair['feature_squared_contribution'],part,**a.NUM) and np.isclose(pair['squared_centroid_distance'],part.sum(),**a.NUM),'Pairwise squared distance')
                a.s.require(np.allclose(pair['contribution_shares'],part/part.sum(),**a.NUM),'Pairwise feature shares')
                a.s.require(np.allclose(pair['raw_pp_right_minus_left'],100*(raw[labels==h].mean(0)-raw[labels==g].mean(0)),**a.NUM),'Pairwise raw pp')
    cases=read('representative_village_cases.json');expected=[]
    # Independent sorting by Python tuples, not the production DataFrame sorting implementation.
    rows=table.to_dict('records')
    for g in range(3):
        group=[r for r in rows if r['assigned_cluster']==g]
        typical=min(group,key=lambda r:(r['distance_squared_assigned'],r['village_id']))
        clear_pool=[r for r in group if r['assignment_stability']>=.9]
        clear=min(clear_pool,key=lambda r:(-r['relative_margin'],-r['assignment_stability'],r['village_id']))
        boundary=min(group,key=lambda r:(r['squared_margin'],r['village_id']))
        expected.extend([(g,k,r['village_id']) for k,r in [('typical',typical),('clear',clear),('boundary',boundary)]])
    a.s.require(expected==[(r['cluster'],r['case_type'],r['village_id']) for r in cases['cases']],'Independent representative selection')
    for c in cases['cases']:
        i=ids.index(c['village_id']);g=c['cluster'];q=arrays['A-M03-K3']
        a.s.require(np.allclose(c['raw_proportions'],raw[i],**a.NUM) and np.allclose(c['valid_denominators'],n[i],**a.NUM),'Case raw and denominator')
        a.s.require(np.allclose(c['group_mean_raw'],raw[q['y']==g].mean(0),**a.NUM),'Case group context')
    cards=read('cluster_explainability_cards.json')['cards'];labels=arrays['A-M03-K3']['y']
    names=a.s.read(root/a.P47/'final_cluster_naming_proposals.json')['A-M03-K3']
    for g,c in enumerate(cards):
        a.s.require(c['approved_name_zh']==names[g]['zh'] and c['village_count']==int((labels==g).sum()),'Approved card names/counts')
        a.s.require(np.allclose(c['raw_equal_village_mean'],raw[labels==g].mean(0),**a.NUM),'Card raw profile')
    registry=read('chapter5_variable_registry.json');official=a.s.read(root/'data/processed/taipei_feature_registry.json');lookup={f['column_name']:f for f in official['features']}
    for v,r in registry['variables'].items():
        a.s.require(r['registered_metadata']==lookup[v] and lookup[v]['allowed_for_external_comparison'],'Exact external metadata contract')
        a.s.require(r['group_numeric_summary_status']=='not_evaluated','No external summary')
    for c in read('external_profile_template.json')['clusters'].values():
        for dim,val in c.items():
            if dim not in ['approved_name','Accident profile']:a.s.require(val=={'status':'not_evaluated','value':None},'Unfilled external profile')
    findings=read('approved_finding_registry.json')['findings']
    for fid in ['02','03']:
        q=findings[fid];a.s.require(q['approval_status']=='approved_with_qualifications' and a.s.sha(root/q['evidence_source'])==q['evidence_sha256'],'Approved finding source')
        a.s.require(q['original_candidate_content']==a.s.read(root/q['evidence_source']),'Unmodified finding evidence')
    a.s.require(len(a.gate.verify_model_fingerprints(root))==5,'Five immutable model fingerprints')
    geo=a.frozen.geography(root)
    a.s.require(geo.index.tolist()==ids and len(geo)==456 and geo.district_id.nunique()==12,'Fixed geographical key connection')
    protected=0;baseline_path=root/a.OUT/'workspace_preflight.json'
    baseline=a.s.read(baseline_path)
    for rel,expected_hash in baseline['protected_prior_artifacts'].items():
        a.s.require(a.s.sha(root/rel)==expected_hash,'Protected prior artifact '+rel);protected+=1
    result={'status':'passed','authorization':authorization,'fixed_sources_verified':len(a.gate.FIXED),
      'models_fingerprints_verified':5,'numerically_explained_models':2,'counts':counts,'village_explanations':456,
      'pairwise_center_comparisons':3,'representative_slots':len(expected),'distinct_case_villages':cases['distinct_villages'],
      'manual_cases':manual_checks(),'negative_tests':a.gate.negative(root),'external_metadata_columns':len(registry['variables']),
      'geography':{'village_count':456,'district_count':12,'epsg':3826,'area_km2':float(geo.area_km2.sum())},
      'protected_prior_files':protected,'baseline_snapshot_available':baseline_path.is_file(),'model_fit_calls':0,
      'external_B_C_group_statistics':False,'unit52_execution_authorized':False,'full_mode_B_reproduction':False,
      'verification_scope':'Independent arithmetic from fixed inputs, scipy cdist and Python selection ordering; no model fitting. Frozen sources are verified by expected byte hashes, not replaced with newly observed values.'}
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=p.parse_args()
    result=verify(args.root);a.save(args.root,'unit51_reproducibility.json',result);print(result)
