"""Bounded motorcycle source supplement and immutable accepted-edge integration."""
from control import *
import ast,base64,collections,io,itertools,math,re,shutil
import pandas as pd

VMETA=['village_id','district_name','village_name','original_MR','original_Base6_positive','Base6_effective_length_m','Base6_inclusive_length_m','Base6_shared_boundary_length_m','Expanded8_effective_length_m','Expanded8_inclusive_length_m','Expanded8_shared_boundary_length_m','Urban_surface_core_candidate_effective_length_m','Urban_surface_core_candidate_inclusive_length_m','Urban_final_adopted_length_m','case_readiness','previous_nonmicro_candidate','new_nonmicro_candidate','Urban_surface_candidate_UNION_any_effective_m','Urban_surface_candidate_UNION_small_effective_m','Urban_surface_candidate_UNION_motorcycle_effective_m']
def j(v):return json.loads(v) if isinstance(v,str) and v else [] if not v else v
def num(v):
 try:return float(v) if v not in ['',None] else None
 except (ValueError,TypeError):return None
def cid(r):
 old=r.get('source_metric_id','');digest=r['source_sha256'];ap=r['approach'];start=r['start'];metric=r['metric'];sheet=r.get('source_sheet') or '調查'
 return '|'.join([digest,sheet,ap,str(start),metric])
def oldid(r):return '|'.join([r['source_sha256'],r['approach'],str(r['start']),r['metric']])

def stream_array(p):
 """Stream an existing JSON array; retain only target node tags, never load all nodes."""
 dec=json.JSONDecoder();buf='';pos=0;done=False
 with p.open(encoding='utf-8-sig') as f:
  buf=f.read(2**20);pos=buf.index('[')+1
  while True:
   while pos<len(buf) and buf[pos] in ' \t\r\n,':pos+=1
   if pos<len(buf) and buf[pos]==']':break
   try:obj,end=dec.raw_decode(buf,pos)
   except json.JSONDecodeError:
    extra=f.read(2**20)
    if not extra:raise
    buf=buf[pos:]+extra;pos=0;continue
   yield obj;pos=end
   if pos>2**20:buf=buf[pos:]+f.read(2**20);pos=0

def pure_helpers():
 # Copy pure functions only; no previous producer or mutable old OUT is imported.
 source=C/'ater2c_ooxml.py';text=source.read_text(encoding='utf-8-sig').replace('from ater2c_common import *','from control import sha')
 text=text.replace('from bs4 import BeautifulSoup','from bs4 import BeautifulSoup')
 p=OUT/'code/source_ooxml_helpers.py';assert not p.exists();p.write_text(text,encoding='utf-8')
 source=C/'ater2c_restrictions.py';text=source.read_text(encoding='utf-8-sig').replace('from ater2c_common import *','import re')
 p=OUT/'code/source_restriction_helpers.py';assert not p.exists();p.write_text(text,encoding='utf-8')

def main():
 assert (OUT/'ATER_3_1_Eligibility_Protocol.json').exists() and not (OUT/'evidence/sources_complete.json').exists()
 protocol=load(OUT/'ATER_3_1_Eligibility_Protocol.json');assert sha(OUT/'ATER_3_1_Eligibility_Protocol.json')==load(OUT/'source_input_pins.json')['protocol_sha256']
 # The initial pin table recorded available CSV headers. This immutable addendum
 # states the actual narrow environment field whitelist before any loading.
 save('source_field_whitelist_addendum.json',{'created':NOW,'initial_pin_used_fields_interpretation':'Available header fields; actual reads restricted by this addendum and task purposes, not all columns implied used.',
  'cumulative_village_case_readiness.csv':VMETA,'taipei_village_base.csv':['village_id','district_name','district_code_source'],
  'helper_extra_pins':[{ 'relative_path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'purpose':'Pure source XML/header or original restriction functions only'} for p in [C/'ater2c_ooxml.py',C/'ater2c_restrictions.py']],
  'prohibited_reads':'No accident Outcome/count/injuries/types/predictions/residuals/model outputs. No new source paths outside scoped pins/helper addendum.'})
 pure_helpers()
 from source_ooxml_helpers import raw_rows,workbook,value
 from source_restriction_helpers import edge_mode_status,relation_effect
 vm=pd.read_csv(C/'cumulative_village_case_readiness.csv',usecols=VMETA,dtype=str,keep_default_na=False,encoding='utf-8-sig')
 base=pd.read_csv(ROOT/'data/processed/taipei_village_base.csv',usecols=['village_id','district_name','district_code_source'],dtype=str,keep_default_na=False,encoding='utf-8-sig')
 assert len(vm)==456 and vm.village_id.is_unique and set(vm.village_id)==set(base.village_id)
 vm['district_id']=vm.village_id.str[:5];assert vm.district_id.nunique()==12
 assert (vm.groupby('district_id').district_name.nunique()==1).all()
 table('evidence/village_environment_whitelist.csv',vm.to_dict('records'))
 segments=rows(C/'cumulative_arterial_segment_registry.csv');obs=rows(C/'cumulative_proxy_observations.csv')
 seg={s['segment_id']:s for s in segments};assert len(seg)==len(segments)
 urban=[s for s in segments if s['version']=='Urban_surface_candidate'];assert len({s['directed_pair_id'] for s in urban})==99 and len({s['corridor'] for s in urban})==20
 native_all=[]
 for origin,p in [('ATER2',A/'directional_traffic_qualification.csv'),('ATER2B',B/'directional_vehicle_proxy_qualification.csv'),('ATER2C',C/'directional_vehicle_proxy_qualification.csv')]:
  for r in rows(p):
   if r['metric'] in [SMALL,MOTO]:r['_origin']=origin;native_all.append(r)
 groups=collections.defaultdict(list)
 for r in native_all:groups[cid(r)].append(r)
 native=[];lookup={};aliases={};conflicts=[]
 def register(group):
  r=dict(group[0]);r.pop('_origin',None);id=cid(r);vs=j(r['source_values']);values=[num(x) for x in vs]
  good=len(vs)==8 and len(set(j(r['source_cells'])))==8 and all(v is not None and v>=0 for v in values)
  versions={(tuple(j(q['source_cells'])),tuple(j(q['source_values'])),q.get('value',''),tuple(j(q['dates']))) for q in group}
  consistent=len(versions)==1
  r.update(canonical_source_id=id,prior_source_id=oldid(r),origin_records=sorted({q.get('_origin','ATER3.1_SUPPLEMENT') for q in group}),native_complete=good and consistent,
   source_qualification='COMPLETE_EIGHT_NATIVE_CELLS' if good and consistent else 'UNRESOLVED_SOURCE_CONFLICT' if not consistent else 'INCOMPLETE_EIGHT_CELLS',
   actual_numeric_values=values,explicit_zero_count=sum(v==0 for v in values if v is not None),blank_count=sum(x in ['',None] for x in vs),
   value=sum(values) if good and consistent else None,missing_reason='' if good and consistent else 'Conflicting definitions or missing/non-numeric/negative original cells')
  if not consistent:conflicts.append({'canonical_source_id':id,'reason':'Conflicting source payloads retained; no first-row selection','records':len(group)})
  native.append(r);lookup[id]=r;aliases[oldid(r)]=id
 for group in groups.values():register(group)
 # Exact bounded station-year ledger is reserved before raw motorcycle reads.
 selected=[]
 for corr,codes in protocol['supplement']['corridors'].items():
  for year,code in itertools.product([2024,2025],codes):selected.append({'corridor':corr,'station_code':code,'calendar_year':year,'station_year_id':f'{code}@{year}','reserved_before_detail':True})
 assert len(selected)==18 and len({r['station_year_id'] for r in selected})==18
 table('motorcycle_supplement_source_ledger.csv',selected)
 # Resolve exact original station identity/dates from previously qualified small fields.
 supplements=[];raw_checks=[]
 for selection in selected:
  code=selection['station_code'];year=selection['calendar_year'];corr=selection['corridor'];ref=[r for r in native_all if r['_origin']=='ATER2' and r['source_file'].endswith('/'+code+'.xlsx') and r['calendar_year']==str(year) and r['metric']==SMALL]
  assert ref and len({r['site_proxy'] for r in ref})==1
  path=A/f'evidence/workbooks/{year-1911}_{code}.json';parsed=load(path);original=ACQ/ref[0]['source_file']
  assert parsed['source_sha256']==sha(original)==ref[0]['source_sha256']
  # Original XLSX independently re-read here only for18 scoped workbooks; compare cache.
  direct=workbook(original);assert direct['sheets']['調查']['cells']==parsed['sheets']['調查']['cells']
  rr=raw_rows(parsed['sheets']['調查']);approaches=['A','C'] if corr=='忠孝東路' else ['B','D']
  for ap,win in itertools.product(approaches,['07-09','17-19']):
   start=420 if win=='07-09' else 1020
   q=[r for r in rr if r['approach']==ap and r['start']>=start and r['end']<=start+120 and r['movement']=='直進' and r['vehicle']=='機車' and str(r['lane']).startswith('一般車道')]
   unique=len(q)==8 and sorted(r['start'] for r in q)==list(range(start,start+120,15));q.sort(key=lambda r:r['start'])
   old=next(r for r in ref if r['approach']==ap and r['window']==win);r={k:old[k] for k in ['site_proxy','calendar_year','part','source_file','source_sha256','dates','weekday_conflicts','approach','approach_road']}
   r.update(start=str(start),end=str(start+120),window=win,metric=MOTO,source_sheet='調查',source_cells=[x['cell'] for x in q],source_values=[x['value'] for x in q],header_ranges=[x['header_ranges'] for x in q],value=sum(x['numeric'] for x in q) if unique and all(x['numeric'] is not None for x in q) else '',
    count_scope='Original general lane through ordinary motorcycle ACTION events only; excludes separately labelled two-stage and special lanes. May include first leg of later two-stage turn.',unit='native_motorcycle_action_events_per_2h',_origin='ATER3.1_SUPPLEMENT',
    original_two_stage_cells=[{'cell':x['cell'],'value':x['value'],'lane':x['lane'],'movement':x['movement'],'vehicle':x['vehicle']} for x in rr if x['approach']==ap and start<=x['start']<start+120 and ('二段' in str(x['vehicle']) or '二段' in str(x['movement']))])
   id=cid(r);reuse=id in lookup
   if reuse:
    assert j(lookup[id]['source_values'])==r['source_values'] and j(lookup[id]['source_cells'])==r['source_cells']
   else:register([r])
   supplements.append({'station_year_id':selection['station_year_id'],'corridor':corr,'approach':ap,'calendar_year':year,'window':win,'source_sha256':r['source_sha256'],'source_file':r['source_file'],'canonical_source_id':id,'prior_qualified_native_reused':reuse,'native_complete':lookup[id]['native_complete'],'source_cells':r['source_cells'],'source_values':r['source_values'],'value':lookup[id]['value'],'missing_reason':lookup[id]['missing_reason'],'motorcycle_scope':'Straight ACTION events, not unique motorcycles or independent trips','two_stage_added':False})
  raw_checks.append({'station_year_id':selection['station_year_id'],'source_sha256':ref[0]['source_sha256'],'cached_vs_original_cells':'MATCH','original_XLSX_read_once':True})
 table('motorcycle_supplement_review.csv',supplements);table('evidence/supplement_raw_readback.csv',raw_checks)
 table('updated_directional_proxy_qualification.csv',native)
 table('evidence/native_source_aliases.csv',[{'prior_source_id':k,'canonical_source_id':v} for k,v in aliases.items()])
 table('evidence/native_source_conflicts.csv',conflicts,['canonical_source_id','reason','records'])
 # Saved accepted original-edge lineage only; no routing/new road construction.
 edgeby=collections.defaultdict(list)
 for e in rows(A/'segment_original_directed_edges.csv'):edgeby[e['segment_id']].append(e)
 for name in ['common_core_edge_lineage_batch_A.csv','common_core_edge_lineage_batch_B.csv','common_core_edge_lineage_batch_R.csv']:
  for e in rows(B/name):edgeby[e['core_segment_id']].append(e)
 for e in rows(C/'central_common_core_original_edges.csv'):edgeby[e['core_segment_id']].append(e)
 accepted_edges=[];needed_ways=set();target_nodes=set()
 for s in segments:
  es=edgeby[s['segment_id']];assert es,'Accepted segment missing original-edge lineage: '+s['segment_id']
  es.sort(key=lambda e:int(e.get('core_step') or e['step']));seen=set()
  for e in es:
   eid='|'.join(str(e[k]) for k in ['way_id','edge_index','from_node','to_node'])
   if eid in seen:continue
   seen.add(eid);row=dict(e,accepted_segment_id=s['segment_id'],origin=s['origin'],version=s['version'],corridor=s['corridor'],directed_edge_id=eid)
   accepted_edges.append(row);needed_ways.add(int(e['way_id']))
   if s['origin']=='ATER2':target_nodes.update([int(e['from_node']),int(e['to_node'])])
 waymap={};wayrefs=collections.defaultdict(list)
 for p in [C/'evidence/pbf/local_original_ways.jsonl',B/'evidence/pbf/local_original_ways.jsonl',ROOT/'data/temp/unit62b/regional_ways.jsonl']:
  with p.open(encoding='utf-8') as f:
   for line in f:
    w=json.loads(line);wid=int(w['way_id'])
    if wid not in needed_ways:continue
    core={k:w[k] for k in ['way_id','node_ids','coordinates_lonlat','tags']}
    if wid in waymap:assert waymap[wid]==core,'Contradictory original Way caches'
    else:waymap[wid]=core
    wayrefs[wid].append(p.relative_to(ROOT).as_posix())
 assert needed_ways<=set(waymap),'Original accepted Way evidence unavailable'
 node_tags={};found=set()
 for n in stream_array(C/'evidence/pbf/local_original_nodes.json'):
  node=int(n['node_id'])
  if node in target_nodes:found.add(node);node_tags[node]=n.get('tags',{})
 save('evidence/supplement_original_node_tags.json',{'target_nodes':sorted(target_nodes),'found_nodes':sorted(found),'missing_nodes':sorted(target_nodes-found),'tags':node_tags})
 save('evidence/accepted_original_way_evidence.json',{'ways':list(waymap.values()),'original_cache_sources':dict(wayrefs)})
 table('evidence/accepted_segment_original_edges.csv',accepted_edges)
 # Within the retained ATER2 paths, re-evaluate motorcycle tags/relations; no new geometry.
 relations=load(C/'evidence/pbf/local_restriction_relations.json');mode=[]
 for s in segments:
  if s['origin']!='ATER2':continue
  es=edgeby[s['segment_id']];es.sort(key=lambda e:int(e['step']));seq=[int(es[0]['from_node'])]+[int(e['to_node']) for e in es]
  alerts=edge_mode_status(es,seq,node_tags,{k:w['tags'] for k,w in waymap.items()},MOTO)
  if not set(seq)<=found:alerts.append({'type':'NODE_TAG_EVIDENCE_UNRESOLVED','nodes':sorted(set(seq)-found)})
  if any(waymap[int(e['way_id'])]['tags'].get('oneway:motorcycle') for e in es):
   # Preserve explicit motorcycle-specific direction changes for review rather than assume.
   for e in es:
    t=waymap[int(e['way_id'])]['tags'];v=t.get('oneway:motorcycle')
    if v in ['yes','1','true'] and e['forward']!='True' or v in ['-1','reverse'] and e['forward']=='True':alerts.append({'type':'WAY_MODE_PROHIBITED','way_id':e['way_id'],'key':'oneway:motorcycle','value':v})
    elif v and v not in ['yes','1','true','no','0','false','-1','reverse']:alerts.append({'type':'MOTORCYCLE_DIRECTION_UNRESOLVED','way_id':e['way_id'],'value':v})
  for win,start in [('07-09',420),('17-19',1020)]:
   rules=[q for r in relations if (q:=relation_effect(r,es,seq,MOTO,start,start+120))]
   bad=any('PROHIBITED' in a['type'] for a in alerts) or any(r['status']=='EXPLICIT_PATH_RESTRICTION' for r in rules)
   unknown=any('UNRESOLVED' in a['type'] for a in alerts) or any(r['status']=='UNRESOLVED_CONDITIONAL' for r in rules)
   mode.append({'segment_id':s['segment_id'],'window':win,'metric':MOTO,'mode_status':'PROHIBITED' if bad else 'UNRESOLVED' if unknown else 'COMPATIBLE_ORIGINAL_RETAINED_PATH','alerts':alerts,'restriction_evidence':rules,'scope':'Retained original path only; no assertion of complete field approach cutline or all external turns'})
 table('evidence/motorcycle_path_mode_review.csv',mode)
 save('evidence/sources_complete.json',{'created':NOW,'native_source_rows':len(native),'supplement_station_years':18,'supplement_native_windows':len(supplements),'raw_workbooks_read':18,'accepted_segments':len(segments),'accepted_edge_records':len(accepted_edges),'needed_ways':len(needed_ways),'missing_supplement_node_tags':len(target_nodes-found),'producer_original_files_executed':0,'new_roads':0})
 print(load(OUT/'evidence/sources_complete.json'))

if __name__=='__main__':main()
