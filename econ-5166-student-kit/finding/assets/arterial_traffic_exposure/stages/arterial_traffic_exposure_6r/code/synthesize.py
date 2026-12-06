from common6R import *
import shutil

def main():
 assert read(D5/'independent_verification.json')['status']=='PASS';protected()
 sources=[]
 for root in [O6,D4,D5]:sources.extend(root/x['relative_path'] for x in read(root/'output_manifest.json')['files']);sources.append(root/'output_manifest.json')
 save(D6/'source_input_pins.json',dict(files=[pin(p) for p in sorted(set(sources))]))
 save(D6/'ATER_6R_Synthesis_Protocol.json',dict(created=now(),exploratory_after_known_original_results=True,
  macro_is_research_core=True,levels=['456 macro','original4 Shilin','accepted7 limited traffic'],original4_and_new7_not_combined=True,
  original_models_seals_cases_unchanged=True,new_models_tests=False,
  revised_question='Spatial proximity, not reliable road attribution',SCI='Aligned share/area ratio; not exposure rate or risk',
  evidence_dimensions=['proximity','road_attribution','vehicle','time','direction','scope','SCI_alignment','radius','year','source_dependency','exploratory'],
  seal_policy='RCP24 core seal, then RCP25 proposal/Completion and outer seal; no core member overwrite'))
 save(D6/'processing_attempt_log.json',dict(events=[]))
 for p in sorted(O6.glob('original_*.csv')):
  with (D6/p.name).open('xb') as f:f.write(p.read_bytes())
 for n in ['macro_target_scale_clarification.csv','review_macro_village_background.csv','review_final_seven_case_summary.csv']:
  with (D6/n).open('xb') as f:f.write((O6/n).read_bytes())
 rcp(D6,18,[D6/'source_input_pins.json',D6/'original_shilin_case_preservation_registry.csv'],'Connect original and revised evidence')
 # Compact original/new comparison from actual saved tables, preserving all source dimensions.
 v=load(D4/'village_proximity_summary.csv');sci=load(D4/'spatial_concentration_index_registry.csv')
 table(D6/'final_seven_proximity_comparison.csv',v)
 table(D6/'final_scope_area_registry.csv',load(D4/'geometry_union_area_registry.csv'))
 table(D6/'final_SCI_registry.csv',sci)
 table(D6/'final_observation_scope_difference.csv',load(D4/'observation_main_scope_difference_audit.csv'))
 # External named/unnamed diagnostic numbers not imposed on original classes.
 diag=load(D4/'road_candidate_ambiguity_diagnostic.csv');counts=diag.loc[diag.geometry_scope.eq('MAIN')&diag.original_class.eq('AMBIGUOUS')].groupby(['radius_m','candidate_composition']).size().rename('events').reset_index()
 ref={'TWO_OR_MORE_NAMED':328,'ONE_NAMED_AND_UNNAMED':245,'ONE_NAMED_ONLY':28,'UNNAMED_ONLY':9}
 counts['external_10m_reference']=[ref.get(r.candidate_composition) if r.radius_m==10 else None for _,r in counts.iterrows()]
 counts['difference_from_external']=[r.events-ref[r.candidate_composition] if r.radius_m==10 and r.candidate_composition in ref else None for _,r in counts.iterrows()]
 table(D6/'ambiguity_composition_summary.csv',counts)
 rcp(D6,19,[D6/'final_seven_proximity_comparison.csv',D6/'final_observation_scope_difference.csv',D6/'ambiguity_composition_summary.csv'],'Revised Findings and30answers')
 old=load(O6/'integrated_research_evidence_registry.csv');evidence=[];cross=[]
 results={
  'F01':('原道路環境與事故負擔條件關聯','原C7B-Y1-JF RD+5 CMR1.299476、MR+10pp1.080283、JF+1 1.030091；各人口及Y1-Y4另表完整保留','CONDITIONAL_ASSOCIATION','original_burden_effects.csv'),
  'F02':('原位置、時間及不同目標異質性','原JF路口／非路口CMR1.042389／1.009717；T5窗長不同；MR不同fractional目標−1.576948／+.088551／−.031225pp不混','CONDITIONAL_ASSOCIATION','original_location_effects.csv; original_temporal_effects.csv; macro_target_scale_clarification.csv'),
  'F03':('士林四里模型解釋界限','名山／天和112／19而mu75.317／71.004；新安／翠山29／6，保留Mixed Evidence，皆不屬114且Q1=False','MIXED_EVIDENCE','original_shilin_case_preservation_registry.csv'),
  'F04':('局部交通資料可行性','114候選、22道路、104有向配對、62.647km，只是指定日原生端點代理，不是全年暴露','CONTEXT_ONLY','../arterial_traffic_exposure_6/traffic_data_research_history.csv'),
  'F05':('A事故差額的空間、時間及車種','78差額：三半徑附近−7／+2／+5、非附近+85／+76／+73；非附近T2差42／36／33最多；NEITHER不是已確認其他道路','OBSERVED_DESCRIPTIVE','../arterial_traffic_exposure_5r/case_A_revised_gap_decomposition.csv'),
  'F06':('B代理與相應局部背景','MC-PM原代理9721／6037，附近第一當事人機車5／2跨半徑一致；N8／3，SCI三距離皆恆安較低；小型車稀疏及全里AM反向保持','ILLUSTRATIVE_COMPATIBILITY','../arterial_traffic_exposure_5r/case_B_observation_specific_traffic_accident_background.csv'),
  'F07':('C1件數、占比及年度異質性','兩年附近7／15、8／16、10／16，龍泉占比反較高但兩年SCI古莊較高；30m年度占比反轉，2025端點76天','MIXED_EVIDENCE','../arterial_traffic_exposure_5r/case_C1_year_and_date_sensitivity.csv'),
  'F08':('D逐觀測範圍參考','Y172 mu172.071032；MAIN附近41／50／56、STRICT35／45／51；同年同窗98不同列涉及15事故18觀測，不是控制組','OBSERVED_DESCRIPTIVE','../arterial_traffic_exposure_5r/case_D_observation_specific_analysis.csv'),
  'F09':('不同尺度下互補證據','宏觀為核心條件關聯，原四里呈模型界限，新七里提供局部接近性／尺度／反向背景，沒有驗證道路因果機制或解釋殘差','ILLUSTRATIVE_COMPATIBILITY','final_macro_micro_evidence_matrix.csv'),
  'F10':('接近性與資料品質限制','原唯一候選33／10／1及歧義610／713／738保持；接近聯集163／208／232是不同問題，可靠道路及行向資格不提高；SCI非暴露事故率','UNRESOLVED','final_seven_proximity_comparison.csv')}
 for _,o in old.iterrows():
  title,res,qual,source=results[o.evidence_id]
  evidence.append(dict(evidence_id=o.evidence_id,research_question=title,actual_result=res,evidence_qualification=qual,source_tables=source,
   proximity_qualification='CONDITIONAL_WORKING_COORDINATES' if o.evidence_id not in ['F01','F02','F03','F04'] else 'Different original scale',
   road_attribution='NOT_CERTIFIED',vehicle_compatibility='PARTIAL_FIRST_PARTY_NOT_ALL_INVOLVED',time_compatibility='Year/clock preserved; survey-day and annual not synchronized',
   direction_compatibility='UNKNOWN',scope_compatibility='Observation-specific; MAIN/STRICT separate',SCI_alignment='Qualified conditional same-subgroup numerator/area only',
   radius_consistency='See full sensitivity table; nested dependent radii',year_sensitivity='Separate2024/25; C1year/date entangled',
   source_dependency='Shared sources and repeated context; no effectiveN',exploratory_revision=True,
   formal_SE=None,formal_CI=None,formal_p=None,causal_claim=False))
  cross.append(dict(evidence_id=o.evidence_id,original_finding=o.actual_result,revised_finding=res,reason='Different spatial-proximity question and aligned subgroup/area descriptions; original road classification and all saved results kept',
   new_tables=source,original_result_preserved=True,original_qualification=o.evidence_qualification,revised_qualification=qual,
   unresolved='CRS/accuracy/direction/all-involvement/exposure/causal attribution remain unresolved'))
 table(D6/'final_revised_evidence_registry.csv',evidence);table(D6/'original_to_revised_finding_crosswalk.csv',cross)
 table(D6/'final_support_counterevidence_registry.csv',load(D5/'support_and_counterevidence_registry.csv'))
 matrix=[dict(level='MACRO456',unit='village pooled2024-25',N=456,purpose='Saved conditional associations',limits='Original Orange; no traffic exposure or new inference'),
  dict(level='SHILIN4',unit='two original illustrative environment pairs',N=4,purpose='Model limits/Mixed Evidence',limits='Outside114/Q1False; no imputed traffic'),
  dict(level='ACCEPTED7',unit='original755 operational events / source-specific proxies',N=7,purpose='Four case questions; proximity and SCI',limits='Purposeful exploratory, conditional coordinates, unknown heading/all-parties; not independent7')]
 table(D6/'final_macro_micro_evidence_matrix.csv',matrix)
 lim=load(O6/'final_research_limitation_registry.csv')
 extra=pd.DataFrame([dict(limit_id='R'+str(i+1).zfill(2),category='REVISION',code=c,limitation=l,consequence='Conditional descriptive only',mitigation='Report full saved sensitivity; no outcome-favouring selection') for i,(c,l) in enumerate([
  ('POST_RESULT','Revision after original results; not blinded/confirmatory'),('PROXIMITY_NOT_ATTRIBUTION','Spatial proximity may coexist with original ambiguity'),
  ('FAMILY_NOT_PHYSICAL','Named family and unnamedWay are not validated physical streets; L/U not true bounds'),('OBS_SCOPE','MAIN union not each observation; D98contexts/15events/18obs'),
  ('BUFFER_APPROXIMATION','High-resolution area approximation converges; exact distance decides proximity'),('SCI_UNIFORM_REFERENCE','SCI relative to area shares, not actual uniform accident assumption/risk'),
  ('SPARSE_SUBGROUP','B first-party subgroups N1/4,2/2,8/3; largeSCI sparse'),('METRIC_YEAR_REVERSAL','Counts, shares, SCI and yearly directions may differ'),
  ('SUBGROUP_DENOMINATOR','Each SCI denominator must match same-year/time/first-party subgroup'),('TEXT_UNCERTIFIED','Location text nonempty755 but reliable road-name identity not established')])])
 table(D6/'final_research_limitation_registry.csv',pd.concat([lim,extra],ignore_index=True))
 # Direct answers: actual recomputed result statements, not intended findings.
 answers=[
 ('歧義候選組成','10m原610歧義中具名>=2為328、一具名加無名245、單具名28、僅無名9；多家族568/643/656、平行104/364/464、grade69/124/170原因可重疊。','F10'),
 ('歧義仍有接近資訊','逐里original_ambiguous_near可加總MAIN：接近性不是可靠歸屬；原分類不改。','F10'),
 ('唯一與接近性差別','唯一33/10/1要求較保守互斥；接近163/208/232只問是否在原道路／原Node搜索範圍，不排除競爭候選。','F10'),
 ('七里件數占比','七里MAIN原分母75/153/115/98/40/102/172，三距離近16/9/51/24/7/15/41、21/23/60/30/8/16/50、23/28/67/32/10/16/56；完整占比與SCI另表。','F10'),
 ('道路與端點可否分開','ROAD_ONLY、SURVEY_ONLY、BOTH、NEITHER互斥另UNKNOWN；BOTH只算一次；原I/O/U不同分類。','F10'),
 ('候選集合資訊','L非空全目標、U至少一目標；無名及同家族非選定區段保留，僅候選資格不是真實事故上下界。','F10'),
 ('逐觀測與MAIN','依原邊IDs及原兩端sites交集；A/B/C1一致，D有差異，不能用MAIN套每一來源。','F08'),
 ('龍門影響多少','同年同窗98列差異涉及15不重複事故18觀測；全部事件情境1160列/41事故/24觀測；相應車種35列/12事故/12觀測。','F08'),
 ('面積','210個village/scope/radius面積定義，保存原面、道路、端點、重疊、聯集與界外，非2*r*L。','F10'),
 ('SCI資格','755事件均原面域相容，全部旗標與精確距離一致；210面積收斂及630同子群SCI核對，N0留NA，無新增定位認證。','F10'),
 ('A空間差','雙連−光能near−7/+2/+5，NEITHER+85/+76/+73，各合78，差額主要非已選範圍附近。','F05'),
 ('A時段差','NEITHER T2差42/36/33最多；每千日曆觀測小時另列，不能當交通暴露率。','F05'),
 ('A車種位置差','NEITHER小型+44/+38/+34，普通機車+41/+37/+38；原I+57/+51/+50，O+28/+25/+23，完整其他/未知帶符號另表。','F05'),
 ('B晚峰機車','2025同窗第一當事人MC附近5/2三半徑一致，與較高代理9721/6037件數方向相容，但N8/3及SCI方向不同。','F06'),
 ('B小型車','AM附近0/0、1/0、1/0；PM0/0、1/0、2/0，N1/4與2/2，零與稀疏限制，不強結論。','F06'),
 ('B全里反向','全里全部車種AM4/15、PM11/5；第一當事人AM小型1/4、PM小型2/2、PMMC8/3，原反向及未知均留。','F06'),
 ('B面積及SCI','恆安面積占比7.856/12.493/16.475%，行仁3.814/6.126/8.213%；MC SCI約7.956/17.480、5.003/10.882、3.794/8.118，與件數方向相反。','F06'),
 ('C1件數占比','古莊近15/16/16多於龍泉7/8/10，但龍泉兩年占比17.5/20/25%高於古莊14.706/15.686/15.686%，原母體40對102。','F07'),
 ('C1年度','2024同日代理near1/7、1/8、2/8；2025near6/8、7/8、8/8。30m占比2024LQ11.1<GZ17.0%，2025LQ36.4>GZ14.5%。76日效果不可隔離。','F07'),
 ('C1與宏觀銜接','環境MR/JF等差與事故件數、組成、SCI有限補充，非單一MR機制或全里暴露控制；Mixed Evidence保持。','F07'),
 ('D範圍','同172事故MAIN41/50/56、STRICT35/45/51；24/16觀測、702.259/513.837m及逐來源範圍不同，不能相加或稱控制組。','F08'),
 ('四類互補','A全里差位置、B來源活動差、C1共享來源環境/尺度、D近擬合參考互補，不能合效果估計。','F09'),
 ('跨半徑一致','A差額主要NEITHER、B晚峰MC附近5/2及SCI恆安較低、C1兩年古莊件數較高但龍泉占比較高，僅巢狀情境一致。','F05/F06/F07'),
 ('尺度年度敏感','A附近差變號；小型車隨半徑；C1年度占比及2025SCI、B件數與SCI方向差異；完整敏感度另表。','F05/F06/F07'),
 ('稀疏限制','B相應子群N8/3、1/4、2/2，零或少數一件大幅改SCI；原翠山6件亦不可當低風險。','F03/F06'),
 ('資訊是否改善','從唯一道路配對無資格延伸為具名空間接近性、逐觀測及同子群面積集中描述；CRS/精度/方向/可靠道路資格未提高。','F10'),
 ('三層銜接','宏觀456為條件關聯核心；士林4提供模型界限及Mixed；新7局部探索補充，不合11交通樣本或說已解釋士林差。','F09'),
 ('核心發現','保留宏觀完整不同模型目標、原四里、A非附近差、B件數與SCI反向尺度、C1年度/尺度、D逐觀測及不可升格限制。','F01-F10'),
 ('仍不可回答','真實道路/同向/全涉及、全年暴露、個人風險、交通因果或殘差因果、工程減量效果。','F10'),
 ('研究範圍完成否','完成本次最後有限探索與驗證後停止；未知接受為最終限制，不再擴站、改門檻或自行正式封存。','F10')]
 table(D6/'final_research_question_answers.csv',[dict(question_number=i+1,question=q,answer=a,evidence_ids=f,from_actual_saved_results=True) for i,(q,a,f) in enumerate(answers)])
 rcp(D6,20,[D6/'final_revised_evidence_registry.csv',D6/'original_to_revised_finding_crosswalk.csv',D6/'final_research_question_answers.csv'],'Full19-section narrative and final figures')
 print('RCP18-20 complete')
if __name__=='__main__':main()
