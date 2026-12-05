"""Scope-specific comparison lengths and finite descriptive summaries."""
from control import *
from qualify_segments import j,yes,number
from village_assessment import lines
import collections,itertools,csv
import geopandas as gpd
from shapely import from_wkt,union_all,STRtree

def main():
 assert not (OUT/'evidence/summaries_complete.json').exists()
 master=rows(OUT/'village_traffic_eligibility_456.csv');vm={r['village_id']:r for r in master}
 # Presentation-scope correction only: earlier comparison length fields were explicitly all-mode unions.
 cp=OUT/'village_geometry_coverage_registry.csv';coverage=rows(cp)
 rename={'same_vehicle_cross_year_common_edge_m':'ANY_METRIC_ANY_WINDOW_cross_year_common_edge_m','AM_PM_common_edge_m':'ANY_METRIC_ANY_YEAR_AM_PM_common_edge_m','two_vehicle_common_edge_m':'ANY_YEAR_ANY_WINDOW_two_vehicle_common_edge_m'}
 if any(k in coverage[0] for k in rename):
  for r in coverage:
   for old,new in rename.items():r[new]=r.pop(old)
  with cp.open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(coverage[0]));w.writeheader();w.writerows(coverage)
  p=OUT/'processing_attempt_log.json';log=load(p);log.append({'time':NOW,'phase':'summary','correction':'Comparison geometry union field names now explicitly ANY mode/window; per-mode/window lengths in separate scoped registry. No source, thresholds, qualifications or geometry changed.'});p.write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 bd=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp');vids=[str(x) for x in bd.CPTVID];geos=list(bd.geometry);tree=STRtree(geos);vg=dict(zip(vids,geos));bs=collections.defaultdict(list)
 for i,g in enumerate(geos):
  for k in tree.query(g,predicate='intersects'):
   if k<=i:continue
   ll=lines(g.boundary.intersection(geos[k].boundary));bs[vids[i]].extend(ll);bs[vids[k]].extend(ll)
 shared={v:union_all(bs[v]) for v in vids};eg={r['directed_edge_id']:from_wkt(r['geometry_wkt']) for r in rows(OUT/'evidence/original_edge_geometry.csv')};ev={}
 for r in rows(OUT/'evidence/original_edge_village_lengths.csv'):
  eid,v=r['directed_edge_id'],r['village_id'];ev[(eid,v)]=union_all(lines(eg[eid].intersection(vg[v]))).difference(shared[v])
 table('evidence/effective_edge_village_geometry.csv',[{'directed_edge_id':e,'village_id':v,'effective_geometry_wkt':g.wkt,'effective_m':g.length} for (e,v),g in ev.items()])
 def length(v,es):return union_all([ev[e,v] for e in es if (e,v) in ev]).length
 qrows=rows(OUT/'evidence/village_comparison_eligibility_evidence.csv');groups=collections.defaultdict(set)
 for r in qrows:
  q=r['Q_type'];metric=r['metric_or_year'] if q!='Q4' else 'BOTH_VEHICLES';year=r['window_or_year'] if q=='Q3' else r['metric_or_year'] if q=='Q4' else 'BOTH_YEARS';win=r['window_or_year'] if q!='Q3' else 'BOTH_WINDOWS'
  groups[(r['village_id'],r['version'],q,metric,year,win)].update(j(r['common_directed_edge_ids']))
 scoped=[{'village_id':v,'version':ver,'comparison_type':q,'metric':m,'calendar_year':y,'window':w,'common_effective_line_union_m':length(v,es),'original_directed_edge_ids':sorted(es),'qualification':'COMMON_INHERITED_DIRECTED_EDGE_ONLY'} for (v,ver,q,m,y,w),es in sorted(groups.items())]
 table('village_comparison_coverage_by_scope.csv',scoped)
 # All villages, including absent qualified geometry, remain in denominators.
 thresholds=[(10,'>'),(50,'>='),(100,'>='),(200,'>=')];sensitivity=[]
 for ver in VERS:
  for metric,year,win in sorted({(r['metric'],r['calendar_year'],r['window']) for r in coverage if r['version']==ver}):
   rr=[r for r in coverage if r['version']==ver and (r['metric'],r['calendar_year'],r['window'])==(metric,year,win)]
   assert len(rr)==456
   for threshold,operator in thresholds:
    passing=[r for r in rr if float(r['effective_line_union_m'])>threshold if operator=='>'] if operator=='>' else [r for r in rr if float(r['effective_line_union_m'])>=threshold]
    sensitivity.append({'version':ver,'metric':metric,'calendar_year':year,'window':win,'comparison':'NATIVE_GEOMETRY','threshold_m':threshold,'operator':operator,'villages_456':len(passing),'original_104':sum(yes(r['original_104']) for r in passing),'districts':len({r['district_name'] for r in passing}),'denominator_456':456,'denominator_original':104,'formal_case_selection_threshold':False})
  for q in ['Q2','Q3','Q4']:
   keys={(r['metric'],r['calendar_year'],r['window']) for r in scoped if r['version']==ver and r['comparison_type']==q}
   for metric,year,win in sorted(keys):
    rr=[r for r in scoped if r['version']==ver and r['comparison_type']==q and (r['metric'],r['calendar_year'],r['window'])==(metric,year,win)]
    for threshold,operator in thresholds:
     passing=[r for r in rr if float(r['common_effective_line_union_m'])>threshold] if operator=='>' else [r for r in rr if float(r['common_effective_line_union_m'])>=threshold]
     sensitivity.append({'version':ver,'metric':metric,'calendar_year':year,'window':win,'comparison':q,'threshold_m':threshold,'operator':operator,'villages_456':len(passing),'original_104':sum(yes(vm[r['village_id']]['original_104']) for r in passing),'districts':len({vm[r['village_id']]['district_name'] for r in passing}),'denominator_456':456,'denominator_original':104,'formal_case_selection_threshold':False})
 table('village_length_threshold_sensitivity.csv',sensitivity)
 district=[]
 for d in sorted({r['district_name'] for r in master}):
  rr=[r for r in master if r['district_name']==d];z={'district_name':d,'all_fixed_villages':len(rr),'original_104':sum(yes(r['original_104']) for r in rr),'original_Base6_positive':sum(yes(r['original_Base6_positive']) for r in rr),'updated_nonmicro_gt10':sum(float(r['updated_positive_geometry_m'])>10 for r in rr)}
  for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:z[q]=sum(yes(r[q]) for r in rr);z[q+'_original_104']=sum(yes(r[q]) and yes(r['original_104']) for r in rr)
  district.append(z)
 table('district_eligibility_summary.csv',district)
 road=[]
 for ver in VERS:
  for metric in ['ANY_NATIVE',SMALL,MOTO]:
   rr=[r for r in coverage if r['version']==ver and r['metric']==metric and r['calendar_year']=='ALL' and r['window']=='ALL']
   non=[r for r in rr if float(r['effective_line_union_m'])>10];z={'version':ver,'metric':metric,'positive_villages':sum(float(r['effective_line_union_m'])>0 for r in rr),'nonmicro_villages':len(non),'original_104_nonmicro':sum(yes(r['original_104']) for r in non),'nonmicro_districts':len({r['district_name'] for r in non}),'denominator_456':456,'original_104_denominator':104,'Urban_adopted_denominator_m':''}
   for q in ['Q2','Q3','Q4']:
    z[q+'_positive_villages']=len({r['village_id'] for r in scoped if r['version']==ver and r['comparison_type']==q and (metric=='ANY_NATIVE' or r['metric']==metric or q=='Q4') and float(r['common_effective_line_union_m'])>0})
   road.append(z)
 table('road_definition_eligibility_comparison.csv',road)
 obs=rows(OUT/'evidence/eligible_segment_observations.csv');baseline=[o for o in obs if o['origin']!='ATER3.1_SUPPLEMENT'];supp=[]
 for corr in load(OUT/'ATER_3_1_Eligibility_Protocol.json')['supplement']['corridors']:
  for phase,oo in [('BEFORE',baseline),('ADDED',[o for o in obs if o['origin']=='ATER3.1_SUPPLEMENT']),('AFTER',obs)]:
   oo=[o for o in oo if o['road_family']==corr and o['version']=='Urban_surface_candidate' and o['metric']==MOTO]
   es={e for o in oo for e in j(o['original_directed_edge_ids'])};vlen={v:length(v,es) for v in vids}
   supp.append({'road_family':corr,'phase':phase,'qualified_logical_pairs':len({o['logical_pair_id'] for o in oo}),'qualified_observation_rows':len(oo),'station_years_reviewed_this_round':6,
    'positive_villages':sum(x>0 for x in vlen.values()),'nonmicro_gt10_villages':sum(x>10 for x in vlen.values()),'qualified_village_ids':[v for v,x in vlen.items() if x>0],
    'new_corridors':0,'geometry_expansion':False,'limitations':'Motorcycle straight action only; source/date/window/mode checks do not establish unique trips or full flow'})
 table('motorcycle_supplement_before_after.csv',supp)
 cores=load(C/'central_urban_definition_protocol.json')['definitions'];core=[]
 lengths=rows(C/'cumulative_segment_village_lengths.csv');lb=collections.defaultdict(list)
 for r in lengths:lb[r['segment_id']].append(r)
 for definition in cores:
  mapping=definition['road_endpoint_code_sets'];oo=[]
  for o in obs:
   if o['version']!='Urban_surface_candidate' or o['road_family'] not in mapping:continue
   allowed=mapping[o['road_family']]
   if allowed is None or all(o[k].split('|')[1] in allowed for k in ['upstream_site','downstream_site']):oo.append(o)
  vs={r['village_id'] for o in oo for r in lb[o['segment_id']] if float(r['effective_m'])>0};es={e for o in oo for e in j(o['original_directed_edge_ids'])};non={v for v in vs if length(v,es)>10}
  z={'core_name':definition['core_name'],'definition':definition,'positive_villages':len(vs),'nonmicro_villages':len(non),'original_104_nonmicro':sum(yes(vm[v]['original_104']) for v in non),'qualified_logical_pairs':len({o['logical_pair_id'] for o in oo}),'village_ids':sorted(non),'metric_ids':sorted({o['metric'] for o in oo}),'years':sorted({o['calendar_year'] for o in oo}),'windows':sorted({o['window'] for o in oo}),'official_area_polygon':False}
  for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:z[q+'_villages']=sum(yes(vm[v][q]) for v in non)
  for q in ['Q2','Q3','Q4']:
   allowedpairs={o['logical_pair_id'] for o in oo};z[q+'_within_core_villages']=len({r['village_id'] for r in qrows if r['Q_type']==q and r['version']=='Urban_surface_candidate' and r['logical_pair_id'] in allowedpairs and r['village_id'] in non})
  core.append(z)
 table('central_area_eligibility_summary.csv',core)
 qcounts=[]
 for universe,rr in [('ALL456',master),('ORIGINAL104',[r for r in master if yes(r['original_104'])])]:
  for q in ['Q1','Q2','Q3','Q4','Q5','Q6','Q7']:qcounts.append({'universe':universe,'Q_type':q,'qualified_villages':sum(yes(r[q]) for r in rr),'denominator':len(rr),'overlap_allowed':True})
 table('eligibility_count_summary.csv',qcounts)
 save('evidence/summaries_complete.json',{'created':NOW,'scope_coverage_rows':len(scoped),'sensitivity_rows':len(sensitivity),'districts':len(district),'named_cores':len(core),'new_roads_or_villages_selected':0})
 print(load(OUT/'evidence/summaries_complete.json'))

if __name__=='__main__':main()
