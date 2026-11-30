"""Independent checks of existing models and final recommendation delivery; no fitting."""
from pathlib import Path
import argparse,json,sys
import numpy as np
import pandas as pd
import geopandas as gpd
from scipy.spatial.distance import cdist
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score,silhouette_samples
from threadpoolctl import threadpool_limits
import validate_taipei_final_cluster_execution as gate
s,OUT=gate.s,gate.OUT
F=['morning_peak_ratio','evening_peak_ratio','late_night_ratio','weekend_ratio','intersection_ratio','rear_end_ratio','side_collision_ratio','pedestrian_collision_ratio']
P42=Path('finding/assets/taipei_k_selection_cluster_validation');P44=Path('finding/assets/taipei_cluster_profiling_interpretation')
P45=Path('finding/assets/taipei_preprocessing_spatial_sensitivity');P46=Path('finding/assets/taipei_cross_year_temporal_stability')
R=lambda root,name:s.read(root/OUT/name)

def same(a,b,message):s.require(np.allclose(a,b,rtol=1e-8,atol=5e-10,equal_nan=True),message)
def verify(root):
    import taipei_cross_year_temporal_stability_support as frozen
    frozen.no_fit_guard();gate.verify_sources(root);gate.authorize(root)
    s.require(all(x['passed'] for x in gate.negative(root)),'Unit47 permission tests')
    registry=R(root,'final_cluster_model_registry.json')['models'];profiles=R(root,'final_cluster_profiles.json')['models']
    source=s.read(root/P42/'k_search_model_registry.json')['models'];cz=s.read(root/P42/'k_search_cluster_centers.json')
    lab=pd.read_csv(root/P42/'k_search_cluster_assignments.csv.gz',dtype={'village_id':str})
    p=pd.read_csv(root/OUT/'final_pooled_cluster_assignments.csv',dtype={'village_id':str,'district_id':str}).set_index('village_id')
    v=pd.read_csv(root/P44/'cluster_village_profiles.csv.gz',dtype={'village_id':str,'district_id':str})
    pooled_cols=['village_id','specification']+F+[f.removesuffix('_ratio')+'_'+suf for f in F for suf in ['numerator','denominator']]
    rawp=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=pooled_cols,dtype={'village_id':str},na_values=['__MISSING__'])
    rawa=pd.read_csv(root/'data/processed/taipei_final_analytical_annual.csv',usecols=pooled_cols+['year'],dtype={'village_id':str},na_values=['__MISSING__'])
    checks=[];groupchecks=0
    with threadpool_limits(limits=1):
      for mid,r in registry.items():
        m=source[mid];ids=r['fitting_village_ids'];old=lab[lab.model_id.eq(mid)].set_index('village_id').loc[ids]
        s.require(F==r['feature_order']==cz[mid]['feature_order'] and ids==m['fitting_village_ids'] and len(ids)==456,'Reference feature/ID contract')
        s.require(r['matrix_fingerprint']==m['matrix_sha256'] and r['parameter_fingerprint']==m['parameter_id'],'Reference fingerprint')
        s.require(s.digest({k:val for k,val in r.items() if k!='model_fingerprint'})==r['model_fingerprint'],'Final model content fingerprint')
        same(r['original_centers'],cz[mid]['space_model'],'Original centers');s.require(r['original_labels']==old.original_label.astype(int).tolist(),'Original labels')
        raw=rawp[rawp.specification.eq('S0')] if mid.startswith('A') else rawa[rawa.specification.eq('S0')&rawa.year.eq(2024)]
        raw=raw.set_index('village_id').loc[ids]
        x=raw[[f.removesuffix('_ratio')+'_numerator' for f in F]].to_numpy(float)
        n=raw[[f.removesuffix('_ratio')+'_denominator' for f in F]].to_numpy(float)
        ratios=x/n;same(ratios,raw[F].to_numpy(float),'Official numerator/denominator')
        smooth=(x+np.array(r['prior_alpha']))/(n+np.array(r['prior_alpha'])+np.array(r['prior_beta']))
        params=r['preprocessing'];z=(smooth-np.array(params['centers']))/params['scales']*params['root_weights']
        distance=cdist(z,r['original_centers']);y=distance.argmin(1)
        s.require(np.array_equal(y,old.original_label),'Fixed reference center labels');same(np.min(distance,axis=1)**2 @ np.ones(len(y)),m['inertia'],'Reference inertia')
        sizes=np.bincount(y,minlength=r['k']).tolist()
        if mid=='A-M03-K3':s.require(sizes==[161,132,163],'Primary size')
        if mid=='A-M04-K2':s.require(sizes==[177,279],'Comparison size')
        for g,profile in enumerate(profiles[mid]['groups']):
            at=y==g;s.require(profile['label']==g and profile['count']==at.sum(),'Profile label/count')
            same(profile['equal_village_mean'],ratios[at].mean(0),'Raw equal-village profile')
            same(profile['numerator_sum'],x[at].sum(0),'Feature numerator sum');same(profile['valid_denominator_sum'],n[at].sum(0),'Feature denominator sum')
            same(profile['weighted_ratio'],x[at].sum(0)/n[at].sum(0),'Feature denominator weighted ratio')
            same(profile['smoothed_mean'],smooth[at].mean(0),'Smoothed means')
            inverse=np.array(r['original_centers'])[g]/params['root_weights']*params['scales']+params['centers']
            same(profile['center_inverse_proportion'],inverse,'Inverse centroid smoothing scale')
            for j,stats in enumerate(profile['raw_statistics']):
                values=ratios[at,j];same([stats[k] for k in ['min','p25','median','p75','max','p5','p95']],np.quantile(values,[0,.25,.5,.75,1,.05,.95]),'Raw distribution quantiles')
                same(stats['sd'],np.std(values,ddof=1),'Raw distribution SD')
            groupchecks+=1
        if mid.startswith('A'):
            prefix='primary' if mid=='A-M03-K3' else 'comparison'
            frame=v[v.model_id.eq(mid)].set_index('village_id').loc[p.index]
            for col in ['model_id','label','eligible','minimum_valid_denominator','reference_silhouette','reference_margin','assignment_stability','max_wilson_width','stability_lt075','stability_lt090','margin_bottom_decile','silhouette_negative','denominator_lt5','denominator_lt10']:
                a,b=p[prefix+'_'+col],frame[col]
                if pd.api.types.is_numeric_dtype(b):same(a.to_numpy(),b.to_numpy(),'Reliability '+col)
                else:s.require(a.tolist()==b.tolist(),'Original pooled '+col)
            s.require(p.index.is_unique and len(p)==456 and p.district_id.nunique()==12 and p[prefix+'_eligible'].all(),'Final pooled skeleton')
            sil=silhouette_samples(z,y);same(sil,p.loc[ids,prefix+'_reference_silhouette'],'Reference silhouette')
            margin=np.sort(distance,axis=1)[:,1]-np.sort(distance,axis=1)[:,0];same(margin,p.loc[ids,prefix+'_reference_margin'],'Reference margin')
            block=profiles[mid]['blocks'];unweighted=(smooth-params['centers'])/params['scales']
            for name,cols in [('Temporal',[0,1,2,3]),('Location',[4]),('Collision',[5,6,7])]:
                a=unweighted[:,cols];tss=((a-a.mean(0))**2).sum();wss=sum(((a[y==g]-a[y==g].mean(0))**2).sum() for g in range(r['k']))
                same([block['blocks'][name][key] for key in ['tss','wss','bss']],[tss,wss,tss-wss],'Common standard block variance')
        checks.append({'model_id':mid,'verified':True,'sizes':sizes,'feature_order':True,'immutable_centers_labels':True,'fit_calls':0})
    # Annual rows are an exact copy plus role and transition direction; preserve every NA.
    annual=pd.read_csv(root/OUT/'final_temporal_cluster_assignments.csv.gz',dtype={'village_id':str,'district_id':str})
    original=pd.read_csv(root/P46/'temporal_cluster_assignments.csv.gz',dtype={'village_id':str,'district_id':str})
    pd.testing.assert_frame_equal(annual[original.columns],original,check_exact=False,rtol=1e-12,atol=1e-12)
    s.require(len(annual)==1368 and not annual.duplicated(['model_id','village_id']).any() and annual.label_2025.isna().sum()==3,'Annual skeleton')
    for mid,g in annual.groupby('model_id'):
        valid=g.label_2025.notna();a=g.loc[valid,'label_2024'].to_numpy(int);b=g.loc[valid,'label_2025'].to_numpy(int);k=registry[mid]['k']
        matrix=np.zeros((k,k),int)
        for left,right in zip(a,b):matrix[left,right]+=1
        m=R(root,'candidate_model_evidence.json')[mid]['temporal_evidence']
        same(matrix,m['counts'],'Annual original-ID transition');same([adjusted_rand_score(a,b),normalized_mutual_info_score(a,b),np.mean(a==b)],[m['ari'],m['nmi'],m['exact_label_agreement']],'Annual metrics')
        s.require(set(g.loc[~valid,'village_id'])=={'6301100044'},'Gongguan NA')
        s.require(g.loc[~valid,['distance_2025','absolute_margin_2025']].isna().all().all(),'NA distance/margin')
    # Check all source quality and per-family method numerator/denominator fields independently.
    schema=R(root,'final_cluster_assignment_schema.json');qc=schema['pooled']['source_quality_columns']
    q=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',dtype={'village_id':str},usecols=['specification','village_id']+qc)
    q=q[q.specification.eq('S0')].set_index('village_id').loc[p.index]
    for col in qc:same(pd.to_numeric(p['source_'+col]).to_numpy(),pd.to_numeric(q[col]).to_numpy(),'A source quality '+col)
    method=pd.read_csv(root/P45/'village_method_sensitivity.csv.gz',dtype={'village_id':str})
    for prefix,mid in [('primary','A-M03-K3'),('comparison','A-M04-K2')]:
        for fam,g in method[method.reference_model_id.eq(mid)].groupby('family'):
            g=g.set_index('village_id').loc[p.index]
            for field in ['eligible_specs','valid_specs','agreements','agreement_all_eligible','agreement_valid_alignment']:
                same(p[prefix+'_method_'+fam+'_'+field].to_numpy(),g[field].to_numpy(),'Method family '+fam)
            same(g.agreement_all_eligible.to_numpy(),(g.agreements/g.eligible_specs).to_numpy(),'Method all-eligible denominator')
    geo=gpd.read_file(root/'data/raw/G97_A_CAVLGE_P.shp').set_index('CPTVID').loc[p.index]
    s.require(geo.crs.to_epsg()==3826 and len(geo)==456 and geo.index.is_unique and geo.CPTID.nunique()==12,'Fixed geographic delivery')
    same(p.area_km2.to_numpy(),geo.geometry.area.to_numpy()/1e6,'Fixed area contract')
    s.require(p.district_id.tolist()==geo.CPTID.tolist(),'District ID join')
    # Independent audit of all cited historical original-label runs, including full Ward.
    historical=R(root,'original_label_stability_verification.json');logged={r['experiment_id']:r for r in historical['experiments']};historical_checks=0
    experiment_registry=s.read(root/'finding/assets/taipei_cluster_stability_algorithm_comparison/stability_experiment_registry.json')['experiments']
    for route,sub in [('A','A_pooled'),('B','B_2024')]:
        original_history=pd.read_csv(root/'finding/assets/taipei_cluster_stability_algorithm_comparison'/sub/'stability_cluster_assignments.csv.gz',dtype={'village_id':str},
          usecols=['experiment_id','village_id','original_label','reference_label'])
        for eid,g in original_history.groupby('experiment_id'):
            if eid not in logged:continue
            rec=logged[eid];m=rec['model_id'];ref=lab[lab.model_id.eq(m)].set_index('village_id').loc[g.village_id]
            s.require(g.village_id.is_unique and len(g)==experiment_registry[eid]['sample_n'],'Historical actual sample IDs/N')
            s.require(np.array_equal(g.reference_label.to_numpy(),ref.original_label.to_numpy()),'Historical original Kmeans reference')
            same([rec['ari'],rec['nmi']],[adjusted_rand_score(g.reference_label,g.original_label),normalized_mutual_info_score(g.reference_label,g.original_label)],'Original-label historical ARI/NMI')
            historical_checks+=1
    s.require(historical_checks==len(logged)==1510,'Historical comparison count')
    proposal=R(root,'final_cluster_naming_proposals.json')
    for mid,rows in proposal.items():
        for name in rows:
            g=profiles[mid]['groups'][name['original_label']]
            for ev in name['support']:
                j=F.index(ev['feature']);same(ev['raw_equal_village_mean'],g['equal_village_mean'][j],'Name numerical support')
                same(ev['difference_pp'],100*(g['equal_village_mean'][j]-profiles[mid]['contrasts']['city_equal_village_mean'][j]),'Name pp difference')
            s.require(name['status']=='pending_student_approval','Name approval remains pending')
    feature_reg=s.read(root/'data/processed/taipei_feature_registry.json');sourcefields={r['column_name']:r for r in feature_reg['features']}
    contract=R(root,'chapter5_external_comparison_contract.json')
    for group,rows in contract['eligible_variable_groups'].items():
        expected=[name for name in feature_reg['candidate_feature_sets'][group] if sourcefields[name]['allowed_for_external_comparison']]
        s.require([r['column_name'] for r in rows]==expected,'External whitelist must exclude quality-only fields')
        for row in rows:
            for field in row:s.require(row[field]==sourcefields[row['column_name']][field],'Exact registry role/unit '+row['column_name'])
    for group,rows in contract['auxiliary_quality_and_sensitivity_metadata'].items():
        expected=[name for name in feature_reg['candidate_feature_sets'][group] if not sourcefields[name]['allowed_for_external_comparison']]
        s.require([r['column_name'] for r in rows]==expected and all(not r['allowed_for_external_comparison'] for r in rows),'Auxiliary metadata never becomes outcome')
    decision=R(root,'final_cluster_selection_decision.json');s.require(decision['primary_descriptive_model']=='A-M03-K3' and decision['location_comparison_model']=='A-M04-K2' and decision['temporal_priority_model']=='B-M04-K2','Final recommendation roles')
    for mid,e in R(root,'candidate_model_evidence.json').items():
        if mid.startswith('A'):s.require(e['temporal_evidence']['status']=='not_evaluated_same_pipeline_and_k','No borrowed temporal results')
    for file in ['research_finding_02_final_candidate.json','research_finding_03_candidate.json']:
        obj=R(root,file);s.require(obj['approval_status']=='pending_student_approval' and obj['adopted'] is False,'Finding approval')
    st=R(root,'chapter4_final_approval_status.json')
    s.require(not any(st[k] for k in ['student_final_model_approved','final_cluster_naming_approved','research_finding02_approved','research_finding03_approved','chapter5_execution_authorized','track_B_execution_authorized','teacher_approval','whole_team_approval']),'No fictional approval')
    old=s.read(root/gate.TEMP/'baseline.json');protected=0
    for rel,fp in old['hashes'].items():
        if rel=='PROJECT.md':continue
        s.verify_file(root/rel,fp);protected+=1
    s.require(protected==680,'Protected prior file count')
    result={'status':'passed','models':checks,'profile_groups_verified':groupchecks,'pooled_rows':456,'annual_rows':1368,
      'invalid_2025':3,'source_quality_columns_verified':len(qc),'method_family_columns_verified':True,
      'model_centers_and_labels_unchanged':True,'external_registry_metadata_exact':True,'names_and_findings_pending':True,
      'protected_prior_files':protected,'fixed_sources':len(gate.FIXED),'negative_permission_tests':5,'fit_calls':0,
      'independently_verified_historical_original_label_comparisons':historical_checks,'fixed_geography_456_and_area':True,
      'scope':'Independent numerators/denominators, fixed transformations, centers, labels, profiles, margins, block variance, annual source/metrics, registry metadata; no external-value analysis.'}
    s.write(root/OUT/'chapter4_reproducibility.json',result)
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a=parser.parse_args()
    print(json.dumps(verify(a.root),ensure_ascii=False))
