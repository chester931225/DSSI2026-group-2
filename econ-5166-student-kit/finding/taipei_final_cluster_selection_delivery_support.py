"""Synthesize fixed Chapter 4 evidence. This module never fits a model."""
from pathlib import Path
import argparse,copy,re
import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score,normalized_mutual_info_score
import validate_taipei_final_cluster_execution as gate
import taipei_cross_year_temporal_stability_support as temporal
s,OUT=gate.s,gate.OUT
F=temporal.FEATURES
ZH=temporal.LABELS_ZH
P42=temporal.K42;P44=temporal.P44;P45=temporal.P45;P46=temporal.OUT;PREP=temporal.PREP
P43=Path('finding/assets/taipei_cluster_stability_algorithm_comparison')
ROLES={'A-M03-K3':'primary_descriptive','A-M04-K2':'location_comparison','B-M04-K2':'temporal_priority',
       'B-M04-K3':'temporal_comparison','B-M03-K2':'temporal_comparison'}
ALL=['A-M03-K2','A-M03-K3','A-M03-K8','A-M04-K2','A-M04-K3','B-M03-K2','B-M03-K6','B-M03-K8','B-M04-K2','B-M04-K3']
PENDING='pending_student_approval'
POSITION='Period-specific Descriptive Accident Typology'
WARN='自然離散群組未證明；非個人風險／因果；輪廓與成員穩健性分開，原始群標籤保持。'

def write(root,name,obj):s.write(root/OUT/name,temporal.clean(obj))
def read(root,folder,name):return s.read(root/folder/name)

def initial_status():
    return {'unit':'4.7','chapter4_local_technical_complete':False,'unit47_technical_complete':False,
      'final_model_recommendation_complete':False,'student_final_model_approved':False,'final_cluster_naming_approved':False,
      'research_finding01_approved':True,'research_finding02_approved':False,'research_finding03_approved':False,
      'chapter5_technical_ready':False,'chapter5_execution_authorized':False,'track_B_execution_authorized':False,
      'full_mode_B_verified':False,'teacher_approval':False,'whole_team_approval':False,
      'human_review':'pending; technical readiness and student final acceptance are separate'}

def raw_history(root):
    """Original labels on their actual shared sample; omit all aligned summaries."""
    summary=read(root,P43,'stability_summary_tables.json');records=[];result={mid:{} for mid in ALL}
    for route,sub in [('A','A_pooled'),('B','B_2024')]:
        labels=pd.read_csv(root/P43/sub/'stability_cluster_assignments.csv.gz',dtype={'village_id':str},
          usecols=['experiment_id','reference_id','village_id','original_label','reference_label','in_valid_alignment'])
        for eid,g in labels.groupby('experiment_id',sort=True):
            mid=g.reference_id.iloc[0]
            if mid not in ALL:continue
            family=eid[len(mid)+1:].rsplit('-',1)[0]
            if family not in ['init1','init50','fixed','ward_full','ward_sub']:continue
            s.require(g.village_id.is_unique and g.original_label.notna().all() and g.reference_label.notna().all(),'Historical original label sample')
            ari=adjusted_rand_score(g.reference_label,g.original_label)
            nmi=normalized_mutual_info_score(g.reference_label,g.original_label,average_method='arithmetic')
            records.append({'experiment_id':eid,'model_id':mid,'family':family,'common_n':len(g),'ari':ari,'nmi':nmi,
              'unmapped_rows':int((~g.in_valid_alignment.astype(bool)).sum()),'used_aligned_labels':False})
        frame=pd.DataFrame(records)
        for mid in [m for m in ALL if m.startswith(route)]:
            src=summary['routes'][route]['models'][mid]
            for family,g in frame[frame.model_id.eq(mid)].groupby('family'):
                old=src['families'][family]['reference']
                for field in ['ari','nmi']:
                    s.require(np.isclose(g[field].median(),old[field]['median'],atol=1e-12) and
                      np.isclose(g[field].quantile(.05),old[field]['p5'],atol=1e-12),'Original-label historical summary mismatch')
                result[mid][family]={'n':len(g),'ari_median':g.ari.median(),'ari_p5':g.ari.quantile(.05),
                  'nmi_median':g.nmi.median(),'unmapped_rows':int(g.unmapped_rows.sum()),
                  'aligned_summary_allowed':not bool(g.unmapped_rows.sum()),'method':'original labels, exact same village IDs; no refit'}
    write(root,'original_label_stability_verification.json',{'status':'passed','experiments':records,'by_model':result,
      'scope':'ARI/NMI only; affected aligned Jaccard, agreement and profile summaries remain prohibited','fit_calls':0})
    return result

def names(root,profiles):
    existing=read(root,P44,'cluster_naming_proposals.json');city=read(root,P44,'cluster_feature_contrasts.json')
    proposal={};cn=['側撞偏高、深夜偏低型','追撞偏高、路口比例偏低型','追撞偏低、週末偏高型']
    en=['Higher Side-collision, Lower Late-night Profile','Higher Rear-end, Lower Intersection-related Profile','Lower Rear-end, Higher Weekend Profile']
    for mid in ROLES:
        rows=[]
        for row in existing[mid]:
            g=int(row['original_label']);p=profiles[mid][g]
            if mid=='A-M03-K3':zh,eng=cn[g],en[g]
            elif 'M04-K2' in mid:
                higher=p['equal_village_mean'][4]>city[mid]['city_equal_village_mean'][4]
                zh=('高' if higher else '低')+'路口附近事故比例群';eng=('Higher' if higher else 'Lower')+' Intersection-related Accident Share'
            else:zh,eng=row['zh'],row['en']
            support=[]
            for ev in row['support']:
                j=ev['feature_index'];delta=100*(p['equal_village_mean'][j]-city[mid]['city_equal_village_mean'][j])
                s.require(np.isclose(ev['contrast_pp'],delta),'Naming evidence differs from saved raw profile')
                support.append({'feature':F[j],'raw_equal_village_mean':p['equal_village_mean'][j],
                  'city_equal_village_mean':city[mid]['city_equal_village_mean'][j],'difference_pp':delta,
                  'denominator_weighted_ratio':p['weighted_ratio'][j],'smoothed_mean':p['smoothed_mean'][j]})
            rows.append({'model_id':mid,'original_label':g,'zh':zh,'en':eng,'support':support,
              'counter_evidence':{'raw_within_group_distributions':p['raw_statistics'],
                'limitations':'Feature directions are relative summaries with overlapping villages; weighting/scaling sensitivity and source count uncertainty remain.'},
              'limitations':WARN,'status':PENDING,'source_original_naming':row})
        proposal[mid]=rows
    return proposal

def model_registry(root,profiles):
    meta=read(root,P42,'k_search_model_registry.json')['models'];centers=read(root,P42,'k_search_cluster_centers.json')
    params=read(root,PREP,'candidate_preprocessing_parameters.json')['parameters']
    prior= s.read(root/s.prep.PRIORS)['prior_records']
    lab=pd.read_csv(root/P42/'k_search_cluster_assignments.csv.gz',dtype={'village_id':str})
    output={}
    for mid,role in ROLES.items():
        m=meta[mid];p=params[m['parameter_id']];ids=m['fitting_village_ids'];g=lab[lab.model_id.eq(mid)].set_index('village_id').loc[ids]
        s.require(ids==sorted(ids) and len(ids)==456 and p['fit_ids']==ids and p['feature_names_in']==F,'Model sample and feature order')
        s.require(s.digest({k:v for k,v in p.items() if k!='parameter_id'})==p['parameter_id'],'Parameter canonical hash')
        ps=[prior[k] for k in p['prior_ids']]
        record={'model_id':mid,'model_role':role,'route':m['route'],'period':m['period'],'spatial_specification':'S0',
          'feature_set':'A1','feature_order':F,'sample_eligibility':'T0; all eight valid positive denominators; 456 fitting villages',
          'fitting_village_ids':ids,'k':m['k'],'effective_k':m['effective_k'],'original_labels':g.original_label.astype(int).tolist(),
          'original_centers':centers[mid]['space_model'],'centers_inverse_smoothed_proportion':centers[mid]['scale_proportion'],
          'original_configuration':m['parameters'],'original_inertia':m['inertia'],'preprocessing':p,
          'smoothing_parameters':ps,'prior_alpha':[v['alpha'] for v in ps],'prior_beta':[v['beta'] for v in ps],
          'matrix_key':m['matrix_key'],'matrix_fingerprint':m['matrix_sha256'],'parameter_fingerprint':m['parameter_id'],
          'reference_model_source':(P42/'k_search_model_registry.json').as_posix(),
          'source_artifact_sha256':{(P42/name).as_posix():gate.FIXED[(P42/name).as_posix()] for name in
           ['k_search_model_registry.json','k_search_cluster_centers.json','k_search_cluster_assignments.csv.gz']},
          'approval_status':PENDING,'student_final_model_approved':False}
        record['model_fingerprint']=s.digest(temporal.clean(record));output[mid]=record
    return output

def candidate_evidence(root,hist):
    interp=read(root,P44,'candidate_interpretation_summary.json');profiles=read(root,P44,'cluster_profile_tables.json')
    blocks=read(root,P44,'cluster_block_diagnostics.json');geo=read(root,P44,'cluster_geographic_distribution.json')
    contrasts=read(root,P44,'cluster_feature_contrasts.json');sens=read(root,P45,'candidate_sensitivity_recommendations.json')['routes']
    tmet=read(root,P46,'temporal_membership_metrics.json');st=read(root,P43,'stability_summary_tables.json')['routes']
    rows={}
    reasons={'A-M03-K3':'三群在時間及碰撞有可解釋組合；保留161/132/163里、20/23方法輪廓方向；以特定期間分類交付。',
      'A-M04-K2':'位置面向約占共同未加權BSS四分之三；作路口導向對照，非多面向模型的普遍替代。',
      'A-M03-K2':'較簡潔但合併三群的碰撞／時間差異；Silhouette相近不證明優於K3。',
      'A-M04-K3':'增加第三群仍受權重／路口面向影響；研究目的不優先，保留比較。',
      'B-M04-K2':'沿用2024事先凍結優先；年度成員敏感仍須如實報告，未因2025改選。',
      'B-M04-K3':'沿用必要年度比較；第三群保留率較低，受影響Ward子樣本對齊摘要停用。',
      'B-M03-K2':'沿用必要年度比較；抽樣及跨年度成員一致性均較弱。'}
    for mid in ALL:
        route=mid[0];z=st[route]['models'][mid];i=interp[mid]
        alg=read(root,P43/('A_pooled' if route=='A' else 'B_2024'),'algorithm_comparison_metrics.json')['models'][mid]['ward_agreement']
        s.require(np.isclose(alg['ari'],hist[mid]['ward_full']['ari_median']),'Ward full original-label verification')
        temporal_scope=tmet[mid] if mid in tmet else {'status':'not_evaluated_same_pipeline_and_k'}
        rows[mid]={'model_id':mid,'route':route,'k':z['k'],'period':z['period'],'sample_n':456,
          'cluster_sizes':[p['count'] for p in profiles[mid]],'internal_quality':z['internal'],
          'original_label_stability':hist[mid],'Ward_full':{'ari':alg['ari'],'nmi':alg['nmi'],'sample_n':alg['n'],
             'status':'verified original labels; independent of Ward_sub mapping issue'},
          'multi_block_evidence':blocks[mid],'raw_profile_spans_pp':i['raw_feature_span_pp'],
          'within_group_overlap':contrasts[mid]['pairs'],'geography':{'same_label_edge_share':geo[mid]['adjacency']['same_label_edge_share'],
            'label_size_baseline_agreement':geo[mid]['adjacency']['label_size_baseline_agreement'],
            'components_by_label':{k:v['component_n'] for k,v in geo[mid]['adjacency']['groups'].items()}},
          'method_sensitivity':sens[route].get(mid,{'status':'historical supplementary; no new high-K analysis'}),
          'temporal_evidence':temporal_scope,'recommendation':ROLES.get(mid,'retained_comparison' if mid in reasons else 'historical_supplementary'),
          'rationale':reasons.get(mid,'高解析候選抽樣一致性較弱且映射受限；不新增完整分析，不作主要模型。'),
          'counter_evidence':'Low native silhouette and overlap; feature/scaling/weight dependence; no natural-group or causal claim. '+
             ('Same Pipeline/K frozen temporal evidence unavailable.' if route=='A' else 'Annual membership sensitivity remains.'),
          'restricted_evidence':'Any historically affected aligned summaries excluded. Raw ARI/NMI retained only after original-label checks.',
          'approval_status':PENDING}
    return rows

def assignment_delivery(root,proposals):
    v=pd.read_csv(root/P44/'cluster_village_profiles.csv.gz',dtype={'village_id':str,'district_id':str},na_values=['__MISSING__'])
    primary=v[v.model_id.eq('A-M03-K3')].set_index('village_id').sort_index()
    comparison=v[v.model_id.eq('A-M04-K2')].set_index('village_id').sort_index()
    s.require(primary.index.equals(comparison.index) and len(primary)==456 and primary.index.is_unique,'Pooled456 join')
    result=primary[['district_id','district_name','village_name','area_km2']].copy()
    selected=['model_id','label','eligible','minimum_valid_denominator','reference_silhouette','reference_margin','assignment_stability',
      'max_wilson_width','stability_lt075','stability_lt090','margin_bottom_decile','silhouette_negative','denominator_lt5','denominator_lt10']
    for prefix,frame,mid in [('primary',primary,'A-M03-K3'),('comparison',comparison,'A-M04-K2')]:
        for col in selected:result[prefix+'_'+col]=frame[col]
        nmap={r['original_label']:r['zh'] for r in proposals[mid]}
        result[prefix+'_proposed_name']=frame.label.map(nmap)
    result['name_approval_status']=PENDING;result['period']='pooled2024-2025';result['spatial_specification']='S0'
    result['population_linkage_policy']='糖廍里provisional_match已接受；正常納入；不作人口數值分析'
    features=s.read(root/'data/processed/taipei_feature_registry.json')['features']
    flags=[r['column_name'] for r in features if r['analytical_role']=='quality_indicator' and
      any(c.startswith(f.removesuffix('_ratio')+'_') for f in F for c in [r['column_name']])]
    base=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=['village_id','specification']+flags,
      dtype={'village_id':str},na_values=['__MISSING__'])
    base=base[base.specification.eq('S0')].set_index('village_id').loc[result.index]
    for col in flags:result['source_'+col]=base[col]
    method=pd.read_csv(root/P45/'village_method_sensitivity.csv.gz',dtype={'village_id':str})
    extras={}
    for prefix,mid in [('primary','A-M03-K3'),('comparison','A-M04-K2')]:
        for family,g in method[method.reference_model_id.eq(mid)].groupby('family'):
            g=g.set_index('village_id').reindex(result.index)
            for field in ['eligible_specs','valid_specs','agreements','agreement_all_eligible','agreement_valid_alignment']:
                extras[prefix+'_method_'+family+'_'+field]=g[field]
    result=pd.concat([result,pd.DataFrame(extras,index=result.index)],axis=1)
    result.index.name='village_id';result.reset_index().to_csv(root/OUT/'final_pooled_cluster_assignments.csv',index=False,encoding='utf8',lineterminator='\n')
    annual=pd.read_csv(root/P46/'temporal_cluster_assignments.csv.gz',dtype={'village_id':str,'district_id':str},na_values=['__MISSING__'])
    annual['transition_direction']=[f'{int(a)}→{int(b)}' if pd.notna(b) else 'unassignable_2025' for a,b in zip(annual.label_2024,annual.label_2025)]
    annual['model_role']=annual.model_id.map(ROLES);annual['approval_status']=PENDING
    annual.to_csv(root/OUT/'final_temporal_cluster_assignments.csv.gz',index=False,compression={'method':'gzip','mtime':0},lineterminator='\n')
    write(root,'final_cluster_assignment_schema.json',{'pooled':{'rows':456,'key':['village_id'],'columns':result.reset_index().dtypes.astype(str).to_dict(),
      'source_quality_columns':flags,'method_columns':'per-family numerator and all-eligible denominator; deterministic specifications are not independent draws',
      'role':'Pending-approved fixed pooled labels. B/C values excluded.'},
      'annual':{'rows':1368,'key':['model_id','village_id'],'columns':annual.dtypes.astype(str).to_dict(),
      'NA_policy':'2025公館里6301100044 label/distance/margin NA in each of three models; not a new cluster'},
      'reliability':'silhouette, margin, Wilson and fixed-subset agreement are descriptive; no calibrated probability, no permanent exclusion',
      'joins':'village_id only; pooled one-to-one; annual never stacked with pooled as independent sample; same numeric label across models has no cross-model meaning'})
    write(root,'final_model_reliability.json',{'models':{m:read(root,P44,'cluster_village_reliability.json')[m] for m in ['A-M03-K3','A-M04-K2']},
      'method_sensitivity_source':{'path':(P45/'village_method_sensitivity.csv.gz').as_posix(),'sha256':gate.FIXED[(P45/'village_method_sensitivity.csv.gz').as_posix()]},
      'exclusion_policy':'No permanent exclusion; candidate robustness samples to be authorized before external results; all456 main skeleton',
      'interpretation':'No classification probability and no claim of erroneous villages. fixed Kmeans mapping intact for main models; affected Ward excluded.'})
    return result.reset_index(),annual

def inventory(root,evidence):
    entries=[]
    by_unit={'4.1':list(s.read(root/'finding/assets/taipei_clustering_model_design_baseline/baseline_model_registry.json')['models']),
      '4.2':list(read(root,P42,'k_search_model_registry.json')['models']),'4.3':ALL,'4.4':ALL,
      '4.5':['A-M03-K3','A-M04-K2','B-M04-K2','A-M03-K2','A-M04-K3','B-M03-K2','B-M04-K3'],
      '4.6':['B-M04-K2','B-M04-K3','B-M03-K2']}
    for rel,fp in gate.FIXED.items():
        unit='upstream'
        for number,part in [('4.1','taipei_clustering_model_design_baseline'),('4.2','taipei_k_selection_cluster_validation'),('4.3','taipei_cluster_stability_algorithm_comparison'),('4.4','taipei_cluster_profiling_interpretation'),('4.5','taipei_preprocessing_spatial_sensitivity'),('4.6','taipei_cross_year_temporal_stability')]:
            if part in rel:unit=number
        entries.append({'unit':unit,'research_objective':{'4.1':'baseline','4.2':'K and quality','4.3':'stability and algorithm','4.4':'profiles and geography','4.5':'method sensitivity','4.6':'frozen temporal assignment'}.get(unit,'fixed formal input'),
          'artifact_path':rel,'expected_sha256':fp,'bytes':(root/rel).stat().st_size,
          'model_ids':by_unit.get(unit,[]),'applicable_scope':'Model IDs are the unit-level reference scope, not a claim that every file contains every model. Affected aligned Ward/high-K summaries prohibited; inspect per-model scopes.',
          'key_numerical_results_reference':'candidate_model_evidence.json; independent original_label_stability_verification.json',
          'known_limitations':'Mode A; inspect historical notices and per-model restrictions; no B/C outcome selection',
          'evidence_status':'fixed hash verified; mixed-scope source requires restrictions',
          'permitted_for_final_selection':not (rel.endswith('.png') and unit in ['4.3','4.4']),
          'permission_limit':'4.3/4.4 images retained as archive, not used as numerical selection evidence where historical alignment may be shown. Verified original-label summaries and full-sample Ward are separate; affected alignment summaries and B/C contrasts prohibited.'})
    write(root,'chapter4_evidence_inventory.json',{'entries':entries,'candidate_evidence':evidence,
      'fixed_count':len(entries),'all_80_matrix_registry':'Original Unit3.6 registry and CSV retained, no matrix creation',
      'historical_exclusions':{'fixed_Kmeans_unmapped':233,'all_family_unmapped':2853,'A-M03-K3_Ward_sub':697,'B-M04-K3_Ward_sub':348},
      'full_sample_Ward':'separately verified original labels; not invalidated by Ward_sub mappings',
      'full_mode_B':False,'original_fixed_evidence_ZIP_requirement':'retained; no hash omission or repackaging'})

def run(root):
    temporal.no_fit_guard();gate.initialize(root)
    if not (root/OUT/'chapter4_final_approval_status.json').exists():write(root,'chapter4_final_approval_status.json',initial_status())
    ready=gate.authorize(root);ready['negative_tests']=gate.negative(root);ready['source_hashes']=gate.verify_sources(root)
    write(root,'execution_readiness.json',ready)
    hist=raw_history(root);allprofiles=read(root,P44,'cluster_profile_tables.json')
    proposed=names(root,allprofiles);registry=model_registry(root,allprofiles)
    write(root,'final_cluster_naming_proposals.json',proposed);write(root,'final_cluster_model_registry.json',{'models':registry,'status':PENDING,'fit_calls':0})
    profiles={m:{'groups':allprofiles[m],'contrasts':read(root,P44,'cluster_feature_contrasts.json')[m],
       'blocks':read(root,P44,'cluster_block_diagnostics.json')[m],'geography':read(root,P44,'cluster_geographic_distribution.json')[m]} for m in ROLES}
    write(root,'final_cluster_profiles.json',{'feature_order':F,'models':profiles,'source':'Unit4.4 immutable actual results','within_input_test_policy':'Descriptive differences; no input-feature p-value search'})
    evidence=candidate_evidence(root,hist);write(root,'candidate_model_evidence.json',evidence);inventory(root,evidence)
    pooled,annual=assignment_delivery(root,proposed)
    import taipei_final_cluster_selection_contracts as contracts
    contracts.deliver(root,evidence,registry,profiles,proposed)
    write(root,'final_selection_execution_summary.json',{'unit':'4.7','fit_calls':0,'main_pooled_models':2,'frozen_delivered_models':5,
      'pooled_rows':len(pooled),'annual_rows':len(annual),'valid_2025_assignments':int(annual.label_2025.notna().sum()),
      'new_K_search':False,'B_C_numeric_external_analysis':False,'selection':'recommendation pending human approval','position':POSITION})
    return evidence

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=parser.parse_args()
    result=run(args.root);print('Unit4.7 evidence and frozen delivery created for',len(result),'candidates; fits=0')
