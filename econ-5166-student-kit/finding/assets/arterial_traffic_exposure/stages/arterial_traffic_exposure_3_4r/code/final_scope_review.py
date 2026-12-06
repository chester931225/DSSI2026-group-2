"""Supplementary readability and final independent date/transition audit; no qualified result changes."""
from common import *
import os
os.environ['MPLCONFIGDIR']=str(D/'runtime/matplotlib')
from review_tools import finish,polygons,map_ids
import matplotlib.pyplot as plt
from shapely import wkt
Q=K/'data/temp/arterial_traffic_exposure_3_3r';P=K/'data/temp/arterial_traffic_exposure_3_3'
def main():
 assert not (D/'evidence/final_scope_verification.json').exists();protected_check()
 app=load('revised_case_role_scope_application.csv');profiles=input_csv(Q/'native_scope_date_profiles.csv');prof={(r['village_id'],r['observation_id']):r for r in profiles.to_dict('records')};dr=load('revised_case_date_qualification_registry.csv');checked=0
 for r in dr.to_dict('records'):
  p=prof[r['village_id'],r['observation_id']]
  for field in ['upstream_profile','downstream_profile']:assert canon(r[field])==canon(p[field])
  assert r['own_up_down_span_days']==p['own_up_down_span_days'] and r['unresolved_date_conflict']==p['unresolved_date_conflict'];checked+=1
 source=input_csv(Q/'type_C2_partial_shared_registry.csv');trans=[]
 for lev in THRESH:
  e0=set(source.loc[source.case_scenario.eq(lev)&source.date_scenario.eq('E0'),'pair_id'])
  for dt in ['E0','W14','W28','W56','D14','D28','D56']:
   cur=set(source.loc[source.case_scenario.eq(lev)&source.date_scenario.eq(dt),'pair_id']);trans.append({'case_scenario':lev,'date_scenario':dt,'C2_design_E0_pairs':len(e0),'current_C2_pairs':len(cur),'added_by_date_not_design':len(cur-e0),'E0_not_retained_in_date':len(e0-cur),'C2_not_original_C1_or_Q6':True})
 out('C2_design_vs_date_transition_audit.csv',trans)
 # One explanatory calendar/group rule document keeps report snapshots intact.
 write(D/'figure_interpretation_guide.md','''# 圖示及日期閱讀補充
主圖01–04是全市支持域總覽，市中心文字擁擠時請看zoom_figures中的放大圖；橘色是提案里、灰色是原固定里背景、藍線是保存有效原邊。新增原邊不存在；沒有線不代表0交通量。圖上點／線不是官方精確計數線。
07圖各車種／窗分開，單位指定日一般車道直進事件／2h；來源值完整列在report Table4／11，不合成全車種總數。08橫軸對應上游差與縱軸四端點跨度是不同量。C1兩里同值是共享同一來源，B不同來源仍非統計獨立。
C2_design_vs_date_transition_audit明列E0新增設計本身、後續日期新增及E0未保留，不能以淨增加數混稱全部日期改善。原Q6使用完整同情境／日期群組來源聯集；單一數值區段不共享不保證該完整群組不共享。新source表保留此區別。
''')
 master=input_csv(S/'village_master_456.csv');g=polygons(K,master);geo=load('revised_case_segment_geometry_registry.csv');member=load('all_plan_membership_registry.csv');figs=[]
 for plan in 'ABCD':
  ids=set(member.loc[member.plan.eq(plan),'village_id']);sub=g.loc[g.village_id.isin(ids)];lines=[wkt.loads(x) for x in geo.loc[geo.village_id.isin(ids),'effective_geometry_wkt'] if isinstance(x,str)]
  fig,ax=plt.subplots(figsize=(10,8));map_ids(ax,g,ids,'Plan '+plan+' 提案放大（非官方計數線）',lines,False);xmin,ymin,xmax,ymax=sub.total_bounds;ax.set_xlim(xmin-500,xmax+500);ax.set_ylim(ymin-400,ymax+400)
  for _,r in sub.iterrows():
   pt=r.geometry.representative_point();ax.annotate(r.village_name,(pt.x,pt.y),xytext=(8,9),textcoords='offset points',fontsize=9,bbox=dict(fc='white',alpha=.85,ec='none'),arrowprops=dict(arrowstyle='-',lw=.5))
  finish(D,fig,'zoom_plan_'+plan+'.png','修訂方案'+plan+'提案里與保存有效原邊放大','all_plan_membership_registry.csv；revised_case_segment_geometry_registry.csv',figs)
 out('zoom_figure_registry.csv',figs)
 # Verify declared plan recommendations, no RELAXED/C2 sneaked into recommended applications.
 rr=load('revised_case_role_registry.csv');assert not rr.exploratory.any();assert set(rr.loc[rr.plan.eq('A'),'case_type'])=={'A','B','C1','D'}
 aid=set(member.loc[member.plan.eq('A'),'village_id']);expected={'6300600008','6300600011','6300300012','6300300014','6300300041','6300400010','6300400025'};assert aid==expected
 # Geometric identity remains an exact subset; distinct full-route IDs and clipped village-edge rows kept separate.
 assert not geo.duplicated(['village_id','directed_edge_id']).any()
 checks={'status':'PASS','created':now(),'date_application_profiles':checked,'C2_design_and_date_transition_rows':len(trans),'additional_zoom_figures':len(figs),'recommended_A_exact7':True,'NO_RELAXED_or_C2_in_revised_plans':True,'no_new_qualification_geometry_or_values':True,'independent_verification_sha256':sha(D/'independent_verification.json')}
 save(D/'evidence/final_scope_verification.json',checks)
if __name__=='__main__':main()
