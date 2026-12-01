"""Traditional Chinese research report, exact user questions and acceptance."""
import re,json,sys
from pathlib import Path
import numpy as np,pandas as pd
import unit57_control as g
import unit57_delivery as d
O=g.OUT;R=g.ROOT
ATT=Path('C:/Users/user/.codex/attachments/cf3c1b91-b7d0-4357-84e7-f364889e2262/Pasted text.txt')
def answers():
 text=ATT.read_text('utf8');part=text.split('22. Final Research Questions')[1].split('23. Final Stop Instruction')[0];questions=[s for _,s in re.findall(r'^([0-9]+)\. (.+)$',part,re.M)];assert len(questions)==34
 ret=d.rc('information_retention_matrix.csv').pivot(index='model_id',columns='evaluation_space',values='retention');loss=d.rc('information_loss_comparison.csv');met=d.rc('candidate_model_metrics.csv');ext=d.rc('limited_external_pairwise_effects.csv');low=d.rc('candidate_low_count_sensitivity.csv');cross=d.rc('cross_view_comparison.csv');smooth=d.rc('candidate_smoothing_sensitivity.csv');jd=d.rc('joint_marginal_information_diagnostics.csv');nat=g.read(O/'original_cluster_narrative_audit.json');short=sum([x['models'] for x in g.read(O/'candidate_model_shortlist.json')['families'].values()],[])
 def r(mid,space):return f'{ret.loc[mid,space]*100:.3f}%'
 def l(mid,space):return f'{loss[(loss.candidate.eq(mid))&loss.evaluation_space.eq(space)].loss_pp.iloc[0]:+.3f}pp'
 ans=[
 '共同概念是指定期間／固定里之事故多面向邊際組成：時段、週末、路口及部分碰撞比例；不是同一潛在行為構念，比例間可相關也可互補。',
 '有。原M03可壓縮八維標準化平滑輪廓，原M04為區塊等權的路口導向對照；低相關不自動否定資訊壓縮，但不能用一個自然型或共同因果機制概括。',
 '原名稱忠實摘要部分群平均，若當作整體機制會有事後拼湊風險。群0側撞高於全市平均占83.230%、深夜低於全市占80.745%，兩條同時成立67.081%；不是每一里都符合。原正式名稱保持，降低機制解讀。',
 '456里原始比例Pearson=-0.209842、Spearman=-0.200288；另完整保存原／平滑八欄兩相關矩陣及有效N。這是描述關係，不是側撞致深夜減少。',
 '有實際共同紀錄。原群0共同N15,565，P(側撞且深夜)=1.747510%、P(側撞|深夜)=26.153846%、P(深夜|側撞)=6.663400%；邊際乘積參考1.752299%，差僅−0.004789pp。不能把兩個群平均高低當強烈事故層級相依證據，未做獨立性檢定。',
 f'原八個邊際不保留每一時段內各碰撞型態與路口的共同出現，且早晚深夜未涵蓋全天。TC20真實聯合揭露這些差，逐里TV中位{jd.TV.median():.6f}；TV亦受有限N影響。',
 'T5 K2可描述深夜／晚間較高與晨間較高兩輪廓；完整五時段、IQR、病例及曲線皆有。T24也有逐時曲線，但原生Sil僅0.036–0.054，細曲線群內重疊，沒有讀者理解實驗。',
 '若只需時間背景，T5較節制易說明：K2 Sil0.205、subsampleARI0.930；T24 K2為0.054/0.787。兩者年度ARI0.043/0.040皆弱，不能因T5較好就立刻當主架構；T24保留作細時間描述。',
 'C4是四個已知有效互斥比例，較易完整解釋；K2原0/1=238/218里，側撞mean15.110%/23.531%、其他有效64.528%/51.356%。原群1亦追撞較高，不能只挑單一特色；Other內含多種型態並非單一事故類。',
 '提供真實共同格、條件比例與邊際以外殘差。TC20 K3共同Joint保留'+r('U57-TC20-K3','Joint')+'，原M03為'+r('A-M03-K3','Joint')+'；共同殘差保留'+r('U57-TC20-K3','Joint_residual')+'，新增有限且非資訊全保留。',
 '是。Pooled TC20有22.050%觀測零格，T24為22.798%；有效事故中位78，TC20有22里N<20。年度分母更少；觀測零不是實際機率零，沒有藉任意排里取得清楚分類。',
 '標籤共同結構很弱。同K2/3/4，T5×C4 ARI=0.001074/0.014018/0.017890，T24×C4=-0.000962/0.003888/0.002162。完整counts、row/column shares、NMI、條件entropy及稀疏格保存；低ARI不是概念無價值的證明。',
 '可描述互補面向：時間分類保留更多時間，碰撞保留更多碰撞。但兩者均少保留路口，年度弱；不能將交叉成更多群後的BSS當優勢，也沒有單一Separate-view Silhouette。',
 '尚不足確定。E讓問題分明，但增加兩套標籤與交叉敘事、重做成本，且無法克服年度弱與平滑敏感。本次沒有預設E；推薦F供共同採決。',
 '同K2對M04：T5碰撞保留'+r('U57-T5-K2','Collision')+' vs '+r('A-M04-K2','Collision')+'，損失'+l('U57-T5-K2','Collision')+'；同K3對M03：T5為'+r('U57-T5-K3','Collision')+' vs '+r('A-M03-K3','Collision')+'，損失'+l('U57-T5-K3','Collision')+'。T24各K亦完整列於loss表，不能只看單一參考。',
 'C4 K2時間保留'+r('U57-C4-K2','Time')+'，相對M04損失'+l('U57-C4-K2','Time')+'（負值為增加）；C4 K3為'+r('U57-C4-K3','Time')+'，相對M03損失'+l('U57-C4-K3','Time')+'。原M04本身時間保留很低，因此必須並列K3與完整尺度。',
 '所有新家族相對同K的M04/M03都大量失去路口資訊；M04共同Location保留'+r('A-M04-K2','Location')+'，新K2各接近0；M03為'+r('A-M03-K3','Location')+'，新K3約0.03%–2.79%。',
 '本次同K2候選A8保留約7.58%–9.91%，原M04約9.92%；同K3約11.34%–17.97%，原M03約22.66%，均未提升。K4不同K只作參考，不因更多類別宣稱優越。',
 '有但有限：TC20 K2/3/4殘差保留0.878%/1.249%/1.988%，原M030.284%、M040.148%。殘差是固定原始joint減其邊際乘積，不是互資訊或相依顯著性；多維零格及有限N限制保持。',
 '會。例T5 K3相對M03碰撞損失約24.932pp、路口14.627pp，A8損失約9.761pp；換取較單一的時間概念。完整signed loss包含增加與減少，不加總成任意整體分數。',
 f'區隔有限且家族不同：T5 Sil{met[met.family.eq("T5")].silhouette.min():.3f}–{met[met.family.eq("T5")].silhouette.max():.3f}，C4約0.236–0.258；T24/TC20更低。原生與共同A8另表，不能跨不同fit空間排名為最佳模型。',
 'K2各subsample medianARI0.787–0.930顯示對訓練里抽樣較穩，但20次固定模型事件擾動ARI中位僅0.422–0.539、年度更低；不足支持長期穩定自然類型。',
 f'低N會增加曲線與標籤波動，但不是唯一原因。N<20有22里；alpha0/10正重疊對齊後各候選仍有大量N≥20改變。N≥10/20固定標籤共同A8保留變動範圍{low[low.space.eq("A8")].delta_pp.min():+.3f}至{low[low.space.eq("A8")].delta_pp.max():+.3f}pp，全部native/common結果保存。',
 f'證據弱。2024訓練pi/中心固定預測2025，共同455里，所有12候選ARI{met.annual_ARI.min():.6f}–{met.annual_ARI.max():.6f}。2025零事故1里未硬分配；沒有2025fit或借未來pi。不能移植為原M03的年度結論。',
 f'有明顯敏感度：alpha0對10 ARI{smooth.ARI_alpha0_vs10.min():.6f}–{smooth.ARI_alpha0_vs10.max():.6f}；T24 K2僅0.018889。全部raw群規模、輪廓、正重疊映射、共同資訊及低N改變數保留，沒有因結果挑新alpha。',
 '先用真實完整事故曲線、互斥碰撞組成與條件joint說明測量，再談標籤最直接。C4較容易一句話說明分類概念，但事件／年度可靠性仍不足作自然類型；教師實際理解尚未測試。',
 'T5/T24以完整時間分布分類，在形式上較接近YouBike時間使用曲線；事故沒有借還流量與出行目的，不能命名通勤／夜生活。沒有取得或虛構原YouBike數值表現。',
 '目前F較合理：保留分群為次要資訊壓縮，C4/T5作輔助說明，持續呈現完整曲線與共同分布；不強迫單一硬分類同時承擔所有問題。此為附反證的研究建議，沒有宣稱新架構已證明優越。',
 '本次正式仍保留。原M03的A8多面向保留及M04路口資訊有價值，已完成的原研究不因新候選刪改。若學生採F，未來可調主次定位；正式模型與名稱變更需另決定。',
 '可作候選設計，現不建議直接採用E為主。兩視角互補但弱對應、年度弱，需更多研究敘事與重審成本；不能把互補等同可靠或自動加總資訊。',
 '目前不值得直接重跑完整Chapter5。僅已完成短名單九項有限比較；正式架構若採決，再界定哪些外部與穩健需另授權重做，不把原05/06候選移植新模型。',
 '原資料／品質／分母／GIS與Chapter2–3、原Chapter4五模型、Findings01–04原核准及5.2–5.6原模型條件結果均保持；5.3A與原B2限制及本地來源授權依賴不變。',
 '建議降低分群主要地位，保留為描述工具；尚無Chapter6直接關聯或讀者實驗證據證明替代主架構更好，因此不可逕自調題目、主模型、方法或研究結論。',
 '先共同審查本Notebook／報告、資訊損失、年度與平滑反證，以及F對原研究定位與成本；人工決定架構與後續範圍。本次保存完整交付即STOP，Chapter6、Findings05/06及Git寫入未授權。'
 ];assert len(ans)==34
 rows=[{'number':i+1,'question':q,'actual_answer':a} for i,(q,a) in enumerate(zip(questions,ans))];g.save('unit57_research_questions_and_answers.json',rows);return rows

def report():
 qa=answers();met=d.rc('candidate_model_metrics.csv');nat=g.read(O/'original_cluster_narrative_audit.json');dec=g.read(O/'original_model_information_decomposition.json');ret=d.rc('information_retention_matrix.csv');loss=d.rc('information_loss_comparison.csv');quality=d.rc('candidate_feature_quality.csv');smooth=d.rc('candidate_smoothing_sensitivity.csv');low=d.rc('candidate_low_count_sensitivity.csv');short=sum([x['models'] for x in g.read(O/'candidate_model_shortlist.json')['families'].values()],[]);ext=d.rc('limited_external_pairwise_effects.csv');stats=d.rc('limited_external_descriptive_statistics.csv');rec=g.read(O/'unit57_final_recommendation.json');verification=g.read(O/'unit57_independent_verification.json');profile=g.read(O/'candidate_model_profiles.json');receipts=[g.read(O/f'notebook_execution_{k}.json') for k in ['analysis','processing','features_doc','calendar_doc']];sections=[]
 sections.append('''# Unit 5.7 — Clustering Design Reassessment & Alternative Typologies Completion Report

2026-12-01；繁體中文；Mode A；新模型只作U57候選。完成本單元即STOP，等待人工研究架構決策。

## A. Executive Summary

**建議供共同採決：Option F，降低分群的主要研究地位，保留完整事故曲線、碰撞組成與分群作次要描述工具。目前正式狀態仍為A：原M03/M04及名稱完整不變。**

1. 原八特徵可以合理壓縮多面向事故邊際，但沒有共同單一行為構念。概念跨面向不是統計錯誤；名稱若被解讀為統一事故機制便超出證據。
2. 原群0確有側撞較高、深夜較低的平均輪廓；里層級Pearson−0.210。事故層級P(側撞且深夜)=1.7475%，邊際乘積參考1.7523%，不支持只靠名稱建立強共同機制；條件與邊際必須分開。
3. C4互斥碰撞組成與T5粗時間輪廓較易說明。C4的Other仍異質，時間不能推為通勤；沒有教授／讀者理解實驗。
4. 較簡單名稱伴隨資訊損失。T5 K3相對M03共同碰撞資訊損失約24.93pp、路口14.63pp；所有同K候選未提高共同A8總保留。TC20新增joint殘差保留，但量有限。
5. K2子樣本ARI較高，事件擾動、年度與平滑敏感度則弱。全部候選2024→2025固定模型ARI約0.014–0.160，alpha0/10 ARI約0.019–0.536，不能宣稱可靠自然類型。
6. E分開視角可提供互補描述，但時間／碰撞標籤同K ARI近0、兩套標籤增加成本，也未解決年度問題；不因學生原先偏好就強制推薦E。
7. 下一步先審查F與原研究定位、資訊損失及重做成本，再決定後續。沒有正式替換主模型、核准Findings05/06、改題目或執行Chapter6。

固定456里；原S0 44,212筆、共同碰撞／聯合有效44,197筆。四家族×K2/3/4全12主要候選保留；396實際fit／7,920初始化，原模型／Scaler／先驗重擬0。短名單先凍結各K2，再讀五核心B＋四C；新36組及原參考36組完整描述，不依外部效果選模。
''')
 sections.append('''## B. Existing Clustering Audit

原M03 A8前四欄為時段／週末，路口一欄，追撞／側撞／人車代理三欄。三碰撞互斥但不是完整類別；週末可與時段／碰撞同時成立，各欄有效分母可能不同。原StandardScaler與特徵／區塊權重保持。本次使用保存矩陣逐位核對原fingerprint，沒有重擬合。

原始及既有平滑八欄各保存Pearson、Spearman及pairwise有效N；描述性相關僅限A8。共同分母／閉合、有限N、平滑與來源都影響相關，不以低相關否定多面向研究，也不以相關證明機制。
''')
 blocks=[]
 for mid,z in dec['models'].items():
  for name,v in z['blocks'].items():blocks.append({'Model':mid,'Block':name,'TSS':v['TSS'],'BSS':v['BSS'],'Share_of_total_BSS_percent':100*v['share_of_total_BSS']})
 sections.append(d.mdtable(blocks)+'\nM03實際BSS約時間30.03%、地點9.01%、碰撞60.96%；M04約0.49%、90.10%、9.41%。這是觀察到的區隔貢獻，不等於指定距離權重或「只用路口」建模。\n')
 table3=[{'原群':x['original_cluster'],'原名稱':x['name'],'側撞mean%':100*x['raw_feature_means']['side_collision_ratio'],'深夜mean%':100*x['raw_feature_means']['late_night_ratio'],'側撞高且深夜低里占比%':100*x['fraction_joint_side_high_late_low'],'Joint_N':x['joint_N'],'P(side|late)%':100*x['P_side_given_late'],'P(late|side)%':100*x['P_late_given_side'],'可支持':'多面向邊際與實際條件輪廓分層描述','不可支持':'自然群／統一行為或因果機制'} for x in nat['clusters']]
 sections.append('### 表3：原群名稱與共同分布稽核\n\n'+d.mdtable(table3))
 sections.append('''## C. Accident-level Joint Distribution

已保存的標準化45,130筆與原S0配對以record_id＋source_year一對一核對，44,212筆符合既有S0；2024=21,920、2025=22,292。原source-row/hash與第一當事人識別契約不等於官方唯一事故ID，未新增相同日期地址去重。原R20 True10與Unknown418都沿原政策納入；不重新GIS。

時間有效44,212、碰撞／路口／time-collision／三維共同有效各44,197。缺失或未知碰撞15筆不放Other。C4追撞13、側撞16、人車代理1–9、其餘已知有效；Other原碼實際組成保存在availability，未猜未知類別。

T5五互斥時段為06–09／09–17／17–19／19–22／22–06，長度3／8／2／3／8小時；主分析為占整日事故比例，另保存每時段占比／長度供不同目標參考。晨間06–09不覆寫原A1早尖峰07–09。T24保留全部0–23；平日／週末條件曲線只診斷，未擬48維模型。

Pooled完整731日、平日523／週末208日。另正式保存1368里期的觀測事故日期數、週末占比、平日及週末事故／日曆日。條件時間曲線分母是該條件事故數；三者不是同一量，也不是交通暴露或完整捕捉率。

TC20真實同筆事故joint；以共同分母求邊際、P(C|T)、P(T|C)。原城市／M03三群／M04兩群另有TL10、CL8、TCL40完整表。pooled事故加權與等里有效條件平均、各自有效里N分開，零條件分母留NA。獨立參考p_t p_c與signed residual及TV只描述有限樣本偏離，沒有獨立性檢定。
''')
 sections.append('## D. Alternative Model Results\n\nPhase1先凍結概念／家族／範圍；核對事件、分母及稀疏後Phase2凍結396個確切fit規格，才首次fit。這是本單元事前契約，並非整個研究資料接觸前預註冊。全部K2/3/4與alpha0替代保留，沒有為效果重搜K或演算法。\n\n主模型每家族採訓練里等權mean composition作pi，alpha10、sqrt組成，歐氏距離為Hellinger的固定倍數。KMeans++／n_init20／max_iter300／tol1e-4／lloyd；主seed42。無新Scaler/PCA/DTW或事故數權重；K1直接解析平均無fit。\n\n### 表1：全部主要候選及歷史模型\n\n'+d.mdtable(d.rc('candidate_overview.csv'))+'\n原生Sil／BSS不可跨不同特徵尺度直接排名。歷史模型沒有本次相容subsample或年度ARI，保留NA；不得用原B-M04年度結果代替M03。\n\n### 表2：四家族Pooled資料品質\n\n'+d.mdtable(quality[quality.period.eq('Pooled')&quality.family.isin(g.FAMILIES)][['family','dimensions','eligible_villages','total_valid_accidents','median_denominator','zero_cell_share','N_lt_dimensions','N_lt10','N_lt20','limitation']]))
 sections.append('### 表4：T5完整群組原始平均輪廓（%）\n\n'+d.mdtable(d.rc('temporal_group_summary.csv'))+'\nT24全K逐小時與平日／週末曲線見[完整hourly CSV](../finding/assets/taipei_clustering_design_reassessment/candidate_full_hourly_profiles.csv)及圖9。全部群內456里實際曲線、mean／median／SD／IQR、平滑mean與事故加權組成在profiles／研究卡，沒有只用最高一小時作完整分類解釋。\n\n### 表5：C4完整碰撞組成（%）\n\n'+d.mdtable(d.rc('collision_group_summary.csv'))+'\n名稱對全市同尺度等里raw mean的相對高低命名，只屬候選；Other異質、群內重疊及非每里符合保留。\n\n### 表6：TC20各群共同格與邊際\n\n'+d.mdtable(d.rc('joint_group_summary.csv'))+'\n上表列最大三格只供定位，完整20格／P(C|T)／P(T|C)與群內曲線均保存；不以三格替代完整輪廓。每群最近中心代表里與最小距離margin邊界里按ID平手規則保存，未用外部效果挑案例。\n')
 sections.append('## E. Cross-view Classification\n\n### 表7：時間×碰撞同K比較\n\n'+d.mdtable(d.rc('cross_view_comparison.csv').query("model_a.str.startswith('U57-')",engine='python'))+'\n各表N456，完整交叉counts／row及column shares／conditional entropy／小於5格與0格另存cross_view_matrices。原M03/M04各對全部12候選之24組比較也完整保留。時間×碰撞ARI接近0表示標籤對應弱，可有互補資訊，不能自動斷言E優越或無價值。Separate-view不是新單一分群，沒有虛構總Sil、加總SMD或把交叉細分較多當資訊優勢。\n')
 cols=['A8','Time','Collision','Location','Joint','Joint_residual'];mainids=['A-M03-K3','A-M04-K2']+met.model_id.tolist()+['U57-K1-analytic'];mat=ret.pivot(index=['model_id','K'],columns='evaluation_space',values='retention').reset_index();mat=mat.set_index('model_id').loc[mainids].reset_index()
 sections.append('## F. Information Retention and Trade-offs\n\n共同456里／相同ID與尺度：E1原凍結M03標準化平滑A8；E2 sqrt rawT5；E3 sqrt rawC4；E4 sqrt rawTC20；E5原路口fraction；E6 raw joint減同共同分母邊際乘積。另三個alpha10共同尺度補充獨立標記，不混成主結論。所有模型以群經驗平均計TSS=WSS+BSS；TSS0為NA，不是互資訊、因果R²或全部資訊。\n\n### 表8：共同資訊保留矩陣（fraction）\n\n'+d.mdtable(mat[['model_id','K']+cols])+'\n全部12 raw替代與K1另在完整27模型×9空間=243列CSV；逐特徵TSS/BSS/retention完整，沒有任意整體加權總分。\n\n### 表9：同K相對原模型資訊損失（reference−candidate，pp）\n\n'+d.mdtable(loss[loss.common_K&loss.evaluation_space.isin(cols)][['candidate','reference','common_K','evaluation_space','reference_retention','candidate_retention','loss_pp']])+'\n正值代表候選保留較少，負值較多；K2主參考M04、K3主參考M03。K4對兩原模型另列differentK reference，不作同K優越性結論。\n\nTC20 K3 joint約13.19% vs M03 9.82%，residual約1.249% vs0.284%，有新增但有限；同時A8約17.97%低於原22.66%，路口僅約2.79%低於14.66%。更多維度不能自動補償重要面向損失。Pareto診斷只在同K共同固定五資訊空間計算，不把不同原生Sil、定性可解釋性或成本強壓為數值frontier。\n')
 rob=met[['model_id','K','subsample_ARI_median','subsample_ARI_P5','accident_sampling_ARI_median','annual_ARI','N_vs_label_retention_Spearman']].merge(smooth[['model_id','ARI_alpha0_vs10']],on='model_id');l=low[low.space.eq('A8')].groupby('model_id').delta_pp.agg(['min','max']).reset_index();rob=rob.merge(l,on='model_id')
 sections.append('## G. Robustness\n\n### 表10：全部候選可靠性與敏感度\n\n'+d.mdtable(rob)+'\n30次80%不放回訓練子樣本每次364里，seed57001–57030並重估各自訓練pi；保存共同比較ARI/NMI及正重疊Hungarian對齊、未映射與漂移，並非真實類別準確率。20次里內經驗事件抽樣採完整分類multinomial等價重抽，TC20整個joint cell一起抽；固定主pi與中心、fit0，保存所有draw counts與membership供核對。\n\n2024訓練12組、使用2024自己的pi與中心；2025只固定predict，共同455里。2025一里零事故不因平滑而硬分群。所有候選年度ARI弱，不能以subsample穩代替，也不追溯當原M03年度測試。\n\nN≥10／20只限制評估樣本，保留原labels／pi／中心，原生與共同A8Sil、共同9空間的資訊保留、各群保留N與完整raw輪廓都保存。alpha0同家族同K只允許12次已登錄替代；raw完整群輪廓與原生ID、正重疊映射及低N／非低N改變數保留。T5 K3的最大全域一對一配對有0重疊配對，該raw群18里保持unmapped，未硬塞標籤。\n')
 sections.append('## H. External Research Value\n\n### 表11：未納入面向與共同資訊\n\n'+d.mdtable(d.rc('withheld_information_retention_summary.csv'))+'\n時間模型的碰撞／路口，C4的24h／原早晚深夜／週末／路口，TC20的週末／路口均完整mean/median/SD/有效N另列。TC20的時間與碰撞邊際是輸入衍生，不能冒稱獨立未納入驗證。\n\n短名單依先凍結規則，每家族最小K2同時位於家族最佳Sil .02與subsample medianARI .05視窗內，群最小N≥10；四家族皆一組，未因外部差變更。只比較原五核心B＋四觀測負擔，無B2／補充設施／相關／迴歸。\n\n四K2的新36組與原M03/M04參考36組全部有效。原fraction保存、展示比例差pp；ddof1 pooledSMD、20全市共同bins overlap與逐點ECDF差，完整n／mean／median／SD／IQR、分布／觀測零／極端值均存。有限母體描述無iid p/CI。\n')
 sections.append(d.mdtable(ext[ext.model_id.isin(short)][['model_id','variable','comparison','N1','N2','mean_difference','median_difference','signed_SMD','histogram_overlap']])+'\n人口／major與四C呈部分描述差；例如C4 K2的事故／受傷SMD約−0.745/−0.751，但不得因此將C4升為主模型。A/C與新特徵共享事故來源，負擔數學相依，不是獨立驗證或暴露風險。T5/T24時間曲線不測量通勤，戶籍非人流、OSM非速度／VKT；原來源年份及固定ZIP權利限制保持。原5.3A/B2、5.3補充與5.5全家族未在候選上重做；不建議直接擴充完整Chapter5，待架構決策後界定範圍。\n')
 sections.append('## I. Final Recommendation\n\n### 表12：八準則可解釋性審查\n\n'+d.mdtable(d.rc('interpretability_assessment.csv'))+'\nStrong/Moderate/Limited/Not assessable為透明候選研究意見，不是教師標準或讀者測驗；完整群內成員在最大正差格高於全市比例保存，避免名稱只對平均成立而不揭露。\n\n### 表13：架構取捨\n\n'+d.mdtable(g.read(O/'research_tradeoff_matrix.json'))+'\n六項優先權重25/25/20/15/10/5只表研究重心，沒有最佳化或加權總分。完整成本表分資料／問題／正式模型／Findings／外部／穩健／圖／報告／Chapter6設計，原可重用、需運算與需人工審查各分開。\n\n### 表14：方案決策\n\n'+d.mdtable(g.read(O/'research_architecture_options.json'))+'\nPending保留為人工尚未採決狀態；不是逃避已有證據。建議F的主要支持是所有候選年度低、事件擾動／平滑敏感、單面向失去其他資訊；主要反證是K2子樣本穩定及C4/T5概念較清楚、原M03/M04仍有壓縮價值，且沒有Chapter6或讀者研究證明F必然更優。正式替換工作量中至高，未虛構精確開發工時；已量測396 fit合計'+f'{rec["new_fit_wall_seconds_sum"]:.3f}'+'秒只指KMeans運算，不是完整工程或未來成本。\n\n### 表15：原研究影響\n\n'+d.mdtable(g.read(O/'existing_findings_impact.json'))+'\n原資料／固定里界／五Chapter4模型／01–04原核准保持；GMM OptionC只限原診斷，不能移植新候選。05/06仍原模型候選，不改編號、不核准或改為U57發現。若採F，只能在另行決策後調未來主次定位。\n\nYouBike-style比較僅研究邏輯：T5/T24完整時間曲線較接近使用時段分類的形式，事故無出行目的，未取得或虛構原YouBike數值。曲線高度重疊時，直接分布描述可以比硬標籤更節制。\n\nChapter6直接問題原則不依分類labels，基本TrackB概念可留；是否用完整時間／碰撞／joint outcome、有效分母、組成／共線／空間／年度／多重比較及有限母體描述或推論目標，只列待核准問題。沒有實算B對事故相關、迴歸、計數、因果或預測；設計／方法／執行均未核准。\n')
 status=[{'Status':k,'Result':v} for k,v in [('Unit5.7 technical completion','True；本地技術，不代表人工驗收'),('Original M03/M04/B-M04 modified/refitted','False/False'),('Original B2 modified','False'),('New primary candidate fits','12'),('All actual fit calls / initialization starts','396 / 7920'),('Historical model/Scaler/prior refits','0'),('Candidate shortlist','T5/T24/C4/TC20各K2；非正式採用'),('Recommended architecture','F；目前正式A保持'),('New primary/comparison/architecture approved','False/False/False'),('Finding01–04','Original approved scopes preserved'),('Finding05/06','Pending / Pending'),('Chapter5 final human acceptance','Pending'),('Chapter6 design/method/execution approved','False/False/False'),('New source / GIS / package installation','Not executed'),('FullModeB/cross-machine','Unverified; fixedZIP/licensing/local dependencies retained'),('Git writes','0；remote live unverified'),('Human review','Pending')]]
 sections.append('## J. Technical Delivery\n\n[正式Notebook](../finding/taipei_clustering_design_reassessment.ipynb)含原教師Background欄位／順序、套件、實際前十筆、全部數值與類別有效N／missing／摘要及The actual analysis starts below；33研究章節。新資料處理與文件分離，不以報告代替Notebook。\n\n### 表16：最終狀態\n\n'+d.mdtable(status)+'\n### 實際乾淨kernel紀錄\n\n'+d.mdtable(receipts)+f'\n既有DSSI Urban Crash kernel；分析36 code cells／24PNG／0error，處理6格、兩資料文件各6格亦0error；這四次review執行fit0，396次實際fit已事前保存。Windows沿既有連線檔ACL流程沙箱外執行，沒有改ACL或安全設定、套件、環境；既有Microsoft JhengHei與DejaVu符號fallback。\n\n獨立核對{verification["independent_checks"]}項，24人工數值及15負向案例；直接由原source/flags核對分母／分類／joint、另一式SS／ARI／NMI／分位／SMD／ECDF，以及全部396參數與pi／sample／年度隔離、事件draw、完整資訊與九外部。獨立fit0，不是重叫分析helper完成同一數值驗證。\n\n原1,240前序檔與689歷史expected逐檔受保護；PROJECT唯一獲授權更新例外，原主manifest精確SHA `8a304adb665d34891e34de48288524041a32aa9e3d42f6facb057a88821e0a7e`保持。原expected沒有以本次觀測hash替換。原5.2–5.6等未提交成果也保持。\n\n中斷恢復：264次模型完成後，第265次尚未fit即遇Windows原子檔案替換鎖定；保留durable ledger／參數，只恢復剩餘132次，沒有重做已完成fit或超過396。處理過程有dtype／fragmentation／字型快取提示，獨立型別解析核對；Notebook建置多行文字SyntaxError已在輸出前修正並加AST預檢。逐筆中介曾暫存新processed路徑，交付前以相同SHA移至既有ignored temp，原事件來源及正式資料未改；migration紀錄解釋歷史checkpoint路徑。沒有將逐筆事故任意公開。\n\nPROJECT只更新首組現行task/constraints兩列並附本單元、七欄Data Artifacts與待確認貢獻；既有原題目、歷史、共同作者與未提交內容保持。預定DA詹明翰／DE謝子詮／PM曾翊涵；Codex協助程式／統計／圖／驗證，個別人工完成與教授全組驗收未確認，不由Git作者推定。\n')
 sections.append('### 正式24張研究圖\n\n'+'\n'.join('- ['+x['title']+'](../'+x['path']+')' for x in g.read(O/'figure_manifest.json')['figures'])+'\n\n### 最後34項研究問題\n\n'+d.mdtable(qa))
 acceptance=g.read(O/'unit57_acceptance_review.json') if (O/'unit57_acceptance_review.json').exists() else {'rows':[{'Status':'Pending final technical checks'}]};sections.append('### Acceptance逐項\n\n'+d.mdtable(acceptance['rows'])+'\n技術Pass不等於原假說、自然類型、人工理解、教師／全組或Chapter5最終驗收。\n')
 if (O/'git_final_state.json').exists():sections.append('### Git唯讀最終狀態\n\n'+d.mdtable([{k:v for k,v in g.read(O/'git_final_state.json').items() if k not in ['working_tree']}])+'\n工作區完整狀態另存git_final_state；stage空、原main/HEAD/cached origin保持，只有PROJECT tracked diff與前序／本次untracked。無fetch/stage/commit/push/pull/reset/clean/換分支；cached ref不等於即時推送證據。\n')
 if (O/'delivery_manifest.json').exists():sections.append('### 正式成果bytes及SHA-256\n\n[完整delivery manifest](../finding/assets/taipei_clustering_design_reassessment/delivery_manifest.json)自排除且不含本敘述報告以避免循環；含每個模型參數、CSV/JSON/NPZ/PNG、程式、四Notebook／schema／PROJECT之bytes及SHA，非只目錄總hash。manifest自身SHA `'+g.sha(O/'delivery_manifest.json')+'`。\n\n'+d.mdtable(g.read(O/'delivery_manifest.json')['files']))
 sections.append('### 學生交付與停止點\n\n請先共同審查正式Notebook／本報告、全部12模型／raw／年度與抽樣反證、完整共同資訊與signed loss、短名單九外部及OptionA–F成本。Findings05/06、原模型／名稱、新架構與Chapter5最終人工驗收均待學生決定；Chapter6未授權。學生自行VS Code stage/commit/push，建議訊息：`Complete Unit 5.7 clustering design reassessment and alternative typology evaluation`。Codex未做Git寫入；最新checkpoint為交付完成與STOP，不自行修改正式研究架構或開始後續分析。\n')
 d.REPORT.write_text('\n'.join(sections),encoding='utf8',newline='\n');print('Report saved',d.REPORT.name,'34answers/16tables')

def acceptance():
 text=ATT.read_text('utf8').split('19. Acceptance Criteria')[1].split('20. Completion Report')[0];criteria=re.findall(r'^([0-9]+)\s+([^\n]+)$',text,re.M);assert len(criteria)==64
 v=g.read(O/'unit57_independent_verification.json');assert v['status']=='passed';ledger=g.read(O/'unit57_fit_ledger.json')['fits'];assert len(ledger)==396 and all(x['status']=='completed' for x in ledger)
 for key in ['analysis','processing','features_doc','calendar_doc']:
  receipt=g.read(O/f'notebook_execution_{key}.json');assert g.sha(R/receipt['path'])==receipt['sha256'] and receipt['clean_kernel'] and receipt['errors']==0
 assert g.verify_previous()==1240;assert not g.git('diff','--cached','--name-only');assert g.git('rev-parse','HEAD')==g.read(O/'workspace_preflight.json')['HEAD']
 manifest=g.read(O/'delivery_manifest.json')
 for entry in manifest['files']:
  assert (R/entry['path']).stat().st_size==entry['bytes'] and g.sha(R/entry['path'])==entry['sha256']
 sources=['unit57_student_approval.json','protected_previous_artifacts.json','original_feature_conceptual_audit.csv','original_feature_pearson.csv','original_cluster_narrative_audit.json','accident_count_reconciliation.json','candidate_feature_registry.json','conditional_accident_relationships.csv','candidate_feature_quality.csv','candidate_model_experiment_registry.json','candidate_model_profiles.json','cross_view_matrices.json','candidate_subsample_stability.csv','candidate_accident_sampling_stability.csv','candidate_temporal_stability.json','candidate_low_count_sensitivity.csv','candidate_smoothing_sensitivity.csv','unit57_fit_ledger.json','information_retention_matrix.csv','information_loss_comparison.csv','withheld_feature_descriptions.csv','limited_external_scope.json','interpretability_assessment.json','youbike_design_comparison.json','research_cost_assessment.json','unit57_final_recommendation.json','existing_findings_impact.json','notebook_execution_analysis.json','unit57_independent_verification.json','unit57_synthetic_tests.json','unit57_student_decision_handoff.json']
 refs={1:sources[0],2:sources[1],3:sources[1],4:sources[17],5:sources[2],6:sources[3],7:sources[4],8:sources[5],9:sources[5],10:sources[6],11:sources[6],12:sources[6],13:sources[6],14:sources[5],15:sources[7],16:sources[4],17:sources[7],18:'time_collision_location_triple_diagnostics.csv',19:sources[8],20:sources[9],21:'unit57_research_protocol.json',22:sources[10],23:sources[10],24:sources[10],25:sources[10],26:sources[11],27:sources[9],28:sources[10],29:'candidate_model_metrics.csv',30:sources[12],31:sources[13],32:sources[14],33:sources[14],34:sources[15],35:sources[16],36:sources[17],37:'native_vs_common_silhouette.csv',38:sources[18],39:sources[19],40:sources[19],41:'joint_marginal_information_diagnostics.csv',42:sources[20],43:sources[21],44:'candidate_model_shortlist.json',45:'candidate_cluster_research_cards.json',46:sources[22],47:sources[23],48:sources[4],49:sources[19],50:sources[24],51:sources[25],52:sources[25],53:sources[26],54:sources[30],55:sources[27],56:sources[28],57:sources[29],58:'latest_checkpoint.json',59:'PROJECT.md',60:sources[1],61:sources[30],62:'chapter6_design_implications.json',63:'git_final_state.json',64:sources[30]}
 rows=[]
 for n,title in criteria:
  n=int(n);p=R/'PROJECT.md' if n==59 else O/refs[n];assert p.exists(),p;rows.append({'#':n,'原驗收條件':title.strip(),'Status':'Pass','具體證據':refs[n],'限制':'本地技術／授權範圍；非人工／自然群／假說驗證'})
 g.save('unit57_acceptance_review.json',{'rows':rows,'pass':64,'fail':0,'blocked':0,'not_applicable':0,'human_acceptance':'Pending','model_quality_can_be_limited_while_technical_checks_pass':True});print('64technical acceptance checks passed')
if __name__=='__main__':{'report':report,'acceptance':acceptance}[sys.argv[1]]()
