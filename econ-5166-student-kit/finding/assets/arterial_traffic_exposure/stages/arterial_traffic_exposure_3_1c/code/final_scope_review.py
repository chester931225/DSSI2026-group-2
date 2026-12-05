"""Final source-Node conditional and unchanged fixed-city residual check."""
from common import *
import shapely as sh,geopandas as gp
def main():
 assert not (O/'evidence/final_node_conditional_city_scope_review.json').exists()
 valid={r['segment_id'] for r in rows(O/'evidence/new_observations.csv')};ss=[r for r in rows(O/'reinforcement_segment_registry.csv') if r['segment_id'] in valid];ids={n for s in ss for n in j(s['original_node_ids'])};flags=[]
 for n in load(O/'evidence/pbf/nodes.json'):
  if n['node_id'] in ids:
   tags={k:v for k,v in n['tags'].items() if k.endswith(':conditional') and k.split(':')[0] in ['access','motor_vehicle','motorcar','motorcycle','vehicle','oneway']}
   if tags:flags.append({'node_id':n['node_id'],'tags':tags})
 assert not flags,flags
 city=sh.union_all(gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp',columns=['geometry']).geometry);out=[{'segment_id':s['segment_id'],'outside_fixed_city_m':sh.from_wkt(s['geometry_wkt']).difference(city).length} for s in ss];assert max(r['outside_fixed_city_m'] for r in out)<1e-6
 save('evidence/final_node_conditional_city_scope_review.json',{'new_unique_original_nodes_checked':len(ids),'relevant_Node_conditional_flags':flags,'retained_segment_city_clip_residuals':out,'max_outside_city_m':max(r['outside_fixed_city_m'] for r in out),'no_snap_or_precision_grid':True})
if __name__=='__main__':main()
