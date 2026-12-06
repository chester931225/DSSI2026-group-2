from commonR import *
import hashlib,base64

def present():
 assert (D4/'evidence/RCP07.json').exists()
 v=load(D4/'village_proximity_summary.csv');a=load(D4/'geometry_union_area_registry.csv');s=load(D4/'spatial_concentration_index_registry.csv')
 dg=load(D4/'road_candidate_ambiguity_diagnostic.csv');audit=load(D4/'observation_main_scope_difference_audit.csv')
 f=load(D4/'road_family_candidate_count_range.csv');plt=plots(D4);registry=[]
 names=load(O4/'village_accident_reconciliation.csv').set_index('village_id').village_name.to_dict()
 specs=[('01_unique_and_proximity.png','原唯一候選與空間接近性（MAIN；各距離755）',v.loc[v.geometry_scope.eq('MAIN')],['original_unique_selected','NEAR_SELECTED_SCOPE'],'事件數'),
  ('02_four_proximity_classes.png','四類接近性：BOTH只計一次',v.loc[v.geometry_scope.eq('MAIN')],PROX,'事件數'),
  ('03_candidate_ambiguity.png','原歧義原因非互斥，不能加總事故',dg.loc[dg.geometry_scope.eq('MAIN')&dg.original_class.eq('AMBIGUOUS')],['multiple_family','parallel','grade','multiple_survey','shared_boundary'],'原因事件數（非互斥）'),
  ('04_family_qualifications.png','候選家族L/U：非真實事故上下界',f.loc[f.geometry_scope.eq('MAIN')],['L','U'],'條件式候選集合事件數'),
  ('05_area_share.png','MAIN搜索聯集面積占固定里面積',a.loc[a.scope_key.eq('MAIN')],['area_share'],'面積占比'),
  ('06_SCI.png','MAIN事故空間集中比（非交通暴露事故率）',s.loc[s.scope_key.eq('MAIN')&s.regime.eq('ALL_2024_2025')],['SCI'],'SCI（非交通暴露事故率）')]
 for file,title,data,cols,ylabel in specs:
  fig,axes=plt.subplots(1,3,figsize=(15,5))
  for ax,r in zip(axes,[10,20,30]):
   g=data.loc[data.radius_m.eq(r)]
   if 'village_id' in g:
    tab=g.groupby('village_id')[cols].sum(min_count=1).reindex(IDS);tab.index=[names.get(x,x) for x in tab.index]
    tab.plot.bar(ax=ax,rot=35)
   ax.set_title(f'{r}m');ax.set_ylabel(ylabel);ax.set_xlabel('固定七里')
  finish(D4,fig,file,title,'village_proximity_summary / road_candidate_ambiguity / geometry_union_area / SCI',registry)
 fig,ax=plt.subplots(figsize=(9,5));audit.loc[audit.regime.eq('SAME_YEAR_AND_CLOCK')].plot.bar(x='case_role',y='different_rows',ax=ax,legend=False,rot=0)
 ax.set_xlabel('角色');ax.set_ylabel('事件×觀測×距離不同判定列（不是事故數）')
 finish(D4,fig,'07_observation_scope_difference.png','MAIN聯集與逐觀測範圍差異','observation_main_scope_difference_audit.csv',registry)
 table(D4/'figure_registry.csv',registry)
 tables=['village_proximity_summary.csv','road_family_candidate_count_range.csv','observation_main_scope_difference_audit.csv',
  'geometry_union_area_registry.csv','geometry_buffer_precision_audit.csv','spatial_concentration_index_registry.csv','external_review_numeric_reconciliation.csv','location_text_availability_review.csv']
 findings='既有工作座標下接近性與原唯一配對為不同維度；事件、ID、資格皆不變。SCI為面積相對集中，不是交通暴露事故率。全半徑／逐觀測範圍及未知保留。'
 notebook(D4,'ATER4R_Review.ipynb',tables,registry,findings,'ATER-4R post-result exploratory spatial proximity')
 write(D4/'README.md','''# ATER-4R

原4/5/6唯讀。freeze → build → review present → 原DSSI乾淨kernel只讀保存結果 → review verify。RCP00–09。逐事件／逐觀測連結及幾何證據本機HOLD。CSV空欄NA；原0不改。完整8,339候選含原3筆補正，未重做背景路網搜索。高精度buffer256/512核面積，不用buffer取代精確接近性旗標。程式需原兄弟來源結構；重建用獨立副本，既有完成檔不覆寫。正式87%，P21 STOP。
''')
 text=f'''# ATER-4R — Spatial Proximity and Candidate-set Analysis

更新：{now()}。已知原結果後的探索性修訂，技術結果見independent_verification.json；待人工研究接受。原唯一道路歸屬資格不提高。

## 原分類與新接近性

{v.to_markdown(index=False)}

ROAD_ONLY／SURVEY_ONLY／BOTH／NEITHER互斥，UNKNOWN另列；NEAR為前三類聯集，BOTH不重算。原AMBIGUOUS可有接近性但仍不可靠歸屬。MAIN755及龍門STRICT_D172分開；三半徑巢狀不是獨立樣本。PRIMARY_DISTANCE_UNRESOLVED，工作Datum及精度未認證，事故方向全UNKNOWN。

## 觀測範圍與MAIN

{audit.to_markdown(index=False)}

觀測鍵為village＋role＋原observation_id的SHA，已驗唯一；完整來源邊與里內有效片段取原ID交集，使用該觀測兩端全部原Node，無新中心或路由。判定不同列不等於不重複事故，完整不同事件及觀測數另列。D原MAIN24、STRICT16及各來源範圍不混用。

## 面積與SCI

EPSG:3826固定有效原邊／原Node與未修復里界建立buffer聯集，再裁里。road-only、survey-only、overlap及聯集保存；精度quad_segs256對512獨立面積收斂，容差事前固定1e-4。點接近性用原ID或精確距離，不以內接buffer裁掉近邊界點。原S0歸里不改；不在原面內的事件保留原分析且分開標記，SCI只用面域相容事件分子及同子群全里分母。

SCI=(N_near/N)/(A_near/A)。N=0或面積無資格為NA，原near=0且分母有效時可為觀測0；不是個人風險、交通暴露事故率或統計顯著性。逐觀測N限同年、同窗、相應第一當事人；未知車種另列，不以755取代子群分母，不平均SCI成里分數。

## 候選集合、語意及核對

完整8,339候選依原family定義：無名Way不是已驗物理街道，同名不強併、無名不排除。L非空全目標、U有目標只是候選集合資格，不是真實事故上下界。多家族／平行／grade等原因非互斥。原事故位置I/O/U與新接近性不同；第一當事人非責任人、全部涉及僅True下界，其餘Unknown，方向不補值。

{load(D4/'external_review_numeric_reconciliation.csv').to_markdown(index=False)}

外部數字只在完成本機計算後比較，不作強制預期。若有差異保留來源粒度與原因。地址欄只用ID／年度／地點欄白名單核非缺失比例，未保存地址內容；schema沒有可靠道路名稱身分定義，不做模糊文字歸路或擴查。官方來源及©OpenStreetMap contributors／ODbL義務保持。

原資料、4/5/6 seal、PROJECT、AGENTS、ignore及Git均不改。保存Review只讀彙整表／無事故點圖；原始事件、精確時地及事件×觀測資料HOLD。獨立驗證及本機seal後依授權進5R。正式87%，P21 STOP。
'''
 write(D4/'ATER_4R_Completion_Report.md',text)
 rcp(D4,8,[D4/'ATER_4R_Completion_Report.md',D4/'ATER4R_Review.ipynb',D4/'figure_registry.csv'],'Clean saved-output kernel; independent verify and seal')
 print('RCP08 presentation ready')

def verify():
 assert not (D4/'independent_verification.json').exists();protected();verify_pins(D4)
 from shapely.geometry import Point
 from shapely import wkt
 from shapely.ops import unary_union
 import geopandas as gp
 m=load(O4/'accident_spatial_match_registry.csv');p=load(D4/'accident_spatial_proximity_registry.csv')
 pd.testing.assert_frame_equal(p[m.columns],m)
 assert p.proximity_class.tolist()==[prox(a,b) for a,b in zip(m.selected_road_nearby,m.survey_complex_nearby)]
 assert p.groupby(['event_key','geometry_scope']).near_selected_scope.apply(lambda x: all(a<=b for a,b in zip(x,x.iloc[1:]))).all()
 o=load(D4/'observation_scope_key_registry.csv');op=load(D4/'observation_specific_proximity_registry.csv')
 assert len(o)==62 and o.observation_key.is_unique and not op.duplicated(['event_key','observation_key','radius_m']).any()
 mm=m.loc[m.geometry_scope.eq('MAIN')].set_index(['event_key','radius_m']);oo=o.set_index('observation_key')
 for _,r in op.iterrows():
  z=oo.loc[r.observation_key];q=mm.loc[(r.event_key,r.radius_m)]
  a=bool(set(arr(z.original_directed_edge_ids))&set(arr(q.selected_edge_candidates)));b=bool({z.upstream_site,z.downstream_site}&set(arr(q.survey_site_candidates)))
  assert r.observation_specific_union_nearby==(a or b) and r.observation_specific_proximity_class==prox(a,b)
 # Independent reconstruction from original effective edges/Nodes and untouched polygons.
 bnd=gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp');polys={str(r.CPTVID):r.geometry for _,r in bnd.iterrows()}
 ed=load(O4/'selected_original_edge_registry.csv');nodes=load(O4/'selected_survey_intersection_registry.csv')
 defs=load(D4/'scope_geometry_definition_registry.csv');areas=load(D4/'geometry_union_area_registry.csv')
 check=0
 for _,d in defs.iterrows():
  es=ed.loc[ed.village_id.eq(d.village_id)&ed.geometry_scope.eq('MAIN')&ed.directed_edge_id.isin(arr(d.edge_ids))].drop_duplicates('directed_edge_id')
  road=unary_union([wkt.loads(x) for x in es.effective_geometry_wkt]);ns=nodes.loc[nodes.site_proxy.isin(arr(d.sites))].drop_duplicates('node_id')
  node=unary_union([Point(r.x_m,r.y_m) for _,r in ns.iterrows()]);polygon=polys[d.village_id]
  for _,a in areas.loc[areas.village_id.eq(d.village_id)&areas.scope_key.eq(d.scope_key)].iterrows():
   hi=road.buffer(a.radius_m,quad_segs=512).union(node.buffer(a.radius_m,quad_segs=512)).intersection(polygon)
   assert abs(hi.area-a.clipped_union_area_m2)/hi.area<1e-4
   assert abs(a.road_only_area_m2+a.survey_only_area_m2+a.overlap_area_m2-a.clipped_union_area_m2)<1e-6
   assert abs(a.original_village_area_m2-polygon.area)<1e-6;check+=1
 al=load(D4/'numerator_denominator_alignment_registry.csv');assert al.saved_flag_matches_exact.all()
 sci=load(D4/'spatial_concentration_index_registry.csv')
 ev=load(O4/'micro_accident_event_registry.csv');tv=load(O4/'accident_exact_time_window_registry.csv');vv=load(O4/'accident_event_vehicle_registry.csv')
 events=ev.merge(tv[['event_key','exact_AM_07_09','exact_PM_17_19']],on='event_key').merge(vv[['event_key','first_party_civilian_small','first_party_ordinary_motorcycle','official_label']],on='event_key')
 for _,s in sci.iterrows():
  h=al.loc[al.village_id.eq(s.village_id)&al.scope_key.eq(s.scope_key)&al.radius_m.eq(s.radius_m)].merge(events,on=['event_key','village_id'])
  if s.regime.startswith('YEAR_'):h=h.loc[h.source_year.eq(int(s.regime[-4:]))]
  elif s.regime.startswith('OBS_'):
   z=oo.loc[s.scope_key];h=h.loc[h.source_year.eq(z.calendar_year)];h=h.loc[h.exact_AM_07_09 if z.window=='07-09' else h.exact_PM_17_19]
   if s.regime=='OBS_YEAR_CLOCK_FIRST_PARTY':h=h.loc[h.first_party_civilian_small.eq(True) if z.metric.endswith('SMALL') else h.first_party_ordinary_motorcycle.eq(True)]
   elif s.regime=='OBS_YEAR_CLOCK_UNKNOWN_VEHICLE':h=h.loc[h.official_label.isna()]
  h=h.loc[h.original_polygon_covers];assert len(h)==s.N and h.exact_union_near.sum()==s.N_near
  if s.N and s.P_area>0:assert abs(s.SCI-(s.N_near/s.N)/s.P_area)<1e-9
  else:assert pd.isna(s.SCI)
 # Independent candidate grouping and nonempty-set predicates, not producer PASS.
 rc=load(O6/'evidence/spatial_candidate_completeness/accident_road_candidate_registry.complete.csv')
 ranges=load(D4/'road_family_candidate_set_registry.csv');groups={k:g for k,g in rc.groupby(['event_key','geometry_scope'])}
 for _,x in ranges.iterrows():
  g=groups.get((x.event_key,x.geometry_scope),rc.iloc[:0]);f=set(g.loc[g.distance_m.le(x.radius_m),'road_family'])
  assert x.L_qualifies==(bool(f) and f=={x.target_family}) and x.U_qualifies==(x.target_family in f)
 nb=read(D4/'ATER4R_Review.ipynb');cc=[x for x in nb['cells'] if x['cell_type']=='code'];assert all(x.get('execution_count') is not None for x in cc)
 assert not any(y['output_type']=='error' for x in cc for y in x.get('outputs',[]))
 imgs=[hashlib.sha256(base64.b64decode(''.join(y['data']['image/png']))).hexdigest() for x in cc for y in x.get('outputs',[]) if 'image/png' in y.get('data',{})]
 assert set(imgs)=={sha(D4/x) for x in load(D4/'figure_registry.csv').figure}
 result=dict(status='PASS',created=now(),events=755,original_classes_unchanged=2781,complete_candidate_rows=8339,observations=62,
  observation_event_radius_rows=len(op),areas_independently_reconstructed=check,SCI_rows_independently_verified=len(sci),
  point_polygon_incompatible_unique_events=int(al.loc[~al.original_polygon_covers,'event_key'].nunique()),
  buffer_approximation_difference_rows=int(al.approximate_buffer_boundary_difference.sum()),reliable_road_attribution=False,
  primary_distance='PRIMARY_DISTANCE_UNRESOLVED',original_sources_unchanged=True,Review_code_cells=len(cc),embedded_PNGs=len(imgs),Git_writes=False,progress=87,P21='STOP')
 save(D4/'independent_verification.json',result);rcp(D4,9,[D4/'independent_verification.json'],'Seal4R then enter5R');sealR(D4,'ATER-4R')
 print(json.dumps(result))
if __name__=='__main__':present() if sys.argv[1]=='present' else verify()
