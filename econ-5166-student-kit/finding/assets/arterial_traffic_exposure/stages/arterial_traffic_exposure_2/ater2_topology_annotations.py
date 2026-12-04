"""Join citywide candidate path nodes to saved branch and village metadata only."""
from ater2_common import *
import shapely as sh
def main():
 assert not (OUT/'citywide_topology_node_annotations.csv').exists()
 pairs=rows(OUT/'citywide_topology_continuity_screen.csv');wanted={n for r in pairs for n in j(r['original_node_union_on_candidate_shortest_routes'])}
 site=collections.defaultdict(set)
 for r in rows(A1/'original_node_candidate_inventory.csv'):site[int(r['node_id'])].add(r['site_proxy'])
 bd,vg,tree,shared=geodata();out=[]
 with (ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv').open(encoding='utf-8-sig') as f:
  for r in csv.DictReader(f):
   nid=int(r['node_id'])
   if nid not in wanted:continue
   pt=sh.Point(float(r['x_m']),float(r['y_m']));hits=tree.query(pt,predicate='covered_by')
   out.append(dict(original_node_id=nid,x_3826=r['x_m'],y_3826=r['y_m'],physical_branch_count=r['physical_branch_count'],candidate_type=r['candidate_type'],grade_signatures=r['grade_signatures'],uncertainty_reason=r['uncertainty_reason'],saved_survey_site_candidates=sorted(site[nid]),has_saved_survey_candidate=bool(site[nid]),compatible_fixed_village_ids=sorted(bd.vid.iloc[hits]),inside_fixed_city=bool(len(hits)),actual_surveyed_status=None,interpretation='Original OSM graph node, not survey coordinate. Absence of saved catalogue Node candidate does not prove no survey. Join with endpoint-pair route-node union and retained endpoint sets to distinguish interior junctions.'))
 table('citywide_topology_node_annotations.csv',out)
 save('topology_annotation_complete.json',dict(completed=now(),requested_original_nodes=len(wanted),diagnostic_nodes_found=len(out),survey_numeric_files_parsed=0,missing_original_node_ids=sorted(wanted-{int(r['original_node_id']) for r in out})))
 print(read(OUT/'topology_annotation_complete.json'))
if __name__=='__main__':main()
