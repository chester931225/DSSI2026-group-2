"""Final role evidence and original-node metadata subset, no new qualification."""
from common import *
import shutil
Q=K/'data/temp/arterial_traffic_exposure_3_3'
def main():
 assert not (D/'evidence/final_scope_verification.json').exists()
 roles=rows(D/'case_role_registry.csv');mm={(r['scenario'],r['pair_id']):r for r in rows(Q/'case_threshold_membership_registry.csv')};dd={(r['scenario'],r['village_id']):r for r in rows(Q/'type_D_reference_candidates.csv')}
 pp={r['pair_id']:r for r in rows(Q/'all_candidate_village_pairs_6441.csv')};vv={r['village_id']:r for r in rows(Q/'village_case_input_114.csv')};app=rows(D/'case_role_scope_application.csv');evidence=[]
 for role in roles:
  ty=role['case_type'];u=role['unit_id'];ar=[r for r in app if r['application_role_id']==role['role_id']]
  for scenario,h in THRESH.items():
   r=dd[scenario,u] if ty=='D' else mm[scenario,u]
   evidence.append({'role_id':role['role_id'],'plan':role['plan'],'case_type':ty,'unit_id':u,'scenario':scenario,'qualified_in_sealed3_3':r[ty],
    'failed_conditions':j(r[ty+'_failed']),'D_env_limit':h['env'],'D_max_limit':h['max'],'model_ratio_limit':h['mu'],'accident_ratio_min':h['acc_ratio'],'accident_gap_min':h['acc_gap'],
    'traffic_ratio_min':h['traffic_ratio'],'C_road_SD_gap_min':h['road_gap'],'actual_length_requirement_m':h['length'],'D_OFR_interval':[h['ofr_low'],h['ofr_high']],'D_abs_residual_max':h['resid'],
    'actual_primary_application':ar[0]['application_scenario'],'minimum_primary_range_m':min(float(x['effective_length_m']) for x in ar),'A_direct_or_context':r.get('A_class','NOT_APPLICABLE'),
    'selected_case_status':'PROPOSED_PENDING_STUDENT_ACCEPTANCE'})
 out('case_role_threshold_evidence.csv',evidence)
 history=[]
 for directory in ['case_cards','pair_cards']:
  for path in sorted((D/directory).glob('*.md')):
   original=sha(path);dst=D/'evidence/cards_before_threshold_append'/directory/path.name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dst)
   if directory=='case_cards':selected=[r for r in evidence if path.stem in r['unit_id'].split('|')]
   else:
    selected=[]
    for role in roles:
     code=hashlib.sha256((role['case_type']+role['unit_id']).encode()).hexdigest()[:12]
     if path.stem==role['case_type']+'_'+code:selected.extend(r for r in evidence if r['role_id']==role['role_id'])
   assert selected
   df=pd.DataFrame(selected)[['role_id','scenario','qualified_in_sealed3_3','failed_conditions','actual_length_requirement_m','actual_primary_application','minimum_primary_range_m']]
   with path.open('a',encoding='utf-8') as f:f.write('\n## 封存3.3逐門檻證據補充\n\n'+df.to_markdown(index=False)+'\n\n所有數字直接來自已seal資格與實際主要範圍；完整RMS／最大差／模型比／事故差／活動比及D門檻見case_role_threshold_evidence.csv與原Protocol。未通過較嚴格情境不改MAIN；PlanC B僅RELAXED，PlanB實際主範圍採STRICT200m。這不是新資格或新分析。\n')
   history.append({'path':path.relative_to(D).as_posix(),'before_sha256':original,'preserved':dst.relative_to(D).as_posix(),'after_sha256':sha(path),'change':'Appended saved role-gate proof only; no source values, qualification or question changed'})
 out('evidence/case_card_threshold_append_history.csv',history)
 edges={e for r in app for e in j(r['original_directed_edge_ids'])};raw=input_csv(C/'evidence/cumulative_original_edge_geometry.csv')
 subset=raw.loc[raw.directed_edge_id.isin(edges)];assert set(subset.directed_edge_id)==edges
 out('selected_original_edge_node_way_registry.csv',subset)
 write(D/'figure_interpretation_guide.md','''# 圖示閱讀補充（適用3.3及3.4）
橘色多邊形是當張圖指示的固定候選／建議里，灰色是其他原固定里，不是交通量或事故為0；藍線是已保存合格代理原邊／里內有效片段，不是整條同名路被監測。沒有新事故點、道路吸附或官方新站點。地圖坐標EPSG3826，軸上的1e6是科學記號offset，不是公里。配對圖只顯示兩里範圍中的既有片段，兩者不相鄰時中間灰色里不是缺失線被補連。
來源網絡採示意圓形佈局，不是道路坐標；線表示列明的實際nativeID／原邊共用，同工作簿另表，不能推統計獨立或有效N。C1相同代理只限具名來源／日期／方向／車種／窗，不控制全年暴露。MAIN B為0，圖中的高比值點若未過環境或長度仍不合格；有符號差與所有車種／窗見完整範圍表，不能只取最大比值。所有方案均PROPOSED_PENDING_STUDENT_ACCEPTANCE。
''')
 # Separate verification of append and exact subset, after initial core verification.
 for r in history:assert sha(D/r['preserved'])==r['before_sha256'] and sha(D/r['path'])==r['after_sha256']
 for r in evidence:
  src=dd[r['scenario'],r['unit_id']] if r['case_type']=='D' else mm[r['scenario'],r['unit_id']]
  assert r['qualified_in_sealed3_3']==src[r['case_type']] and r['failed_conditions']==j(src[r['case_type']+'_failed'])
  assert r['minimum_primary_range_m']>=THRESH[r['actual_primary_application']]['length']
 saved=rows(D/'selected_original_edge_node_way_registry.csv');source={r['directed_edge_id']:r for r in rows(C/'evidence/cumulative_original_edge_geometry.csv')}
 for r in saved:
  ss=source[r['directed_edge_id']]
  for c in ['directed_edge_id','geometry_wkt']:
   assert r[c]==ss[c]
 protected_check()
 save(D/'evidence/final_scope_verification.json',{'status':'PASS','created':now(),'role_scenario_evidence_rows':len(evidence),'card_append_histories':len(history),'original_edge_node_way_rows':len(saved),'new_geometry_created':False,'new_qualification_or_weights':False,'3_3_seal_unchanged':True})
 print('Final scope/card evidence PASS',len(evidence),len(history),len(saved))
if __name__=='__main__':main()
