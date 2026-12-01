"""Local parameter-free audit, partial-identification and feasibility evidence."""
from pathlib import Path
import sys,json,itertools,hashlib,math
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'data/code'))
import unit53a_land_use_audit_support as a
OUT=a.OUT;read=a.read;save=a.save;CORE=a.CORE
SOURCES={
'taipei_planning':{'title':'臺北市都市計畫主要及細部計畫','publisher':'臺北市都市發展局','url':'https://data.taipei/dataset/detail?id=3bab0a01-7936-4218-8cb5-f74dfcb43dda','reference_date':'2025-01內容說明；資源2026-04-09，法定生效日未證實','coverage':'全市主計畫3840面；原細計15518面','format':'SHP無PRJ','cost':'免費','license':'政府資料開放授權條款1.0','research_use':'允許附來源；Grade B測量限制保留','redistribution':'OGL1允許條件使用；本次原檔只存ignored temp','access':'既有Unit1.4證據包重用，非新取得','actual_pilot':'主計畫全市簡單覆蓋；最多36里語義試驗','time_compatibility':'非兩年歷史重建'},
'national_park':{'title':'陽明山國家公園第4次通盤檢討範圍及分區','publisher':'內政部國家公園署／陽明山國家公園管理處','url':'https://data.gov.tw/dataset/174421','reference_date':'2022-02-16核定／2022-04-08公告；XML2022-10-14','coverage':'完整公園範圍1面及27分區；與臺北固定界實際相交','format':'ZIP內RAR內SHP，XML明列3826','cost':'免費','license':'政府資料開放授權條款1.0，官方目錄連結TGOS','research_use':'本地研究具官方開放依據','redistribution':'本次不將原始圖資加入正式交付','access':'2026-12-01臺北時間實際取得','actual_pilot':'一次全市範圍覆蓋與分區語義診斷','time_compatibility':'第4次通盤檢討，非2024/25逐年觀測；另法定制度'},
'cadastral':{'title':'臺北市土地使用分區地號資料','publisher':'臺北市都市發展局','url':'https://data.gov.tw/dataset/145623','reference_date':'metadata2026-10-13；半年更新，個別生效時間不明','coverage':'地段地號屬性；未取得相容同期全市地籍面','format':'CSV地號，非面幾何','cost':'屬性免費；同期地籍圖取得條件未驗證','license':'屬性OGL1；地籍幾何另議','research_use':'不能以CSV直接計里內面積','redistribution':'地籍圖未取得，不推定授權','access':'metadata only','actual_pilot':'Not executed；缺同期面與key/多分區規則','time_compatibility':'地籍異動及時點配對未解'},
'actual_land_use':{'title':'國土利用現況調查成果數值資料／WFS','publisher':'內政部國土測繪中心','url':'https://www.nlsc.gov.tw/cp.aspx?n=16732','reference_date':'114年度第2批2026-01-13公告；臺北僅部分地區，2026-02-06供應','coverage':'全國產品；456里調查年與面圖涵蓋未逐片核驗','format':'詳細SHP／需申請WFS；開放CSV僅統計','cost':'免費圖台/WMS不等於免費向量；學術短期服務需申請；SHP首次非加值每幅150元（總幅數/最終報價待確認）','license':'WFS/API申請條件及成果再散布限制須逐項確認；不套用一般網站OGL到受管制向量','research_use':'學術短期申請管道存在，尚未獲核准','redistribution':'未確認，原圖不得加入公開Git','access':'Blocked：未授權申請/購買；無可直接取得之本研究向量','actual_pilot':'Not executed，並非GIS Pass','time_compatibility':'都市約2年更新、森林約5年；每面影像/調查/製作年待檔案確認'}}

def bounds(L,U,labels,model,variant):
 rows=[];pairs=[(0,1),(0,2),(1,2)] if model=='primary' else [(1,0)]
 for j,cat in enumerate(CORE):
  for g,h in pairs:
   x=labels==g;y=labels==h;lo=L[x,j].mean()-U[y,j].mean();hi=U[x,j].mean()-L[y,j].mean()
   rows.append({'model':model,'variable':cat+'_observed_share','comparison':f'{g}-{h}','variant':variant,'n_a':int(x.sum()),'n_b':int(y.sum()),'lower_bound':lo,'upper_bound':hi,'width':hi-lo,'direction_identifiable':lo>0 or hi<0,'conditional_not_CI':True})
 return rows

def build_bounds(root=ROOT):
 f=pd.read_csv(root/OUT/'village_uncertainty_audit.csv',dtype={'village_id':str});p=pd.read_csv(root/OUT/'limited_pilot_village_results.csv',dtype={'village_id':str});assert f.village_id.tolist()==p.village_id.tolist()
 A=f.fixed_village_area_m2.to_numpy();Q=f.uncertain_union_area_m2.to_numpy();I=f[[c+'_identified_area_m2' for c in CORE]].to_numpy();L=I/A[:,None];U=np.minimum(1,L+Q[:,None]/A[:,None]);G=p.conditional_verified_gain_m2.to_numpy()
 gain=np.column_stack([p.get('gain_'+c+'_m2',pd.Series(np.zeros(456))).to_numpy() for c in CORE]);Lc=(I+gain)/A[:,None];Uc=np.minimum(1,Lc+(Q-G)[:,None]/A[:,None]);assert (Lc>=L-1e-10).all() and (Uc<=U+1e-10).all();assert np.max(abs(Lc[~p.detailed_pilot]-L[~p.detailed_pilot]))==0
 per=[]
 for j,c in enumerate(CORE):
  for i in range(456):per.append({'village_id':f.village_id[i],'category':c,'pilot':bool(p.detailed_pilot[i]),'original_I_m2':I[i,j],'original_Q_m2':Q[i],'candidate_I_m2':I[i,j]+gain[i,j],'candidate_Q_specific_m2':Q[i]-G[i],'L':L[i,j],'U':U[i,j],'candidate_L':Lc[i,j],'candidate_U':Uc[i,j],'information_status':'conditional_exact_main_mapping' if p.detailed_pilot[i] else 'untested_original_preserved'})
 pd.DataFrame(per).to_csv(root/OUT/'feature_specific_uncertainty_and_bounds.csv',index=False,lineterminator='\n')
 originals=[];candidates=[];scenarios=[];thresholds=[]
 for model,col in [('primary','primary_label'),('comparison','comparison_label')]:
  labels=f[col].to_numpy();old=bounds(L,U,labels,model,'original');new=bounds(Lc,Uc,labels,model,'limited_conditional_pilot_untested_kept');originals+=old;candidates+=new
  for row,ref in zip(new,old):row.update({'original_lower_bound':ref['lower_bound'],'original_upper_bound':ref['upper_bound'],'original_width':ref['width'],'width_reduction':ref['width']-row['width'],'relative_width_reduction':1-row['width']/ref['width'],'not_full_city_reclassification':True})
  for reduction in [.1,.25,.5,.75,.9,1.0]:
   Us=np.minimum(1,L+(1-reduction)*Q[:,None]/A[:,None])
   for row in bounds(L,Us,labels,model,'hypothetical_Q_exclusion_I_unchanged'):row['Q_reduction']=reduction;row['achievability_verified']=False;scenarios.append(row)
  for row in old:
   j=CORE.index(row['variable'].removesuffix('_observed_share'));g,h=map(int,row['comparison'].split('-'));delta=L[labels==g,j].mean()-L[labels==h,j].mean();qmean=(Q/A)[labels==(h if delta>0 else g)].mean();critical=1-abs(delta)/qmean if qmean>0 else None
   thresholds.append({'model':model,'variable':row['variable'],'comparison':row['comparison'],'observed_delta':delta,'Q_reduction_must_exceed':max(0,critical) if critical is not None and delta!=0 else None,'direction':'positive' if delta>0 else 'negative' if delta<0 else 'none','assumptions':'I unchanged, uniformly remove target-admissible Q, no saturation for original I+Q<=A; not adoption target','no_achievable_gain_claim':True})
 oldfile=pd.read_csv(root/'finding/assets/taipei_land_use_transportation_facilities_comparison/zoning_pairwise_identification_bounds.csv');orig=pd.DataFrame(originals)
 for row in originals:
  z=oldfile[(oldfile.model_role==row['model'])&(oldfile.variable==row['variable'])&(oldfile.comparison==row['comparison'])].iloc[0];assert abs(z.lower_bound-row['lower_bound'])<1e-12 and abs(z.upper_bound-row['upper_bound'])<1e-12
 orig.to_csv(root/OUT/'original_twenty_bounds_reconciliation.csv',index=False,lineterminator='\n');pd.DataFrame(candidates).to_csv(root/OUT/'candidate_identification_bounds.csv',index=False,lineterminator='\n');pd.DataFrame(scenarios).to_csv(root/OUT/'identification_improvement_scenarios.csv',index=False,lineterminator='\n');save(root,'direction_identification_thresholds.json',thresholds)
 save(root,'feature_specific_uncertainty_contract.json',{'admissible_sets':'On verified selected main unique category a: singleton{category}; original Q outside verified main includingpark: all original categories remain admissible. No naming-based exclusion. All untested villages keeporiginalL/U.','I_star':'I+verified_target_area','Q_specific':'Q-verified_all_unambiguous_categories; mapped otherrecognized classes exclude all five targets only conditionally','bounds':'L*=I*/A,U*=min(1,L*+Q*/A); information nested under exact coarse category/time assumptions','national_park_admissible_original_five':'unresolved; separatelegalregime cannotexclude automatically','pilot_n':int(p.detailed_pilot.sum()),'original_direction_n':sum(r['direction_identifiable'] for r in originals),'conditional_pilot_direction_n':sum(r['direction_identifiable'] for r in candidates),'scenario':'10/25/50/75/90/100% Q exclusion with I fixed, hypothetical not achieved','bounds_SMD':False})
 return f,p

def build_sources(root=ROOT):
 save(root,'candidate_source_registry.json',SOURCES)
 logs=[]
 for n in ['acquisition_log.json','candidate_acquisition_log.json']:
  logs+=a.gate.read(root/a.TEMP/'source_metadata'/n)
 for row in logs:
  if 'file' in row:
   row['file']=row['file'].replace('\\','/');q=root/row['file'];assert a.gate.sha(q)==row['sha256']
   if 'national_park' not in row['file'] and 'park_' not in row['file']:row['license_basis_correction']='Public official metadata/document only; NPS open-catalog license does not apply to NLSC restricted vectors.'
 for q in [root/a.TEMP/'source_metadata/actual_use_fees.pdf']:
  logs.append({'file':q.relative_to(root).as_posix(),'sha256':a.gate.sha(q),'bytes':q.stat().st_size,'url':'https://law.moj.gov.tw/LawClass/LawGetFile.ashx?FileId=0000400574&lan=C','status':200,'retrieved_date_Taipei':'2026-12-01','license_basis':'Official published fee document, no data purchase'})
 save(root,'candidate_download_manifest.json',{'files':logs,'main_reuse':read(root,'source_reuse_provenance.json'),'raw_Git':False,'download_at_runtime_notebook':False})
 variables=[('actual_use_commercial_share',['0501'],'商業活動用地，非商業分區'),('actual_use_pure_residential_share',['0502'],'純住宅，不將混合住宅全算純住宅'),('actual_use_mixed_residential_share',['0503'],'住宅占50%以上之混合使用住宅，非全樓層比例'),('actual_use_manufacturing_share',['0504'],'製造業利用，非所有法定工業'),('actual_use_transport_share',['03'],'交通使用，非VKT'),('actual_use_school_share',['0602'],'學校用地，非學生或暴露'),('actual_use_park_green_square_share',['0702'],'公園綠地廣場，非所有森林'),('actual_use_forest_share',['02'],'森林另列，不能直接當都市公園')]
 save(root,'candidate_actual_land_use_variable_registry.json',{'source_classification_url':'https://www.nlsc.gov.tw/NLSC_Content.aspx?n=11987&s=336098&sms=11699','downloaded_classification_PDF_SHA':a.gate.sha(root/a.TEMP/'source_metadata/actual_use_classes.pdf'),'variables':[{'variable':n,'official_prefixes':codes,'denominator':'fixed original village area; require complete/certified nonoverlappingpolygoncoverage','research_value':note,'feasibility':'conditional; no actual vector acquired','namespace':'actual_use_* distinctfromB2','unit':'fraction','NA':'unverifiedcoverage/year or denominator nonpositive -> NA, never zero'} for n,codes,note in variables]})
 save(root,'actual_land_use_source_assessment.json',{'source':SOURCES['actual_land_use'],'annual_bulletin':'https://www.nlsc.gov.tw/NLSC_Content.aspx?n=11987&s=336098&sms=11699','classifications':'official downloaded third-level list; eight candidate aggregations documented, not adopted','citywide_survey_year_distribution':None,'reason':'114batch2announcement includes onlypartialTaipei; annualbulletin year noteachpolygonimage/surveydate','known_size':'SHP not acquired; actual recordcount/bytes NA','pilot_status':'Blocked','pilot_reason':'No direct free lawful detailedvectoridentified; WFS/API academicapplication not submitted; SHP paid acquisition excluded','no_year_map_fabricated':True})
 save(root,'actual_land_use_acquisition_requirements.json',{'preferred':'Confirm academic short-term WFS/API scope and offline retention/reproduction/derived-table/publication rights with NLSC before any application','official_service':'https://www.nlsc.gov.tw/cp.aspx?n=16732','official_purchase':'https://whgis-nlsc.moi.gov.tw','scope':'All original456Taipei villages; matching1:5000sheets; nearest confirmed2024/2025 observation; requesteachpolygonreferenceimage/survey/productiondate and fullclasslegend; 114batch2alone insufficient','fee_reference':'https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0060114','noncommercial_first_fee_per_sheet_TWD':150,'fee_note':'PublishedfeeandofficialFAQ; fullTaipeisheetcount/finalquote notverified; school50%reduction requireseligibilityreview, notautomaticallyfree','free_route':'Academic short-term WFS/API service application potentiallyfree; approval/licenserestrictions pending','purchased':False,'application_submitted':False,'student_action':'Decide whethertoaskinstitution/NLSCaboutacademicserviceandcompatibleyear/scope/rights; noapplicationauthorizedbythisunit','student_data_needed':True})
 save(root,'land_use_mix_feasibility.json',{'status':'Conditional, actual vector unavailable','formula':'H=-sum(p_j ln p_j)/ln J; 0ln0=0; fixed J=9 officiallevel1classes01..09;J>1','full_village_contract':'mutuallyexclusive exhaustivecategoryareas/fixedA; identifiedsum=A withingeometrytolerance; unknown/missingcoverage -> fullH NA, no renormalization','built_environment_alternative':'separate predeclared subset and own denominator/J; conditional built-mix differentestimand; do not use entireforestasurbanpark','classification_granularity':'Keepfixedlevelacrossvillages/year; noJ=observedpresentclasscount','temporal':'Require observedyearcoverage; mixeddate fieldflagretained','entropy_zero':'oneclass ->0','entropy_one':'all9equal ->1','cannot_infer':'activitymix byfloorarea, daytimepopulation, trafficexposure orcausality'})
 save(root,'cadastral_zoning_feasibility.json',{'source':SOURCES['cadastral'],'verdict':'Current limitedbenefit relativetohighcost; do notstartcityparcelreconstruction','missing':['same-datepublicparcelpolygons','stableparcelkeysincludingmother/subnumber','multiplezoningintersectionrules','temporalalignmentandredistributionrights'],'GIS_pilot':'Not executed','actual_gain_m2':None,'reason':'AttributeCSVcannotproduceunionarea; not used asTier1'})

def decision(root=ROOT):
 evidence=read(root,'option_b_improvement_evidence.json');baseline=read(root,'baseline_coverage_reconciliation.json')
 scores={'A':{'quality':2,'relevance':3,'newinformation':0,'feasibility':5},'B':{'quality':None,'relevance':3,'newinformation':None,'feasibility':2},'C':{'quality':None,'relevance':4,'newinformation':4,'feasibility':None},'B+C':{'quality':None,'relevance':4,'newinformation':4,'feasibility':None}}
 why={'A':'已知B2面積加權覆蓋低、界限方向未辨識；保留已執行研究且無新增工程成本','B':'36里條件試驗不能代表全市語義品質；國家公園異制，不能將幾何大面積當原變數改善；有限主計試驗可作證據','C':'實際利用與研究問句契合且不同於法定分區；未取得向量/逐片年份/使用授權，品質與成本未知','B+C':'概念互補但須分欄；成本與資訊有重疊，不能直接加總；雙來源限制尚未解'}
 rows=[];weights=read(root,'unit53a_feasibility_protocol.json')['scoring']['sensitivity_weights'];dims=['quality','relevance','newinformation','feasibility']
 for i,w in enumerate(weights):
  for option,s in scores.items():
   known=sum(w[j]*s[d] for j,d in enumerate(dims) if s[d] is not None);missing=sum(w[j] for j,d in enumerate(dims) if s[d] is None)
   rows.append({'scenario':i,'weights':w,'option':option,'complete_score':known if missing==0 else None,'unknown_score_weight':missing,'mathematical_range_not_estimated_value':[known,known+5*missing],'rank':None,'conclusion':'A可保留；B限條件試驗；C/B+C待取得及年份授權，不能靠總分通過必要條件'})
 save(root,'land_use_cost_benefit_assessment.json',{'weights_frozen_before_pilot':True,'dimensions':dims,'scores':scores,'justifications':why,'scale':'0..5, highfeasibility=lowcost; missingNA neverfilled3','score_not_empirical_statistic':True,'noncompensatory_status':{'A':'Pass within known originalqualifiedscope','B':'Conditional: fullcitysemanticpriority/time notverified','C':'Blocked acquisition/time/fullcoverage/license','B+C':'Blocked C plusBconditions'},'workload':{'A':'低；保留既有證據及限制，無新資料工程','B':'中至高；已完成兩候選簡單覆蓋和<=36里；正式全市分類/字典/面積/驗證/教師組員審查另待決策','C':'未知至高；取得授權、逐片年/向量、分類/幾何/面積/完整性、獨立驗證及審查；不得虛構工時','B+C':'高且依C取得；共用地理/驗證可重用，不可將兩成本或分數直接相加'},'measured_pilot_seconds':evidence['runtime_seconds'],'formal_development_hours':None,'incremental_cash_spent_TWD':0,'fullcity_quality_estimate':None})
 save(root,'land_use_decision_sensitivity.json',{'rows':rows,'ranking_complete_options_only':False,'reason':'Only A complete; missingrestrictedsourcequality/cost cannot be compensated by researchvalue','all_weight_scenarios_same_access_condition':True,'not_statistical_significance':True})
 save(root,'chapter5_chapter6_research_value.json',{'Chapter5':'A保留原有條件描述；B若相容資訊確立可縮小測量界限，不能保證增加群差；C另列實際利用，避免混同規劃；不改名稱/labels','Chapter6':'C實際土地利用可能比法定分區更貼近日常活動背景，但非暴露量；B提供管制背景，互補。逐片年份、組成資料、未知範圍/空間相依及模型契約仍須另議','not_executed':True,'no_result_selection':True})
 recommendation={'decision':'Pending additional information; keep OptionA formalbaseline now','reason':'先保留原B2與5.3限制，主計詳細試驗僅有限條件資訊；大面積國家公園補充屬不同制度；C有學術服務管道但未取得向量、年份及權利','support':{'baseline':baseline['area_weighted_coverage'],'pilot_gain_m2':evidence['Tier1_conditional_verified_pilot_m2'],'geometric_union_m2':evidence['Tier2_union_geometric_m2']},'counter':'現況利用有新增資訊潛力；主要計畫少量相容補充不等於毫無價值，不將未採用解讀為失敗','recommend_B':'不建議直接啟動全市正式重建；先共同審查條件語義和實測增益','recommend_C':'學生若願意先確認學術短期服務、2024/25逐片涵蓋與研究再現/發布權；不代申請','recommend_BplusC':'待兩來源必要條件滿足才考慮概念互補，不混分母/分類','exit':'若向量/年份/權利不適合或新增資訊不值得成本，維持A並停止擴充；5.4另授權','pending':['是否接受5.3A技術及限制','是否願意向NLSC詢問學術服務及2024/25範圍','是否繼續B/C可行性補件或保留A；非正式採用核准'],'formal_B_approved':False,'formal_C_approved':False,'student_final_decision':'Pending'}
 save(root,'land_use_final_recommendation.json',recommendation)
 save(root,'land_use_decision_handoff.json',{'problem':'原分區未知面積大；法律規劃與實際利用不同，需按證據選擴充是否值得','baseline':baseline,'evidence':evidence,'recommendation':recommendation,'required_data':read(root,'actual_land_use_acquisition_requirements.json'),'future_work_categories_only':['取得來源與權利及逐片年份','若另核准再設計正式分類/面積/驗證','教師與全組研究審查'],'formal_execution_plan_created':False,'unit53b_execution_authorized':False,'unit53c_execution_authorized':False,'unit54_execution_authorized':False,'chapter6_execution_authorized':False,'model_refit':0,'GMM_role':'OptionC diagnostics only','Finding01_04':'preserved approved','Finding05':'preserved candidate'})

def summaries(root=ROOT):
 result={}
 for file in ['village_uncertainty_audit.csv','limited_pilot_village_results.csv','feature_specific_uncertainty_and_bounds.csv','candidate_identification_bounds.csv','identification_improvement_scenarios.csv']:
  df=pd.read_csv(root/OUT/file,dtype={'village_id':str});rows=[]
  for c in df:
   s=df[c];valid=s.dropna();rec={'variable':c,'dtype':str(s.dtype),'N':len(s),'validN':len(valid),'missing':int(s.isna().sum())}
   if pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s) and c not in ['primary_label','comparison_label'] and not c.endswith('_code'):rec.update({'mean':valid.mean(),'min':valid.min(),'Q1':valid.quantile(.25),'median':valid.median(),'Q3':valid.quantile(.75),'max':valid.max(),'SD_ddof1':valid.std(ddof=1)})
   else:
    counts=valid.astype(str).value_counts().head(10).to_dict();rec.update({'category_top10':counts,'percentage_valid':{k:100*v/len(valid) for k,v in counts.items()} if len(valid) else {},'category_denominator':len(valid),'unique':int(valid.nunique())})
   rows.append(rec)
  result[file]={'rows':len(df),'variables':rows}
 save(root,'analysis_variable_summary.json',result)

def run(root=ROOT):
 a.gate.authorize(root);build_bounds(root);build_sources(root);decision(root);summaries(root)
if __name__=='__main__':run()
