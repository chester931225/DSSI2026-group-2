"""Approved findings and proposed future comparison contracts; metadata only for B/C."""
from pathlib import Path
import argparse
import pandas as pd
import numpy as np
import taipei_external_comparison_design_explainability_support as a

s,OUT,F,ZH=a.s,a.OUT,a.F,a.ZH
DOCS=[
 {'title':'SciPy Welch ANOVA','url':'https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html','use':'equal_var=False; independent-observation assumption is not removed by allowing unequal variance.'},
 {'title':'SciPy Kruskal-Wallis','url':'https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kruskal.html','use':'Independent samples; rank testing does not remove spatial dependence; not generally a median-only test.'},
 {'title':'SciPy Games-Howell','url':'https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.tukey_hsd.html','use':'equal_var=False; unequal-variance pairwise mean comparisons still require defensible dependence assumptions.'},
 {'title':'Statsmodels multiplicity methods','url':'https://www.statsmodels.org/stable/generated/statsmodels.stats.multitest.multipletests.html','use':'Holm step-down family-wise correction and BH/BY options; adjustment does not repair invalid underlying p-values.'}]
LIMITS=['特定2024–2025觀測期間描述分類，非自然離散群、永久里型態、風險或因果。',
 'Silhouette約0.124，群內分布重疊；單一里可能同時具有多群特徵。',
 '尺度、特徵權重與演算法敏感；受影響Ward_sub對齊後摘要停止引用。',
 'A-M03-K3沒有同Pipeline/K的2024固定模型年度驗證；不能借B模型替代。']

def planning(extra=None):
    return {'status':'proposed_pending_student_method_review','statistical_protocol_approved':False,
       'external_B_C_analysis_executed':False,'unit52_execution_authorized':False,**(extra or {})}

def findings(root):
    reg={}
    for num,name in [('02','research_finding_02_final_candidate.json'),('03','research_finding_03_candidate.json')]:
        path=a.P47/name;original=s.read(root/path)
        reg[num]={'finding_id':num,'approval_status':'approved_with_qualifications','approval_source':str(a.gate.FINAL),
          'approval_sha256':s.sha(root/a.gate.FINAL),'evidence_source':str(path),'evidence_sha256':s.sha(root/path),
          'original_candidate_content':original,'formal_notebook':'finding/taipei_external_comparison_design_explainability.ipynb',
          'formal_section':'Research Finding '+num,'prior_executed_notebook':'finding/taipei_final_cluster_selection_delivery.ipynb',
          'teacher_and_whole_team_approval':'pending','new_external_claims':False}
        a.save(root,'research_finding_'+num+'_approved.json',reg[num])
    p='finding/taipei_village_spatial_heterogeneity_finding.ipynb'
    reg['01']={'finding_id':'01','approval_status':'previously_approved_original_preserved','evidence_source':p,'evidence_sha256':s.sha(root/p),'reanalysis_executed':False}
    a.save(root,'approved_finding_registry.json',{'findings':reg,'delivery_rule':'Course rules require an executed statistical notebook, not one notebook per numbered finding. Findings02/03 are separate approved sections in this unit notebook, with immutable full candidate evidence and the original executed notebook referenced. No duplicate upstream recomputation.'})

def cards(root):
    p=s.read(root/a.P47/'final_cluster_profiles.json')['models']['A-M03-K3'];names=s.read(root/a.P47/'final_cluster_naming_proposals.json')['A-M03-K3']
    cases=s.read(root/OUT/'representative_village_cases.json')['cases'];pairs=s.read(root/OUT/'pairwise_cluster_separation.json')['pairs']
    sep=s.read(root/OUT/'cluster_feature_separation.json')['models']['A-M03-K3']['native_model_space']
    hypotheses=[['H5-1','H5-6'],['H5-2','H5-6'],['H5-3','H5-4','H5-6']]
    text=[
      '這組以側撞較多、深夜較少為主要組合。與群1區分主要是側撞、追撞及路口；與群2主要是側撞、週末及深夜。不是每個成員都符合每一個高低方向。',
      '這組追撞比例較高、路口比例較低。它不是高事故數或高風險群；與群0靠碰撞組合及路口區分，與群2靠追撞、人車碰撞代理及路口區分。',
      '這組追撞較少、週末較多，另有人車碰撞代理相對較高。與群0主要是側撞、週末、深夜，與群1主要是追撞、人車碰撞代理、路口。']
    result=[]
    for g,group in enumerate(p['groups']):
        involved=[q for q in pairs if g in [q['left'],q['right']]]
        result.append({'original_label':g,'approved_name_zh':names[g]['zh'],'approved_name_en':names[g]['en'],
          'village_count':group['count'],'village_share':group['village_share'],'feature_order':F,
          'raw_equal_village_mean':group['equal_village_mean'],'city_equal_village_mean':p['contrasts']['city_equal_village_mean'],
          'city_difference_pp':p['contrasts']['city_difference'][g] if isinstance(p['contrasts']['city_difference'],list) else None,
          'raw_statistics':group['raw_statistics'],'weighted_proportions':group['weighted_ratio'],'smoothed_mean':group['smoothed_mean'],
          'naming_evidence':names[g]['support'],'global_separation_feature_order':sep['ranking'],'pairwise_differences_and_overlap':involved,
          'cases':[c for c in cases if c['cluster']==g],'map':str(a.P47/'04-proposed-pooled-cluster-maps.png'),
          'map_sha256':s.sha(root/a.P47/'04-proposed-pooled-cluster-maps.png'),
          'original_group_reliability':{k:v for k,v in group.items() if any(w in k for w in ['stability','silhouette','margin','denominator','wilson'])},
          'model_fixed_subsampling_ARI_median':.8900918543239984,'fixed_subsampling_ARI_p5':.8027784200638879,
          'plain_language':text[g],'unsupported_labels':['住宅型','商業型','高齡型','高風險型','高事故負擔型'],
          'limitations':LIMITS,'future_hypotheses':hypotheses[g],'external_evidence_status':'not_evaluated'})
        result[-1]['city_difference_pp']=(100*(np.array(group['equal_village_mean'])-p['contrasts']['city_equal_village_mean'])).tolist()
    a.save(root,'cluster_explainability_cards.json',{'model':'A-M03-K3','cards':result,'teacher_feedback_response':
      '先以八維距離及有符號距離差說明為何被分在這群，再用原始百分比呈現差異；都市環境與負擔是否不同仍須後續外部比較，並非已知。'})

def variables(root):
    path=Path('data/processed/taipei_feature_registry.json');r=s.read(root/path);features={f['column_name']:f for f in r['features']};sets=r['candidate_feature_sets']
    bcore=sets['B1_core_external']+sets['B3_priority_external']
    bsup=sets['B2_supplementary_observed']+sets['B3_conditional_supplementary']+sets['B3_2026_current_supplementary']
    cmain=['observed_accident_count','injuries_observed_sum','mean_injuries_per_accident','mean_annual_observed_accidents_per_fixed_km2']
    csup=[v for v in sets['C_burden_and_sensitivity'] if v not in cmain and features[v]['allowed_for_external_comparison']]
    groups={'B_core':bcore,'B_supplementary':bsup,'C_primary':cmain,'C_supplementary':csup}
    sensitivity=list(dict.fromkeys(sets['B3_sensitivity']+sets['C_R20_sensitivity']))
    records={v:{'role':role,'registered_metadata':features[v],'eligible_population':'All456 fixed S0 pooled IDs; per-variable valid/coverage rule applies, no global complete-case deletion.',
       'planned_spatial_specifications':['S0','S1'],'group_numeric_summary_status':'not_evaluated'} for role,vs in groups.items() for v in vs}
    for v in records:s.require(features[v]['allowed_for_external_comparison'],'Quality-only field cannot become outcome '+v)
    auxiliary={v:{'role':'sensitivity_outcome' if features[v]['allowed_for_external_comparison'] else 'quality_or_audit_only','registered_metadata':features[v]} for v in sensitivity if v not in records}
    # Inspect only keys/column existence, never retain B/C values or group numeric coverage summaries.
    skel=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',usecols=['specification','village_id'],dtype={'village_id':str})
    keys={spec:{'rows':len(q),'unique_ids':q.village_id.nunique(),'duplicate_ids':int(q.village_id.duplicated().sum())} for spec,q in skel.groupby('specification')}
    s.require(keys['S0']['rows']==keys['S0']['unique_ids']==456,'Pooled contract IDs')
    headers=pd.read_csv(root/'data/processed/taipei_final_analytical_pooled.csv',nrows=0).columns.tolist()
    s.require(set(records).issubset(headers),'External planned columns exist')
    result=planning({'source':str(path),'source_sha256':s.sha(root/path),'groups':groups,'variables':records,'sensitivity_and_quality_metadata':auxiliary,
      'schema_key_checks':keys,'fixed_skeleton':456,'registry_definition_unit_source_year_preserved':True,
      'coverage_policy':{'missing':'Keep NA, distinguish unobserved from measured zero; report eligible/missing N and source coverage separately by variable only after future authorization.',
       'B2':'Observed zoning shares are partial identified observations, not full mutually exhaustive land use. Planned zoning is not actual land use. Keep recognized/identified/uncertain union coverage and existing interpretations; no normalization to100%, zero-fill or joint deletion of villages.',
       'B3':'Road/facility/MRT snapshots reflect registered source years; 2026 facilities are supplementary and not verified historical exposure. OSM road lengths/proportions are not traffic volumes.',
       'B1':'Household-registered population is not traffic exposure; age-ratio denominators remain original contract.',
       'C':'Two fatality windows remain distinct, never summed. Observed count and area density are burden/context, not individual traffic risk; C shares accident-source and denominator information with A. Accident observation counts can affect the original classification through smoothing and valid denominators even though C is not an A1 input.',
       'density_duplicate':'For the same fixed pooled period, pooled density and mean-annual density are a factor-of-period-years re-expression; no independent primary tests for both.'}})
    a.save(root,'chapter5_variable_registry.json',result);return result

def hypotheses(root,v):
    specs=[
     ('H5-1','0 vs1/2',['osm_road_density','osm_major_road_ratio','observed_signal_location_density','crosswalk_area_ratio'],'側撞與路口的相對差異是否伴隨道路網／設施差異？','側撞26.274%，群1為14.845%；路口是描述之一，主模型Location BSS僅9.01%。','core_road_supplementary_facilities'),
     ('H5-2','1 vs0/2',['osm_major_road_ratio','median_annotated_road_width'],'追撞偏高群是否有不同主要道路及可觀測路寬？','群1追撞18.949%，群0為11.426%、群2為8.459%。','core_road_supplementary_width'),
     ('H5-3','2 vs0/1',['population_density','crosswalk_area_ratio'],'人車碰撞代理相對較高群是否有不同人口密度或行穿設施？','群2人車碰撞代理13.487%，群0為9.343%、群1為6.806%。','core_population_supplementary_facilities'),
     ('H5-4','2 vs0/1',v['groups']['B_supplementary'][:5],'週末偏高群是否有不同已識別分區組成？','群2週末25.981%，群0為19.760%、群1為21.811%。','supplementary'),
     ('H5-5','omnibus; all3pairs',v['groups']['C_primary'],'三群觀測事故負擔是否不同？','事故比例不表示事故量；四項負擔以正式C契約衡量。','primary_C'),
     ('H5-6','omnibus; all3pairs',['elderly_ratio','children_ratio'],'三群戶籍人口年齡結構是否不同？','內部事故組成不足以推論人口年齡；此為外部待驗證問題。','primary_B')]
    rows=[]
    for hid,comparison,vs,q,evidence,priority in specs:
        rows.append({'hypothesis_id':hid,'research_question':q,'target_cluster_comparison':comparison,'external_variables':vs,
         'expected_direction':'non-directional','rationale':'將已知事故組成對應可檢驗的外部描述問題；未有足夠依據指定單向效果。',
         'accident_profile_evidence':evidence,'priority':priority,'alternative_explanations':['來源年不一致','道路使用與交通量未觀測','樣本涵蓋及分母差異','群界重疊或分類方法依賴'],
         'interpretation_limitations':['外部數值尚未比較','群組不是隨機處置','不是因果假說或接觸所有資料前事前註冊']})
    a.save(root,'chapter5_hypothesis_registry.json',planning({'hypotheses':rows,'timing':'Formulated after Chapter4 accident-profile evidence, before this project executes external group comparisons; not a pre-data preregistration.'}))

def plans(root,v):
    common=planning({'research_question':'在固定事故組成分類的情況下，不同事故群組是否具有不同人口結構、都市環境及事故負擔特徵？',
      'model':'A-M03-K3','comparison_model':'A-M04-K2','sample':'S0 pooled2024–2025 fixed456 village IDs','pairs':[[0,1],[0,2],[1,2]],
      'estimand':{'primary':'Finite-population, equal-village external-variable mean difference Delta_gh=mean_g(X)-mean_h(X), conditional on this fixed classification and observed coverage.',
       'missing_target':'For a partially observed variable, describe its valid observed village subset and coverage, not an automatically identified full456 mean.',
       'alternatives':{'population_weighted':'Resident-context weighted average, not exposure-adjusted traffic risk.','accident_weighted':'Accident-composition target only with feature-specific valid denominator; not a universal external-variable weighting.','area_weighted':'Territorial coverage average; large villages count more.'}},
      'descriptive':{'group_summary':['eligible_N','valid_N','missing_N','group_N','mean','sd_ddof1','median','q1','q3','iqr','p5','p95','minimum','maximum','measurement_coverage'],
       'pairwise':['raw_mean_difference_g_minus_h','raw_median_difference_g_minus_h','percentage_point_difference_for_proportions','SMD','ECDF','histogram_overlap'],
       'smd':'(mean_g-mean_h)/sqrt(((n_g-1)*s_g^2+(n_h-1)*s_h^2)/(n_g+n_h-2)); n<2 or zero pooled SD -> NA with reason, no silent division.',
       'distribution':'ECDF and bins fixed from the same unlabeled pooled variable distribution; compare identical support/binning for all groups, disclose histogram sensitivity.',
       'uncertainty':'For the fixed observed administrative-village population, show actual distributions and coverage; no fabricated iid mean confidence intervals. Any model-based CI needs a separately approved target/dependence design.'},
      'inference':{'recommended_primary':'Descriptive raw-scale differences and effect sizes. No significance threshold decides substantive worth.',
       'optional_candidates':[{'method':'Welch ANOVA','purpose':'Unequal-variance mean omnibus','assumptions':'Independent observations under a defensible model; unequal variance allowed; not a spatial correction.'},
         {'method':'Kruskal-Wallis','purpose':'Rank/distribution omnibus','assumptions':'Independent samples; median-only reading requires appropriate common-shape assumptions; not a spatial correction.'},
         {'method':'Games-Howell or preplanned Welch two-sample','purpose':'Pairwise mean contrasts','assumptions':'Unequal variance and group sizes allowed; still requires a defensible dependence model; do not run both as significance search.'},
         {'method':'Rank-based effect size (e.g. Cliff delta)','purpose':'Descriptive ordinal separation','assumptions':'Interpret actual paired spatial population; inferential uncertainty needs its own model.'},
         {'method':'Spatial robust uncertainty or justified spatial block resampling','purpose':'Dependence-aware optional model inference','assumptions':'Predefine target, correlation structure, valid block/exchangeability assumptions and interval construction before execution.'}],
       'approval_required':'Student must select exact methods, inferential target, model assumptions, CI construction and spatial/multiplicity choices; this document does not approve or execute them.'},
      'no_independent_external_validation_claim':'A features built the groups; B may add external context; C shares accident source/denominators and is not wholly independent validation.',
      'failure_policy':'Preserve fixed centers, labels, K, scales and weights regardless of external result; substantive revision needs a new authorized version.',
      'official_method_sources':DOCS})
    a.save(root,'external_comparison_analysis_protocol.json',common)
    multiplicity=planning({'recommended_primary_reporting':'Descriptive full tables without manufacturing p-values; adjustment only if a formal inferential stage is separately approved.',
      'proposed_alpha':.05,'families':{
       'B_core':{'variables':v['groups']['B_core'],'omnibus_hypotheses':5,'pairwise_hypotheses':15},
       'C_primary':{'variables':v['groups']['C_primary'],'omnibus_hypotheses':4,'pairwise_hypotheses':12},
       'B_supplementary':{'variables':v['groups']['B_supplementary'],'omnibus_hypotheses':10,'pairwise_hypotheses':30},
       'C_supplementary':{'variables':[x for x in v['groups']['C_supplementary'] if x!='observed_accidents_per_fixed_km2'],
        'duplicate_density_excluded_from_separate_test':True,'pairwise_multiplier':3},
       'sensitivity':{'policy':'Finite prespecified one-at-a-time descriptive contrasts; no automatic additional p-value family or Cartesian combinations.'}},
      'proposed_primary_control':'Holm family-wise correction across all planned p-values within each declared primary family; omnibus and all3pairs are separate named families. Do not choose pairs only after significance.',
      'exploratory_control':'BH-FDR only for explicitly exploratory families with valid p-values and defensible dependence conditions; BY may be considered under arbitrary dependence. Exact choice pending review.',
      'model_comparison_policy':'A-M04-K2 is a dependent sensitivity comparison on the same villages, not a second independent confirmatory sample. If testing it, declare its additional family before execution.',
      'display':'All planned variables/contrasts, raw and adjusted p-values, effective N, missingness, effect sizes and assumptions; no significance-only selection.',
      'no_model_feedback':True,'official_source':DOCS[3]})
    family=multiplicity['families']['C_supplementary'];family['omnibus_hypotheses']=len(family['variables']);family['pairwise_hypotheses']=3*len(family['variables'])
    a.save(root,'multiple_comparison_plan.json',multiplicity)
    spatial=planning({'source':'finding/assets/taipei_village_spatial_diagnostics/spatial_weights.json',
      'graph_contract':'Use original Chapter3 fixed Queen graph / vertex IDs and row-standardization convention; no rebuilding neighbors or geometry.',
      'isolated_ids':['6300300008','6301100034','6301100037'],'isolates':'Retain isolates; separately report statistic convention and effective denominator, no fabricated neighbors.',
      'future_diagnostics':['External-variable spatial autocorrelation with documented NA/weights policy','Residual spatial autocorrelation only if a model is authorized','12 leave-one-district-out descriptive contrasts'],
      'possible_inference':'Spatial robust covariance or defensible block resampling must specify target, effective sample information and block/small-sample assumptions.',
      'district_limit':'Only12 administrative districts: generic cluster-robust asymptotics may be poor; do not claim ordinary robust SE automatically solves dependence.',
      'permutation':'No automatic ordinary label permutation: justify what is exchangeable and whether group sizes/local spatial structure are preserved. Constrained permutations change the null and do not by themselves prove validity.',
      'limitations':['Existing geometry holes/minor overlap and snapshot versions retained','No direct adjacency is not independence','Cluster0/1/2 are nominal IDs, never continuous Moran I values'],
      'B_C_spatial_diagnostics_executed':False})
    # Resolve the actual fixed source, never guess an unverified filename.
    choices=[p for p in a.gate.FIXED if p.endswith('/spatial_weights.json')]
    s.require(len(choices)==1,'Unique verified spatial weights source');spatial['source']=choices[0];spatial['source_sha256']=a.gate.FIXED[choices[0]]
    a.save(root,'spatial_inference_plan.json',spatial)
    a.save(root,'external_sensitivity_plan.json',planning({'main':'All456 fixed primary labels; per-variable eligible subsets only.',
      'one_at_a_time':[{'id':'stable075','rule':'Exclude original fixed-subsample assignment_stability <0.75; no relabeling.'},
       {'id':'stable090','rule':'Supplementary exclusion <0.90.'},{'id':'low_margin','rule':'Original bottom-decile reference Euclidean margin flag; threshold not external-result-tuned.'},
       {'id':'negative_silhouette','rule':'Original silhouette<0 diagnostic.'},{'id':'T5','rule':'Original minimum valid A denominator>=5.'},
       {'id':'T10','rule':'Original minimum valid A denominator>=10.'},{'id':'M04','rule':'Fixed approved A-M04-K2 dependent comparison.'},
       {'id':'S1_fixed_labels','rule':'Same primary labels, alternate external-data spatial specification if its variable contract exists.'},
       {'id':'S1_existing_labels','rule':'Existing4.5 S1 classification, same external variable; explicitly distinct from changing external-data assignment.'},
       {'id':'historical_boundary','rule':'Only needed existing verified historical sensitivity, report availability; no new GIS or refits.'}],
      'no_cartesian_search':True,'thresholds_are_not_probability_calibration':True,'all_villages_retained_in_primary':True}))
    roadmap=[('5.1','External Comparison Design & Cluster Explainability','DatasetA +B/C metadata','Explainability, hypotheses, method proposals'),
      ('5.2','Population & Road Network Comparison','B1 core + B3 roads','Coverage, full raw-scale contrasts/effect sizes'),
      ('5.3','Land Use & Transportation Facilities','B2 and supplementary B3','Partial-coverage profiles and limitations'),
      ('5.4','Accident Burden Comparison','Primary4C + bounded supplementaryC','Observed burden profiles; separate fatality windows'),
      ('5.5','External Comparison Robustness','Fixed finite sensitivity plan','Uncertainty/spatial/measurement sensitivity'),
      ('5.6','External Profiles & Research Findings','Verified5.2–5.5 evidence','Qualified external profiles and findings for review')]
    a.save(root,'chapter5_roadmap.json',{'version':'1.0','framework':'Research Framework Revision2.0 / TrackA','prior_history_preserved':True,
      'units':[{'unit':u,'title':t,'variables':vs,'required_outputs':o,'execution_authorized':u=='5.1'} for u,t,vs,o in roadmap]})
    a.save(root,'external_interpretation_scenarios.json',planning({'scenarios':[
      {'scenario':'A','condition':'Substantively large and robust external differences','interpretation':'Additional contextual descriptive value; still conditional on this classification, not natural groups or causation.'},
      {'scenario':'B','condition':'Some differences, sensitive to method/coverage','interpretation':'Partial conditional usefulness; report counter-evidence and source-year/measurement limits.'},
      {'scenario':'C','condition':'Most differences weak or unstable','interpretation':'Accident composition typology has limited environmental differentiation. Preserve findings and fixed models; later authorized TrackB may study continuous associations without retuning.'}]}))
    cards_data=s.read(root/OUT/'cluster_explainability_cards.json')['cards']
    a.save(root,'external_profile_template.json',{'clusters':{str(c['original_label']):{'approved_name':c['approved_name_zh'],
      'Accident profile':{'status':'evaluated','raw_equal_village_mean':c['raw_equal_village_mean'],'feature_order':F},
      **{field:{'status':'not_evaluated','value':None} for field in ['Population density','Elderly ratio','Children ratio','Road density','Major road ratio','Land use','Transport facilities','Accident burden']}} for c in cards_data}})
    a.save(root,'unit52_handoff.json',planning({'local_technical_ready':True,'source_model_registry':str(a.gate.MODELS),
      'model_fingerprints':a.gate.MODEL_FPS,'primary_model':'A-M03-K3','comparison_model':'A-M04-K2','fixed_skeleton':456,
      'approved_chapter4_source':str(a.gate.FINAL),'approved_findings_registry':str(OUT/'approved_finding_registry.json'),
      'inputs':a.gate.FIXED,'B_primary_variables':v['groups']['B_core'],'required_before_execution':['Student method review/approval','Explicit Unit5.2 authorization','Verify current exact source pins and per-variable coverage'],
      'not_authorized':['Unit5.2','Chapter6','Chapter7','Any fit or model feedback'],
      'research_limits':LIMITS+['Full ModeB and cross-machine reproduction unverified; original ZIP fixed SHA and source licensing dependencies remain required.']}))

def build(root):
    a.gate.authorize(root,action='future_method_planning');findings(root);cards(root);v=variables(root);hypotheses(root,v);plans(root,v)
    print('Approved findings02/03; metadata-only external plans saved;5.2=False.')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=parser.parse_args();build(args.root)
