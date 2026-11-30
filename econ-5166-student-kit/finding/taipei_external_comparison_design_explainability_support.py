"""Unit5.1: immutable Dataset A geometry explanations; no fitting or external comparisons."""
from pathlib import Path
import argparse,itertools
import numpy as np
import pandas as pd
import validate_taipei_external_design_execution as gate
import taipei_cross_year_temporal_stability_support as frozen

s,OUT=gate.s,gate.OUT
F=frozen.FEATURES
ZH=frozen.LABELS_ZH
P47=gate.previous.OUT
BLOCKS={'Temporal':list(range(4)),'Location':[4],'Collision':[5,6,7]}
NUM={'rtol':1e-8,'atol':5e-10}

def save(root,name,value):s.write(root/OUT/name,frozen.clean(value))

def load(root):
    gate.verify_sources(root);gate.authorize(root);frozen.no_fit_guard()
    models=gate.verify_model_fingerprints(root)
    # A-only usecols: no Dataset B/C research values enter this loader.
    cols=['specification','village_id']+F+[f.removesuffix('_ratio')+e for f in F for e in ['_numerator','_denominator']]
    source=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=cols,dtype={'village_id':str},na_values=['__MISSING__'])
    source=source[source.specification.eq('S0')].set_index('village_id').sort_index()
    meta=pd.read_csv(root/P47/'final_pooled_cluster_assignments.csv',dtype={'village_id':str,'district_id':str}).set_index('village_id').sort_index()
    ids=models['A-M03-K3']['fitting_village_ids']
    s.require(source.index.is_unique and source.index.tolist()==meta.index.tolist()==ids and len(ids)==456,'A-only fixed village skeleton')
    x=source[[f.removesuffix('_ratio')+'_numerator' for f in F]].to_numpy(float)
    n=source[[f.removesuffix('_ratio')+'_denominator' for f in F]].to_numpy(float)
    raw=source[F].to_numpy(float)
    s.require((n>0).all() and np.allclose(raw,x/n,**NUM),'Raw proportions')
    keys=[models[mid]['matrix_key'] for mid in ['A-M03-K3','A-M04-K2']]
    matrices=frozen.load_matrices(root,keys)
    arrays={}
    for mid in ['A-M03-K3','A-M04-K2']:
        m=models[mid];p=m['preprocessing'];smooth=(x+m['prior_alpha'])/(n+np.array(m['prior_alpha'])+m['prior_beta'])
        standard=(smooth-p['centers'])/p['scales'];z=standard*p['root_weights']
        official=matrices[m['matrix_key']].loc[ids].to_numpy(float)
        s.require(s.prep.matrix_digest(ids,F,official)==m['matrix_fingerprint'],'Official matrix fingerprint')
        s.require(np.allclose(z,official,**NUM),'Frozen preprocessing reproduction')
        centers=np.asarray(m['original_centers']);y=np.array(m['original_labels'])
        d2=((official[:,None,:]-centers[None,:,:])**2).sum(2)
        s.require(np.array_equal(d2.argmin(1),y) and np.isclose(d2[np.arange(456),y].sum(),m['original_inertia'],**NUM),'Original assignments/inertia')
        prefix='primary' if mid=='A-M03-K3' else 'comparison'
        s.require(np.array_equal(meta[prefix+'_label'].to_numpy(),y),'Handoff labels')
        arrays[mid]={'z':official,'standard':official/np.array(p['root_weights']),'smooth':smooth,'y':y,'centers':centers,'d2':d2}
    return models,source,meta,x,n,raw,arrays

def variance(z,y):
    mean=z.mean(0);tss=((z-mean)**2).sum(0);wss=np.zeros(z.shape[1]);bss=wss.copy()
    for label in sorted(set(y)):
        q=z[y==label];c=q.mean(0);wss+=((q-c)**2).sum(0);bss+=len(q)*(c-mean)**2
    s.require(np.allclose(tss,wss+bss,**NUM),'TSS partition')
    r=np.divide(bss,tss,out=np.full_like(tss,np.nan),where=tss>0)
    q=bss/bss.sum() if bss.sum()>0 else np.full_like(bss,np.nan)
    order=np.argsort(-bss,kind='stable');rank=np.empty(len(bss),int);rank[order]=np.arange(1,len(bss)+1)
    rows=[dict(feature=f,label_zh=ZH[j],tss=tss[j],wss=wss[j],bss=bss[j],bss_tss=r[j],bss_contribution=q[j],rank=rank[j]) for j,f in enumerate(F)]
    blocks={b:{'tss':tss[js].sum(),'wss':wss[js].sum(),'bss':bss[js].sum(),'bss_tss':bss[js].sum()/tss[js].sum(),
        'share_of_total_bss':bss[js].sum()/bss.sum()} for b,js in BLOCKS.items()}
    return {'features':rows,'blocks':blocks,'total':{'tss':tss.sum(),'wss':wss.sum(),'bss':bss.sum()},'ranking':[F[j] for j in order]}

def selection_protocol():
    return {'version':'1.0','model':'A-M03-K3','fixed_before_case_calculation':True,'external_values_used':False,
      'typical':'Minimum squared distance to own original centroid, then ascending village_id.',
      'clear':'Among assignment_stability >= 0.90, maximize relative Euclidean margin; ties higher stability then village_id. If none, maximize stability then relative margin then ID; record fallback.',
      'boundary':'Minimum squared-distance margin d_second^2-d_assigned^2, then ascending village_id.',
      'duplicates':'Retain duplicate selection slots and report distinct village count; never substitute an external-context example.',
      'types':['typical','clear','boundary'],'tie_break':'Exact numeric ordering, then village_id; no rounding for selection.'}

def select_cases(frame):
    selected=[]
    for label,g in frame.groupby('assigned_cluster',sort=True):
        typical=g.sort_values(['distance_squared_assigned','village_id'],kind='stable').iloc[0]
        pool=g[g.assignment_stability.ge(.90)];fallback=pool.empty
        if fallback:pool=g
        keys=['assignment_stability','relative_margin','village_id'] if fallback else ['relative_margin','assignment_stability','village_id']
        clear=pool.sort_values(keys,ascending=[False,False,True],kind='stable').iloc[0]
        boundary=g.sort_values(['squared_margin','village_id'],kind='stable').iloc[0]
        for kind,row in [('typical',typical),('clear',clear),('boundary',boundary)]:
            selected.append({'case_type':kind,'cluster':int(label),'village_id':row.village_id,'clear_fallback':fallback if kind=='clear' else False})
    return selected

def build(root):
    gate.verify_sources(root);gate.authorize(root)
    # This protocol is written once before opening the arrays used to select examples.
    gate.write_once(root/OUT/'representative_case_selection_protocol.json',selection_protocol())
    models,source,meta,x,n,raw,arrays=load(root)
    profiles=s.read(root/P47/'final_cluster_profiles.json')['models'];names=s.read(root/P47/'final_cluster_naming_proposals.json')
    # Registry is a historical reference, not an edited replacement of the old pending registry.
    save(root,'approved_cluster_model_references.json',{'approval_source':str(gate.FINAL),'approval_sha256':s.sha(root/gate.FINAL),
      'models':{mid:{'model_fingerprint':m['model_fingerprint'],'source':str(gate.MODELS),'source_sha256':s.sha(root/gate.MODELS),
       'student_approved':True,'original_labels_retained':True,'role':m['model_role']} for mid,m in models.items()}})
    separation={}
    for mid,a in arrays.items():
        common=variance(a['standard'],a['y']);native=variance(a['z'],a['y'])
        old=profiles[mid]['blocks']
        for block in BLOCKS:
            s.require(np.isclose(common['blocks'][block]['bss'],old['blocks'][block]['bss'],**NUM),'Previous block decomposition')
        delta=max(np.max(np.abs(a['z'][a['y']==g].mean(0)-a['centers'][g])) for g in range(len(a['centers'])))
        separation[mid]={'common_unweighted_standardized_A1':common,'native_model_space':native,'original_center_vs_member_mean_max_difference':delta}
    save(root,'cluster_feature_separation.json',{'models':separation,'feature_order':F,'interpretation':'R=BSS/TSS; Q=BSS/sum(BSS). Both are descriptive within model-input geometry, not causal or independent predictive importance.'})
    a=arrays['A-M03-K3'];centers=a['centers'];y=a['y'];pairs=[]
    for g,h in itertools.combinations(range(3),2):
        sq=(centers[h]-centers[g])**2;share=sq/sq.sum();order=np.argsort(-share,kind='stable')
        old=next(p for p in profiles['A-M03-K3']['contrasts']['pairs'] if p['label_left']==g and p['label_right']==h)
        pp=100*(raw[y==h].mean(0)-raw[y==g].mean(0))
        s.require(np.allclose(pp,old['pp_right_minus_left'],**NUM),'Original pairwise percentage-point differences')
        pairs.append({'left':g,'right':h,'squared_centroid_distance':sq.sum(),'centroid_distance':np.sqrt(sq.sum()),
          'feature_squared_contribution':sq,'contribution_shares':share,'top_three_features':[F[j] for j in order[:3]],
          'center_right_minus_left':centers[h]-centers[g],'raw_pp_right_minus_left':pp,
          'raw_histogram_overlap':old['raw_histogram_overlap'],'overlap_definition':profiles['A-M03-K3']['contrasts']['overlap_definition'],
          'raw_within_sd_left':raw[y==g].std(0,ddof=1),'raw_within_sd_right':raw[y==h].std(0,ddof=1)})
    save(root,'pairwise_cluster_separation.json',{'feature_order':F,'model':'A-M03-K3','pairs':pairs})
    d2=a['d2'];order=np.argsort(d2,axis=1,kind='stable');second=order[:,1];idx=np.arange(456)
    nearest=d2[idx,y];other=d2[idx,second];dist=np.sqrt(nearest);dist2=np.sqrt(other)
    contributions=(a['z']-centers[second])**2-(a['z']-centers[y])**2
    s.require(np.allclose(contributions.sum(1),other-nearest,**NUM),'Feature margin identity')
    frame=meta[['district_id','district_name','village_name']].reset_index()
    frame['assigned_cluster']=y;frame['nearest_centroid']=order[:,0];frame['second_centroid']=second
    frame['distance_squared_assigned']=nearest;frame['distance_squared_second']=other;frame['squared_margin']=other-nearest
    frame['absolute_margin']=dist2-dist;frame['relative_margin']=np.divide(dist2-dist,dist2,out=np.zeros_like(dist),where=dist2>0)
    for g in range(3):frame[f'distance_squared_cluster_{g}']=d2[:,g]
    for col in ['reference_silhouette','reference_margin','assignment_stability','minimum_valid_denominator','max_wilson_width']:
        frame[col]=meta['primary_'+col].to_numpy()
    for j,f in enumerate(F):
        for prefix,value in [('raw',raw),('numerator',x),('denominator',n),('smooth',a['smooth']),('standard',a['standard']),('model',a['z']),('margin_contribution',contributions)]:
            frame[prefix+'_'+f]=value[:,j]
    s.require(np.allclose(frame.absolute_margin,meta.primary_reference_margin.to_numpy(),**NUM),'Inherited Euclidean margin')
    frame.to_csv(root/OUT/'village_assignment_explanations.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    cases=select_cases(frame);case_records=[]
    for c in cases:
        row=frame[frame.village_id.eq(c['village_id'])].iloc[0];i=frame.index[frame.village_id.eq(c['village_id'])][0];g=c['cluster']
        positive=[F[j] for j in np.argsort(-contributions[i],kind='stable') if contributions[i,j]>0][:3]
        negative=[F[j] for j in np.argsort(contributions[i],kind='stable') if contributions[i,j]<0][:3]
        case_records.append({**c,'district':row.district_name,'village':row.village_name,'raw_proportions':raw[i],
          'city_mean_raw':raw.mean(0),'group_mean_raw':raw[y==g].mean(0),'valid_denominators':n[i],
          'distance_squared_to_all_centroids':d2[i],'distance_to_all_centroids':np.sqrt(d2[i]),'second_cluster':int(second[i]),
          'positive_support_features':positive,'opposing_features':negative,'signed_contributions':contributions[i],
          'squared_margin':row.squared_margin,'absolute_margin':row.absolute_margin,'relative_margin':row.relative_margin,
          'silhouette':row.reference_silhouette,'assignment_stability':row.assignment_stability,'minimum_denominator':row.minimum_valid_denominator,
          'max_wilson_width':row.max_wilson_width,'interpretation_limit':'Distances explain this frozen classifier only; stability is not a belonging probability and no environment/cause is inferred.'})
    save(root,'representative_village_cases.json',{'selection_protocol_sha256':s.sha(root/OUT/'representative_case_selection_protocol.json'),
      'feature_order':F,'selection_slots':len(cases),'distinct_villages':len({c['village_id'] for c in cases}),'cases':case_records})
    save(root,'execution_readiness.json',{'authorization':gate.authorize(root),'negative_tests':gate.negative(root),'fixed_sources':gate.FIXED,
      'model_fit_calls':0,'external_B_C_group_summaries_executed':False,'correlation_regression_executed':False})
    return frame,separation,pairs,case_records

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=parser.parse_args()
    result=build(args.root)
    print('456 explanations; feature ranking:',result[1]['A-M03-K3']['native_model_space']['ranking'])
    for c in result[3]:print(c['cluster'],c['case_type'],c['district'],c['village'],c['squared_margin'],c['assignment_stability'])
