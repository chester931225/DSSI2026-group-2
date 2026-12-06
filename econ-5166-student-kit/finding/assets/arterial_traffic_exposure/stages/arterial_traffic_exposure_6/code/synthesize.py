"""Synthesis only from saved qualified original models and sealed ATER-5 results."""
from common6 import *

def main():
 assert not (D/'evidence/CP18.json').exists()
 for root in [E4,E5]:
  assert read(root/'independent_verification.json')['status']=='PASS'
  for r in read(root/'output_manifest.json')['files']:assert sha(root/r['relative_path'])==r['sha256']
 src=[E4/'output_manifest.json',E5/'output_manifest.json',E4/'code/common.py',
  E4/'village_accident_reconciliation.csv',E4/'spatial_sensitivity_city_case_totals.csv',E4/'vehicle_qualification_summary.csv',
  E4/'source_input_pins.json',E4/'student_crs_addendum.md',E4/'evidence/official_crs_datum_review.json',
  E5/'case_evidence_qualification_registry.csv',E5/'case_A_accident_gap_decomposition.csv',E5/'case_B_traffic_activity_comparison.csv',
  E5/'case_B_compatible_accident_background.csv',E5/'case_B_village_vehicle_clock_background.csv',E5/'case_C1_same_day_sensitivity.csv',
  E5/'case_environment_actual_differences.csv',E5/'case_D_actual_traffic_scopes.csv',E5/'case_D_strict_main_scope_comparison.csv',
  E5/'final_seven_village_background.csv',E5/'case_source_dependency_matrix.csv',S32/'village_master_456.csv',S32/'model_specification_registry.csv',
  S32/'village_exact_AM_accident_background.csv',S32/'accident_burden_group_comparison.csv',
  P/'case_selection_threshold_registry.csv',T/'arterial_traffic_exposure_3_3r/temporal_scenario_registry.csv',
  T/'arterial_traffic_exposure_3_4ra/student_case_acceptance_record.json',
  BUR/'chapter7_burden_effect_registry.csv',BUR/'chapter7_burden_model_results.csv',BUR/'chapter7_burden_main_comparison_table.csv',
  LOC/'chapter7_location_count_effect_registry.csv',LOC/'chapter7_count_composition_bridge.csv',LOC/'chapter7_location_fractional_model_reference.csv',
  TEMP/'chapter7_temporal_count_effect_registry.csv',TEMP/'chapter7_temporal_core_CMR_matrix.csv',TEMP/'chapter7_weekday_weekend_results.csv',
  JOINT/'chapter7_joint_count_effect_registry.csv',INF/'chapter7_temporal_primary_contrast_results.csv',INF/'chapter7_temporal_inference_qualification_registry.csv',
  INF/'chapter7_final_core_evidence_matrix.csv',
  SH/'chapter7_case_existing_model_comparison.csv',SH/'chapter7_case_road_environment_comparison.csv',SH/'chapter7_case_accident_burden.csv',
  SH/'chapter7_case_temporal_comparison.csv',SH/'chapter7_case_evidence_qualification.csv']
 save(D/'source_input_pins.json',dict(created=now(),files=[pin(p) for p in src],role='Saved-result synthesis only; original model and event processing never rerun'))
 save(D/'ATER_6_Synthesis_Protocol.json',dict(created=now(),source5_seal_sha256=sha(E5/'output_manifest.json'),
  research_title='都市空間異質性與交通事故型態之關聯：以臺北市行政里為例',
  levels=['Fixed456 macro association','Original Unit7.6 Shilin4 illustrative environment cases','Accepted7 limited traffic cases'],
  original4_and_new7_not_single_traffic_sample=True,evidence_classes=['OBSERVED_DESCRIPTIVE','CONDITIONAL_ASSOCIATION','ILLUSTRATIVE_COMPATIBILITY','MIXED_EVIDENCE','COUNTER_PATTERN','SENSITIVITY_DEPENDENT','CONTEXT_ONLY','UNRESOLVED'],
  new_models_or_inference=False,spatial_inference='Orange',temporal_inference='Orange / DIAGNOSTIC_ONLY',
  micro_space='CONDITIONAL_EXPLORATORY; datum/accuracy uncertified; no primary distance',
  output_policy='Research core seal at CP24; new CP25 publication proposal and Completion then outer final output manifest. No seal is overwritten.'))
 save(D/'processing_attempt_log.json',[])
 write(D/'README.md','# ATER-6 — 全市、士林四里與新七里整合\n\n先核對sealed ATER-4／5及原正式保存模型；synthesize → present → deliver_report → saved-output execute_review → independent verify → seal_core（CP24）→ publication_closeout（CP25）→ final_verify_and_seal。研究core與CP25新提案分層封存，不覆寫任何seal。原微觀事件／精確坐標／原GIS及含事故點舊海報本機HOLD；Review只展示彙整圖表。重建需原相對兄弟來源／pins及原環境，不能從Git public投影替代。正式87%，P21 STOP。\n')
 city=load(S32/'village_master_456.csv');assert len(city)==456 and city.village_id.is_unique
 assert city.observed_accident_count.sum()==44212 and city.injuries_observed_sum.sum()==58663 and city.injuries_valid_accident_count.sum()==44211
 table(D/'macro_village_background_456.csv',city)
 for target,source in [('original_burden_effects.csv',BUR/'chapter7_burden_effect_registry.csv'),('original_location_effects.csv',LOC/'chapter7_location_count_effect_registry.csv'),
  ('original_location_count_composition_bridge.csv',LOC/'chapter7_count_composition_bridge.csv'),('original_fractional_model_reference.csv',LOC/'chapter7_location_fractional_model_reference.csv'),
  ('original_temporal_effects.csv',TEMP/'chapter7_temporal_count_effect_registry.csv'),('original_joint_time_location_effects.csv',JOINT/'chapter7_joint_count_effect_registry.csv'),
  ('original_weekday_weekend_effects.csv',TEMP/'chapter7_weekday_weekend_results.csv'),('original_temporal_inference_qualification.csv',INF/'chapter7_temporal_inference_qualification_registry.csv'),
  ('original_temporal_primary_contrasts.csv',INF/'chapter7_temporal_primary_contrast_results.csv'),('original_case_selection_thresholds.csv',P/'case_selection_threshold_registry.csv'),
  ('original_date_scenario_definitions.csv',T/'arterial_traffic_exposure_3_3r/temporal_scenario_registry.csv')]:
  # These are exact saved CSV copies, not a new model or formula replay.
  data=source.read_bytes();p=D/target;assert not p.exists();p.write_bytes(data)
 model=load(SH/'chapter7_case_existing_model_comparison.csv');model=model.loc[model.model_id.eq('C7B-Y1-JF')]
 se=load(SH/'chapter7_case_road_environment_comparison.csv');bur=load(SH/'chapter7_case_accident_burden.csv')
 sh=[]
 for _,r in model.iterrows():
  c=city.loc[city.village_id.eq(r.village_id)].iloc[0]
  assert not c.updated_114_flag and not c.updated_Q1
  assert c.observed_accident_count==r.observed and abs(c.fitted_conditional_mean-r.fitted_mean)<1e-9
  target=dict(village_id=r.village_id,village_name=c.village_name,district_name=c.district_name,pair='A' if r.village_id in ['6301100026','6301100039'] else 'B',
   RD=c.RD,MR=c.MR,JF=c.JF,observed_accidents=r.observed,saved_conditional_mean=r.fitted_mean,
   raw_residual=r.observed_minus_fitted,intersection_count=c.intersection_count,nonintersection_count=c.nonintersection_count,
   location_valid_count=c.location_valid_count,intersection_share=c.intersection_count/c.location_valid_count,
   updated_114=False,traffic_Q1=False,evidence_qualification='ILLUSTRATIVE_COMPATIBILITY' if r.village_id in ['6301100026','6301100039'] else 'MIXED_EVIDENCE',
   not_a_traffic_case=True)
  sh.append(target)
 assert len(sh)==4
 table(D/'original_shilin_case_preservation_registry.csv',sh)
 table(D/'original_shilin_environment_values.csv',se);table(D/'original_shilin_accident_burdens.csv',bur)
 table(D/'original_shilin_temporal_counts.csv',load(SH/'chapter7_case_temporal_comparison.csv'))
 table(D/'original_shilin_evidence_qualification.csv',load(SH/'chapter7_case_evidence_qualification.csv'))
 cp(D,18,[D/'original_shilin_case_preservation_registry.csv',D/'original_burden_effects.csv',D/'original_temporal_inference_qualification.csv'],'Preserve traffic acquisition, date revision and original case thresholds')
 history=[('TV-P1','原調查工作簿原生欄／表頭讀取Pilot','Yellow；不是完整方向交通量'),
 ('TV-P1R','分車道／動作／車種／日期語意審查','B；PCU／二段式不任意加總'),
 ('ATER-1','既有官方目錄與原OSM道路覆蓋metadata','主要道路覆蓋不等於已監測流量'),
 ('ATER-2','三幹道12有向配對、17非微小里','原生一般層直進代理'),
 ('ATER-2B','新增六道路與羅斯福替代；聯集40里','EI089分檔等未解保持'),
 ('ATER-2C','20幹道99配對56.949km，104里','地理擴張仍目的性配置'),
 ('ATER-3.1/B','指標用途、Q1–Q7及104候選支持域盤點','Q6不代表獨立，市中心集中'),
 ('ATER-3.1C','12站年硬預算，新增內湖2／文山5／士林3；更新114里、22路104配對','延平北失敗；低RD及大面積極端未補齊'),
 ('ATER-3.2','114與456里事故／模型保存結果連結','Outcome-aware；不是交通效果'),
 ('ATER-3.3/4','原STRICT/MAIN/RELAXED及方案保留','原MAIN B缺席，不因結果調門檻'),
 ('ATER-3.3R/4R','另列日期E0/W/D，修訂A七里','W14非原Q6/E0；日期修訂已知結果後進行'),
 ('ATER-3.4RA','學生接受七里及四stage手動Git','本輪前已核對451blob／main push'),
 ('ATER-4/5','755原操作性事件＋條件式空間及固定案例解讀','datum／精度未認證；無可靠主要距離／方向／全涉及者')]
 table(D/'traffic_data_research_history.csv',[dict(stage=x,result=y,limit=z,source_scope='Prior sealed reports, fixed 3.2 background and accepted design; no old producer rerun') for x,y,z in history])
 cp(D,19,[D/'traffic_data_research_history.csv',D/'original_case_selection_thresholds.csv',D/'original_date_scenario_definitions.csv'],'Integrate actual sealed ATER-5 case results')
 seven=load(E5/'final_seven_village_background.csv');units=load(E4/'selected_case_analysis_unit_registry.csv')
 selected=units.loc[units.geometry_scope.eq('MAIN'),['village_id','physical_geometry_union_m','actual_observations','min_actual_scope_m','max_actual_scope_m']]
 seven=seven.merge(selected,on='village_id',validate='one_to_one')
 seven['spatial_evidence']='CONDITIONAL_EXPLORATORY_DATUM_UNCERTIFIED';seven['reliable_road_attribution']=False
 table(D/'final_seven_case_summary.csv',seven)
 e5=load(E5/'case_evidence_qualification_registry.csv')
 matrix=[]
 for role in ['A','B','C1','D']:
  r=e5.loc[e5.case_type.eq(role)].iloc[0]
  matrix.append(dict(case_type=role,research_question=r.question,actual_result=r.observed_result,whole_village_qualification='Original S0 / model background qualified',
   spatial_qualification='Conditional only; reliable physical attribution not granted',vehicle_qualification='Official first-party groups; native-equivalence PARTIAL / full involvement unresolved',
   direction_qualification='UNKNOWN',date_limitation='W14 14-day regime, 2025 only' if role=='B' else '2025 76-day endpoint lag; 2024-only sensitivity kept' if role=='C1' else 'Original ordered endpoint dates, same date not synchronization',
   evidence_qualification=r.evidence_class,support=r.support,counterevidence=r.counterevidence))
 table(D/'cross_case_research_question_matrix.csv',matrix)
 cp(D,20,[D/'final_seven_case_summary.csv',D/'cross_case_research_question_matrix.csv'],'Findings and explicit macro / micro compatibility limits')
 findings=[
 ('F01','MACRO456','道路環境與事故負擔的條件關聯','原C7B-Y1-JF：RD+5 CMR1.299476，MR+10pp1.080283，JF+1 1.030091；不同負擔尺度另列原Y2–Y4','CONDITIONAL_ASSOCIATION','original_burden_effects.csv','456里／2024–25 pooled','原模型各自Outcome及尺度；非交通暴露分母','未測活動／固定環境／面積自由係數；原Orange，SE/CI/p維持NA'),
 ('F02','MACRO456','事故位置、時段與尺度異質性','JF路口CMR1.042389、非路口1.009717；RD各T5點估計約28.29/29.03/35.13/29.78/29.51%；時段長度不同，絕對與相對量不同','CONDITIONAL_ASSOCIATION','original_location_effects.csv; original_temporal_effects.csv','456里／位置與時段原模型','位置有效44197；原731日與各時段小時','點估計不是顯著差異；完整40時位方向不是40個獨立研究'),
 ('F03','SHILIN4','宏觀模型的個案解釋界限','名山/天和112/19、mu75.317/71.004且路口比例68.75%/68.42%接近；新安/翠山29/6、MR11.91%/0%保留Mixed Evidence','MIXED_EVIDENCE','original_shilin_case_preservation_registry.csv; original_shilin_evidence_qualification.csv','原四里、與七里不同制度','原每里件數及位置有效分母','四里不屬114、Q1=False；新七里不能解釋其缺失交通活動'),
 ('F04','TRAFFIC114','為何只用有限端點代理','最終114里、22路104有向配對、62.647km；不是全年全里交通量。端點平均只為一般層直進原生事件','CONTEXT_ONLY','traffic_data_research_history.csv; original_case_selection_thresholds.csv','114里有限資料候選／七里目的性案例','來源配對／車種／方向／窗／有序日期','非全市代表，Q5/Q6與不同來源不保證統計獨立；EI022/EI064D及NA保持'),
 ('F05','CASE_A','相似環境下的78件事故差距在哪','全里75/153、差78。10m條件式調查路口差−1、非端點差0、其他候選+24、歧義+54；20/30m歧義+72/+77','SENSITIVITY_DEPENDENT','../arterial_traffic_exposure_5/case_A_accident_gap_decomposition.csv','光能／雙連','各距離75與153原事件，互斥合計','共享承德代理不代表全里同流量；無可靠具名道路差距或道路殘差分解'),
 ('F06','CASE_B','不同局部活動與事故背景是否相應','恆安/行仁MC-PM9721/6037，小型AM1534.5/987.5、PM2018/1413.5；2025全里同鐘點AM4/15、PM11/5。AM背景方向相反','COUNTER_PATTERN','../arterial_traffic_exposure_5/case_B_traffic_activity_comparison.csv; ../arterial_traffic_exposure_5/case_B_compatible_accident_background.csv','恆安／行仁／2025三原範圍','全年全里背景 vs 指定日2h端點平均，分母不互換','W14非同步；道路候選稀少且敏感，不能證明同向同車種交通效果；非統計顯著反證'),
 ('F07','CASE_C1','共享代理下的環境與事故差異','MR0/0.308827、JF9.539829/6.813713。全里40/102；僅2024同日情境18/47，排序維持','MIXED_EVIDENCE','../arterial_traffic_exposure_5/case_environment_actual_differences.csv; ../arterial_traffic_exposure_5/case_C1_same_day_sensitivity.csv','龍泉／古莊／C-FULL與C-SAMEDAY','兩年142事件 vs 2024的65事件','共享來源不等於暴露控制；2025相隔76日；年度構成改變不是日期落差獨立效果'),
 ('F08','CASE_D','全里近擬合能提供何種參考','龍門172，mu172.071032，OFR0.999587。24 MAIN／16 STRICT；MAIN物理線702.259m、STRICT513.837m','OBSERVED_DESCRIPTIVE','../arterial_traffic_exposure_5/case_D_reference_analysis.csv; ../arterial_traffic_exposure_5/case_D_actual_traffic_scopes.csv','龍門／原保存模型及實際來源','原172件；MAIN/STRICT分列且不重加事件','非控制組／低風險／樣本外成功；未證道路／車種／時間機制'),
 ('F09','INTEGRATED','宏觀與微觀是否互補','宏觀原點估計可描述條件平均；原四里呈現模型落差，新七里提供局部來源與反向背景。原模型沒有道路層條件平均，微觀不能驗證其道路因果機制','ILLUSTRATIVE_COMPATIBILITY','cross_case_research_question_matrix.csv; macro_micro_evidence_comparison.csv','456宏觀＋原四里＋新七里三層','不同設計／尺度／來源，不合成11里交通樣本','地理支持域與來源相依、微觀方向／空間未知，不能說流量已解釋殘差'),
 ('F10','METHOD_LIMITS','哪些資料與政策需求可由結果支持','755事件皆有工作座標但datum/精度未認證；10/20/30選定道路／路口排他候選33/10/1、歧義610/713/738；無已認證可靠歸屬資格','UNRESOLVED','../arterial_traffic_exposure_4/spatial_sensitivity_city_case_totals.csv; final_research_limitation_registry.csv','七里755操作性事件','每情境755；可靠資格數0不是真實道路事故0','主距離未解；749第一當事人可判、6未知；全部涉及未完整、755方向未知；優先改善定位與連結metadata')]
 rr=[]
 for eid,level,q,result,qual,source,unit,den,limit in findings:
  rr.append(dict(evidence_id=eid,research_level=level,research_question=q,actual_result=result,numeric_statement=result,
    source_tables=source,analysis_unit=unit,denominator=den,years='2024-2025; Case B qualified traffic only2025; C-SAMEDAY only2024',
    vehicles='Official accident first-party subgroups vs original native general-lane through scopes; not equivalent',
    direction='Original traffic directed; accident compass direction UNKNOWN',windows='Original T5 plus exact07-09/17-19; annual vs survey-day not synchronized',
    dependency='Fixed original source relationships; no statistical independence/effectiveN',sensitivity='All10/20/30, E0/W14 and C1 year subset preserved',
    limitations=limit,evidence_qualification=qual,formal_SE=None,formal_CI=None,formal_p=None,causal_claim=False))
 table(D/'integrated_research_evidence_registry.csv',rr)
 micro=[dict(evidence_id=r['evidence_id'],claim=r['research_question'],support=r['actual_result'],counter_or_unresolved=r['limitations'],evidence_qualification=r['evidence_qualification'],sources=r['source_tables']) for r in rr]
 table(D/'research_support_and_counterevidence.csv',micro)
 bridge=[
 dict(topic='RD count association',macro='C7B-Y1-JF RD+5 CMR1.299476',micro='A RD34.660/34.331 and Y75/153; C1 RD37.720/36.854 Y40/102',relationship='Average conditional association does not predict each paired outcome',qualification='ILLUSTRATIVE_COMPATIBILITY',limit='Pair differences are not adjusted model coefficient estimates'),
 dict(topic='MR and location target',macro='C7B MR count CMR1.080283; fractional MR AME differs across F/EXT-I2/JU targets',micro='Shilin newan/cui-shan MR11.91/0 and intersection share41.38/33.33',relationship='Preserve original Mixed Evidence and different model targets; not all proportional projections have same direction',qualification='MIXED_EVIDENCE',limit='Original count-derived vs direct fractional estimands differ; not causal'),
 dict(topic='JF location',macro='I/O JF CMR1.042389/1.009717',micro='Mingshan/tianhe JF9.845/8.009; intersection shares close',relationship='More total/intersection counts need not imply large proportion difference',qualification='ILLUSTRATIVE_COMPATIBILITY',limit='Old four have no trafficQ1'),
 dict(topic='Traffic proxy contrast',macro='Macro model lacks actual comprehensive traffic exposure',micro='B larger local proxies do not provide aligned directional annual accident numerator',relationship='Adds context and identifies unresolved pathways, not residual explanation',qualification='CONTEXT_ONLY',limit='W14 / direction / spatial / vehicle / scale limits'),
 dict(topic='Temporal heterogeneity',macro='Saved T5 relative effects and per-hour count effects differ',micro='C1 2024-only ordering maintained; B AM count direction opposite traffic contrast',relationship='Retain mixed contextual directions without formal interaction test',qualification='MIXED_EVIDENCE',limit='Date/year/sample changes not isolated effects')]
 table(D/'macro_micro_evidence_comparison.csv',bridge)
 cp(D,21,[D/'integrated_research_evidence_registry.csv',D/'research_support_and_counterevidence.csv',D/'macro_micro_evidence_comparison.csv'],'Limits, policy and explicit answers / presentation storyline')
 limits=[('DATA','CRS_DATUM','Original working4326-to3826 datum is not certified; student authorized conditional fallback'),('DATA','POSITION_PRECISION','No reliable accuracy bound; no primary distance'),
 ('DATA','PARALLEL_GRADE','Competing mapped roads, ramps, layer, parallel carriages and boundary candidates retained'),('DATA','SURVEY_CUTLINE','OSM Nodes are operational candidates, not precise official survey positions'),
 ('DATA','EVENT_ID','Source hash plus first-party row is operational ID, not official unique accident ID'),('DATA','ALL_PARTIES','No certified all-party linkage, lower-bound known positives only'),
 ('DATA','VEHICLE_SCOPE','Official B/C groups are not certified equal to general-lane native through counts'),('DATA','DIRECTION','All755 compass travel directions unknown'),('DATA','TIME_SCALE','Annual same-clock background not single survey date'),
 ('DATA','W14','Same weekday / compatible office daytype within14 days is not synchronization'),('DATA','C1_76_DAYS','2025 endpoints76 days apart; 2024-only changes year/sample too'),
 ('DATA','ENVIRONMENT_SNAPSHOT','Fixed2025-01-01 road and original fixed boundary snapshots, not two historical networks'),('DATA','UNMEASURED_CONDITIONS','Weather, construction, signals, speed, activities and trip demand not measured here'),
 ('DATA','NATIVE_SOURCE_CAVEATS','EI022 noninteger / EI064D special lane and unadjusted_count_proxy NA maintained'),('DATA','INJURIES','Observed injured person instances not unique people; valid denominator44,211'),
 ('DESIGN','SUPPORT_DOMAIN','114 selected finite arterial-data villages not representative of456'),('DESIGN','PURPOSIVE_OUTCOME_AWARE','Seven selected by mixed environmental and outcome-aware design, not randomized'),
 ('DESIGN','POST_RESULT_DATE_REVIEW','Date sensitivity revision after known original outcomes; not fully pre-outcome study'),('DESIGN','SHARED_SOURCES','Same or different direct sources do not imply independence; repeated rows not effectiveN'),
 ('DESIGN','SHILIN_SEPARATE','Old Shilin4 outside114 / Q1False; no new traffic data imputed'),('DESIGN','WITHIN_SAMPLE_RESIDUAL','Original residual/OFR and MAE/RMSE are in-sample descriptions, not traffic-caused risk'),
 ('INFERENCE','ORANGE','Original spatial and temporal inference Orange / DIAGNOSTIC_ONLY; formalSE/CI/p stayNA'),('INFERENCE','NO_EXPOSURE_RATE','No full annual exposure; no accidents divided by two-hour proxy'),
 ('INFERENCE','NO_CAUSAL_IDENTIFICATION','No new model/tests, no causal effect or policy reduction percentage'),('INFERENCE','NO_GENERALIZATION','No expansion to all roads / villages / unique-trip risks'),
 ('PUBLICATION','CONTROLLED_MICRO','Event keys, dates/coordinates, party records and unreviewed original GIS/photos remain localHOLD')]
 table(D/'final_research_limitation_registry.csv',[dict(limit_id='L'+str(i+1).zfill(2),category=cat,code=code,limitation=txt,consequence='Retain source uncertainty, no causal/risk upgrade',mitigation='Improve metadata / sources only if separately authorized; do not adjust current frozen specs') for i,(cat,code,txt) in enumerate(limits)])
 policies=[('定位metadata','先公布座標datum、定位方法及誤差範圍','F10','避免將中心線鄰近當確定道路事故；不估事故降低量'),
 ('事件鍵','建立可合法連結事故與當事人的穩定匿名事件鍵','F10','支持全涉及者去重；不是公開個人識別資料'),
 ('調查可比性','穩定站點、車道／動作／車種定義及年度共同調查窗','F04/F06/F07','改善跨年與來源日期語意；不保證代表性或因果'),
 ('方向與立交','保留可靠行向／道路層級／平行車道metadata','F05/F10','減少歧義；不按最近道路硬派'),
 ('多尺度診斷','將里級負擔、物理道路背景及路口事件分層檢視','F01/F03/F05/F08','不能按事故總數高低認定危險程度'),
 ('整合透明性','保留反向與未解結果、分母、原始NA與共享來源','F06/F09/F10','不能由小樣本推估政策效果百分比')]
 table(D/'policy_implication_evidence_registry.csv',[dict(topic=a,recommendation=b,evidence_ids=c,limit=d,estimated_policy_effect=None) for a,b,c,d in policies])
 answers=[
 ('可靠匹配件數','尚無事件取得已認證可靠道路／調查路口歸屬（資格數0，實際可靠件數未解）；33/10/1僅條件式排他候選。','F10'),
 ('主要空間距離','官方來源未確認datum及定位精度；依學生補充採工作座標，PRIMARY_DISTANCE_UNRESOLVED，不選20m或匹配最多規格。','F10'),
 ('距離結果差異','10/20/30m選定候選33/10/1、歧義610/713/738；每情境合755，擴半徑增加競爭候選。','F10'),
 ('車種可否分類','749/755第一當事人可按官方民用小型／普通機車子群判定，6未知；與原生層僅PARTIAL。任一涉及僅第一當事人陽性下限，完整及共同涉及未知。','F10'),
 ('行向確認件數','已確認行向資格0；755均方向未知，不能把物理道路候選當北／西／東向事故。','F10'),
 ('A78差距空間','10m歧義差54、其他道路候選24、端點−1、非端點0、範圍外1；20/30歧義差72/77；不能可靠歸因某道路。','F05'),
 ('A共享路是否有明顯差','10m條件式道路／調查路口3對2（雙連−光能−1），20/30皆無排他選定分類；無可靠道路差或風險比較資格。','F05'),
 ('B交通是否相應事故差','三代理恆安較高；2025全里AM4/15、PM11/5；10m候選AM1/0、PM1/1。方向未知、空間未認證，無法直接回答同向同車種道路關聯。','F06'),
 ('B反向結果','AM全里背景4/15與小型車代理1534.5/987.5方向相反；非相容暴露分子，僅描述性counter-pattern，不是顯著或因果反證。','F06'),
 ('C1空間差','全里40/102，10m龍泉選定候選0、古莊2，20m0/2、30m0/0，歧義占多數；不能說MR造成道路事故差。','F07'),
 ('C1排除2025','2024同日代理情境全里18/47，較多排序維持；從兩年改單年，不能隔離76天落差效果。','F07'),
 ('D參考限制','172接近mu172.071，24 MAIN/16 STRICT有資料完整性參考；不是控制、低風險、樣本外或道路機制驗證。','F08'),
 ('四類互補','A模型落差、B來源活動對比、C1共享來源環境差、D近擬合參考互補；來源可交疊，不能平均成處理效果。','F09'),
 ('宏微相容與不相容','原道路變數條件點估計與部分個案方向相容，MR比例／件數目標與B AM背景保留混合反向；微觀不驗證宏觀因果或解釋殘差。','F01/F03/F06/F09'),
 ('士林四里保留','名山／天和Illustrative、路口比例接近；新安／翠山Mixed。四里不在114、Q1False，與七里是兩套選樣，不合11里交通樣本。','F03'),
 ('目前可解釋現象','可描述全市條件平均關聯、里間總量與時位組成、局部交通來源差異及可比較性限制；不是機制因果解釋。','F01/F02/F09'),
 ('仍不能解釋','完整同向同車種道路事故、全涉及者、全年暴露及個人風險、流量造成的殘差與工程效果仍未解。','F10'),
 ('局部交通補充價值','有：具名方向／車種／窗／日期的來源對比、共享／不共享和反向背景透明化；未建立直接交通活動效果。','F04/F06/F09'),
 ('品質日期限制','所有空間結果條件式；B W14、C1 76天、D MAIN/STRICT、全涉及者及方向限制保留，來源相依不是獨立N。','F05/F06/F07/F08/F10'),
 ('報告簡報核心','依三層設計：原宏觀點估計與Orange→士林解釋界限→有限交通取得→七里各自結果→反向／未知與資料治理需求。','F01-F10')]
 table(D/'research_question_answer_registry.csv',[dict(question_number=i+1,question=q,answer=a,evidence_ids=e,answered_from_saved_results=True) for i,(q,a,e) in enumerate(answers)])
 cp(D,22,[D/'final_research_limitation_registry.csv',D/'policy_implication_evidence_registry.csv',D/'research_question_answer_registry.csv'],'Prepare reused/new figure index, complete narrative and saved-output Notebook')
 print('CP18-22 complete: original macro / Shilin4 preserved, ten finding themes and twenty explicit answers')
if __name__=='__main__':main()
