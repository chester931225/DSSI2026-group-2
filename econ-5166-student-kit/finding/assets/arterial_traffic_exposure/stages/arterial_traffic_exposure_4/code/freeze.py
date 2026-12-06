"""Metadata review and binding, before micro outcomes. Exact source bytes preserved."""
from common import *
import zipfile,pymupdf

def main():
 assert (D/'evidence/CP00.json').exists() and not (D/'evidence/CP02.json').exists()
 s=read(K/'data/processed/taipei_crashes_2024_2025_standardized_schema.json')
 spatial=read(K/'data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json')
 srcs=[D/'student_authorization_ATER456.txt',D/'student_crs_addendum.md',K/'data/processed/taipei_crashes_2024_2025_standardized.csv',K/'data/processed/taipei_crash_spatial_assignment_2024_2025.csv',
  K/'data/processed/taipei_crashes_2024_2025_standardized_schema.json',K/'data/processed/taipei_crash_spatial_assignment_2024_2025_schema.json',
  K/'data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv',
  K/'data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv.schema.json',
  S32/'village_master_456.csv',W/'revised_case_role_scope_application.csv',W/'revised_case_segment_geometry_registry.csv',
  W/'revised_case_source_lineage.csv',W/'revised_case_analysis_unit_registry.csv',W/'revised_case_source_dependency_registry.csv',
  T/'arterial_traffic_exposure_3_4ra/student_case_acceptance_record.json',
  T/'arterial_traffic_exposure_3_4ra/accepted_case_scope_reading_guide.csv',
  T/'arterial_traffic_exposure_3_4/selected_original_edge_node_way_registry.csv',
  C/'evidence/cumulative_original_edge_geometry.csv',C/'evidence/cumulative_edge_village_geometry.csv',
  T/'ater1_major_road_survey_coverage/original_node_candidate_inventory.csv',
  T/'arterial_traffic_exposure_2/citywide_topology_node_annotations.csv',
  T/'arterial_traffic_exposure_3_3r/official_calendar_daytype_731.csv',
  T/'traffic_volume_pilot_1/pilot_vehicle_movement_dictionary.csv',
  K/'data/raw/taiwan-250101-free.shp.zip',K/'data/raw/unit17_supplementary_source_evidence_manifest.json',
  K/'data/code/unit17_validation_config.json',K/'data/code/unit22_spatial_support.py']
 srcs += [K/p for p in s['source_inputs'] if p.endswith('.pdf') or p.endswith('.csv')]
 srcs += [K/('data/raw/G97_A_CAVLGE_P.'+x) for x in ['shp','shx','dbf','prj','cpg']]
 # Verify original known source expectations; record separate new bindings, never revise old expectations.
 bindings=read(K/'data/code/unit17_validation_config.json')['existing_bindings']
 bindings.update(spatial['source_inputs']);bindings.update(s['source_inputs'])
 for p in srcs:
  rp=p.relative_to(K).as_posix()
  if rp in bindings:assert sha(p)==bindings[rp],rp
 assert sha(K/'data/processed/chapter7_temporal_joint_analysis/chapter7_event_temporal_joint_mapping.csv')=='df8c718687557acb3ed65b9e3f50cfc0cb16c8142f7d3d5c17d4900a3e870985'
 pins=[]
 for p in sorted(set(srcs)):
  cols=list(pd.read_csv(p,nrows=0).columns) if p.suffix=='.csv' else None
  pins.append(pin(p,cols,'Metadata/header review at freeze; row use governed by field whitelist'))
 for p in sorted((D/'evidence/official_crs_lookup').iterdir()):pins.append(pin(p,role='New explicitly authorized bounded official metadata lookup'))
 save(D/'source_input_pins.json',dict(created=now(),files=pins,original_inputs_read_only=True,
  micro_whitelist=['record_id','source_year','source_row_number','party_sequence','first_party_vehicle_code','accident_date','hour','minute','injured_count','injured_count_structural_valid','intersection','intersection_valid','accident_position_code','road_shape_code','first_party_action_code'],
  scope='Seven fixed villages only after official S0 membership filter. No age/sex/name/contact/identity fields loaded. Original raw files read for source row/party/vehicle validation only.'))
 official=D/'evidence/official_crs_lookup/official_report_form_after_1120701.pdf'
 assert sha(official)==s['source_inputs'][next(p for p in s['source_inputs'] if p.endswith('.pdf'))]
 with pymupdf.open(official) as doc:
  text='\n'.join(p.get_text() for p in doc)
  assert all(x in text for x in ['B01','B13','C03','C04','C05'])
 review=dict(created=now(),official_form_bytes_match_existing_codebook=True,official_form_sha256=sha(official),
  official_after_date='112.07.01; source landing page links this form for 2024 and 2025 resources',
  reviewed_urls=['https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735','https://data.gov.tw/dataset/130110',
  'https://www-ws.gov.taipei/001/Upload/467/relfile/32284/5040008/7ddb52e9-ebae-4834-b41a-5f41d5074279.pdf'],
  finding='Dataset metadata describes X/Y but does not identify a datum or accuracy; linked blank official report form supplies vehicle/position meanings, not coordinate precision. Bounded official search did not resolve CRS. Absence in these sources is not proof no other document exists.',
  previous_crs_statement=spatial['crs']['accident_source'],CRS_status='WORKING_ASSUMPTION_NOT_CERTIFIED',
  actual_position_precision='UNRESOLVED',primary_distance='PRIMARY_DISTANCE_UNRESOLVED',
  fallback='Student expressly authorizes existing Unit2.2 saved projected points for conditional 10/20/30m descriptions only; no reliable road attribution granted',
  outcome_lookup_before_freeze=False)
 save(D/'evidence/official_crs_datum_review.json',review)
 table(D/'spatial_metadata_and_precision_registry.csv',[
  dict(source='Accidents 2024 and 2025',CRS=spatial['crs']['accident_source'],datum_certified=False,precision_m=None,qualification='CONDITIONAL_EXPLORATORY',basis='Original Unit2.2 + bounded official lookup + new explicit student fallback'),
  dict(source='Fixed original 456 village boundaries',CRS='EPSG:3826',datum_certified=True,precision_m=None,qualification='PRJ_SUPPORTED_FIXED_GEOMETRY',basis='Original PRJ and schema; no repair'),
  dict(source='Original OSM roads / selected source edges',CRS='EPSG:4326 to saved EPSG:3826',datum_certified=True,precision_m=None,qualification='SOURCE_COORDINATE_SYSTEM_NOT_SURVEY_CUTLINE_CERTIFICATION',basis='OSM source / saved original Node-Way geometry')])
 cp(D,1,[D/'source_input_pins.json',D/'evidence/official_crs_datum_review.json'],'Freeze conditional spatial and vehicle specifications')
 spatialprotocol=dict(created=now(),stage='ATER-4',fixed_villages=IDS,expected_original_accidents=EXPECTED_COUNTS,
  source_datum='UNCERTIFIED; use existing Unit2.2 projected coordinates without altering them',
  student_fallback_authorized=True,primary_distance='PRIMARY_DISTANCE_UNRESOLVED',distances_m=[10,20,30],
  reliable_road_attribution_granted=False,spatial_evidence='CONDITIONAL_EXPLORATORY_ONLY',
  classification_priority=['INVALID_OR_MISSING_COORDINATE','AMBIGUOUS','SELECTED_SURVEY_INTERSECTION','SELECTED_SEGMENT_NON_ENDPOINT','OTHER_ROAD_CANDIDATE','OUTSIDE_SELECTED_SCOPE','UNMATCHED'],
  selected_geometry='Only saved effective village x original edge geometry used by accepted Plan A roles; directions collapsed only for physical accident deduplication. MAIN and STRICT scopes separate.',
  survey_intersection='All original Node candidates for an exact accepted endpoint identity, radius union only; no invented center or hull, no similar-name additions. Multiple distinct endpoint complexes within radius -> ambiguous.',
  ambiguity='Multiple distinct road families; multiple disconnected parallel same-family lines; bridge/tunnel/nonzero-layer or ramp candidates; conflicting survey complexes; candidate selected shared-boundary edge. At a unique accepted endpoint complex, intersecting at-grade road families are expected and may be tagged survey-intersection; unresolved grade/parallel/site identity still ambiguous.',
  other_roads='Unique contiguous at-grade mapped non-selected road candidate, still conditional; never certified OTHER_CONFIRMED_ROAD under unresolved datum.',
  boundary='Preserve original S0 village. Distance to boundary flag separate; exact shared-road evidence or multiple original containing polygons -> ambiguity, not reassignment.',
  direction='No cardinal direction in original accident schema. All events DIRECTION_UNKNOWN; generic through/turn code is not compass direction.',
  density='No road accident density without fully compatible unique non-endpoint numerator and denominator. Main road density remains NA under uncertified attribution.',
  prohibited=['nearest-road forced assignment','snap','boundary repair','source overwrite','outcome-driven CRS/distance choice','new traffic parsing'])
 save(D/'ATER_4_Spatial_Matching_Protocol.json',spatialprotocol)
 save(D/'spatial_matching_protocol.json',dict(canonical_protocol='ATER_4_Spatial_Matching_Protocol.json',sha256=sha(D/'ATER_4_Spatial_Matching_Protocol.json')))
 vehicle=dict(created=now(),source_codebook_sha256=sha(official),codebook_applicability='Official linked form after 112.07.01, both years',
  civilian_small_codes=['B01','B02','B03','B11','B12','B13'],ordinary_motorcycle_codes=['C03','C04','C05'],
  exclusions={'heavy_motorcycle':['C01','C02'],'military':['D01','D02','D03'],'special':['E01','E02','E03','E04','E05'],'slow':['F01','F02','F03','F04','F05','F06','F07']},
  known_other='All remaining officially labelled codes false for these explicitly civilian/ordinary code groups; unknown codes -> NA',
  traffic_compatibility='PARTIAL: official accident code groups are interpretable but not certified identical to source traffic general-lane through categories; no lane/action/direction equivalence',
  event_key='Unchanged original record_id (year+source SHA+logical first-party source row). Operational research event, not official event ID. Never deduplicate by time/coordinate signature.',
  all_party_rule='No official event ID in either local raw schema. Do not assign additional parties via time+coordinates. Link each original first party directly via source row. First-party TRUE implies any-involvement TRUE lower bound; otherwise any-involvement UNKNOWN, never FALSE from incomplete parties. Both groups UNKNOWN. Full-party linkage remains unresolved.',
  first_party_not_fault=True,missing_injury_not_zero=True,AM='07:00<=time<09:00',PM='17:00<=time<19:00',T5_unchanged=True)
 save(D/'ATER_4_Vehicle_Semantics_Protocol.json',vehicle)
 cross=[]
 for year in [2024,2025]:
  rr=[]
  for code,label in s['reference_codebooks']['vehicle']['labels'].items():
   group='CIVILIAN_SMALL' if code in vehicle['civilian_small_codes'] else 'ORDINARY_MOTORCYCLE' if code in vehicle['ordinary_motorcycle_codes'] else 'KNOWN_OTHER'
   rr.append(dict(year=year,official_code=code,official_label=label,accident_group=group,official_code_qualification='CONFIRMED_LINKED_FORM',traffic_comparison_qualification='PARTIAL',basis_sha256=sha(official),not_fault_assignment=True))
  table(D/f'vehicle_semantics_crosswalk_{year}.csv',rr);cross+=rr
 table(D/'traffic_accident_vehicle_compatibility.csv',[dict(accident_group=g,code_group_semantics='CONFIRMED',traffic_equivalence='PARTIAL',lane_action_direction='UNRESOLVED',all_party_linkage='UNRESOLVED',use='Accident first-party subgroup background only; lower-bound any involvement, not full native-through equivalence') for g in ['CIVILIAN_SMALL','ORDINARY_MOTORCYCLE']])
 save(D/'processing_attempt_log.json',[dict(time=now(),issue='Preflight initially treated source_pins list as dict; partial identity CSV was byte-checked and reused',resolution='Corrected unsealed new helper; no old expected or source changed'),dict(time=now(),issue='Read-only sandbox Git remote connection failed',resolution='Approved read-only network check succeeded; no fetch'),dict(time=now(),issue='Datum source uncertainty found before micro outcomes',resolution='Student explicitly authorized bounded official lookup then conditional fallback; no spatial results viewed before freeze')])
 write(D/'README.md','# ATER-4 — 七里微觀事故資料建構\n\n固定755件操作性S0事件；研究ID不是官方事故ID。CRS及精度未認證，依學生補充授權沿用Unit2.2工作座標，只作10／20／30m條件式探索。主要距離未解，可靠道路歸屬未授予。\n\n先preflight → fetch_official_metadata（只首次）→ freeze → construct → matching → present → verify → seal；只能於獨立副本重建。來源／pins與原相對兄弟結構不可省略。原始事件、當事人、精確坐標及原始GIS證據預設HOLD。正式87%，P21 STOP。\n')
 cp(D,2,[D/'ATER_4_Spatial_Matching_Protocol.json',D/'ATER_4_Vehicle_Semantics_Protocol.json'],'Read fixed seven-village original event records; no matching outcomes read before this checkpoint')
 print('CP01-02 complete; conditional spatial / vehicle protocols frozen before micro outcomes')
if __name__=='__main__':main()
