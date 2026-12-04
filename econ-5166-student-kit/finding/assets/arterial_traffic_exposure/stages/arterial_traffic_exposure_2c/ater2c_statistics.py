"""Saved union statistics, dependency deduplication and bounded issue registries."""
from ater2c_common import *
def main():
 ss={r['segment_id']:r for r in rows(OUT/'cumulative_arterial_segment_registry.csv')};obs=rows(OUT/'cumulative_proxy_observations.csv');deps=rows(OUT/'shared_corridor_dependency_registry.csv');vv=rows(OUT/'cumulative_village_case_readiness.csv');stats=rows(OUT/'expansion_before_after_comparison.csv');urban='Urban_surface_candidate';sourcepairs=collections.defaultdict(set);bookcorr=collections.defaultdict(set)
 for o in obs:
  pair=o['directed_pair_id'].split('|',1)[1]
  for x in j(o['source_metric_ids']):sourcepairs[x].add(pair);bookcorr[x.split('|')[0]].add(o['corridor'])
 for d in deps:
  ids=j(d['source_metric_ids']);d.update(source_ids_shared_across_logical_pairs=[x for x in ids if len(sourcepairs[x])>1],source_workbooks_shared_across_corridors=[x for x in j(d['source_workbook_sha256']) if len(bookcorr[x])>1],dependence_note='Versions collapsed for logical-pair and cross-corridor workbook sharing. Original all-version segment references also retained.')
 table('shared_corridor_dependency_registry.csv',deps)
 core=rows(OUT/'central_urban_coverage_registry.csv')
 for r in core:
  ids=j(r['source_metric_ids']);r['shared_source_fraction_all_versions']=r['shared_source_fraction'];r['shared_source_fraction']=sum(len(sourcepairs[x])>1 for x in ids)/len(ids) if ids else None;r['sharing_denominator']='distinct SHA/approach/window/metric source IDs; other logical directed pairs after collapsing road versions'
 table('central_urban_coverage_registry.csv',core);table('core_area_coverage_before_after.csv',[r for r in core if r['version']==urban and r['metric']=='ANY_NATIVE'])
 for r in stats:
  oo=[o for o in obs if o['version']==r['version'] and (r['stage']=='UNION' or r['stage']=='BEFORE' and o['origin'] in ['ATER2','ATER2B'] or o['origin']==r['stage']) and (r['metric']=='ANY_NATIVE' or o['metric']==r['metric'])];by=collections.defaultdict(set)
  for o in oo:by[(o['directed_pair_id'],o['metric'])].add(o['calendar_year'])
  ids={x for o in oo for x in j(o['source_metric_ids'])};r.update(dual_year_pairs_with_same_vehicle_metric=len({p for (p,m),ys in by.items() if ys=={'2024','2025'}}) if r['assessed']=='True' else None,source_ids_shared_fraction=sum(len(sourcepairs[x])>1 for x in ids)/len(ids) if ids else None,ANY_NATIVE_note='Geometry/qualification union of separate native vehicle strata, NEVER sum vehicle values. Either-metric dual-year geometry may differ; same-vehicle dual-year count separate.')
 table('expansion_before_after_comparison.csv',stats);table('road_definition_sensitivity_comparison.csv',[r for r in stats if r['stage'] in ['BEFORE','ATER2C','UNION']])
 sensitivity=[]
 for r in stats:
  if r['assessed']!='True':continue
  suffix='small' if r['metric'].endswith('SMALL') else 'motorcycle' if r['metric'].endswith('MOTORCYCLE') else 'any';key=r['version']+'_'+r['stage']+'_'+suffix+'_effective_m'
  for threshold in [10,50,100,200]:
   eligible=[v for v in vv if float(v[key])>=threshold];sensitivity.append(dict(version=r['version'],stage=r['stage'],metric=r['metric'],diagnostic_length_m=threshold,village_count=len(eligible),districts=sorted({v['district_name'] for v in eligible}),not_case_selection_threshold=True))
 table('village_length_diagnostic_sensitivity.csv',sensitivity)
 routine={v['village_id'] for v in vv if v['case_readiness']=='LIMITED_NATIVE_PROXY_CANDIDATE_PENDING_STUDENT'};shared={v for d in deps if d['version']==urban and int(d['village_count'])>1 for v in j(d['compatible_village_ids'])};dist=collections.Counter(v['district_name'] for v in vv if v['village_id'] in routine);oldDist=collections.Counter(v['district_name'] for v in vv if v['previous_nonmicro_candidate']=='True')
 table('district_candidate_distribution.csv',[dict(district=k,before_nonmicro=oldDist[k],union_nonmicro=dist[k],added_nonmicro=dist[k]-oldDist[k],before_share=oldDist[k]/40,union_share=dist[k]/len(routine)) for k in sorted({v['district_name'] for v in vv})])
 issues=[('I01','PARTIAL','有限原生方向指標與完整截面','一般車道直進小型車／機車事件分開；完整流量資格0，真實監測長與全年暴露NA'),('I02','UNRESOLVED','普通機車旅次去重','二段式另欄不相加，可能是第一階段，不稱獨立車輛'),('I03','UNRESOLVED','PCU跨站及跨年口徑','讀取發布PCU不等於建立一致車種及車道當量'),('I04','UNRESOLVED','平行路徑與共有連續核心','仁愛及部分敦化、信義候選沒有唯一共有鏈，不選一條補齊'),('I05','PARTIAL','車種限定通行','部分原邊motorcar=no但motorcycle可用，故機車與小型車幹道數／路徑不同'),('I06','PARTIAL','轉向限制及條件','682局部relation保留，明示禁轉排除；相關條件未釋讀則C，不認證所有現場法定通行'),('I07','UNRESOLVED','精確計數線與端點轉換','照片圖示支持路口複合體，非官方截面座標；核心線可能短於兩個計數位置'),('I08','PARTIAL','異日非同步及未測支路','端點均值與差不是流量守恆或實測全路段量'),('I09','PARTIAL','SI023缺PDF','113 XLSX／HTM／照片支持部分原生層；PDF未取得、官方PCU跨格式資格不補造'),('I10','UNRESOLVED','五六向矩陣／特殊車道','EI025／EI026／EI057／EI084等逐方向與不同原生表單保留，不強套一般直進'),('I11','PARTIAL','跨年度站號重用','NI0342024與2025完整站名不同，不按站號合併'),('I12','PARTIAL','顯示值與一般原數不相等','636格範圍或算術未解，不任意加其他車道，不判全部原檔錯誤'),('I13','PARTIAL','共有來源非獨立實驗','道路版本、車種、時窗、多里與多路口共享表單均保留依賴'),('I14','UNRESOLVED','Urban trunk及links','未自動採用，不改原MR及Base6'),('I15','PARTIAL','核心地名非官方範圍','具名站對走廊及相容里，無任意多邊形；不能宣稱整個商圈皆涵蓋'),('I16','PARTIAL','目的性資料及固定快照','非全市代表性；固定2025-01-01路網不是兩年度每日路網'),('I17','UNRESOLVED','既有路段調查整合','沿用2B位置、晚峰及展示差異限制，未新增路段站或當幹道全量'),('I18','PARTIAL','微小片段與共界','10m警示及50/100/200m描述性敏感度，不設定最終選里門檻'),('I19','PARTIAL','現地真值與圖像','僅每檔簡圖加前三大圖，照片重複／Office旋轉限制保留，無現場或全物件驗證')]
 table('unresolved_issue_registry.csv',[dict(issue_id=i,status=s,issue=t,restriction=n) for i,s,t,n in issues])
 save('delivery_statistics.json',dict(completed=now(),union_nonmicro_villages=len(routine),new_nonmicro_villages=sum(v['new_nonmicro_candidate']=='True' for v in vv),nonmicro_villages_sharing_segment=len(routine&shared),before_districts=oldDist,union_districts=dist,new_districts=sorted(set(dist)-set(oldDist)),source_workbooks_shared_across_corridors=sum(len(v)>1 for v in bookcorr.values()),distinct_source_workbooks=len(bookcorr),all_task_count=12,detail_station_years=100,detail_workbooks=100,full_flow_qualified=0))
 print(read(OUT/'delivery_statistics.json'))
if __name__=='__main__':main()
