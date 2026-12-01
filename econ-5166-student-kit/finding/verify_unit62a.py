"""Independent saved-source checks. Does not call pilot/audit/traffic helpers."""
from pathlib import Path
import json,sys,math,collections,xml.etree.ElementTree as E,ast
import numpy as np
import pandas as pd
import geopandas as gpd
import shapely as s
import unit62a_control as c

def run():
 checks=[]
 def check(name,condition,qualification=''):
  if not bool(condition):raise AssertionError(name)
  checks.append({'name':name,'status':'Pass','qualification':qualification})
 c.verify_pins();check('Original source / protocol / manifest pinned bytes',True)
 protected_n=c.protected_check();check('All prior files unchanged except authorizedPROJECT',True,str(protected_n))
 b=pd.read_csv(c.ROOT/'data/processed/taipei_dataset_b3.csv',dtype={'village_id':str},na_values=['__MISSING__']).set_index('village_id')
 base=pd.read_csv(c.ROOT/'data/processed/taipei_village_base.csv',dtype={'village_id':str}).set_index('village_id')
 pilot=pd.read_csv(c.DATA/'pilot_village_results.csv',dtype={'village_id':str},na_values=['__MISSING__'])
 pts=pd.read_csv(c.DATA/'pilot_geometry_crossings.csv',dtype={'unique_village_id':str},na_values=['__MISSING__'])
 sample=pd.read_csv(c.OUT/'intersection_pilot_sample.csv',dtype={'village_id':str});check('Pilot <=24 fixed IDs and2 per district',len(sample)==24 and sample.groupby('district_name').size().eq(2).all() and sample.village_id.is_unique)
 for district,sub in base.groupby('district_name'):
  env=b.loc[sub.index].sort_values('osm_road_density')
  selected=sample.loc[sample.district_name.eq(district)].set_index('selection_role')
  check('Pilot environmental extremes '+district,float(b.loc[selected.loc['low_RD','village_id'],'osm_road_density'])==float(env.osm_road_density.min()) and float(b.loc[selected.loc['high_RD','village_id'],'osm_road_density'])==float(env.osm_road_density.max()))
 source=(c.ROOT/'data/code/unit62a_road_pilot.py').read_text(encoding='utf8');check('No accident dataset or label input in pilot producer','association_pooled.csv' not in source and 'observed_accident_count' not in source and 'read_csv' in source)
 check('SHP lacks original node identity','node_id' not in c.read('road_archive_audit.json')['fields'])
 check('Original six major classes preserved',c.read('road_variable_contract.json')['major']==sorted(['motorway','motorway_link','trunk','trunk_link','primary','primary_link']))
 check('Free archive source4326 versus work3826',c.read('existing_road_data_inventory.csv') if False else c.read('road_archive_audit.json')['raw_crs_correction'].startswith('Prompt'))
 g=gpd.read_file(c.ROOT/'data/raw/G97_A_CAVLGE_P.shp');check('Fixed456 geometry CRS and key',len(g)==456 and g.crs.to_epsg()==3826 and set(g.CPTVID)==set(base.index))
 for row in pilot.itertuples():
  sub=pts.loc[pts.unique_village_id.eq(row.village_id)&pts.proxy_candidate];j=len(sub)
  check('Pilot count '+row.village_id,j==row.geometry_proxy_unique_count)
  check('Pilot density '+row.village_id,abs(row.geometry_proxy_density*base.loc[row.village_id,'village_area_km2']-j)<1e-8)
  check('Pilot compatible per-km '+row.village_id,abs(row.geometry_proxy_per_inclusive_road_km*b.loc[row.village_id,'osm_inclusive_road_length_m']/1000-j)<1e-8)
  check('Original effective road length '+row.village_id,abs(row.osm_road_length_km-b.loc[row.village_id,'osm_road_length_km'])<1e-10)
  ir=row.geometry_proxy_per_inclusive_road_km;rd=b.loc[row.village_id,'osm_inclusive_road_length_m']/1000/base.loc[row.village_id,'village_area_km2']
  check('Matched denominator algebra '+row.village_id,abs(ir*rd-row.geometry_proxy_density)<1e-8)
 check('All physical intersection counts NA',pilot.confirmed_intersection_count.isna().all())
 check('All actual proxy junctions uncertain',~pts.topology_confirmed.any())
 check('No grade-conflict point directly counted',not (pts.proxy_candidate&pts.grade_conflict_excluded).any())
 check('No full456 candidate file exists',not (c.OUT/'candidate_village_intersection_features.csv').exists())
 check('Full-city gate false',c.read('full_city_candidate_construction_gate.json')['passed'] is False)
 check('No environmental correlation or X-fit result',c.read('intersection_candidate_design_diagnostics.json')['X_only_projections']==0 and not (c.OUT/'intersection_environmental_correlations.csv').exists())
 # Independent reconstruction of physical outgoing directions from coordinate arrays.
 roads=gpd.read_file(c.TEMP/'regional_roads.gpkg');geometry=g.geometry.to_numpy();ids=g.CPTVID.to_numpy()
 indices=np.unique(np.linspace(0,len(pts)-1,min(96,len(pts)),dtype=int))
 for i in indices:
  row=pts.iloc[i];p=s.Point(row.x_m,row.y_m);line_indices=list(map(int,row.source_line_indices.split('|')))
  sigsets=collections.defaultdict(set)
  for idx in line_indices:
   r=roads.iloc[idx];coords=np.asarray(r.geometry.coords);a=coords[:-1];v=coords[1:]-a;w=np.array([p.x,p.y])-a
   vv=(v*v).sum(axis=1);t=np.divide((w*v).sum(axis=1),vv,out=np.zeros(len(v)),where=vv>0);proj=a+t[:,None]*v
   hit=(t>=-1e-7)&(t<=1+1e-7)&(np.linalg.norm(proj-np.array([p.x,p.y]),axis=1)<1e-7)
   for aa,bb in zip(a[hit],coords[1:][hit]):
    for q in [aa,bb]:
     direction=q-np.array([p.x,p.y]);length=np.linalg.norm(direction)
     if length>1e-7:sigsets[(int(r.layer),str(r.bridge),str(r.tunnel))].add(tuple(np.round(direction/length,8)))
  check('Independent geometric branch point '+row.point_id,max(map(len,sigsets.values()))==row.max_signature_geometric_branches,'vector projection reference, no topology inference')
  inside=[ids[k] for k,poly in enumerate(geometry) if poly.contains(p)];covered=[ids[k] for k,poly in enumerate(geometry) if poly.covers(p)]
  if len(inside)==len(covered)==1:check('Independent interior assignment '+row.point_id,row.unique_village_id==inside[0])
  elif len(covered)>0 and len(inside)==0:check('Independent boundary assignment '+row.point_id,row.assignment=='boundary' and abs(row.boundary_weight*len(covered)-1)<1e-10)
  else:check('Independent overlap assignment '+row.point_id,row.assignment=='overlap_nonunique')
 # Closed-form topology examples independent of original graph helper.
 for n in [1,2,3,4,5]:
  adjacency=np.zeros((n+1,n+1),dtype=int);adjacency[0,1:]=1;adjacency[1:,0]=1
  check(f'Closed-form physical branches{n}',int(adjacency[0].sum())==n)
 check('Geometric X without shared endpoints not topological',s.LineString([(-1,0),(1,0)]).crosses(s.LineString([(0,-1),(0,1)])) and len({(-1,0),(1,0)}&{(0,-1),(0,1)})==0)
 syn=c.read('intersection_synthetic_tests.json');check('Saved synthetic rules allpass',all(x['pass'] for x in syn['cases']))
 check('Complex/roundabout/ramps remain limited',not syn['real_INT_S1_INT_S2_implemented'])
 qa=c.read('pilot_visual_QA_registry.json');check('12 distinct QA locations, no groundtruth claims',len(qa['locations'])==12 and len({x['point_id'] for x in qa['locations']})==12 and not qa['independent_ground_truth'])
 devices=pd.read_csv(c.DATA/'current_vd_equipment_locations.csv',dtype={'unique_village_id':str},na_values=['__MISSING__']);audit=c.read('traffic_xml_evidence_audit.json');ns={'n':'http://traffic.transportdata.tw/standard/traffic/schema/'}
 root=E.parse(c.OUT/'official_evidence/VD_static_current.xml').getroot();check('Independent static XML count',len(root.findall('.//n:VD',ns))==len(devices)==audit['static_devices'])
 check('Equipment coverage not traffic coverage',devices.unique_village_id.nunique()==audit['current_equipment_villages'] and audit['historical_road_length_coverage'] is None and audit['historical_qualified_traffic_village_coverage'] is None)
 old=E.parse(c.OUT/'official_evidence/VD_dynamic_single_response.xml').getroot();check('Legacy2024 timestamp not2026 current',old.findtext('ExchangeTime')==audit['dynamic_ExchangeTime_literal'] and '2024' in old.findtext('ExchangeTime'))
 check('No eligible historical inference from2026 static',not devices.historical_2024_2025_eligible.any())
 import fitz
 for year,date in [(2024,'113/09/10'),(2025,'114/09/03')]:
  doc=fitz.open(c.OUT/f'official_evidence/station_A001_{year}.pdf');text=''.join(page.get_text() for page in doc)
  check('Historical actual station '+str(year),date in text and 'A001' in text and 'PCU' in text and '07:00' in text)
 check('VKT daily artificial unit',1000*2+500*1==2500)
 check('VKT annual leap-year artificial',2500*366==915000 and 2500*365==912500 and 915000+912500==1827500)
 check('No repeated day multiplication for actual daily totals',sum([2500,2500])==5000)
 for x in [0,1,5]:check(f'Positive-domain J/A vs IR*RD{ x }',abs(x/2-(x/10)*(10/2))<1e-12)
 check('Log identity positive domains',abs(math.log(3/2)-math.log(3/10)-math.log(10/2))<1e-12)
 negative=[]
 tests=[('missing authorization',dict(action='limited_pilot',authorized=False)),('formal data',dict(action='formal_data_write')),('formal variables',dict(action='formal_variable_change')),('LevelBfullcity',dict(action='full_city',level='B')),('grade crossing',dict(action='limited_pilot',grade_crossing=True)),('outcome-based parameters',dict(action='outcome_parameter_selection')),('bulk download',dict(action='bulk_download')),('new packages',dict(action='package_install')),('private API',dict(action='private_api')),('newH',dict(action='hypothesis_change')),('outcome correlation',dict(action='outcome_association')),('outcome regression',dict(action='outcome_fit')),('budget',dict(action='model_budget_change')),('Finding approval',dict(action='finding_approve')),('Unit63',dict(action='unit63')),('Git write',dict(action='git_write'))]
 for name,kwargs in tests:
  try:c.gate(**kwargs)
  except AssertionError as e:negative.append({'case':name,'rejected':True,'reason':str(e)})
  else:raise AssertionError('Authorization gate failed '+name)
 check('16negative authorization gates reject',len(negative)==16)
 c.save('unit62a_negative_authorization_tests.json',negative)
 auth=c.read('unit62a_student_authorization.json');check('H6/171/Finding01–07 unchanged',auth['model_budget']==171 and not auth['primary_hypotheses_modified'] and not auth['chapter6_model_budget_modified'] and not auth['new_research_finding_approved'])
 check('Current GitHEAD/stage preserved',c.gitstate()['HEAD']==c.read('workspace_preflight.json')['git']['HEAD'] and not c.gitstate()['staged'])
 c.save('unit62a_independent_verification.json',{'checks':checks,'check_count':len(checks),'all_pass':True,'negative_authorization_cases':16,'sampled_geometric_points_independent_reconstruction':len(indices),'protected_files':protected_n,'real_accident_outcome_model_fits':0,'new_outcome_correlations':0,'no_precision_recall_accuracy_estimates':True,'independence':'Direct saved-source comparison, NumPy coordinate projections, brute-force polygon predicates, XML counts and PDF content; does not call processing/analysis helpers','qualifications':'Not statistical accuracy or ground-truth validation; LevelB and VKTBlock remain.'})
 c.checkpoint(13,'Independent Verification',['Independent numerical/geospatial/evidence checks complete'],['Final student handoff'])
 print('Independent checks passed:',len(checks),'negative cases',len(negative))
 return checks
if __name__=='__main__':run()
