from common5R import *
import base64,hashlib

def present():
 assert (D5/'evidence/RCP15.json').exists() and not (D5/'evidence/RCP16.json').exists()
 table(D5/'cross_case_proximity_comparison.csv',load(D4/'village_proximity_summary.csv'))
 table(D5/'cross_case_metric_sensitivity.csv',load(D5/'cross_case_radius_year_metric_sensitivity.csv'))
 table(D5/'revised_hypothesis_support_and_counterevidence.csv',load(D5/'support_and_counterevidence_registry.csv'))
 reg=[];plt=plots(D5)
 for original,new in [('01_unique_and_proximity.png','01_unique_and_proximity.png'),('03_candidate_ambiguity.png','02_ambiguity.png'),('02_four_proximity_classes.png','03_four_classes.png'),('05_area_share.png','17_seven_area_share.png'),('06_SCI.png','18_seven_SCI.png')]:
  src=D4/'figures'/original;dest=D5/'figures'/new;dest.parent.mkdir(parents=True,exist_ok=True)
  with dest.open('xb') as f:f.write(src.read_bytes())
  reg.append(dict(figure='figures/'+new,title='沿用4R：'+original,source_tables='Exact4R figure; sourceSHA='+sha(src),publication='REVIEW_AGGREGATE_ONLY',exact_event_points=False,attribution=FOOT))
 for file,title,inputfile,filter_scope in [
  ('04_A_gap.png','A雙連−光能：附近與非附近差合78','case_A_revised_gap_decomposition.csv',None),
  ('05_A_time.png','A非附近T5差距：日曆時數分母另列','case_A_time_gap_decomposition.csv','NEITHER'),
  ('06_A_vehicle.png','A非附近第一當事人車種差距','case_A_vehicle_gap_decomposition.csv','NEITHER'),
  ('07_A_position.png','A非附近原I/O/U差距（非調查路口分類）','case_A_original_location_gap_decomposition.csv','NEITHER')]:
  x=load(D5/inputfile)
  if filter_scope:x=x.loc[x.scope.eq(filter_scope)]
  if 'proximity_class' in x:x=x.loc[x.proximity_class.isin(['NEAR_SELECTED_SCOPE','NEITHER'])];cat='proximity_class'
  else:cat='category'
  fig,ax=plt.subplots(figsize=(10,5));x.pivot(index=cat,columns='radius_m',values='signed_shuanglian_minus_guangneng').plot.bar(ax=ax,rot=0)
  ax.set_ylabel('雙連減光能觀測件數差');ax.set_xlabel('互斥分類');ax.axhline(0,color='black',lw=.6)
  finish(D5,fig,file,title,inputfile,reg)
 b=load(D5/'case_B_observation_specific_traffic_accident_background.csv');b=b.loc[b.regime.eq('OBS_YEAR_CLOCK_FIRST_PARTY')].copy()
 b['comparison']=np.where(b.metric.str.endswith('SMALL'),'小型車','普通機車')+' '+b.window
 fig,axes=plt.subplots(1,3,figsize=(13,4.5))
 for ax,(key,g) in zip(axes,b.loc[b.radius_m.eq(10)].groupby('comparison',sort=False)):
  g.plot.bar(x='village_name',y='endpoint_average_proxy',ax=ax,legend=False,rot=0);ax.set_title(key);ax.set_ylabel('指定日兩小時端點平均事件')
 finish(D5,fig,'08_B_traffic.png','B原三項合格代理；2025 W14非同步','case_B_observation_specific_traffic_accident_background.csv',reg)
 for file,title,value,ylabel in [('09_B_local_counts.png','B同年／窗／第一當事人附近件數','N_near','觀測事件數'),
  ('10_B_SCI.png','B SCI：非交通暴露事故率','SCI','SCI（非交通暴露事故率）'),
  ('11_B_share.png','B子群事故接近占比：分母不同且稀疏','P_near','同年／窗／第一當事人子群比例')]:
  fig,axes=plt.subplots(1,3,figsize=(14,5))
  for ax,radius in zip(axes,[10,20,30]):
   b.loc[b.radius_m.eq(radius)].pivot(index='comparison',columns='village_name',values=value).plot.bar(ax=ax,rot=30)
   ax.set_title(str(radius)+'m');ax.set_ylabel(ylabel);ax.set_xlabel('原三個比較')
  finish(D5,fig,file,title,'case_B_observation_specific_traffic_accident_background.csv',reg)
 c=load(D5/'case_C1_count_share_concentration_comparison.csv');names={IDS[4]:'龍泉里',IDS[5]:'古莊里'}
 fig,axes=plt.subplots(1,3,figsize=(14,5))
 for ax,measure,label in zip(axes,['N_near','P_near','SCI'],['附近事件數','附近事件占比','SCI（非交通暴露事故率）']):
  g=c.loc[c.regime.eq('ALL_2024_2025')].copy();g['里']=g.village_id.map(names)
  g.pivot(index='radius_m',columns='里',values=measure).plot.bar(ax=ax,rot=0);ax.set_xlabel('半徑m');ax.set_ylabel(label)
 finish(D5,fig,'12_C1_metrics.png','C1兩年：件數、占比與SCI不等同','case_C1_count_share_concentration_comparison.csv',reg)
 fig,axes=plt.subplots(1,2,figsize=(12,5))
 for ax,year in zip(axes,[2024,2025]):
  g=c.loc[c.regime.eq('YEAR_'+str(year))].copy();g['里']=g.village_id.map(names)
  g.pivot(index='radius_m',columns='里',values='P_near').plot.bar(ax=ax,rot=0);ax.set_title(str(year)+('同日代理' if year==2024 else '76天異日代理'));ax.set_ylabel('附近事件占比');ax.set_xlabel('半徑m')
 finish(D5,fig,'13_C1_years.png','C1分年占比：年度與日期條件同時改變','case_C1_year_and_date_sensitivity.csv',reg)
 env=load(D5/'case_environment_comparison.csv');g=env.loc[env.case_type.eq('C1')&env.variable.isin(['RD','MR','JF'])]
 fig,axes=plt.subplots(1,3,figsize=(12,4.5))
 for ax,(_,r) in zip(axes,g.iterrows()):ax.bar(['龍泉','古莊'],[r.value_a,r.value_b]);ax.set_ylabel(r.variable);ax.set_title(r.variable)
 finish(D5,fig,'14_C1_environment.png','C1核心道路環境：不將差異歸因單一變數','case_environment_comparison.csv',reg)
 d=load(D5/'case_D_main_strict_proximity_comparison.csv');d=d.loc[d.regime.eq('ALL_2024_2025')]
 fig,ax=plt.subplots(figsize=(9,5));d.pivot(index='radius_m',columns='scope_key',values='N_near').plot.bar(ax=ax,rot=0);ax.set_ylabel('相同172件母體中附近件數');ax.set_xlabel('半徑m')
 finish(D5,fig,'15_D_scopes.png','D MAIN與STRICT_D不相加','case_D_main_strict_proximity_comparison.csv',reg)
 dif=load(D5/'case_D_observation_scope_difference.csv')
 fig,ax=plt.subplots(figsize=(11,5));ax.bar(['全部事件×觀測×距離','同年同窗','再限第一當事人車種'],dif.different_rows);ax.set_ylabel('不同判定列（不是不重複事故）')
 finish(D5,fig,'16_D_observations.png','D逐觀測範圍與MAIN聯集差異','case_D_observation_scope_difference.csv',reg)
 reg=sorted(reg,key=lambda x:x['figure']);table(D5/'figure_registry.csv',reg)
 # Every user figure requirement maps to actual figures, with combinations explicit.
 req=['七里唯一與接近性','候選歧義','四類接近性','A78差','A時段','A車種','A原位置','B三交通代理','B全里至局部','B面積及占比','B交通及SCI','C1件數占比','C1年度','C1環境型態','D MAIN STRICT','D逐觀測','七里面積','七里SCI','跨案例支持反向矩陣']
 refs=[['01'],['02'],['03'],['04'],['05'],['06'],['07'],['08'],['09'],['11','17'],['08','10'],['12'],['13'],['14'],['15'],['16'],['17'],['18'],[]]
 table(D5/'requested_figure_coverage.csv',[dict(requirement=i+1,description=x,expression='Combined saved figures and complete tables; no invented missing result',
  figure=json.dumps([z['figure'] for z in reg if z['figure'].split('/')[1][:2] in refs[i]]),
  table='support_and_counterevidence_registry.csv' if i==18 else 'case_C1_accident_type_comparison.csv' if i==13 else 'case_B_whole_village_to_local_comparison.csv' if i==8 else '') for i,x in enumerate(req)])
 tables=['case_A_revised_gap_decomposition.csv','case_A_time_gap_decomposition.csv','case_A_vehicle_gap_decomposition.csv','case_A_original_location_gap_decomposition.csv',
  'case_B_whole_village_to_local_comparison.csv','case_B_observation_specific_traffic_accident_background.csv','case_C1_year_and_date_sensitivity.csv',
  'case_D_main_strict_proximity_comparison.csv','case_D_observation_specific_analysis.csv','cross_case_metric_sensitivity.csv','support_and_counterevidence_registry.csv']
 notebook(D5,'ATER5R_Review.ipynb',tables,reg,'原78差在三距離主要非附近；B晚峰機車局部5/2但SCI方向不同；C1件數／占比／年度及SCI敏感；D MAIN不是每筆觀測範圍。全部為事後探索。','ATER-5R refined case description')
 write(D5/'README.md','''# ATER-5R

只讀sealed4R。analyze → review present → 原DSSI乾淨kernel讀保存表／圖 → review verify。RCP10–17。所有三半徑、年、原車種／時窗／來源範圍分開，不平均SCI，不將SCI稱風險或暴露事故率。完整欄位見各CSV及4R Protocol，NA不是0。重建在相同兄弟來源的獨立副本。正式87%，P21 STOP。
''')
 ev=load(D5/'support_and_counterevidence_registry.csv')
 specific=[('A','case_A_revised_gap_decomposition.csv'),('B','case_B_observation_specific_traffic_accident_background.csv'),('C1','case_C1_year_and_date_sensitivity.csv'),('D','case_D_main_strict_proximity_comparison.csv')]
 for role,file in specific:
  ee=ev.loc[ev.case_type.eq(role)].iloc[0]
  write(D5/f'revised_case_interpretation_cards/Case_{role}.md',f'''# Case {role} 修訂研究卡

研究定位：已知原結果後的探索修訂。原七里、選樣門檻、交通來源及模型不改。

證據：{ee.qualification}。支持：{ee.support}。反向／限制：{ee.counterevidence}。

{load(D5/file).to_markdown(index=False)}

同年同窗、第一當事人及實際觀測空間仍不等於同向事故、完整涉及或同調查日。CRS／精度未認證，PRIMARY_DISTANCE_UNRESOLVED；SCI不是交通暴露事故率。完整環境／原模型／來源依賴、稀疏事件及所有半徑另見本包表。正式87%，P21 STOP。
''')
 text=f'''# ATER-5R — Refined Case-based Traffic Activity and Accident Analysis

更新：{now()}。只讀4R保存成果，獨立驗證另見JSON。事後探索，不新增模型／檢定或可靠歸屬。全里755件原母體不變。

## Case A：差額主要非附近，但不是已確認其他道路

{load(D5/'case_A_revised_gap_decomposition.csv').to_markdown(index=False)}

三距離NEAR差為−7／+2／+5，NEITHER+85／+76／+73，各合78。範圍外09–17差42／36／33最大，完整帶符號T5及每千日曆觀測小時（731日乘原窗長）另表，不稱每千車輛小時率。第一當事人小型／機車／其他已知／未知及原I/O/U各自互斥分解，原位置路口不混調查端點。共享承德代理不控制全里交通，不解釋殘差因果。

## Case B：件數與尺度不同

{b[['village_name','metric','window','radius_m','endpoint_average_proxy','N','N_near','P_near','P_area','SCI']].to_markdown(index=False)}

只限原三2025比較。晚峰機車附近5／2跨半徑一致，但N8／3、占比62.5%／66.7%，恆安搜索面積占比較大，SCI約7.956／17.480、5.003／10.882、3.794／8.118，方向與交通代理及原件數不同。早峰小型附近0/0→1/0→1/0，晚峰小型0/0→1/0→2/0，分母僅1/4及2/2，稀疏零不能強結論。恆安早峰另有未知車種事件，表內保留。全里全部車種AM4/15及PM11/5；相應第一當事人MC-PM8/3、SMALL-AM1/4、PM2/2，原反向背景不刪。W14非E0，6/26–6/12對6/12–6/12、方位未知、車種PARTIAL，非全年暴露。

## Case C1：件數、占比、SCI及年度不能互換

{c.to_markdown(index=False)}

兩年附近7/15、8/16、10/16，古莊件數較高；龍泉占比17.5%/20%/25%，高於古莊14.706%/15.686%/15.686%。但古莊面積占比小，兩年SCI較高。2024同日代理情境18/47、附近1/7、1/8、2/8；2025為22/55、6/8、7/8、8/8。30m占比2024龍泉11.1%低於古莊17.0%，2025則36.4%高於14.5%；2025 SCI亦隨半徑改方向。保留MR0/.308827、JF9.53983/6.81371等差與其他人口環境，不能歸因MR。2025端點相差76天，排除2025也改年度事故母體，不隔離日期效果。Mixed Evidence保留。

## Case D：全里近擬合不是完整局部解釋

{d.to_markdown(index=False)}

MAIN附近41/50/56，STRICT_D35/45/51，同172件不相加。原MAIN24觀測三配對、STRICT16兩配對，物理線702.259/513.837m；逐觀測同年同窗98不同判定列涉及15事故及18觀測，不能拿MAIN代替。Y172、mu172.071032、OFR.999587，龍門不是控制組、低風險里或樣本外驗證，與C1來源仍共享。

## 跨案例支持、反向與限制

{ev.to_markdown(index=False)}

支持的是已保存原生來源、有限空間／時段／車種的描述補充；件數、占比、SCI、年度、距離有不同方向。SCI是相對面積均勻基準的描述，不是假設事故應均勻，更非交通暴露事故率／個人風險。零、未知與NA分開，無新檢定、交通加權、模型或有效樣本N。原唯一配對及來源依賴不改，EI022/EI064D警告保留。所有表與18張圖、4張研究卡及保存Review併讀；獨立PASS及seal後依授權進6R。正式87%，P21 STOP。
'''
 write(D5/'ATER_5R_Completion_Report.md',text)
 rcp(D5,16,[D5/'ATER_5R_Completion_Report.md',D5/'ATER5R_Review.ipynb',D5/'figure_registry.csv'],'Clean review / independent verification / seal')
 print('RCP16 presentation complete',len(reg),'figures')

def verify():
 assert not (D5/'independent_verification.json').exists();protected();verify_pins(D5)
 p=load(D4/'spatial_proximity_time_vehicle_registry.csv');g=load(D5/'case_A_revised_gap_decomposition.csv')
 for _,r in g.iterrows():
  z=p.loc[p.geometry_scope.eq('MAIN')&p.radius_m.eq(r.radius_m)]
  z=z.loc[z.near_selected_scope] if r.proximity_class=='NEAR_SELECTED_SCOPE' else z.loc[z.proximity_class.eq(r.proximity_class)]
  assert int(z.village_id.eq(IDS[1]).sum())-int(z.village_id.eq(IDS[0]).sum())==r.signed_shuanglian_minus_guangneng
 assert g.loc[g.proximity_class.isin(PROX)].groupby('radius_m').signed_shuanglian_minus_guangneng.sum().eq(78).all()
 for file in ['case_A_time_gap_decomposition.csv','case_A_vehicle_gap_decomposition.csv','case_A_original_location_gap_decomposition.csv']:
  x=load(D5/file)
  for radius in [10,20,30]:
   assert x.loc[x.radius_m.eq(radius)&x.scope.eq('ALL'),'signed_shuanglian_minus_guangneng'].sum()==78
   for scope in ['NEAR','NEITHER','UNKNOWN']:
    actual=x.loc[x.radius_m.eq(radius)&x.scope.eq(scope),'signed_shuanglian_minus_guangneng'].sum()
    expected=g.loc[g.radius_m.eq(radius)&g.proximity_class.eq('NEAR_SELECTED_SCOPE' if scope=='NEAR' else scope),'signed_shuanglian_minus_guangneng'].iloc[0]
    assert actual==expected
   if 'time_gap' in file:
    for _,r in x.loc[x.radius_m.eq(radius)].iterrows():
     h=731*dict(T1=3,T2=8,T3=2,T4=3,T5=8)[r.category];assert r.calendar_observation_hours==h
     assert abs(r.difference_per_1000_calendar_hours-r.signed_shuanglian_minus_guangneng/h*1000)<1e-10
 bs=load(D5/'case_B_observation_specific_traffic_accident_background.csv');obs=load(D4/'observation_scope_key_registry.csv').set_index('observation_key')
 op=load(D4/'observation_event_time_vehicle_linkage.csv')
 for _,r in bs.iterrows():
  z=op.loc[op.observation_key.eq(r.observation_key)&op.radius_m.eq(r.radius_m)&op.same_year_clock]
  if r.regime=='OBS_YEAR_CLOCK_FIRST_PARTY':z=z.loc[z.same_vehicle]
  elif r.regime=='OBS_YEAR_CLOCK_UNKNOWN_VEHICLE':z=z.loc[z.first_party_group.eq('UNKNOWN')]
  assert len(z)==r.N and z.observation_specific_union_nearby.sum()==r.N_near
  if r.N:assert abs(r.SCI-r.N_near/r.N/r.P_area)<1e-9
  else:assert pd.isna(r.SCI)
 assert bs.observation_key.nunique()==6
 bg=load(D5/'case_B_whole_village_to_local_comparison.csv');assert set(bg.calendar_year)=={2025}
 c=load(D5/'case_C1_year_and_date_sensitivity.csv')
 for _,r in c.iterrows():
  x=p.loc[p.village_id.eq(r.village_id)&p.geometry_scope.eq('MAIN')&p.radius_m.eq(r.radius_m)]
  if r.regime.startswith('YEAR_'):x=x.loc[x.source_year.eq(int(r.regime[-4:]))]
  assert len(x)==r.N and x.near_selected_scope.sum()==r.N_near
 d=load(D5/'case_D_main_strict_proximity_comparison.csv')
 for _,r in d.iterrows():
  x=p.loc[p.village_id.eq(r.village_id)&p.geometry_scope.eq(r.scope_key)&p.radius_m.eq(r.radius_m)]
  if r.regime.startswith('YEAR_'):x=x.loc[x.source_year.eq(int(r.regime[-4:]))]
  assert len(x)==r.N and x.near_selected_scope.sum()==r.N_near
 nb=read(D5/'ATER5R_Review.ipynb');cc=[x for x in nb['cells'] if x['cell_type']=='code'];assert all(x.get('execution_count') is not None for x in cc)
 assert not any(y['output_type']=='error' for x in cc for y in x.get('outputs',[]))
 png=[hashlib.sha256(base64.b64decode(''.join(y['data']['image/png']))).hexdigest() for x in cc for y in x.get('outputs',[]) if 'image/png' in y.get('data',{})]
 assert set(png)=={sha(D5/x) for x in load(D5/'figure_registry.csv').figure}
 result=dict(status='PASS',created=now(),A_signed_gap_all_radii=78,B_qualified_comparisons=3,B_observation_scopes=6,B_local_rows_checked=len(bs),
  C1_year_rows_checked=len(c),D_MAIN_STRICT_rows_checked=len(d),zero_unknown_NA_preserved=True,whole_village_counterpattern_retained=True,
  SCI_not_exposure_rate=True,Review_code_cells=len(cc),embedded_PNGs=len(png),new_models=0,new_tests=0,Git_writes=False,progress=87,P21='STOP')
 save(D5/'independent_verification.json',result);rcp(D5,17,[D5/'independent_verification.json'],'Seal5R then6R');sealR(D5,'ATER-5R');print(json.dumps(result))
if __name__=='__main__':present() if sys.argv[1]=='present' else verify()
