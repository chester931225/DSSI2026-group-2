"""Supplement catalogue-only names with existing basic_direction_labels metadata.

No raw traffic counts opened; this is an additional name tier, never a location.
"""
from ater1_control import *
from ater1_inventory import union
import geopandas as gpd
import collections
def main():
 recs=csvread(ACQ/'survey_station_inventory.csv');sites=csvread(OUT/'survey_site_proxy_inventory.csv');site_meta=collections.defaultdict(set);evidence=[]
 for r in recs:
  for label in json.loads(r['basic_direction_labels']):
   if '=' not in label:continue
   direction,name=label.split('=',1);fam=family(name)
   if fam and fam not in ['-','0','__MISSING__']:
    site_meta[siteid(r)].add(fam);evidence.append(dict(site_proxy=siteid(r),station_key=r['station_key'],calendar_year=r['calendar_year'],category=r['category'],direction_label=direction,original_road_name=name,road_family=fam,source='Existing inventory basic_direction_labels only; no source counts read'))
 write('basic_direction_road_name_evidence.csv',evidence)
 roads=gpd.read_file(OUT/'selected_road_lines.gpkg');city=csvread(OUT/'city_summary.csv');rr=csvread(OUT/'road_inventory.csv');classrows=csvread(OUT/'road_class_summary.csv');expanded=[];summaries=[];rank=[]
 for version,classes in [('base6',BASE),('plus_secondary8',SENS)]:
  road=roads.loc[roads.fclass.isin(classes)];whole=union(road.geometry);families=set(road.family)-{''}
  for period in PERIODS:
   ss=[s for s in sites if period=='2024_2025_union' or period in json.loads(s['years'])]
   def sf(s):return set(json.loads(s['road_families']))|site_meta[s['site_proxy']]
   allf={f for s in ss for f in sf(s)};metaf={f for s in ss for f in site_meta[s['site_proxy']]};matching=families&allf;mg=union(road.loc[road.family.isin(matching)].geometry)
   # Per-period metadata use restricted to records in that year, not next year's labels.
   if period!='2024_2025_union':
    period_meta=collections.defaultdict(set)
    for e in evidence:
     if e['calendar_year']==period:period_meta[e['site_proxy']].add(e['road_family'])
    def sf(s):return set(json.loads(s['road_families']))|period_meta[s['site_proxy']]
    allf={f for s in ss for f in sf(s)};matching=families&allf;mg=union(road.loc[road.family.isin(matching)].geometry)
   for row in rr:
    if row['version']!=version or row['period']!=period:continue
    hits=[s for s in ss if row['road_family'] in sf(s)]
    row['metadata_expanded_site_proxies']=[s['site_proxy'] for s in hits]
    for c in ['intersections','road_sections','roundabouts','pedestrians']:row['metadata_expanded_'+c+'_site_proxies']=sum(s['category']==c for s in hits)
    row['metadata_expanded_vehicle_site_proxies']=sum(s['category']!='pedestrians' for s in hits)
    row['metadata_expanded_name_present']=bool(hits)
   for row in city:
    if row['version']==version and row['period']==period:
     row['metadata_expanded_family_names_in_survey']=len(matching);row['metadata_expanded_family_name_fraction']=len(matching)/len(families);row['metadata_expanded_name_associated_length_m']=mg.length;row['metadata_expanded_name_associated_length_fraction']=mg.length/whole.length
   for row in classrows:
    if row['version']==version and row['period']==period:
     c=road.loc[road.fclass==row['osm_class']];cg=union(c.geometry);c_names=set(c.family)-{''};matched=c_names&allf
     row['metadata_expanded_names_in_survey']=len(matched);row['metadata_expanded_name_fraction']=len(matched)/len(c_names) if c_names else None;row['metadata_expanded_name_associated_length_m']=union(c.loc[c.family.isin(matched)].geometry).length;row['metadata_expanded_name_associated_length_fraction']=row['metadata_expanded_name_associated_length_m']/cg.length if cg.length else None
   ranked=sorted([r for r in rr if r['version']==version and r['period']==period],key=lambda r:(-r['metadata_expanded_vehicle_site_proxies'],-r['metadata_expanded_intersections_site_proxies'],r['road_family']))[:20]
   rank.extend([dict(rank=i+1,ranking_basis='Catalogue plus existing basic-direction name metadata; vehicle categories only',**r) for i,r in enumerate(ranked)])
 write('road_inventory.csv',rr);write('city_summary.csv',city);write('road_class_summary.csv',classrows)
 write('top20_catalogue_name_only.csv',csvread(OUT/'top20_major_road_names.csv'));write('top20_major_road_names.csv',rank)
 # Metadata-only extra potential is a full-name corridor association, not a site point.
 village=csvread(OUT/'village_coverage_inventory.csv');rv=csvread(OUT/'road_village_effective_lengths.csv');vf=collections.defaultdict(set)
 for r in rv:
  if r['road_family']:vf[r['version'],r['village_id']].add(r['road_family'])
 lookup={(r['version'],r['period'],r['road_family']):r for r in rr}
 for r in village:
  k=(r['version'],r['village_id']);families=vf[k];st=set();length=0
  for x in rv:
   if x['version']==r['version'] and x['village_id']==r['village_id'] and x['road_family']:
    roadrow=lookup[r['version'],r['period'],x['road_family']]
    if roadrow['metadata_expanded_name_present']:length+=float(x['effective_length_m'])
  # Family length sum can duplicate exact different-name geometry; do not call it a union coverage fraction.
  r['metadata_expanded_name_family_length_sum_m']=length
  r['metadata_expanded_name_potential_note']='Sum over same-name families only; may contain cross-name coincident geometry. Not monitored length; catalogue union fraction remains separate.'
 write('village_coverage_inventory.csv',village)
 save('metadata_name_scope_addendum.json',{'scope':'Existing inventory basic-direction names supplement catalogue road-name tokens. Main spatial candidates and crossing classification remain catalogue-based to avoid conflating conflicting names with locations.','annual_labels':'Use metadata from same survey year only; union uses either year','top20':'Broader metadata-expanded vehicle-site name association. Catalogue-only ranking preserved separately.','no_new_location_or_flow_qualification':True})
 print([(r['version'],r['period'],r['metadata_expanded_family_names_in_survey']) for r in city])
if __name__=='__main__':main()
