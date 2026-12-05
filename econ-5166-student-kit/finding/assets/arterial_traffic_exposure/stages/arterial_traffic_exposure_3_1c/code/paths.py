"""Strict original endpoint paths before count reads, including Batch C mode stop gate."""
from common import *
from restrictions import relation_effect,edge_mode_status
import networkx as nx
from pyproj import Transformer
from shapely.geometry import LineString
def bearing(a,b):return math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]))%360
def main():
 assert not (O/'evidence/topology_complete.json').exists()
 meta=load(O/'evidence/pbf/complete.json');selection=rows(O/'frozen_reinforcement_selection.csv');bounds=load(O/'local_extract_bounds.json')['bbox'];tr=Transformer.from_crs(4326,3826,always_xy=True);ways={};xy={};ll={};graphs=collections.defaultdict(nx.DiGraph)
 for line in (O/'evidence/pbf/ways.jsonl').open(encoding='utf-8'):
  w=json.loads(line);ways[w['way_id']]=w;t=w['tags'];f=family(t.get('name',''));sig=(str(t.get('layer','0')),t.get('bridge','no'),t.get('tunnel','no'))
  for n,p in zip(w['node_ids'],w['coordinates_lonlat']):xy[n]=tr.transform(*p);ll[n]=p
  if f not in meta['families'] or not surface(t) or not allowed(t):continue
  versions=[v for v in VERS if t['highway'] in (BASE if v=='Base6' else EXP if v=='Expanded8' else ['primary','secondary'])]
  for i,(a,b) in enumerate(zip(w['node_ids'],w['node_ids'][1:])):
   g=LineString([xy[a],xy[b]])
   for ver,d in itertools.product(versions,directions(t)):
    u,v=(a,b) if d==1 else (b,a);rec={'way_id':w['way_id'],'edge_index':i,'from_node':u,'to_node':v,'length':g.length,'name':t.get('name'),'fclass':t['highway'],'oneway':t.get('oneway',''),'grade_signature':list(sig),'geometry_wkt':LineString([xy[u],xy[v]]).wkt}
    graph=graphs[ver,f]
    if not graph.has_edge(u,v) or rec['length']<graph[u][v]['length']:graph.add_edge(u,v,**rec)
 sn={r['site_proxy']:set(j(r['Node_candidate_ids'])) for r in selection};tasks={}
 for r in selection:tasks.setdefault(r['batch'],{'family':r['road_family'],'sites':[]});tasks[r['batch']]['sites']=sorted(set(tasks[r['batch']]['sites']+[r['site_proxy']]))
 relations=load(O/'evidence/pbf/relations.json');used_nodes={n for w in ways.values() for n in w['node_ids']};nt={r['node_id']:r['tags'] for r in load(O/'evidence/pbf/nodes.json') if r['node_id'] in used_nodes};waytags={w:t['tags'] for w,t in ways.items()};paths=[];edge_rows=[];stops=[];siteinfo=[]
 for s,ns in sn.items():
  pp=[xy[n] for n in ns if n in xy];span=max((math.dist(a,b) for a,b in itertools.combinations(pp,2)),default=0);siteinfo.append({'site_proxy':s,'all_original_Node_ids':sorted(ns),'original_nodes_with_pbf_xy':sorted(n for n in ns if n in xy),'max_span_m':span,'operational_complex':bool(pp) and span<=300,'official_position_confirmed':False})
 for batch,task in tasks.items():
  f=task['family']
  for ver in VERS:
   graph=graphs[ver,f]
   for sa,sb in itertools.permutations(task['sites'],2):
    found=[]
    for a,b in itertools.product(sorted(sn[sa]),sorted(sn[sb])):
     if a==b or a not in graph or b not in graph:continue
     try:seq=nx.shortest_path(graph,a,b,weight='length')
     except nx.NetworkXNoPath:continue
     if set(seq[1:-1])&(sn[sa]|sn[sb]):continue
     es=[dict(graph[u][v]) for u,v in zip(seq,seq[1:])];pid=ver+'|'+f+'|'+sa+'>'+sb+'|'+str(a)+'>'+str(b);line=LineString([xy[n] for n in seq]);i=next((i for i in range(1,len(seq)) if math.dist(xy[seq[0]],xy[seq[i]])>=15),len(seq)-1);ii=next((i for i in range(len(seq)-2,-1,-1) if math.dist(xy[seq[-1]],xy[seq[i]])>=15),0)
     mode={}
     for metric in [SMALL,MOTO]:
      rules=[z for rel in relations if any(m['type']=='w' and int(m['ref']) in {e['way_id'] for e in es} for m in rel['members']) for z in [relation_effect(rel,es,seq,metric,420,540)] if z];alerts=edge_mode_status(es,seq,nt,waytags,metric);outbbox=any(not(bounds[0]<=ll[n][0]<=bounds[2] and bounds[1]<=ll[n][1]<=bounds[3]) for n in seq)
      conditional={str(e['way_id']):{k:v for k,v in waytags[e['way_id']].items() if k.endswith(':conditional') and k.split(':')[0] in ['oneway','access','vehicle','motor_vehicle','motorcar','motorcycle','lanes']} for e in es}
      conditional={k:v for k,v in conditional.items() if v}
      mode[metric]={'rules':rules,'alerts':alerts,'prohibited':any(x['status']=='EXPLICIT_PATH_RESTRICTION' for x in rules) or any('PROHIBITED' in x['type'] for x in alerts),'uncertain':outbbox or bool(conditional) or any(x['status']=='UNRESOLVED_CONDITIONAL' for x in rules) or any('UNRESOLVED' in x['type'] for x in alerts),'original_conditional_direction_or_lane_tags':conditional,'conditional_scope_reason':'Original timing/lane-allocation correspondence not independently certified; no assumption that general native layer has identical conditional scope' if conditional else '', 'outside_tagged_node_bbox':outbbox}
     p={'path_id':pid,'batch':batch,'version':ver,'corridor':f,'upstream_site':sa,'downstream_site':sb,'from_node':a,'to_node':b,'original_node_ids':seq,'original_way_ids':list(dict.fromkeys(e['way_id'] for e in es)),'length_m':line.length,'geometry_wkt':line.wkt,'upstream_azimuth':bearing(xy[seq[0]],xy[seq[i]]),'downstream_azimuth':bearing(xy[seq[ii]],xy[seq[-1]]),'other_selected_sites_interior':[s for s in task['sites'] if s not in [sa,sb] and set(seq[1:-1])&sn[s]],'mode_review':mode,'path_status':'ORIGINAL_DIRECTED_SURFACE_CANDIDATE','exact_countline_confirmed':False};paths.append(p);found.append(p)
     edge_rows.extend({'path_id':pid,'step':i,**e,'directed_edge_id':'|'.join(str(e[k]) for k in ['way_id','edge_index','from_node','to_node'])} for i,e in enumerate(es))
    if not found:paths.append({'path_id':ver+'|'+f+'|'+sa+'>'+sb+'|NO_PATH','batch':batch,'version':ver,'corridor':f,'upstream_site':sa,'downstream_site':sb,'path_status':'NO_STRICT_SURFACE_PATH','NA_reason':'No original same-family/class/grade/oneway/access path; no new edges or snap'})
  actual=[p for p in paths if p['batch']==batch and p['version']=='Urban_surface_candidate' and p['path_status']=='ORIGINAL_DIRECTED_SURFACE_CANDIDATE'];legal=[p for p in actual if any(not m['prohibited'] and not m['uncertain'] for m in p['mode_review'].values())]
  stops.append({'batch':batch,'family':f,'surface_candidate_variants':len(actual),'mode_compatible_variants':len(legal),'raw_count_review_allowed':bool(legal) if batch=='C' else True,'reason':'Original mode/grade candidates exist; source identity/orientation and common core still unqualified' if legal else 'No legal original surface candidate; Batch C stops before raw count parsing' if batch=='C' else 'No candidate; preserve source-level limited evidence without path qualification'})
 table('evidence/original_path_candidates.csv',paths);table('evidence/original_path_edges.csv',edge_rows);table('evidence/site_complex_metadata.csv',siteinfo);table('batch_topology_gates.csv',stops)
 save('evidence/topology_complete.json',{'paths':sum(p['path_status']=='ORIGINAL_DIRECTED_SURFACE_CANDIDATE' for p in paths),'rows':len(paths),'original_edge_rows':len(edge_rows),'batches':stops,'no_snap_or_new_edges':True});print(json.dumps(stops,ensure_ascii=False))
if __name__=='__main__':main()
