from common6 import *
import shutil
from shapely import wkt

def main():
 assert (D/'evidence/CP22.json').exists() and not (D/'final_figure_registry.csv').exists()
 plt=plots(D);figs=[]
 def done(fig,name,title,source,main=True):
  finish(D,fig,name,title,source,figs)
  figs[-1].update(reused_original=False,new_figure=True,suitable_main_text=main,suitable_appendix=True,publication='REVIEW_AGGREGATE_NO_EVENT_POINTS',source_SHA256=None)
 def reuse(path,title,source,main=True):
  assert path.exists()
  figs.append(dict(figure=Path(os.path.relpath(path,D)).as_posix(),title=title,source_tables=source,publication='REVIEW_EXISTING_AGGREGATE_NO_EVENT_POINTS',
   exact_event_points=False,attribution='Original attribution retained; government sources and OSM ODbL separately apply',reused_original=True,new_figure=False,
   suitable_main_text=main,suitable_appendix=True,source_SHA256=sha(path)))
 def boxes(name,title,rows):
  fig,ax=plt.subplots(figsize=(12,5));ax.axis('off')
  for i,(head,body) in enumerate(rows):
   y=.86-i*.25;ax.text(.02,y,head,fontsize=14,weight='bold',transform=ax.transAxes)
   ax.text(.26,y,body,fontsize=11,va='center',transform=ax.transAxes,bbox=dict(boxstyle='round',fc='#e9f0f4',ec='#52758b'))
  done(fig,name,title,'integrated_research_evidence_registry.csv; cross_case_research_question_matrix.csv')
 boxes('01_research_framework.png','同一研究問題，三種分析層次與證據資格',[
  ('全市456里','道路／人口環境 → 原保存PPML條件平均\n原空間與時間Orange；不重估'),
  ('原士林四里','名山／天和、新安／翠山：模型解釋界限\n沒有目前合格交通Q1，不補造流量'),
  ('新接受七里','A／B／C1／D：原生端點事件與事故背景\n755操作性事件；道路結果僅條件式')])
 reuse(S32/'figures/02_environment_distributions.png','全456與固定候選都市環境支持域','Original ATER-3.2 environment distribution and master')
 reuse(S32/'figures/03_accident_burden_distributions.png','全市及候選事故負擔尺度','Original ATER-3.2 accident burden comparisons')
 effects=load(D/'original_burden_effects.csv');core=effects.loc[effects.model_id.eq('C7B-Y1-JF')]
 fig,ax=plt.subplots(figsize=(10,4));ax.barh(core.variable,core.CMR_percent);ax.axvline(0,color='black',lw=.6);ax.set(xlabel='保存CMR相對變化（%）；各變數原增量不同',ylabel='原模型變數');ax.text(.99,.02,'原點估計；SE／CI／p未具正式資格',transform=ax.transAxes,ha='right',fontsize=9)
 done(fig,'04_macro_saved_point_estimates.png','C7B-Y1-JF：條件關聯，不是個人風險或交通效果','original_burden_effects.csv')
 loc=load(D/'original_location_count_composition_bridge.csv');tm=load(D/'original_temporal_effects.csv')
 tm=tm.loc[tm.specification_id.eq('M74-01')&tm.variable.eq('osm_road_density')&tm.period.eq('pooled')]
 fig,ax=plt.subplots(1,2,figsize=(12,4));loc.set_index('variable')[['I_CMR','O_CMR']].plot.barh(ax=ax[0]);ax[0].set(xlabel='原路口／非路口CMR',ylabel='不同原增量變數');ax[0].axvline(1,color='black',lw=.6)
 ax[1].bar(tm.category,tm.CMR_percent);ax[1].set(xlabel='原T1–T5，持續小時不同',ylabel='RD+5原CMR百分比');ax[1].text(.98,.95,'非正式跨模型顯著差異',ha='right',transform=ax[1].transAxes,fontsize=9)
 done(fig,'05_macro_location_temporal.png','原位置與時段點估計：相對與絕對尺度分開','original_location_count_composition_bridge.csv; original_temporal_effects.csv')
 sh=load(D/'original_shilin_case_preservation_registry.csv')
 for pair in ['A','B']:
  z=sh.loc[sh.pair.eq(pair)]
  fig,ax=plt.subplots(1,3,figsize=(13,4))
  z.set_index('village_name')[['observed_accidents','saved_conditional_mean']].plot.bar(ax=ax[0],rot=0);ax[0].set(ylabel='觀測件數／保存mu',xlabel='士林原案例')
  z.set_index('village_name')[['RD','JF']].plot.bar(ax=ax[1],rot=0);ax[1].set(ylabel='原RD與JF（不同單位）',xlabel='數值並列，不是綜合分數')
  ax[2].bar(z.village_name,z.intersection_share*100);ax[2].set(ylabel='原位置有效事故中的路口比例（%）',xlabel='非調查路口空間分類')
  done(fig,f'0{6 if pair=="A" else 7}_shilin_pair_{pair}_aggregate.png',('名山／天和：比例接近，總量差距較大' if pair=='A' else '新安／翠山：Mixed Evidence；翠山僅6件'),
   'original_shilin_case_preservation_registry.csv; original_shilin_environment_values.csv')
 boxes('08_traffic_candidate_flow.png','456 → 114 → 七里：資料資格及目的性研究母體',[
  ('456固定里','全市原研究；不是每里皆有可比較交通來源'),
  ('114候選里','原104＋新增10；119正幾何另有5微小警示\n22道路／104有向來源配對，兩個104單位不同'),
  ('七里案例','A光能／雙連；B恆安／行仁\nC1龍泉／古莊；D龍門；不是隨機代表樣本')])
 reuse(T/'arterial_traffic_exposure_3_3r/figures/02_temporal_pairs.png','既有日期規格的敏感度機會（原Q6不改）','Original ATER-3.3R temporal pair registry',False)
 reuse(E4/'figures/01_selected_roads_surveys.png','七里既有道路與調查Node候選；無事故點','Sealed ATER-4 selected original road/node units')
 boxes('11_case_selection_plain_language.png','原完整門檻另表保存；主文以研究問題解釋',[
  ('A／B','A：環境／模型相近而事故差大\nB：環境相近而三項不同來源活動代理有差；W14非同步'),
  ('C1','精確共享局部原生來源，核心道路環境差異\n不表示整里暴露已控制'),
  ('D','原模型全里近擬合且交通資料相對完整\nMAIN／STRICT分開，不是控制組')])
 reuse(E5/'figures/03_A_signed_gap_decomposition.png','A：78件全里差距的全部帶符號情境','Sealed ATER-5 case_A_accident_gap_decomposition.csv')
 reuse(E5/'figures/05_B_three_native_proxies.png','B：三個指定原生來源範圍','Sealed ATER-5 case_B_traffic_activity_comparison.csv')
 reuse(E5/'figures/07_B_background_counterpattern.png','B：AM全里背景反向，尺度不相容','Sealed ATER-5 B native and annual clock backgrounds')
 reuse(E5/'figures/10_C1_2024_same_day_sensitivity.png','C1：完整兩年與2024同日情境','Sealed ATER-5 case_C1_same_day_sensitivity.csv')
 reuse(E5/'figures/12_D_main_strict_spatial.png','D：MAIN／STRICT候選背景分開','Sealed ATER-5 D scope and spatial tables')
 boxes('17_integrated_evidence_matrix.png','互補的研究價值，不是交通活動已解釋事故或殘差',[
  ('可直接描述','宏觀保存條件點估計、里級負擔、原生來源差異\n原士林案例的相容與Mixed Evidence'),
  ('保留反向','B早峰全里背景與小型代理反向\nA道路候選不能承接全里78件差距'),
  ('仍未解','道路可靠歸屬／方向／完整涉及者／全年暴露\n原Orange與所有條件式限制保持')])
 boxes('18_limitations_and_implications.png','資料治理建議由實際缺口支持，不估工程降事故效果',[
  ('來源品質','datum與實際誤差、匿名事件連結鍵\n原始方向、車種、車道與計數線語意'),
  ('設計支持域','目的性114／七里；日期修訂已知原結果\n來源共享、未測需求／天氣／速度等'),
  ('可討論意涵','定位與調查標準化、跨尺度資料串接\n不認定某里較危險、不推估政策降低百分比')])
 reuse(E4/'figures/05_distance_sensitivity.png','10／20／30m完整敏感度；不選主要距離','Sealed ATER-4 spatial sensitivity')
 reuse(E4/'figures/09_vehicle_qualification.png','第一當事人、涉及下限與全部涉及未知','Sealed ATER-4 vehicle qualification summary')
 reuse(E5/'figures/14_shared_source_dependency.png','七里來源依賴不等於有效N','Sealed ATER-5 21-pair dependency matrix',False)
 # Improve the geometry-only ambiguity example without plotting an accident point or changing sealed ATER-4.
 roads=load(E4/'evidence/background_road_geometry.csv');nodes=load(E4/'selected_survey_intersection_registry.csv')
 site=nodes.loc[nodes.site_proxy.str.contains('EI004',regex=False)];x,y=site.x_m.mean(),site.y_m.mean()
 from shapely.geometry import box
 window=box(x-65,y-65,x+65,y+65)
 fig,ax=plt.subplots(figsize=(6,6))
 for _,r in roads.iterrows():
  geo=wkt.loads(r.geometry_wkt)
  if not geo.intersects(window):continue
  for ln in ([geo] if geo.geom_type=='LineString' else list(geo.geoms)):
   ax.plot(*ln.xy,color='#a85c45' if r.grade_uncertain else '#9dabb1',lw=1)
 ax.scatter(site.x_m,site.y_m,s=22,color='#176c9a',label='原調查複合體Node候選')
 ax.set(xlim=(x-65,x+65),ylim=(y-65,y+65),xlabel='EPSG:3826 easting (m)',ylabel='northing (m)');ax.set_aspect('equal');ax.legend(fontsize=8)
 done(fig,'22_competing_geometry_example.png','固定EI004原Node附近競爭道路／匝道幾何；無事故點','Sealed ATER-4 background_road_geometry.csv; selected_survey_intersection_registry.csv',False)
 for i,r in enumerate(figs):r['figure_id']='G'+str(i+1).zfill(2);r['research_use']=r['title'];r['bytes']=(D/r['figure']).stat().st_size;r['sha256']=sha(D/r['figure'])
 table(D/'final_figure_registry.csv',figs);table(D/'figure_registry.csv',figs)
 # All referenced reused images become fixed dependencies, without copying or editing originals.
 save(D/'evidence/figure_input_pins.json',dict(created=now(),files=[pin((D/r['figure']).resolve(),role='Exact reused aggregate figure; no accident event points') for r in figs if r['reused_original']]))
 print('22 final indexed figures:',sum(r['new_figure'] for r in figs),'new aggregate/geometry-only, rest exact reused')
if __name__=='__main__':main()
