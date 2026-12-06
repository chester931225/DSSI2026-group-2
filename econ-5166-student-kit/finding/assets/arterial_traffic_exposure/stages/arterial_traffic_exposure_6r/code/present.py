from common6R import *
from shapely import wkt
from shapely.geometry import Point
from shapely.ops import unary_union
import geopandas as gp

def md(root,file,cols=None):
 x=load(root/file)
 return x[cols].to_markdown(index=False,floatfmt='.6g') if cols else x.to_markdown(index=False,floatfmt='.6g')

def main():
 assert (D6/'evidence/RCP20.json').exists() and not (D6/'evidence/RCP23.json').exists()
 registry=[]
 for root,files in [(O6,['04_macro_saved_point_estimates.png','05_macro_location_temporal.png','06_shilin_pair_A_aggregate.png','07_shilin_pair_B_aggregate.png','08_traffic_candidate_flow.png','11_case_selection_plain_language.png']),
  (D5,[Path(x).name for x in load(D5/'figure_registry.csv').figure])]:
  for filename in files:
   src=root/'figures'/filename;name=root.name+'_'+filename;dest=D6/'figures'/name;dest.parent.mkdir(parents=True,exist_ok=True)
   with dest.open('xb') as f:f.write(src.read_bytes())
   registry.append(dict(figure='figures/'+name,title='原保存／修訂彙整：'+filename,source_tables=src.relative_to(K).as_posix(),source_sha256=sha(src),
    new_figure=False,exact_event_points=False,publication='PENDING_AGGREGATE_RIGHTS_PRIVACY_REVIEW',attribution=FOOT))
 plt=plots(D6)
 fig,ax=plt.subplots(figsize=(12,5));ax.axis('off')
 flow=['全市456里宏觀條件關聯（核心；不重fit）','士林四里：模型界限與Mixed Evidence','原交通來源／114候選 → 七里四類目的性案例',
  '原唯一道路分類保留 → 新增道路／調查端點接近性','逐觀測實際範圍／同子群SCI → 件數、占比、面積與年度敏感度','有限描述補充；非道路歸屬、暴露事故率或因果解釋']
 for i,x in enumerate(flow):ax.text(.5,.95-i*.16,x,ha='center',va='center',fontsize=13,bbox=dict(boxstyle='round',facecolor='#e4eef4',edgecolor='#6b8294'))
 finish(D6,fig,'01_revised_framework.png','研究架構：宏觀核心與有限接近性補充','原各階段Protocol及final evidence registry',registry)
 # Illustration only from fixed saved geometry; no accident coordinates or points.
 polygons=gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp');polys={str(r.CPTVID):r.geometry for _,r in polygons.iterrows()}
 ed=load(O4/'selected_original_edge_registry.csv');nodes=load(O4/'selected_survey_intersection_registry.csv');obs=load(D4/'observation_scope_key_registry.csv')
 for radius in [10,20,30]:
  fig,axes=plt.subplots(4,2,figsize=(13,15));axes=axes.ravel()
  for ax,vid in zip(axes,IDS):
   poly=polys[vid];e=ed.loc[ed.village_id.eq(vid)&ed.geometry_scope.eq('MAIN')].drop_duplicates('directed_edge_id');road=unary_union([wkt.loads(x) for x in e.effective_geometry_wkt])
   ob=obs.loc[obs.village_id.eq(vid)];ns=nodes.loc[nodes.site_proxy.isin(set(ob.upstream_site)|set(ob.downstream_site))].drop_duplicates('node_id');node=unary_union([Point(r.x_m,r.y_m) for _,r in ns.iterrows()])
   search=road.buffer(radius,quad_segs=256).union(node.buffer(radius,quad_segs=256)).intersection(poly)
   gp.GeoSeries([poly],crs=3826).plot(ax=ax,facecolor='#eeeeee',edgecolor='#666666')
   gp.GeoSeries([search],crs=3826).plot(ax=ax,color='#b5d7e8')
   gp.GeoSeries([road],crs=3826).plot(ax=ax,color='#185c87',linewidth=1)
   ax.set_title(ob.village_name.iloc[0]+f' MAIN {radius}m');ax.set_xlabel('EPSG:3826工作東向m');ax.set_ylabel('工作北向m');ax.ticklabel_format(style='plain',useOffset=False)
  axes[-1].axis('off');axes[-1].text(.1,.5,'灰：固定里界\n淺藍：裁里搜索聯集\n深藍：原有效代理邊\n不畫事件點；不作道路事故歸屬',fontsize=12)
  finish(D6,fig,f'map_{radius}m_fixed_search.png',f'七里固定搜索範圍 {radius}m（無事故點）','sealed4R original edges/Nodes, fixed polygons; areas in geometry_union_area_registry',registry)
 table(D6/'figure_registry.csv',registry);table(D6/'final_figure_registry.csv',registry)
 # Additional explicit numerical answers preserve previously pinned RCP19/20 outputs.
 v=load(D4/'village_proximity_summary.csv');table(D6/'final_seven_proximity_count_share.csv',v.assign(P_near=v.NEAR_SELECTED_SCOPE/v.N))
 qa=load(D6/'final_research_question_answers.csv');q2=qa.loc[qa.question_number.eq(2)].copy()
 q2['answer']='MAIN original ambiguous with proximity: 130 / 198 / 231 at10/20/30m; proximity is not reliable road attribution; original classes unchanged.'
 table(D6/'final_research_question_answer_clarification.csv',q2)
 old=(O6/'ATER_6_Integrated_Research_Report.md').read_text('utf-8')
 macro=old.split('## 3. 全市宏觀研究\n',1)[1].split('## 4. 原士林四里',1)[0]
 shilin=old.split('## 4. 原士林四里：保留模型解釋界限與混合證據\n',1)[1].split('## 5. 為何引入',1)[0]
 traffic=old.split('## 5. 為何引入交通活動，及其資料可行性\n',1)[1].split('## 6. 案例選擇',1)[0]
 selection=old.split('## 6. 案例選擇與實際適用範圍\n',1)[1].split('## 7. 事故資料建構',1)[0]
 report=f'''# ATER-6R — 都市空間異質性與交通事故型態之關聯：臺北市行政里最終整合

更新：{now()}。本輪是已知原ATER-4／5／6結果後的最後有限探索修訂，**不是完全事前、盲選或確認性分析**。宏觀模型仍為研究核心；新接近性與SCI增加描述資訊，未提高可靠道路歸屬或因果資格。技術驗證及seal另見最終JSON，研究接受待ChatGPT及學生審查。

## 1. 研究問題

道路、人口環境如何對應事故負擔、位置與時段？原平均條件關聯以外的里際差距，有限局部交通活動及空間分布能補充什麼？問題從「事故確定歸哪條路」分開延伸為「既有工作座標與搜索情境下，是否接近固定代理道路或調查端點」。不得以新問題冒充已修復原道路匹配。

## 2. 研究架構

![修訂研究架構](figures/01_revised_framework.png)

456里宏觀→原士林四里環境案例→模型解釋界限→有限交通資料與114候選→原七里四類→原唯一配對限制→接近性、觀測範圍與SCI補充。三層母體不合併，七里不是更高等級的因果驗證。

## 3. 資料與方法

原2024–25、731日、456里／12區、44,212事故、58,663受傷觀測人次、44,211有效受傷事故、44,197有效位置不變。宏觀原C7B-Y1-JF等保存模型不重fit，原Orange／DIAGNOSTIC_ONLY與SE／CI／p NA保持。新七里原755操作性事件、1031受傷觀測人次、755有效受傷分母不變；原事件鍵非官方唯一事故ID，第一當事人非責任人，原歸里不重新指派。新SCI不除交通代理，不建全年暴露／AADT／VKT、權重、檢定或新模型。

## 4. 全市宏觀研究（原封存數值及定位保留）

{macro}

## 5. 士林四里環境案例（原結果保留）

{shilin}

## 6. 交通資料取得與支持域

{traffic}

## 7. 七里選樣標準及適用資格

{selection}

原七里A光能／雙連、B恆安／行仁、C1龍泉／古莊、D龍門不重選。事後日期修訂及本次接近性延伸均明示探索性；不將不同交通觀測、版本、車種、年度或巢狀半徑當獨立觀測。

## 8. 原唯一道路分類與競爭候選

原唯一選定33／10／1，歧義610／713／738保持，可靠歸屬資格0、真實道路事故歸屬未解。完整8339候選含原8336加3筆近30m補正，原2781分類均不變。原family去路段部分字串、無名依Way識別，不等於已驗物理街道；同名不硬併、無名不排除。

{md(D6,'ambiguity_composition_summary.csv')}

多家族568／643／656、平行104／364／464、grade／結構69／124／170是可重疊原因，不加總為事故。原歧義仍接近選定範圍130／198／231件，這是新增維度而非解除歧義。全部755方位UNKNOWN，全涉及未取得，工作Datum與精度未認證。

## 9. 四類空間接近性及候選集合

{md(D6,'final_seven_proximity_count_share.csv')}

ROAD_ONLY／SURVEY_ONLY／BOTH／NEITHER互斥，UNKNOWN另列。NEAR是前三類聯集，BOTH不重複；MAIN755與D STRICT172另表不相加。163／208／232是接近性而非新增可靠匹配，原歧義可以同時有接近資訊。L非空且全候選目標、U至少一目標，只為候選集合資格計數，不是真實事故界限、置信區間或因果部分識別。原道路家族與選定區段尺度不同，同家族非原邊亦單列。

## 10. 搜索面積、逐觀測與SCI

固定3826有效原邊及所有原端點Node，去重方向／邊／Node後在10／20／30m buffer聯集、裁固定里界，保留道路專屬、端點專屬、重疊、界外及總面。210面積規格以quad_segs256與512收斂核對，最大相對差約1.10e-6，不用2*r*L。接近性仍用原候選ID與精確距離，不以內接buffer截掉邊界事件。755件皆在原里固定面域內，未改歸里；本次點／buffer判定差異0。

SCI=(N_near/N)/(A_near/A)，是相對里面積均勻參照的描述，並非假設事故應均勻。每觀測N限同年、同窗、相應第一當事人；N0／A0或未合格分母NA，N_near0且分母有效可為觀測0但非風險0。**SCI不是交通暴露事故率、個人風險或交通控制效果。** 不平均成里分數。62觀測鍵已驗village＋role＋observation_id唯一，原邊及兩端sites交集界定實際範圍，不拿MAIN代替。

{md(D6,'final_observation_scope_difference.csv')}

三距離原幾何搜索圖皆不含事故點，完整面積、SCI與稀疏N另表。

![10m幾何情境](figures/map_10m_fixed_search.png)

## 11. Case A：78件差額在哪

{md(D5,'case_A_revised_gap_decomposition.csv')}

附近差−7/+2/+5，NEITHER+85/+76/+73，均合78；三距離原差主要不位於本固定代理道路／端點附近，NEITHER不能叫已認證其他道路。共享承德N只為指定日代理，不能控制全里暴露或定位殘差因果來源。

{md(D5,'case_A_time_gap_decomposition.csv')}

非附近T2差42/36/33最多；每千日曆觀測小時用731×T5窗長，非每千車輛小時。非附近小型+44/+38/+34、普通機車+41/+37/+38、其他+1/+1/+1、未知−1/0/0；原I+57/+51/+50、O+28/+25/+23。完整互斥車種與原位置表不與調查端點重算。

## 12. Case B：原生代理、相應子群與面積尺度

{md(D5,'case_B_observation_specific_traffic_accident_background.csv',['village_name','metric','window','radius_m','regime','endpoint_average_proxy','N','N_near','P_near','P_area','SCI'])}

三項2025原合格來源保持9721/6037、1534.5/987.5、2018/1413.5；不加早峰機車。MC-PM第一當事人附近5/2三距離一致，是與較高代理件數方向相容的局部描述；但分母8/3，附近占比62.5%/66.7%，SCI恆安約7.956/5.003/3.794低於行仁17.480/10.882/8.118。件數與尺度方向不一致要同報。小型AM附近0/0→1/0→1/0，PM0/0→1/0→2/0，N1/4與2/2極稀疏，零不強推論。

{md(D5,'case_B_whole_village_to_local_comparison.csv')}

原全里AM4/15反向與PM11/5、第一當事人MC-PM8/3、小型AM1/4及PM2/2完整保留，恆安AM未知另表。2025全里60/59；原兩年115/98不混。W14非E0非同步，恆安端點6/26及6/12，行仁6/12；物理附近不是西向事故，車種僅PARTIAL，代理不是全年暴露。主資格ILLUSTRATIVE_COMPATIBILITY，加全里COUNTER_PATTERN／METRIC_SENSITIVE／SPARSE_CONTEXT，不稱直接效果。

## 13. Case C1：共享來源下件數、占比及年度

{md(D5,'case_C1_year_and_date_sensitivity.csv')}

古莊兩年附近件數15/16/16高於龍泉7/8/10，但龍泉兩年占比17.5/20/25%較高；古莊搜索面積占比小，兩年SCI反較高。2024同日代理情境全里18/47，near1/7、1/8、2/8；2025全里22/55，near6/8、7/8、8/8。30m占比2024龍泉11.1%低於古莊17.0%，2025龍泉36.4%高於古莊14.5%；2025SCI10/20m古莊較高、30m龍泉較高。MR0/.308827、JF9.53983/6.81371並有人口差，不歸因單一MR。2025端點76天，排除年也改事件母體，不能隔離日期效果。Shared source不等於全里暴露相等；Mixed Evidence保持，原I/O/U、車種、T5及傷人次完整另表。

## 14. Case D：MAIN／STRICT／逐觀測

{md(D5,'case_D_main_strict_proximity_comparison.csv')}

同172件MAIN41/50/56、STRICT35/45/51，不相加。24 MAIN三配對、16 STRICT兩配對、物理線702.259/513.837m；同年同窗98不同列涉15事故18觀測，全部情境1160列涉41事故24觀測，相應第一當事人子群35列涉12事故12觀測。實際逐觀測事件數、面積及SCI見case_D_observation_specific_analysis，不用MAIN聯集冒充該來源。Y172、mu172.071032、OFR.999587，非控制組、低風險或樣本外驗證；與C1仍有來源依賴。

## 15. 跨案例及敏感度

{md(D5,'cross_case_metric_sensitivity.csv')}

A附近差變號但差額主要NEITHER；B機車件數相容但SCI反向、小型車零稀疏；C1件數／占比／SCI／年度不一致；D觀測範圍差異。不同度量不可任挑有利方向。DIRECTION_CONSISTENT_ACROSS_RADII不代表三獨立研究；RADIUS／METRIC／YEAR_SENSITIVE及SPARSE_CONTEXT、UNRESOLVED分開。

## 16. 宏觀及微觀整合與Finding

{md(D6,'final_revised_evidence_registry.csv',['evidence_id','research_question','actual_result','evidence_qualification'])}

宏觀是環境條件平均的研究核心，原士林案例揭露解釋界限，後半部有限空間描述提供補充而非驗證更高層機制。原四里不補交通、不合11里樣本；交通未解釋殘差。原Finding與現行版本逐項對照表保留原結果、改動理由及新維度，不回寫舊報告。

## 17. 研究限制

{md(D6,'final_research_limitation_registry.csv',['limit_id','category','code','limitation'])}

限制保留主文：工作Datum／精度未認證、PRIMARY_DISTANCE_UNRESOLVED、755方向未知、全涉及不合格、第一當事人非肇責、同年同鐘點非同日同步、原生機車動作非去重旅次、EI022/EI064D及NA、固定路網與支持域、Outcome-aware目的性、已知結果後修訂、面積基準非真暴露、稀疏與共享來源、原Orange推論。地點文字755皆非空，但schema僅事故地點、轉錄細節未知，未有可靠道路名身分規格，不模糊文字歸路或額外下載查核。

## 18. 政策、發布及後續研究意涵

結果支持改善匿名事件鍵、datum及實際精度、同窗與穩定站點、車種／方向定義、保留歧義及尺度分層。不能按事故數或SCI排序個人風險、估工程減量或建立交通因果主張。原始逐事件／逐觀測、精確時地與Node／GIS證據HOLD；彙整小計數、Notebook及圖亦待權利與隱私審查。政府開放授權及例外、照片／第三方與OSM ODbL分開，不因私人repo免審。重建須精確pins／原兄弟來源及環境，單獨clone子集不保證重播。

## 19. 最終結論與合理研究範圍

已能描述原道路環境與事故負擔的條件關聯、原位置時段異質性、案例差距、局部代理、選定範圍內外件數組成與面積集中，以及尺度改變的方向差異。仍不能確認真實事故道路、同向事故、完整涉及、全年暴露、個人風險、交通因果／殘差因果或工程減量效果。新分析改善資訊，沒有提高道路可靠歸屬資格。

30項問題在final_research_question_answers及clarification逐項作答。完成本次最後有限修訂後停止，未知接受為最終限制，不為完整敘事再擴資料／改資格。RCP是獨立技術檢核，不解鎖P21。本輪只提六階段封存，不建立正式副本或Git寫入。正式87%，P21 STOP，原TV-P1 Yellow、TV-P1R B及空間／時間Orange保持，等待ChatGPT及學生最終研究驗收。
'''
 write(D6/'ATER_6R_Final_Integrated_Research_Report.md',report)
 rcp(D6,21,[D6/'ATER_6R_Final_Integrated_Research_Report.md'],'Final Finding index / presentation storyline')
 evidence=load(D6/'final_revised_evidence_registry.csv');idx=['# ATER-6R現行Finding索引\n\n原Finding不覆寫；每項獨立空間／車種／時間／方向／SCI資格見registry。']
 slides=[]
 for _,r in evidence.iterrows():
  idx.append(f'## {r.evidence_id} — {r.research_question}\n\n{r.actual_result}\n\n資格：{r.evidence_qualification}。表：{r.source_tables}；Notebook：ATER6R_Review.ipynb；圖：final_figure_registry。限制：非因果，原Orange，條件式接近性不是可靠歸屬。\n')
  slides.append(dict(slide=len(slides)+1,title=r.research_question,research_message=r.actual_result,concrete_values=r.actual_result,evidence_id=r.evidence_id,
   recommended_tables=r.source_tables,recommended_figures='See final_figure_registry and matching named A/B/C1/D/macro figures',necessary_limitations='Conditional coordinates; SCI not exposure rate; source/date/direction/vehicle limits preserved'))
 write(D6/'ATER_6R_Final_Finding_Index.md','\n'.join(idx));table(D6/'presentation_slide_registry.csv',slides)
 write(D6/'ATER_6R_Final_Presentation_Storyline.md','# 最終簡報敘事（10個證據段落；每段可拆頁）\n\n先講宏觀，再原四里、交通資料、四類七里及反向／限制，不另製PPT。\n\n'+pd.DataFrame(slides).to_markdown(index=False))
 rcp(D6,22,[D6/'ATER_6R_Final_Finding_Index.md',D6/'ATER_6R_Final_Presentation_Storyline.md'],'Review / table index')
 tables=['review_macro_village_background.csv','original_shilin_case_preservation_registry.csv','final_seven_proximity_count_share.csv','ambiguity_composition_summary.csv','final_observation_scope_difference.csv',
  'final_SCI_registry.csv','original_to_revised_finding_crosswalk.csv','final_revised_evidence_registry.csv','final_research_question_answers.csv','final_research_question_answer_clarification.csv']
 notebook(D6,'ATER6R_Review.ipynb',tables,registry,'宏觀仍核心；原四里Mixed保留；接近性163/208/232不提高歸路；A非附近差、B件數/SCI、C1年度/尺度及D逐觀測差異完整呈現。','ATER-6R final exploratory synthesis')
 table(D6/'final_table_registry.csv',[dict(stage=root.name,path=p.relative_to(K).as_posix(),sha256=sha(p),bytes=p.stat().st_size,privacy='See final six-stage proposal; event-level defaults HOLD') for root in [D4,D5,D6] for p in sorted(root.glob('*.csv'))])
 write(D6/'README.md','''# ATER-6R 最終研究整合

先讀Final_Integrated_Research_Report、Final_Finding_Index與Completion。synthesize → present → 原DSSI乾淨kernelReview → verify → coreseal RCP24 → 六階段proposal與Completion → finalcloseout及outerseal RCP25。原4/5/6及4R/5R不覆寫；所有晚期新增有addendum，seal排除自身。無事件點圖。SCI非暴露事故率，原研究限制及事後探索性不變。重建在相同兄弟來源獨立副本；不能覆寫本包或呼叫原producer。正式87%，P21 STOP。
''')
 rcp(D6,23,[D6/'ATER6R_Review.ipynb',D6/'final_figure_registry.csv',D6/'final_table_registry.csv'],'Clean review / independent verification / coreseal')
 print('RCP21-23 ready',len(registry),'final figures')
if __name__=='__main__':main()
