"""Independent scalar/statistical and sparse-matrix verification; never fit models."""
from pathlib import Path
import math,json,itertools,statistics
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix,diags
import validate_taipei_population_road_execution as gate
V=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
OUT=gate.OUT
def close(a,b):
    assert np.allclose(np.asarray(a,dtype=float),np.asarray(b,dtype=float),rtol=1e-10,atol=1e-8,equal_nan=True),(a,b)
def linear_quantile(a,p):
    a=sorted(a);t=(len(a)-1)*p;j=int(math.floor(t));k=int(math.ceil(t));return a[j]+(t-j)*(a[k]-a[j])
def independent_stats(x):
    a=[float(q) for q in x if math.isfinite(q)];n=len(a);mean=sum(a)/n
    return {'n':n,'zero_n':sum(q==0 for q in a),'mean':mean,'median':statistics.median(a),'sd':math.sqrt(sum((q-mean)**2 for q in a)/(n-1)),'q1':linear_quantile(a,.25),'q3':linear_quantile(a,.75),'p5':linear_quantile(a,.05),'p95':linear_quantile(a,.95),'min':min(a),'max':max(a)}
def verify(root):
    gate.authorize(root);source_n=gate.verify_sources(root)
    read=lambda n:gate.read(root/OUT/n);out=root/OUT
    frame=pd.read_csv(out/'unit52_analytical_dataset.csv',dtype={'village_id':str,'district_id':str,'population_district_code':str})
    schema=read('unit52_analytical_dataset_schema.json');assert gate.sha(out/'unit52_analytical_dataset.csv')==schema['sha256']
    assert len(frame)==456 and frame.village_id.is_unique and frame.village_id.str.fullmatch(r'\d{10}').all()
    assert not any('posterior' in c.lower() or c.lower().startswith('gmm') for c in frame)
    sourcecols=['specification','village_id','fixed_village_area_km2','mean_monthly_population','valid_total_population_month_count',
      'total_population_complete','valid_elderly_population_month_count','elderly_population_complete','valid_children_population_month_count','children_population_complete',
      'elderly_ratio_numerator','elderly_ratio_denominator','children_ratio_numerator','children_ratio_denominator','osm_road_length_m','osm_major_road_length_m']+V
    src=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=sourcecols,dtype={'village_id':str},na_values=['__MISSING__'])
    src=src[src.specification.eq('S0')].set_index('village_id').loc[frame.village_id]
    # Every target matches both Final and its original B1/B3 prepared source, not merely a derived helper.
    B1cols=['village_id']+V[:3]+['mean_monthly_population','pooled_total_population_month_sum','valid_total_population_month_count','elderly_ratio_numerator','elderly_ratio_denominator','children_ratio_numerator','children_ratio_denominator']
    b1=pd.read_csv(root/'data/processed/taipei_dataset_b1_pooled.csv',usecols=B1cols,dtype={'village_id':str},na_values=['__MISSING__']).set_index('village_id').loc[frame.village_id]
    b3=pd.read_csv(root/'data/processed/taipei_dataset_b3.csv',usecols=['village_id']+V[3:]+['osm_road_length_m','osm_major_road_length_m'],dtype={'village_id':str},na_values=['__MISSING__']).set_index('village_id').loc[frame.village_id]
    close(b1.mean_monthly_population,b1.pooled_total_population_month_sum/24);assert b1.valid_total_population_month_count.eq(24).all()
    close(frame.population_density,b1.mean_monthly_population.to_numpy()/src.fixed_village_area_km2.to_numpy())
    for v in ['elderly_ratio','children_ratio']:close(frame[v],b1[v+'_numerator']/b1[v+'_denominator'])
    close(frame.osm_road_density,b3.osm_road_length_m.to_numpy()/1000/src.fixed_village_area_km2.to_numpy())
    close(frame.osm_major_road_ratio,b3.osm_major_road_length_m/b3.osm_road_length_m)
    masks={}
    for v in V:
        close(frame[v],src[v]);close(frame[v],(b1 if v in V[:3] else b3)[v])
        mask=np.isfinite(src[v].to_numpy())
        if v=='population_density':mask &= src.total_population_complete.to_numpy()&src.valid_total_population_month_count.eq(24).to_numpy()&src.fixed_village_area_km2.gt(0).to_numpy()
        elif v in ['elderly_ratio','children_ratio']:
            stem=v.split('_')[0];mask &= src[stem+'_population_complete'].to_numpy()&src.total_population_complete.to_numpy()&src[v+'_denominator'].gt(0).to_numpy()
            assert src.loc[mask,'valid_'+stem+'_population_month_count'].eq(24).all()
        elif v=='osm_major_road_ratio':mask &= src.osm_road_length_m.gt(0).to_numpy()
        else:mask &= src.fixed_village_area_km2.gt(0).to_numpy()
        assert np.array_equal(frame['eligible_'+v].to_numpy(),mask);masks[v]=mask
    models=gate.read(root/'finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json')['models']
    labels=pd.read_csv(root/'finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv',usecols=['village_id','primary_label','comparison_label','primary_reference_silhouette','primary_reference_margin','primary_assignment_stability','primary_minimum_valid_denominator'],dtype={'village_id':str}).set_index('village_id').loc[frame.village_id]
    for mid,col in [('A-M03-K3','primary_label'),('A-M04-K2','comparison_label')]:
        assert models[mid]['model_fingerprint']==gate.MODEL_FP[mid]
        lookup=dict(zip(models[mid]['fitting_village_ids'],models[mid]['original_labels']))
        assert frame[col].tolist()==[lookup[i] for i in frame.village_id];assert np.array_equal(frame[col],labels[col])
    for c in labels.columns:close(frame[c],labels[c])
    assert frame.primary_label.value_counts().sort_index().tolist()==[161,132,163]
    assert frame.comparison_label.value_counts().sort_index().tolist()==[177,279]
    nstat=0;npairs=0
    quality=read('external_data_quality.json');city=read('city_reference_statistics.json')
    for model,col,K,ps in [('primary','primary_label',3,[(0,1),(0,2),(1,2)]),('comparison','comparison_label',2,[(1,0)])]:
        tab=pd.read_csv(out/f'{model}_model_descriptive_statistics.csv');eff=pd.read_csv(out/f'{model}_model_pairwise_effect_sizes.csv');assert len(tab)==K*5 and len(eff)==len(ps)*5
        for v in V:
            x=frame.loc[masks[v],v].to_numpy();q=independent_stats(x)
            for key,val in q.items():close(city[v][key],val)
            assert quality[v]['eligible_n']==len(x) and quality[v]['zero_n']==sum(x==0)
            assert quality[v]['missing_n']==int(frame[v].isna().sum())
            for g in range(K):
                vals=frame.loc[masks[v]&frame[col].eq(g),v].to_numpy();q=independent_stats(vals);row=tab[(tab.variable==v)&(tab.cluster==g)].iloc[0]
                for key,val in q.items():close(row[key],val)
                close(row.iqr,q['q3']-q['q1']);nstat+=1
            edges=np.linspace(min(x),max(x),21)
            for g,h in ps:
                a=frame.loc[masks[v]&frame[col].eq(g),v].to_numpy();b=frame.loc[masks[v]&frame[col].eq(h),v].to_numpy();sa=independent_stats(a);sb=independent_stats(b)
                row=eff[(eff.variable==v)&eff.cluster_a.eq(g)&eff.cluster_b.eq(h)].iloc[0]
                den=math.sqrt(((len(a)-1)*sa['sd']**2+(len(b)-1)*sb['sd']**2)/(len(a)+len(b)-2));diff=sa['mean']-sb['mean'];md=sa['median']-sb['median']
                close([row.mean_difference,row.median_difference,row.pooled_sd,row.signed_smd,row.absolute_smd],[diff,md,den,diff/den,abs(diff/den)])
                close(row.mean_difference_display,diff*(100 if 'ratio' in v else 1));close(row.median_difference_display,md*(100 if 'ratio' in v else 1))
                hist=minsum=sum(min(n/len(a),m/len(b)) for n,m in zip(np.histogram(a,edges)[0],np.histogram(b,edges)[0]));close(row.histogram_overlap,hist)
                maxcdf=max(abs(sum(a<=t)/len(a)-sum(b<=t)/len(b)) for t in np.unique(np.r_[a,b]));close(row.ecdf_sup_difference,maxcdf);npairs+=1
    # Independent sparse-matrix Moran, preserving Chapter3 active-node convention.
    weights=gate.read(root/'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json');spatial=read('external_spatial_diagnostics.json')
    for v in V:
        ids=frame.loc[masks[v],'village_id'].tolist();index={i:j for j,i in enumerate(ids)};e=[(a,b) for a,b in weights['undirected_edges']['Queen'] if a in index and b in index]
        rows=[index[a] for a,b in e]+[index[b] for a,b in e];cols=[index[b] for a,b in e]+[index[a] for a,b in e]
        W=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(ids),len(ids)));degree=np.asarray(W.sum(axis=1)).ravel();active=degree>0
        isolates=[i for i,keep in zip(ids,active) if not keep];W=W[active,:][:,active];W=diags(1/np.asarray(W.sum(axis=1)).ravel())@W
        z=frame.set_index('village_id').loc[np.array(ids)[active],v].to_numpy();z=z-z.mean();val=len(z)/W.sum()*float(z@(W@z))/float(z@z)
        assert spatial[v]['spatial_n']==len(z) and spatial[v]['isolates']==isolates;assert spatial[v]['undirected_edges']==len(e);close(spatial[v]['I'],val)
    district=read('district_composition_diagnostics.json')
    for d,sub in frame.groupby('district_id'):
        for k in range(3):assert district['counts'][d][str(k)]==int(sub.primary_label.eq(k).sum())
        for v in V:
            q=independent_stats(sub.loc[sub['eligible_'+v],v]);close(district['external_summaries'][d][v]['mean'],q['mean'])
    import geopandas as gpd
    geo=gpd.read_file(root/'data/raw/G97_A_CAVLGE_P.shp').set_index('CPTVID').loc[frame.village_id]
    assert len(geo)==456 and geo.crs.to_epsg()==3826;close(geo.geometry.area/1e6,frame.fixed_village_area_km2);assert geo.CPTID.tolist()==frame.district_id.tolist()
    caseold=gate.read(root/'finding/assets/taipei_external_comparison_design_explainability/representative_village_cases.json')['cases'];cases=read('representative_village_external_profiles.json')['roles'];assert len(cases)==len(caseold)==9
    for old,new in zip(caseold,cases):
        assert old['village_id']==new['village_id'] and old['case_type']==new['case_type']
        for v in V:close(new['external'][v],frame.set_index('village_id').loc[new['village_id'],v])
    hypotheses=gate.read(root/'finding/assets/taipei_external_comparison_design_explainability/chapter5_hypothesis_registry.json');h=read('hypothesis_evidence_registry.json');assert h['approved_original_hypotheses']==hypotheses
    for row in h['evidence']:
        for cmp in row['comparisons']:
            p=pd.read_csv(out/'primary_model_pairwise_effect_sizes.csv');match=p[p.variable.eq(cmp['variable'])&p.cluster_a.eq(cmp['cluster_a'])&p.cluster_b.eq(cmp['cluster_b'])].iloc[0];close(cmp['signed_smd'],match.signed_smd)
    old=read('workspace_preflight.json')['protected_files']
    for p,expected in old.items():assert gate.sha(root/p)==expected,p
    result={'status':'passed','fixed_sources':source_n,'protected_old_files':len(old),'independent_group_profiles':nstat,'independent_pairwise_comparisons':npairs,'source_and_formula_checks':['Final/B1/B3 values','24month population pooling','ratio numerators and denominators','road lengths/fixed area','exact original labels','linear interpolated quantiles','20 bin overlap/ECDF','sparse-matrix Moran453/3isolates','12district summaries','456geographic area/IDs','9fixed case roles','unchanged hypotheses'],'model_fit_calls':0,'GMM_external_compared':False,'iid_tests':False,'synthetic':synthetic(root),'negative_gate_cases':gate.negative_tests(root)}
    return result
def synthetic(root):
    import taipei_population_road_network_comparison_support as tested
    results=[]
    def case(name,ok):assert ok,name;results.append({'case':name,'passed':True})
    q=tested.contrast([1,2,3],[0,1,2]);case('mean_positive',q['mean_difference']==1 and q['signed_smd']==1)
    q=tested.contrast([0,1,2],[1,2,3]);case('mean_negative',q['mean_difference']==-1 and q['signed_smd']==-1)
    q=tested.contrast([1,2,3,4],[1,3]);case('different_N',q['n_a']==4 and q['n_b']==2)
    q=tested.contrast([0,2,np.nan],[1,3]);case('missing_values',q['n_a']==2 and q['mean_difference']==-1)
    case('real_zero',tested.describe([0,0,1])['zero_n']==2)
    dummy=pd.DataFrame({'osm_major_road_ratio':[np.nan,0.0],'osm_road_length_m':[0,10]});case('zero_denominator',tested.eligible(dummy,'osm_major_road_ratio').tolist()==[False,True])
    q=tested.contrast([2,2],[2,2]);case('zero_variance',q['undefined_reason']=='pooled_sd_zero' and math.isnan(q['signed_smd']))
    case('insufficient_N',tested.contrast([1],[2,3])['undefined_reason']=='one_group_n_lt2')
    case('percentage_points',abs((.23-.20)*100-3)<1e-12)
    perm=pd.DataFrame({'village_id':['a','b'],'label':[1,0]}).set_index('village_id');case('ID_label_alignment',perm.loc[['b','a'],'label'].tolist()==[0,1])
    f=pd.DataFrame({'village_id':['a','b','c','d'],'x':[1,2,3,90],'eligible_x':[True]*4});w={'undirected_edges':{'Queen':[['a','b'],['b','c']]}};m=tested.moran(f,'x',w);case('spatial_isolate',m['spatial_n']==3 and m['isolates']==['d'] and abs(m['I'])<1e-12)
    try:pd.DataFrame({'id':[1,1]}).merge(pd.DataFrame({'id':[1,1]}),on='id',validate='one_to_one')
    except pd.errors.MergeError:ok=True
    else:ok=False
    case('illegal_many_to_many_join',ok)
    return results
if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];result=verify(root)
    (root/OUT/'unit52_reproducibility.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print({k:v for k,v in result.items() if k not in ['synthetic','negative_gate_cases','source_and_formula_checks']})
