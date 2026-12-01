"""Concrete final review package after all three technical gates. STOP afterward."""
from pathlib import Path
import sys,json,re,platform,importlib,ast
import numpy as np,pandas as pd
import taipei_chapter5_execution_control as c
import taipei_chapter5_batch_support as s
import taipei_chapter5_delivery as dl
import taipei_chapter5_integration as integration
R=c.ROOT;M=R/c.MASTER
REPORT=R/'report/taipei-chapter5-overnight-completion.md'
def tables_and_answers():
 D54=R/c.ASSETS[54];D55=R/c.ASSETS[55];D56=R/c.ASSETS[56]
 stats=s.readcsv(D54/'descriptive_statistics.csv');agg=s.readcsv(D54/'group_aggregates.csv');effects=s.readcsv(D56/'all_seventy_six_comparisons.csv');sen=s.readcsv(D55/'sensitivity_effect_sizes.csv');claim=s.readcsv(D55/'claim_robustness_assessment.csv');matrix=s.readcsv(D56/'integrated_nineteen_variable_matrix.csv');h=s.readcsv(D56/'hypothesis_integrated_evidence.csv');cards=c.read(D56/'integrated_cluster_research_cards.json');decisions=c.read(D56/'chapter6_research_design_handoff.json');summaries=[]
 for u in [54,55,56]:
  x=c.read(R/c.ASSETS[u]/'notebook_execution_validation.json');g=c.read(R/c.ASSETS[u]/'technical_acceptance_gate.json');summaries.append({'Unit':f'5.{str(u)[1]}','status':'completed','gate_pass':len(g['criteria']),'code_cells':x['code_cells'],'embedded_PNG':x['embedded_PNG'],'errors':x['errors'],'fit_calls':0,'human_acceptance':'Pending'})
 t={};t[1]=pd.DataFrame(summaries)
 t[2]=stats[stats.model.eq('primary')][['cluster','variable','n','mean','median','sd']]
 t[3]=agg[['model','cluster','village_n','village_share','accident_sum','accident_share','injuries_sum','injuries_share','injuries_valid_accident_sum','area_km2_sum','area_share','aggregate_injuries_per_valid_accident','aggregate_annual_accidents_per_km2','equal_village_mean_density']]
 t[4]=effects[effects.variable.isin(c.C4)][['model','variable','comparison','mean_difference','median_difference','signed_smd','histogram_overlap']]
 inv=s.readcsv(D55/'experiment_inventory.csv');rows=[]
 for fam,x in inv.groupby('family',sort=False):
  z=sen[sen.family.eq(fam)];rows.append({'family':fam,'planned_registry_rows':len(x),'completed_rows':int(x.status.isin(['completed','completed_diagnostic']).sum()),'blocked':int(x.status.eq('blocked').sum()),'expanded_cases':int(x.case_count.sum()),'effect_rows':len(z),'defined_effects':int(z.signed_smd.notna().sum()),'NA_effects':int(z.signed_smd.isna().sum()),'max_abs_delta_smd':z.delta_smd.abs().max() if len(z) else None,'interpretation':'相依規格／診斷覆蓋；非獨立試驗成功率'})
 t[5]=pd.DataFrame(rows)
 t[6]=claim[claim.claim.ne('H')][['claim','model','variable','comparison','baseline_smd','status','max_global_abs_delta_smd','LODO_influential_district','within_support_districts','within_same_direction','within_opposite_direction','within_warning']]
 # H comprises every comparison; keep its aggregate overlap range explicit without pretending trials.
 overlap=effects.groupby('model').histogram_overlap.agg(['min','max']);t[6]=pd.concat([t[6],pd.DataFrame([{'claim':'H','model':m,'variable':'all19','comparison':'all fixed pairs','status':f'基準histogram overlap {row["min"]:.6f}–{row["max"]:.6f}; ECDF與區內異質另表','within_warning':'重疊不是posterior或分類錯誤機率'} for m,row in overlap.iterrows()])],ignore_index=True)
 t[7]=matrix[['variable','evidence_role','unit','valid_city_N','city_mean','city_median','C0_N','C0_mean','C0_median','C1_N','C1_mean','C1_median','C2_N','C2_mean','C2_median','0-1_SMD','0-2_SMD','1-2_SMD','quality_limit']]
 cardrows=[]
 for card in cards['primary_cards']:
  g=card['original_A8_profile'];row={'cluster':card['original_label'],'name':card['approved_name_zh'],'N':g['count'],'A8_raw_mean_percent':json.dumps([round(v*100,3) for v in g['equal_village_mean']]),'A8_smoothed_mean_percent':json.dumps([round(v*100,3) for v in g['smoothed_mean']]),'A8_weighted_percent':json.dumps([round(v*100,3) for v in g['weighted_ratio']]),'median_assignment_stability':card['original_reliability']['stability']['median'],'mean_reference_silhouette':card['original_reliability']['silhouette']['mean'],'external19':'完整mean/median/N/SD與76比較見表7及機器卡','burden_aggregate_accidents':card['burden_aggregate']['accident_sum'],'burden_aggregate_injuries':card['burden_aggregate']['injuries_sum'],'counter':'重疊、區內異質、B2方向未辨識、C同來源；原名稱不改'};cardrows.append(row)
 t[8]=pd.DataFrame(cardrows)
 t[9]=pd.DataFrame([{'model':'A-M03-K3','purpose':'八事故比例多面向描述壓縮','groups':'原0/1/2=161/132/163','environment':'群2人口較密；群0年齡較年輕；群1major較高','burden':'群1等里事故／受傷／年化密度mean較高','limits':'低分離／重疊／區內異質；無同模型年度驗證','replacement':'保持主模型'}, {'model':'A-M04-K2','purpose':'區塊等權下路口導向對照','groups':'低原0=177／高原1=279','environment':'高1人口／道路／號誌／行穿較高，major較低','burden':'高1等里事故較低、年化密度較高；群總量不同','limits':'同一456里，非獨立樣本；Pooled A-M04不等於RouteB B-M04','replacement':'只作目的不同對照'}])
 t[10]=h;t[11]=s.readcsv(D56/'research_finding_status_registry.csv');t[12]=pd.DataFrame({'number':range(1,11),'major_limit':integration.TEN_LIMITS});t[13]=pd.DataFrame({'decision_number':range(1,len(decisions['student_method_decisions'])+1),'student_decision':decisions['student_method_decisions'],'status':'Pending; no Chapter6 execution'})
 t[14]=pd.DataFrame([{'status':k,'result':v} for k,v in {'Unit54/55/56 technical completion':'True/True/True','Gates54/55/56':'15/22/25 Pass','Chapter5 final human approval':'False;Pending','Finding01–04':'Existing approved scopes preserved','Finding05/06':'Qualified final candidates;approvedFalse','GMM':'OptionC diagnostic;externalFalse','Formal B2/B/C enhancement':'OriginalB2 retained;B/CFalse','Landuse new acquisition/application/payment':'Not executed','Chapter6 design/method/inference/execution':'False/False/False/False','TrackB Chapter6–9 actual research':'Not executed','Model/Scaler/prior fit calls':'0','Git stage/commit/push/fetch/pull/reset':'Not performed','ModeA vs FullModeB':'ModeA;FullModeB/crossmachine unverified'}.items()])
 primary=stats[stats.model.eq('primary')];eC=effects[effects.model.eq('primary')&effects.variable.isin(c.C4)];a=agg[agg.model.eq('primary')]
 def means(v):return '／'.join(f'{x:.3f}' for x in primary[primary.variable.eq(v)].sort_values('cluster')['mean'])
 def maxdelta(fam,vars=None):
  x=sen[sen.family.eq(fam)];x=x if vars is None else x[x.variable.isin(vars)];return float(x.delta_smd.abs().max())
 lodo=s.readcsv(D55/'leave_one_district_out_summary.csv');influ=lodo.influential_district.value_counts();influ_text='、'.join(f'{k}（{v}組）' for k,v in influ.items())
 al=c.read(D55/'S1_alignment_verification.json')['alignments'];altext='；'.join(f"{x['model']}/{x['experiment'].split('__')[-1]}={x['agreement']:.3%}" for x in al)
 answers=[
 f'群1（追撞偏高、路口比例偏低型）最高；原0/1/2每里平均事故={means(c.C4[0])}件，中位與完整分布見表2。',
 f'群1觀測事故總量16,953件；群0=15,574、群2=11,685。各群里數不同，不能只看總量解釋典型里。',
 f'群1受傷觀測總數22,786人次、每里平均172.621；群0=20,417、群2=15,460。觀測加總不是完整獨立傷者人數，來源限制保留。',
 f'每有效事故受傷等里mean原0/1/2={means(c.C4[2])}；主SMD約−0.199／−0.044／+0.171，差較有限、重疊高；不是嚴重度或顯著性證明。',
 f'等里年化面積密度mean群1最高：原0/1/2={means(c.C4[3])}件/年/km²。若用群總事故/(2×群總面積)，群0=99.823反高於群1=93.802；兩者estimand不同，均非暴露風險。',
 '會。群1典型里負擔較高且總量亦最高，但群面積聚合年化密度排序為0>1>2，等里密度平均為1>2>0；面積與里數異質必須揭露。',
 f'四可靠性規格全76對比最大|ΔSMD|={maxdelta("classification_reliability"):.6f}；未因此宣稱個別分類正確。每模型自己的原指標／flags及完整保留率見5.5。',
 f'T5/T10用最小A1有效分母，原固定樣本453/450已核對；全19最大|ΔSMD|={maxdelta("low_count"):.6f}，四C最大{maxdelta("low_count",c.C4):.6f}。有限規格未顯示低分母里主導全市差，不能證明任何低事故數都無影響。',
 '影響依變數與比較不同；76組各自最大LODO影響區的計數為'+influ_text+'。這是描述覆蓋，不是獨立顯著性；完整每區delta及範圍均保存。',
 '有部分延續與部分異質：major指定0−1/1−2在7/7與8/8支持區同方向；群2人口相對1在8/8同向，相對0有6同/2異。道路密度0−2為4同/4異、1−2為3同/5異。每群N≥5；N支持與零SD的SMD未定義分開。',
 f'使用既有S1_assignment/S1_fixed_refit，分開原labels＋替代C、替代labels＋原量測、聯合；全家族最大|ΔSMD|={maxdelta("spatial_matching"):.6f}。保存labels一致比例：{altext}；沒有新fit或重新對齊。',
 f'只排除明確True10件，Unknown418保留，44,212→44,202；四C全16比較最大|ΔSMD|={maxdelta("R20"):.6f}。這不代表移除所有潛在R20的效果。',
 f'19變數原P1/P99保留平手的全76比較最大|ΔSMD|={maxdelta("extreme_values"):.6f}；方向與原均差／中位差各自保存。未顯示這個有限排除規格完全改變主要全市差，不能宣稱沒有極端值影響；未永久剔除或Winsorize。',
 f'會改變觀測樣本與差異：50/70/80/90門檻最大|ΔSMD|={maxdelta("zoning_coverage"):.6f}，有5個兩端|SMD|≥.1的反向情境。原／保留樣本L/U完整，不以篩選較大差當改善，95/99只品質計數。',
 '相對較一致者包括群1major的兩個指定對比、群2相對1人口密度，以及群1相對2事故／受傷觀測數；全市有限規格與部分區內證據相符。仍須限定原模型、來源、分母及觀測期。',
 '完整分區差方向未辨識須維持品質受限；道路密度與面積密度負擔的共同地理敘事須降低；每事故受傷及群1/2高齡基準差有限；M03時間穩定未有同模型證據。',
 '原0側撞較高／深夜較低；原1追撞較高／路口較低；原2追撞較低／週末較高。原八欄raw、平滑、事故分母加權及中心／距離／margin見三張完整卡，未用外部結果改名或調K。',
 '有部分核心差：群2人口較密，群0高齡較低／幼年較高，群1major較高。道路密度較弱，分布重疊且區內不完全同向；不能等同三種自然都市環境型。',
 '有指定期間的部分觀測負擔差；四C、全部12＋4效果及群聚合並列。A/C同來源且數學相依，既非四次獨立驗證也非風險。',
 'M03用既有八事故特徵多面向壓縮；M04描述路口導向差並有較清楚的部分設施輪廓。兩者目的、群數、成員不同，同456里非獨立樣本；外部較大SMD不是換主模型依據。',
 '五B2受未知／敏感幾何與GradeB工作定位限制；路寬僅已註記、三NA；號誌位置非實體路口、行穿非人流；MRT2026非事故前；戶籍／OSM皆非交通暴露。',
 '群0側撞較高卻非道路／號誌最密；群1major較高而路寬median未升；群2人口較密但MRT2026覆蓋較低；M04高路口major反較低。另等里／聚合密度排序不同，保留反證不改原非方向性假說。',
 '足以提出附限制的Finding05最終候選：部分核心環境描述差，完整60環境比較、家族敏感度與反證均在；不等於學生已採用或自然類型已證實。',
 '建議保留Finding06獨立附限制候選，因負擔estimand不同於05環境背景；同時明示A/C同來源、區內密度異質、每事故受傷差弱。是否獨立、合併或延後留學生決定。',
 '目前可用八A特徵／中心／距離解釋為何如此分群，再以15B與4C說明哪些外部輪廓不同、哪些弱或受限；可靠性與反證完整，仍不足證明自然類型、獨立預測或機制。五層回答與30秒／2分鐘稿已交付。',
 '分群只作固定資訊壓縮，不能回答連續事故組成與環境的多變量條件關聯；Chapter6需另設計outcome／有效分母／空間與推論契約。此次未計任何相關矩陣或迴歸係數。',
 '須核准正式outcomes、分母／樣本／缺失、核心與補充角色、描述或推論目標、連結／分布／過度離散、面積offset非暴露、空間權重／年度敏感度、多重比較與驗證／停止規則。所有Chapter6核准旗標仍False。',
 '十主要限制見表12：有限母體、低分離／方法依賴、地理異質／空間相依、非暴露、B2方向未辨識、5.3A有限試驗、設施時點與涵蓋、A/C同源與分母、M03無同模型年度證據、ModeA／授權／人工驗收限制。']
 prompt=Path('C:/Users/user/.codex/attachments/ebb2b8c4-5454-4b51-8711-006b176c62e1/Pasted text.txt').read_text('utf8');part=prompt.split('13. Final Research Questions',1)[1];qs=re.findall(r'^([0-9]+)\.\s+([^\r\n]+)',part,re.M)[:28];assert [int(i) for i,_ in qs]==list(range(1,29));qa=pd.DataFrame([{'number':int(i),'research_question':q,'actual_answer':a} for (i,q),a in zip(qs,answers)]);return t,qa
def update_project():
 p=R/'PROJECT.md';before=p.read_bytes();snapshot=(R/'data/temp/chapter5_overnight/PROJECT_initial.md').read_bytes();assert before==snapshot,'PROJECT changed during batch; preserve user edit before adapting update'
 text=before.decode('utf8');newline='\r\n' if '\r\n' in text else '\n';replacements={
 'Current task / target variables':'Unit5.3A技術接受；5.4→Gate54→5.5→Gate55→5.6→FinalReview技術完成。固定456里／19外部變數／76比較，34事前敏感度規格、118case、fit0。三正式Notebook乾淨執行；停止等待學生最終審查。',
 'Assignment constraints':'原B2／模型／labels／名稱與Findings01–04保持；Findings05/06附限制最終候選、approved=False。GMM OptionC僅診斷；原5.3A B/C建置／新圖資／申請付款暫緩。Chapter5 final human approval Pending；Chapter6僅設計交接，執行／擬合／推論False；無Git寫入。'}
 oldrows={}
 for key,value in replacements.items():
  pat=r'(?m)^\| '+re.escape(key)+r' \|[^\r\n]*';matches=list(re.finditer(pat,text));assert matches,key;oldrows[key]=matches[0].group();text=re.sub(pat,lambda m:'| '+key+' | '+value+' |',text,count=1)
 section='''

### Chapter 5 Overnight Batch — Units5.4/5.5/5.6 Final Review, 2026-12-01

學生明示授權依序執行5.4→技術Gate54→5.5→技術Gate55→5.6→Gate56→FinalReview→STOP，單元間無需人工再核准；這不等於最終研究或教師／全組驗收已完成。已接受5.3A技術及限制，原B2保留；敏感幾何與國家公園變數僅未來候選，未新取土地來源、申請、付款或啟動5.3B/5.3C。

5.4四C及完整12＋4比較：兩年44,212件、受傷觀測58,663人次、有效受傷事故44,211件。原群1等里事故／受傷／年化面積密度mean最高；但群總事故/(2×群總面積)群0=99.823高於群1=93.802，須分開estimand。每事故受傷差較弱，A/C同事故來源，均非暴露校正風險，死亡口徑分開。

5.5原76比較全部重算一致；34事前規格展開118case，2,652行含262未定義結果附原因。可靠性、T5/T10、12區LODO、區內每群有效N≥5、原S1 labels與量測分解、R20、P1/P99、原B2覆蓋與界限、路寬品質及三原權重完整。區內N支持與零變異SMD可定義分開；全市方向多保持，但區內異質不能視為空間混雜已控制。R20明確True10排除，Unknown418保留。

5.6原A8 raw／smoothed／事故分母加權、中心／距離／margin及分類可靠性保持；三主群與兩對照卡、全部19變數／76比較、七里九角色、原H5-1–6與教師五層回答整合。原B2全部20差界限含0；5.3A 36里0.315029km²不是全市增益上界。MRT2026、來源年份、GMM OptionC及RouteB年度限制保留，不將B-M04年度結果移植M03。

Findings01–04原核准文字／限制保留，05環境與06負擔為附限制最終候選，approved=False。Chapter5最終人工驗收Pending；Chapter6保留原五核心，12問題與方法候選僅設計交接，design／execution／fitting／inference均False。未計相關係數、迴歸或推論。

| Unit | Primary Owner（預定） | Collaborator（預定） | Reviewer（預定） | Actual Contribution／驗收 |
| --- | --- | --- | --- | --- |
| 5.4 Accident Burden | 詹明翰 DA | 謝子詮 DE | 曾翊涵 PM | Codex協助程式／統計／圖／驗證；個別人工工作及教授全組驗收未確認 |
| 5.5 External Robustness | 詹明翰 DA | 謝子詮 DE | 曾翊涵 PM | 同上；不以職務或Git作者推定人工完成 |
| 5.6 External Profiles & Findings | 詹明翰 DA | 謝子詮 DE | 曾翊涵 PM | 同上；Findings05/06及最終研究決策待學生 |

| Artifact | Current delivery |
| --- | --- |
| 5.4 Notebook / report | [Notebook](finding/taipei_accident_burden_comparison.ipynb)；[完成報告](report/taipei-accident-burden-comparison-completion.md)；[manifest](finding/assets/taipei_accident_burden_comparison/delivery_manifest.json) |
| 5.5 Notebook / report | [Notebook](finding/taipei_external_comparison_robustness.ipynb)；[完成報告](report/taipei-external-comparison-robustness-completion.md)；[manifest](finding/assets/taipei_external_comparison_robustness/delivery_manifest.json) |
| 5.6 Notebook / report | [Notebook](finding/taipei_external_profiles_research_findings.ipynb)；[完成報告](report/taipei-external-profiles-research-findings-completion.md)；[manifest](finding/assets/taipei_external_profiles_research_findings/delivery_manifest.json) |
| Chapter5 Final Review | [總報告與14表／28問](report/taipei-chapter5-overnight-completion.md)；[主checkpoint／log／方法](finding/assets/taipei_chapter5_overnight_execution/overnight_checkpoint_manifest.json) |
| Finding05 / Finding06 | [05最終候選](finding/assets/taipei_external_profiles_research_findings/research_finding_05_final_candidate.json)；[06最終候選](finding/assets/taipei_external_profiles_research_findings/research_finding_06_final_candidate.json) |
| Chapter6 design only | [待核准交接](finding/assets/taipei_external_profiles_research_findings/chapter6_research_design_handoff.json)；無Chapter6實際分析 |

15/22/25項技術閘門、三Notebook乾淨DSSI kernel、獨立數值／整合核對與24人工情境通過；fit0，無套件安裝／環境改動／HTML。689歷史expected與1,056起始前序檔保護，並逐單元凍結新成果。ModeA與原固定ZIP／來源授權依賴保留，FullModeB／跨機器未驗證。Git main、HEAD/cached origin仍c0a59f45f34db5063d17086596824d15761fbcee、stage空；原5.2/5.3/5.3A及本次成果皆待學生自行VS Code檢閱提交，未fetch或確認即時push。停止FinalReview，不自動開始Chapter6–9。
'''
 text=text.rstrip('\r\n')+section.replace('\n',newline)+newline
 # Verify every old byte except the first two current rows remains, including all historical handoffs.
 undo=text[:text.index(newline+newline+'### Chapter 5 Overnight Batch')]
 for key,oldrow in oldrows.items():undo=re.sub(r'(?m)^\| '+re.escape(key)+r' \|[^\r\n]*',lambda m:oldrow,undo,count=1)
 assert undo.rstrip('\r\n')==before.decode('utf8').rstrip('\r\n')
 p.write_bytes(text.encode('utf8'));c.save('master','PROJECT_update_verification.json',{'original_sha256':c.sha(R/'data/temp/chapter5_overnight/PROJECT_initial.md'),'current_sha256':c.sha(p),'changed_previous_rows':list(replacements),'new_section_only':True,'all_other_historical_text_exactly_preserved':True,'previous_uncommitted_content_kept':True})
def build():
 state=c.read(M/'overnight_execution_state.json');assert all(state[f'unit{u}']['status']=='completed' for u in [54,55,56]);assert state['chapter5_final_student_approval'] is False;protected=c.verify_protected()
 tables,qa=tables_and_answers()
 for n,df in tables.items():df.to_csv(M/f'final_summary_table_{n:02d}.csv',index=False,float_format='%.17g',encoding='utf8',lineterminator='\n')
 qa.to_csv(M/'final_28_research_questions.csv',index=False,encoding='utf8',lineterminator='\n')
 update_project()
 versions={'Python':platform.python_version()}
 for package in ['numpy','pandas','scipy','sklearn','geopandas','shapely','matplotlib','nbformat','nbclient']:versions[package]=importlib.import_module(package).__version__
 c.save('master','environment_versions.json',{'versions':versions,'package_installation':False,'environment_changed':False,'kernel':'DSSI Urban Crash','font':'Microsoft JhengHei + existing DejaVu Sans symbol fallback','Mode':'A','FullModeB_and_cross_machine':'unverified'})
 gates=[];notebooks=[]
 for u in [54,55,56]:
  out=R/c.ASSETS[u];g=c.read(out/'technical_acceptance_gate.json');assert g['technical_pass'] and all(x['status']=='Pass' for x in g['criteria']);gates+=g['criteria'];receipt=c.read(out/'notebook_execution_validation.json');nbpath=R/'finding'/(dl.STEMS[u]+'.ipynb');assert c.sha(nbpath)==receipt['notebook_sha256'];nb=c.read(nbpath);assert not [o for cell in nb['cells'] if cell['cell_type']=='code' for o in cell.get('outputs',[]) if o['output_type']=='error'];assert sum('image/png' in o.get('data',{}) for cell in nb['cells'] if cell['cell_type']=='code' for o in cell.get('outputs',[]))==receipt['embedded_PNG'];notebooks.append({'unit':u,'path':nbpath.relative_to(R).as_posix(),**receipt})
  for record in c.read(out/'delivery_manifest.json')['files']:assert (R/record['path']).stat().st_size==record['bytes'] and c.sha(R/record['path'])==record['sha256']
  for fig in c.read(out/'figure_manifest.json')['figures']:assert c.sha(R/fig['path'])==fig['sha256']
 gitstate={'branch':c.git('branch','--show-current'),'HEAD':c.git('rev-parse','HEAD'),'cached_origin_main':c.git('rev-parse','refs/remotes/origin/main'),'staged':c.git('diff','--cached','--name-only'),'tracked_diff':c.git('diff','--name-only'),'untracked_count':len(c.git('ls-files','--others','--exclude-standard').splitlines()),'remote_push_verified':False,'write_operations_performed':[]}
 initial=c.read(M/'workspace_preflight.json');assert gitstate['HEAD']==initial['HEAD'] and gitstate['cached_origin_main']==initial['cached_origin_main'] and gitstate['branch']==initial['branch']=='main' and not gitstate['staged'];assert all(x.endswith('PROJECT.md') for x in gitstate['tracked_diff'].splitlines());c.save('master','workspace_final_git_verification.json',gitstate)
 c.save('master','chapter5_final_acceptance_review.json',{'technical_pass':True,'technical_criteria_passed':len(gates),'criteria':gates,'notebook_receipts':notebooks,'protected_previous_and_completed_unit_files':protected,'historical_expected_count':len(c.read(M/'protected_artifact_registry.json')['fixed_historical_expected']),'human_acceptance':'Pending','finding05_06_approved':False,'chapter6_authorized':False,'teacher_whole_team_acceptance':'unconfirmed','model_fit_calls':0})
 c.save('master','chapter5_final_student_review_package.json',{'entry_report':REPORT.relative_to(R).as_posix(),'review_notebooks':[x['path'] for x in notebooks],'review_priorities':['事故等里／聚合密度排序不同及有效受傷分母','全部19／76差異與重疊','LODO／區內方向異質及262NA原因','B2二十原辨識界限、5.3A有限試驗與C取得限制','Findings05/06候選主張／反證／是否獨立','教師五層回答、Chapter6僅設計交接','PROJECT diff及個別人工貢獻確認'],'decisions_pending':['Accept/revise/defer Chapter5 final research conclusions','Adopt/revise/merge/defer Finding05/06','Decide whether/when authorize Chapter6.1 design'],'final_research_approvals_granted':False,'student_review_pending':True,'Git_student_only':'Review and stage/commit/push manually in VS Code when ready','suggested_commit_message':'Complete Chapter 5 accident burden, robustness and qualified external-profile synthesis','STOP':True})
 state['final_review_package_complete']=True;state['batch_execution_finished']=True;state['chapter5_technical_completion']=True;state['status']='completed_pending_student_final_review';state['next_allowed_work']='STOP; await explicit student decisions';state['chapter6_design_approved']=False;state['chapter6_model_fitting_authorized']=False;state['chapter6_statistical_inference_approved']=False;c.save('master','overnight_execution_state.json',state)
 # Shared code is now final. Add it to protection after the unit manifests have been frozen.
 shared=[R/'finding'/x for x in ['taipei_chapter5_execution_control.py','taipei_chapter5_batch_support.py','taipei_chapter5_robustness.py','taipei_chapter5_integration.py','taipei_chapter5_delivery.py','verify_taipei_chapter5_batch.py','taipei_chapter5_final_review.py']]
 for p in shared:ast.parse(p.read_text('utf8'))
 protect=c.read(M/'protected_artifact_registry.json')
 for p in shared:protect['files'][p.relative_to(R).as_posix()]=c.sha(p)
 c.save('master','protected_artifact_registry.json',protect);n=c.verify_protected()
 c.save('master','final_audit.json',{'pass':True,'all_three_gates_passed':True,'technical_conditions':62,'historical_expected':689,'initial_protected_files':1056,'protected_now':n,'new_sources':0,'model_fit_calls':0,'new_png':33,'reused_png_references':11,'notebook_count':3,'notebook_embedded_png_total':44,'all_artifacts_under_25MiB':True,'human_approval':'Pending','Findings05_06_approved':False,'Chapter6_execution':False,'Git_write':False,'final_review_STOP':True,'repair_notes':['Within-district bounds enforce same N>=5 support rule','Common-support N and defined SMD separated; zero-variance SMD retains NA','Equal-district mean includes every N-supported district even when SMD is undefined'],'fit_or_research_repeated':False})
 c.checkpoint('master','final_review_complete','54/55/56 gates and manifests verified; final14 tables/28 answers, PROJECT update, student review package complete','STOP; no Chapter6/no Git',[M/'chapter5_final_acceptance_review.json',M/'chapter5_final_student_review_package.json',R/'PROJECT.md'])
 # Delivery manifest excludes itself and this narrative report to avoid a hash cycle.
 files=[]
 for u in [54,55,56]:files.extend([p for p in (R/c.ASSETS[u]).glob('*') if p.is_file()]);files.append(R/'finding'/(dl.STEMS[u]+'.ipynb'))
 files+=shared+[R/'PROJECT.md',R/'report/taipei-accident-burden-comparison-completion.md',R/'report/taipei-external-comparison-robustness-completion.md',R/'report/taipei-external-profiles-research-findings-completion.md']
 files.extend(p for p in M.glob('*') if p.is_file() and p.name!='delivery_manifest.json');files=sorted(set(files));assert all(p.stat().st_size<25*1024**2 for p in files)
 c.save('master','delivery_manifest.json',{'files':[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':c.sha(p)} for p in files],'self_excluded':True,'final_narrative_report_excluded_to_avoid_cycle':REPORT.relative_to(R).as_posix(),'shared_code_final_and_protected':True,'new_sources':False,'ModeA_source_and_license_dependencies_retained':True})
 titles={1:'執行總覽',2:'四項C等里mean／median',3:'群總量、占比與聚合比率',4:'四C完整主／對照效果',5:'敏感度家族覆蓋',6:'研究主張A–H與反證',7:'完整19項外部矩陣',8:'三群整合研究卡摘要',9:'M03／M04研究定位',10:'H5-1至H5-6證據',11:'Findings01–06狀態',12:'十主要限制',13:'Chapter6學生待核准方法決策',14:'最終執行狀態'}
 body=f'''# Chapter 5 Overnight Final Report — Accident Burden, Robustness & External Profiles

2026-12-01；繁體中文；Mode A；**5.4→5.5→5.6技術完成，停止Final Review。**

固定456里、19項外部變數、57主＋19對照比較完成；34事前敏感度規格展開118case，2,652行含262未定義結果均保留原因。三份正式Notebook乾淨執行，62項技術閘門通過，模型／Scaler／先驗擬合0。Findings05／06僅附限制最終候選、approved=False；Chapter5最終人工驗收Pending，Chapter6所有設計／方法／推論／執行核准False。

**實質結果：群1每里事故／受傷及年化面積密度平均較高；每事故受傷差較小。人口／年齡／major的全市有限規格方向多保持，但區內異質與原分區方向未辨識必須並列。** 群總事故/(2×群總面積)則群0=99.823高於群1=93.802，與等里密度平均排序不同，不可混稱風險。原44,212件中受傷有效分母44,211；R20只移除明確True10，Unknown418保留。

## 執行範圍與前序保護

依學生Master Prompt明示依序續行，不需要單元間人工確認；各技術閘門通過後才授權下一單元。主A-M03-K3與對照A-M04-K2原K、labels／名稱、中心、Scaler／先驗／權重不變；Findings01–04原核准及歷史Pending保留，GMM OptionC僅診斷。原B2／5.3保持，5.3A技術接受、B/C正式建置／新土地來源／申請付款暫緩。未啟動5.3B/5.3C、TrackB實際分析或Chapter6–9。

689歷史expected與1,056起始前序檔逐檔保護，後續各單元新增成果再凍結；目前{n}個靜態檔受保護。PROJECT是唯一獲授權修改的前序檔，只替換第一組現行focus/constraints兩列並追加本批次段落，所有歷史與既有未提交內容保留。原歷史expected未用本次觀測hash替換。

依AGENTS／PROJECT／FINDING-RULES／README及stat-analysis、data-preparation、maintain-project-context與教師.ipynb範本；固定有限母體、等里、逐變數有效N、SD ddof1、linear quantile、pooledSD signedSMD、固定方向、共同20bins／ECDF。無iid p值／CI／顯著性、回歸、相關、空間推論、因果或預測。變數篩選與規格不依效果量決定。原死亡兩口徑分開，不相加或新增比較家族。

DA詹明翰、DE謝子詮、PM曾翊涵為學生預定責任，三共同作者保持。Codex完成程式／統計／圖／驗證協助；個別人工工作、教授與全組驗收未確認，不由角色或Git作者推定。

## 四份正式報告與三份Notebook

- [Unit5.4完成報告](taipei-accident-burden-comparison-completion.md)／[Notebook](../finding/taipei_accident_burden_comparison.ipynb)
- [Unit5.5完成報告](taipei-external-comparison-robustness-completion.md)／[Notebook](../finding/taipei_external_comparison_robustness.ipynb)
- [Unit5.6完成報告](taipei-external-profiles-research-findings-completion.md)／[Notebook](../finding/taipei_external_profiles_research_findings.ipynb)
- 本總報告附14摘要表與28研究問題，完整機器表及來源／狀態／checkpoint／log在主交付目錄。

'''
 for number,df in tables.items():body+=f'## 表{number}：{titles[number]}\n\n'+dl.mdtable(df)+'\n\n'
 response=c.read(R/c.ASSETS[56]/'teacher_question_response.json')
 body+='## 老師問題的直接回應\n\n> '+response['original_quote']+'\n\n'+response['formal_report_paragraph']+'\n\n30秒／約2分鐘及一頁海報內容候選、五層逐問回答另存[teacher_question_response.json](../finding/assets/taipei_external_profiles_research_findings/teacher_question_response.json)，非已核准海報。\n\n'
 body+='## 最後28項研究問題逐項回答\n\n'+dl.mdtable(qa)+'\n\n'
 body+=f'''## 驗證、環境、恢復與停止

5.4獨立由原C年度／Pooled、labels及另式sum/sampleSD/linear quantile/pooledSMD/bin/ECDF／鄰居Moran核對；5.5逐118case重建原flags、T5/T10 IDs、S1 mapping、R20量測／有效分母、極端門檻、完整2,652效果、界限、57Moran與LODO／區內摘要；5.6逐19矩陣、76比較、原五A8群輪廓、九角色、01–04原核准與05/06未核准、Chapter6 false核對。24人工數值／GIS概念／資格情境與各單元授權負向拒絕通過。技術核對不是研究假說、教師／全組或學生人工驗收。

視覺核對時將區內N支持與零變異SMD分開，支援區內分區界限採相同N≥5資格，等區均差仍保留N足夠但SMD因零SD未定義的區；屬既定方法資格修正，未新增研究規格。已更新相關摘要／圖／Notebook並重核。沒有重新擬合或重做前序GIS。Windows既有DSSI kernel依前序ACL流程執行，未改ACL、安全或套件；先加入既有DejaVu符號字型fallback以補負號顯示。沒有HTML或新環境。

{dl.mdtable(pd.DataFrame([{'package':k,'version':v} for k,v in versions.items()]))}

三Notebook共107 code cells／44內嵌PNG／0error；本批次33張新PNG、11張原圖直接重用，原path／SHA／數值來源／用途與layout保持紀錄完整。原教師Background順序、套件、實際前十筆及全部用變數摘要均保留。正式檔皆<25MiB。ModeA與固定ZIP／來源授權依賴保持，FullModeB及跨機器未驗證。

Git起迄main／HEAD/cached origin維持`{gitstate['HEAD']}`，stage空，tracked diff只有PROJECT；舊5.2/5.3/5.3A和新成果待學生自行檢閱提交。無fetch／stage／commit／push／pull／reset／clean或分支操作，cached ref不等於即時push證據。

主[delivery_manifest.json](../{c.MASTER.as_posix()}/delivery_manifest.json)列全部本批次正式檔bytes/SHA，含各單元manifest與共享程式；自身與本敘述報告排除避免循環。主manifest SHA `{c.sha(M/'delivery_manifest.json')}`。單元manifest及三報告均已凍結，原引用檔hash逐項核對。最新[checkpoint](../{c.MASTER.as_posix()}/overnight_checkpoint_manifest.json)指向final_review_complete；[學生審查交付](../{c.MASTER.as_posix()}/chapter5_final_student_review_package.json)列具體待決事項。執行狀態completed_pending_student_final_review，下一步為STOP。

請先審閱三Notebook、四C等里／聚合差、完整76／19矩陣、家族敏感度／區內反證、B2界限、Findings05/06與PROJECT diff。學生可自行VS Code stage／commit／push，建議訊息：`Complete Chapter 5 accident burden, robustness and qualified external-profile synthesis`。Codex未執行Git寫入、未核准Findings05/06或Chapter5最終結論，不開始Chapter6–9。
'''
 REPORT.write_text(body,encoding='utf8')
 manifest=c.read(M/'delivery_manifest.json')
 for row in manifest['files']:assert (R/row['path']).stat().st_size==row['bytes'] and c.sha(R/row['path'])==row['sha256'],row['path']
 assert len(qa)==28 and len(tables)==14 and c.verify_protected()==n
 print('FINAL REVIEW COMPLETE:62 gates;3 notebooks;14 tables;28 answers;',n,'protected files;',len(files),'delivery records;STOP')
if __name__=='__main__':build()
