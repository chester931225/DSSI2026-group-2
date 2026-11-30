"""Versioned interpretation and future-analysis plans; no external-value analysis."""
from pathlib import Path
import re
import taipei_final_cluster_selection_delivery_support as st
s,OUT=st.s,st.OUT

def justification(e):
    return [
      {'question':'為什麼A1而非A2？','rationale':'A1保留時間／位置／碰撞八項組成；不把多人受傷當嚴重程度或與Dataset C負擔重疊。A2作既有敏感度而非結果導向選擇。','counter_evidence':'A2可有實質訊息，並非證明A1唯一正確；主模型A2 ARI約0.853。'},
      {'question':'為什麼平滑？','rationale':'各里有效分母不同，既有block-compatible先驗弱化小樣本極端比例；同時保留raw、weighted、smooth。','counter_evidence':'平滑引入假設，Raw ARI約0.903、EB約0.783，不能把全部差異只歸平滑，Scaler也不同。'},
      {'question':'為什麼StandardScaler？','rationale':'八項比例變異不同；標準化讓低變異特徵有可辨識影響。標準化空間三區塊BSS分別約30.03%、9.01%、60.96%。','counter_evidence':'標準化是研究選擇；M10無標準化ARI約0.116、M01約0.270，尺度改變分類；非尺度不變的自然群。'},
      {'question':'為什麼特徵等權而非區塊等權？','rationale':'主要研究以八組事故資訊的綜合輪廓為目標；單一位置欄不獲相當於一整區塊的權重，M04路口導向留作對照。','counter_evidence':'特徵等權使4時間、3碰撞欄位多於1位置欄；並非規範上優於區塊等權，M03/M04 K3 ARI約0.218。'},
      {'question':'為什麼K3而非K2？','rationale':'161/132/163里三群保留側撞／深夜、追撞／路口及追撞／週末的不同組合，補充K2摘要；K2保留為必要比較。','counter_evidence':'Silhouette K3約0.124116，K2約0.125136，未改善明顯分離；增加解釋細節不證明K3唯一最佳。'},
      {'question':'為什麼不選較高K？','rationale':'主要目的為簡潔可解釋的分類；高K fixed抽樣ARI較低，且歷史映射與小群診斷限制更多，維持補充。','counter_evidence':'高K仍可能描述局部異質性；未宣告所有高K無用或重新搜尋K。'},
      {'question':'為什麼保留低Silhouette？','rationale':'定位是特定期間描述性的資訊壓縮，而非離散自然群辨識；0.124與群界重疊必須揭露。','counter_evidence':'若研究目標要求明顯自然分離或穩定個別分類，該模型不足；以連續特徵的Track B補充。'},
      {'question':'為什麼可交接Chapter5？','rationale':'先固定事故資訊的建構與標籤，後比較B/C，可提出條件於此分類的描述性群間差異；全456里及可靠性旗標保存。','counter_evidence':'需人工核准及5.1設計，不將條件群差當自然類型或因果；外部結果不得反向調模型。'},
      {'question':'向教授揭露什麼？','rationale':'低分離、重疊、尺度權重敏感、Ward full ARI約0.321、受影響Ward_sub摘要停用、A-M03-K3缺同Pipeline/K年度驗證、資料與Mode B限制。','counter_evidence':'原始比例及多數指定方法方向支持有條件的描述性分類，不應只列弱點也不應省略反證。'}]

def chapter5(root):
    reg=s.read(root/'data/processed/taipei_feature_registry.json');rows={r['column_name']:r for r in reg['features']};sets=reg['candidate_feature_sets']
    order=['B1_core_external','B3_priority_external','B2_supplementary_observed','B3_conditional_supplementary','B3_2026_current_supplementary','C_burden_and_sensitivity','C_R20_sensitivity']
    variables={};auxiliary={}
    for group in order:
        variables[group]=[];auxiliary[group]=[]
        for name in sets[group]:
            r=rows[name];s.require('pooled' in r['dataset_variants'],'Missing pooled field variant')
            meta={k:r[k] for k in ['column_name','analytical_role','definition','unit','missing_rule','readiness','allowed_for_external_comparison','source_dataset','interpretation_limitations','dataset_variants']}
            (variables[group] if r['allowed_for_external_comparison'] else auxiliary[group]).append(meta)
    # Metadata-only quality contract; retain actual registered names, never create substitutes.
    quality=[{k:r[k] for k in ['column_name','definition','unit','analytical_role']} for r in rows.values()
      if r['analytical_role']=='quality_indicator' and any(f in str(r['source_dataset']) for f in ['dataset_b','dataset_c'])]
    contract={'version':'1.0','status':'planning_pending_student_approval','primary_model':'A-M03-K3','comparison_model':'A-M04-K2',
      'labels':{'path':(OUT/'final_pooled_cluster_assignments.csv').as_posix(),'sha256':s.sha(root/OUT/'final_pooled_cluster_assignments.csv'),
        'key':'village_id','rows':456,'specification':'S0','period':'2024–2025 pooled; one row per village'},
      'data_source':{'path':'data/processed/taipei_final_analytical_pooled.csv','sha256':st.gate.FIXED['data/processed/taipei_final_analytical_pooled.csv'],
         'schema':'data/processed/taipei_final_analytical_pooled_schema.json','registry':'data/processed/taipei_feature_registry.json'},
      'eligible_variable_groups':variables,'auxiliary_quality_and_sensitivity_metadata':auxiliary,
      'auxiliary_metadata_policy':'Registry allowed_for_external_comparison=False fields are audit/coverage/denominator metadata only; never promoted to group-comparison outcomes. Their source definitions and flags remain intact.',
      'source_quality_metadata':quality,'B_C_values_read_for_research':False,
      'priority':['B1_core_external','B3_priority_external'],'supplementary':['B2_supplementary_observed','B3_conditional_supplementary','B3_2026_current_supplementary'],
      'main_estimand':'Equal-village descriptive difference across frozen period-specific partitions; all456 with outcome-specific nonmissing N',
      'alternative_estimands':'Any accident-,area-,population-weighted quantity needs a separately stated target and prior authorization; not interchangeable.',
      'join_and_sample_policy':'Select S0 pooled first; verify 456 unique IDs and one-to-one join; do not multiply B1/B2/B3 by specifications or stack annual as independent. Sugar village included normally.',
      'coverage_policy':'Keep per-variable missing N and quality/coverage. No global complete-case loss or zero imputation; B2 uncertainty never excludes B1/B3 villages. Coverage thresholds remain pending 5.1.',
      'B2_policy':'Observed share of fixed village area is incomplete classified zoning, not complete actual land use. Show recognized, unclassified/uncertain and L/U widths; no renormalization to100%.',
      'B3_policy':'OSM roads are geometry not flow/VKT; partial signals/crosswalks/plan-width and mixed dates retained. MRT2026 only current supplemental snapshot, never prior-year predictor.',
      'C_policy':'Counts and densities are observed burden, not personal risk. Zero observed sum and NA coverage distinguished; keep valid/missing counts and original R20 main/sensitivity separately.',
      'fatality_policy':'fatalities_source_observed_sum and fatalities_2_30d_observed_sum are separate original-source definitions; unverified source window, never combine or substitute total deaths.',
      'population_policy':'Registered residents are not traffic exposure or accident parties residence; no population denominator claiming individual risk.',
      'statistics_plan':{
        'descriptive':'N/nonmissing/missing, group mean/SD, median/IQR/quantiles, density/ECDF, pairwise percentage-point or original-unit differences; all456 nearly target geographic population',
        'effect_sizes':'Raw differences first; standardized descriptive differences and overlap with definitions; no arbitrary weighted evidence score',
        'tests':'Candidate Welch/robust rank methods considered only after distribution and spatial dependence assessment; no iid p-value alone as substantive evidence. Formal test/SE policy pending 5.1.',
        'multiple_comparisons':'Predefine core five B variables and C outcome families, report all planned results. Candidate Holm for confirmatory family, BH for explicitly exploratory family; exact families and alpha pending 5.1.',
        'spatial':'Existing fixed adjacency diagnostics on outcomes/residuals, not numeric cluster IDs; spatial block/permutation or robust approach requires 5.1 approved design; no unvalidated iid permutations.',
        'sensitivity':'Frozen comparison M04K2; existing S1 and reliability/low-denominator candidate restrictions transparently prespecified. Do not choose restrictions to maximize B/C differences.',
        'uncertainty':'Define inferential target beyond observed complete villages before confidence intervals. Show empirical spreads; no invented iid precision for clustered geography.'},
      'pending_5_1':['Formal model/name/student approval','Core outcome families and multiplicity','Spatial inference method and inferential population','Outcome quality and B2 thresholds','Any weighted estimands and sensitivity samples'],
      'track_isolation':'Track A conditional group comparison; Track B direct associations remains6.1 plan. No B/C or TrackB results may revise K/features/weights/centers/labels without new version+student authorization.',
      'chapter5_execution_authorized':False,'track_B_execution_authorized':False,'external_comparisons_executed':False}
    st.write(root,'chapter5_external_comparison_contract.json',contract)
    return contract

def deliver(root,e,models,profiles,names):
    st.write(root,'final_cluster_selection_decision.json',{'version':'1.0','research_purpose':st.POSITION,
      'primary_descriptive_model':'A-M03-K3','location_comparison_model':'A-M04-K2','temporal_priority_model':'B-M04-K2',
      'necessary_temporal_comparisons':['B-M04-K3','B-M03-K2'],'other_comparisons':['A-M03-K2','A-M04-K3'],
      'deprioritized_candidates':['A-M03-K8','B-M03-K6','B-M03-K8'],'decision_basis':{m:r['rationale'] for m,r in e.items()},
      'supporting_and_counter_evidence':e,'primary_justification':justification(e),
      'alternatives':['Report continuous A profiles without discrete main model if descriptive typology is not accepted.',
        'Use A-M03-K2 for a simpler summary with less collision/temporal detail; no proof of universally optimal K.',
        'Use M04K2 as primary only if the study goal explicitly becomes location-oriented and receives a versioned decision.'],
      'methodological_limitations':st.WARN+' RouteA同Pipeline/K年度未驗證；完整ModeB與跨機器未驗證；不以B/C選模。',
      'input_fingerprints':st.gate.FIXED,'model_fingerprints':{m:r['model_fingerprint'] for m,r in models.items()},
      'preserved_route_B_decision':{'path':st.temporal.gate.DECISION.as_posix(),'bytes_sha256':'487c25a2ef14a039666fde8e57b23965c3fe3275bcc95db181935f9d6c84ada6',
        'canonical':'cfe24b4399e4679af22edc52d71db70196a326acd4a47921fc40aa4c86074328'},
      'technical_selection_complete':True,'student_final_model_approved':False,'chapter5_execution_authorized':False,'approval_status':st.PENDING})
    sources={name:{'path':(folder/file).as_posix(),'sha256':st.gate.FIXED[(folder/file).as_posix()]} for name,folder,file in
      [('original',st.P44,'research_finding_02_candidate.json'),('method',st.P45,'research_finding_02_evidence_addendum.json'),('temporal',st.P46,'research_finding_02_temporal_addendum.json')]}
    metric=st.read(root,st.P46,'temporal_membership_metrics.json')['B-M04-K2'];dynamic=st.read(root,st.P46,'annual_cluster_profiles.json')['B-M04-K2'];fixed=st.read(root,st.P46,'fixed_cohort_profiles.json')['B-M04-K2']
    f02={'version':'unit47_revision_v1','research_question':['RQ2','RQ4'],
      'title':'路口導向事故分類具有可重複辨識的群組輪廓，但個別行政里的分類具有年度敏感性。',
      'finding_statement':'在特定A1及區塊等權設定下形成路口導向描述分類；固定2024模型於2025仍分出高低輪廓，但同里成員一致有限。',
      'data_and_methods':'RouteA pooledM04K2與RouteB 2024frozenM04K2各自解讀；456固定地理、年度共同455；不fit、不年度對齊。',
      'support':{'A_pooled':e['A-M04-K2'],'B_2024_fixed_ARI_median':e['B-M04-K2']['original_label_stability']['fixed']['ari_median'],
        'annual_original_ID_metrics':metric,'dynamic_profiles':dynamic,'fixed_2024_cohort':fixed,
        'T0_T5_T10':st.read(root,st.P46,'temporal_threshold_sensitivity.json')['B-M04-K2'],
        'S1':st.read(root,st.P46,'temporal_spatial_sensitivity.json')},
      'counter_evidence':{'changed_villages':125,'ARI':metric['ari'],'NMI':metric['nmi'],
        'fixed_cohort_intersection_gap_pp':[100*(fixed[str(y)]['groups'][1]['raw_mean'][4]-fixed[str(y)]['groups'][0]['raw_mean'][4]) for y in [2024,2025]],
        'A2_strict_weight_leave_out':{m:e[m]['method_sensitivity'] for m in ['A-M04-K2','B-M04-K2']}},
      'limits':'組成是模型輸入，非獨立外部驗證；同年重抽樣不等於年度成員穩定，不能推論轉組確切機制；非個人風險／因果。',
      'profile_assessment':'Supported with qualification','membership_assessment':'Temporally sensitive','prior_versions':sources,
      'approval_status':st.PENDING,'adopted':False,'outstanding':'Student final review; no inference on untested RouteA M03K3 temporal stability.'}
    st.write(root,'research_finding_02_final_candidate.json',f02)
    robust=st.read(root,st.P45,'sensitivity_profile_robustness.json')['M03_K3']
    preserved=sum(all(g['both_preserved'] for g in x['aligned_cluster_evidence'].values()) for x in robust.values())
    s.require(preserved==20 and len(robust)==23,'Profile direction evidence count')
    f03={'version':'unit47_candidate_v1','research_question':['RQ1','RQ2'],
      'title':'臺北市行政里的事故組成可建立具有一定方法穩健性的多面向描述性分類。',
      'finding_statement':'在2024–2025 pooled A1、既有平滑、StandardScaler及特徵等權下，三群展現不同時間與碰撞特徵組合；這是條件於方法的觀測期間描述。',
      'data_and_methods':'Reuse A-M03-K3 original456labels/centers, actual raw/weighted/smoothed profiles and existing fixed-subset and sensitivity outputs; no refit.',
      'support':{'profiles':profiles['A-M03-K3'],'same_year_stability':e['A-M03-K3']['original_label_stability'],
        'profile_directions':{'preserved_all_three':preserved,'total_specifications':len(robust),'details':robust},
        'leave_location_out_ARI':robust['A-M03-K3__leave_location_out']['ari']},
      'contradictory_evidence':{'native_silhouette':e['A-M03-K3']['internal_quality']['silhouette']['mean'],
        'within_feature_overlap':e['A-M03-K3']['within_group_overlap'],'Ward_full':e['A-M03-K3']['Ward_full'],
        'method_sensitivity':e['A-M03-K3']['method_sensitivity'],'same_model_temporal':'not_evaluated_same_pipeline_and_k',
        'historical_restriction':'A-M03-K3 Ward_sub 697 unmapped rows; affected aligned summaries not used'},
      'independence_from_finding02':'Finding03 concerns pooled feature-equal multidimensional compression; Finding02 concerns block-weighted location profile plus verified annual membership limits.',
      'limits':st.WARN+' 20/23是指定非獨立規格的方向描述，不是普遍穩健機率；重抽樣分位數不是母體信賴區間。',
      'approval_status':st.PENDING,'adopted':False,'recommendation':'Submit as qualified independent candidate; student may retain only continuous profiles or decline finding.'}
    st.write(root,'research_finding_03_candidate.json',f03)
    project=(root/'PROJECT.md').read_text(encoding='utf8');rq=[]
    text={1:('Chapter3 spatial heterogeneity + pooled profiles','空間及多面向事故組成存在描述差異；Finding01原核准內容保持','完成Chapter5/6後再討論環境意涵','partially_answered'),
      2:('Unit4.1–4.7 evidence synthesis','可建立有條件且可解釋的描述分類；低分離與方法敏感，不證明自然群','人工最終模型／命名／Findings核准','answered_with_qualification'),
      3:('No B/C comparisons executed','尚無都市環境群間差異結論','Chapter5群組外部比較；Chapter6直接關聯','not_yet_analyzed'),
      4:('Unit4.6 three original2024models','共同455里M04K2 ARI0.2003；輪廓與成員穩健性分開；A-M03K3同模型未評估','如需新模型年度分析須另行授權，不能填補成已驗證','answered_for_RouteB_only'),
      5:('Historical non-core dual-clustering plan retained','未執行都市環境獨立分群；方案C非核心','僅另行授權才執行歷史選用分析','historical_noncore'),
      6:('Prediction deferred, not executed','尚未驗證預測能力','Chapter8暫緩；另行定義預測時點與防洩漏','deferred'),
      7:('TrackB planning only','沒有直接關聯數值結論','Unit6.1假說／模型／空間年度與多重比較設計','planned_not_executed')}
    for line in project.splitlines():
        match=re.match(r'\| RQ([1-7])[^|]*\| (.*?) \|',line)
        if match:
            i=int(match[1]);done,conclusion,remaining,status=text[i]
            rq.append({'id':'RQ'+str(i),'original_research_question':match[2],'relevant_dataset':'A'+(' / B / C' if i in [3,5,6,7] else ''),
              'completed_analysis':done,'supported_conclusion':conclusion,'counter_evidence':'低分離／方法／時間限制及未執行環境關聯不得外推。',
              'remaining_analysis':remaining,'research_status':status})
    s.require(len(rq)==7 and len({r['id'] for r in rq})==7,'Original RQ definitions')
    st.write(root,'research_question_evidence_mapping.json',{'questions':rq,'renumbered':False,'RQ7':'TrackB provisional; formal design pending6.1'})
    contract=chapter5(root)
    decisions=[('Chapter4技術成果','接受或附限制接受'),('主要描述性模型','Pooled M03 K=3'),('路口導向對照模型','Pooled M04 K=2'),
      ('RouteB年度模型','維持原2024-only候選決策及年度敏感性結論'),('群組名稱','依原標籤與數值提出的候選'),('Finding02','修訂後有條件採用'),
      ('Finding03','有條件採用或保留候選；不強制'),('Chapter5分析契約','先審查規劃，正式方法待5.1'),('開始Unit5.1','尚未授權，須另行明示')]
    st.write(root,'student_final_review_decisions.json',{'decisions':[{'decision':d,'recommendation':r,'student_approval':'Pending'} for d,r in decisions]})
    st.write(root,'chapter5_handoff.json',{'unit':'5.1','local_technical_ready':False,'execution_authorized':False,'models':st.ROLES,
      'final_model_approved':False,'naming_approved':False,'findings_approved':{'01':True,'02':False,'03':False},
      'required_assets':{(OUT/n).as_posix():s.sha(root/OUT/n) for n in ['final_cluster_selection_decision.json','final_cluster_model_registry.json',
        'final_pooled_cluster_assignments.csv','final_temporal_cluster_assignments.csv.gz','final_cluster_assignment_schema.json',
        'final_cluster_profiles.json','final_cluster_naming_proposals.json','final_model_reliability.json','research_finding_02_final_candidate.json',
        'research_finding_03_candidate.json','research_question_evidence_mapping.json','chapter5_external_comparison_contract.json']},
      'remaining_gates':['Student final model and naming decision','Findings acceptance decided separately','Chapter5 contract approval','New Unit5.1 authorization'],
      'methodological_limits':st.WARN+' 同模型RouteA時間未評估；Ward_sub限制；固定hash ZIP依賴與來源授權保留。',
      'new_fits':0,'new_external_results':False,'full_mode_B_verified':False})
