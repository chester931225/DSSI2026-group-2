from commonR import *
import subprocess

def main():
 assert not (D4/'evidence/RCP01.json').exists()
 base=read(O4/'protection_baseline.json');expected=dict(base['expected_files'])
 for root in [O4,O5,O6]:
  m=read(root/'output_manifest.json')
  for x in m['files']:
   p=root/x['relative_path'];assert sha(p)==x['sha256'];expected[p.relative_to(R).as_posix()]=x['sha256']
  expected[(root/'output_manifest.json').relative_to(R).as_posix()]=sha(root/'output_manifest.json')
 for p,h in base['expected_files'].items():assert sha(R/p)==h,p
 for p,h in base['Git_metadata'].items():assert sha(R/'.git'/p)==h,p
 assert subprocess.check_output(['git','branch','--show-current'],cwd=R).decode().strip()=='main'
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()==base['HEAD']
 save(D4/'protection_baseline.json',dict(expected_files=expected,Git_metadata=base['Git_metadata'],HEAD=base['HEAD']))
 # Exact old package bytes, fixed boundary/schema/calendar and field-limited address review.
 sources=[]
 for root in [O4,O5,O6]:
  sources.extend(root/x['relative_path'] for x in read(root/'output_manifest.json')['files'])
  sources.append(root/'output_manifest.json')
 sources.extend(K/'data/raw'/f'G97_A_CAVLGE_P.{s}' for s in ['shp','dbf','shx','prj','cpg'])
 sources.extend([K/'data/processed/taipei_crashes_2024_2025_standardized_schema.json',K/'data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json',
  K/'data/processed/taipei_crashes_2024_2025_standardized.csv',T/'arterial_traffic_exposure_3_3r/official_calendar_daytype_731.csv'])
 save(D4/'source_input_pins.json',dict(files=[pin(p,columns=['record_id','source_year','accident_location_text'] if p.name=='taipei_crashes_2024_2025_standardized.csv' else None,
  role='Fixed read-only source; old producer never executed') for p in sorted(set(sources))]))
 save(D4/'git_preflight.json',dict(created=now(),branch='main',HEAD=base['HEAD'],tracked_diff=[],staged_diff=[],conflicts=0,
  supporting_commit_verified_against_original_preflight=True,formal_collection_files=1084,formal_bytes=246072546,
  immediate_remote_queried=False,remote_note='Previous start-of-task ls-remote is historical; no current remote claim',Git_writes=False,
  original_stage_seals_verified=[dict(stage=root.name,sha256=sha(root/'output_manifest.json')) for root in [O4,O5,O6]]))
 rcp(D4,0,[D4/'git_preflight.json',D4/'protection_baseline.json'],'Freeze revision spec')
 protocol=dict(created=now(),exploratory_after_original_results=True,events=755,original_I_O_U_and_membership_unchanged=True,
  original_match_rows=2781,complete_candidates=8339,observations=62,radii_m=[10,20,30],primary_distance='PRIMARY_DISTANCE_UNRESOLVED',
  coordinate_policy='Existing Unit2.2 working assumption only; datum/accuracy uncertified',
  proximity_classes=PROX,proximity_rule='Original saved candidate IDs and flags; edge/site intersections for each observation; UNKNOWN distinct',
  candidate_family_rule='Existing named family/UNNAMED_WAY definition; no empty-set ALL; L/U are conditional qualifications only',
  geometry=dict(CRS='EPSG:3826 fixed working',buffer_quad_segs=256,independent_quad_segs=512,max_relative_area_difference=1e-4,
   numerator='Original membership retained; separate polygon-covered events for SCI; exact distances decide continuous search membership',
   denominator='Fixed village polygon and clipped union of original effective edges and all original endpoint Node candidates',
   area_approximation='Inscribed high-resolution circular buffers; preserve convergence and point/polygon approximation discrepancies; no 2*r*length proxy'),
  SCI='(compatible near events / compatible all-village subgroup events) / (clipped union area / original village area)',
  SCI_zero_policy='N/A/A_near <=0 or unresolved alignment => NA; near=0 with valid denominators => observed0, not risk0',
  vehicle_rule='Original official first-party groups only; other known/unknown separate; any-involved positive lower bound',
  direction='UNKNOWN; not filled from traffic',time='Original T5, exact07-09/17-19, dates and official office calendar preserved',
  forbidden=['new routing','full background search','new traffic data','models/tests','nearest assignment','exposure rates','Git mutation'])
 save(D4/'ATER_4R_Spatial_Proximity_Protocol.json',protocol);save(D4/'spatial_proximity_protocol.json',protocol)
 save(D4/'processing_attempt_log.json',dict(events=[],original_sources_immutable=True))
 rcp(D4,1,[D4/'ATER_4R_Spatial_Proximity_Protocol.json',D4/'source_input_pins.json'],'Build saved-set proximity and fixed geometry areas')
 print('RCP00-01 PASS; original4/5/6 and source protection verified')
if __name__=='__main__':main()
