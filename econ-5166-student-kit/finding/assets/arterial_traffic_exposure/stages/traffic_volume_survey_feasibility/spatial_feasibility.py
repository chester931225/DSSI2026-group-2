"""Name-based candidate coverage ONLY; never assign invented survey coordinates.

Actual survey-coordinate village/VD overlap remains unknown without verified
locations. Geometric crossings are not guaranteed physical junctions.
"""
from pathlib import Path
import collections
import itertools
import json
import re
import unicodedata
import numpy as np
import pandas as pd
import geopandas as gpd
import shapely
from acquire_surveys import OUT,ROOT,save_json,write_csv,sha,protect

def clean(value):
    text=unicodedata.normalize('NFKC',str(value)).replace('臺','台')
    return re.sub(r'\s+','',text)

def stem(value):
    # Explicit relaxed road-family comparison only. Never qualifies a location.
    text=clean(value)
    return re.sub(r'[一二三四五六七八九十百0-9]+段','',text)

def road_tokens(name):
    return [stem(s) for s in re.split(r'[~～]',name) if s.strip()]

def extract_points(geom):
    if geom.is_empty: return []
    if geom.geom_type=='Point': return [geom]
    if geom.geom_type in ('MultiPoint','GeometryCollection'):
        return [point for item in geom.geoms for point in extract_points(item)]
    return []

def run():
    protect()
    stations=json.loads((OUT/'station_catalogue_records.json').read_text(encoding='utf-8'))
    bd=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp',engine='pyogrio')
    assert bd.crs.to_epsg()==3826 and len(bd)==456
    tree=shapely.STRtree(bd.geometry.array)
    # Resolve requested case identities by district AND exact name; do not guess IDs.
    targets={}
    for name in ['名山里','天和里','新安里','翠山里']:
        sub=bd.loc[(bd.TNAME=='士林區')&(bd.VNAME==name)]
        assert len(sub)==1
        targets[str(sub.CPTVID.iloc[0])]=name
    city=shapely.union_all(bd.geometry.array)
    bbox=tuple(gpd.GeoSeries([city],crs=3826).to_crs(4326).total_bounds)
    archive=ROOT/'data/raw/taiwan-250101-free.shp.zip'
    roads=gpd.read_file('/vsizip/'+archive.as_posix()+'/gis_osm_roads_free_1.shp',bbox=bbox,engine='pyogrio').to_crs(3826)
    classes={'motorway','motorway_link','trunk','trunk_link','primary','primary_link','secondary','secondary_link','tertiary','tertiary_link','unclassified','residential','living_street','service','busway'}
    roads=roads.loc[roads.fclass.isin(classes)&roads['name'].notna()].copy()
    roads['road_stem']=roads['name'].map(stem)
    roads=roads.loc[roads.geometry.intersects(city)]
    groups={key:sub for key,sub in roads.groupby('road_stem',sort=True)}
    vd=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv',dtype=str,keep_default_na=False)
    assert len(vd)==726 and vd.device_id.is_unique
    vd_groups={key:sub for key,sub in vd.assign(road_stem=vd.road_name.map(stem)).groupby('road_stem')}
    united={}; crossing_cache={}; rows=[]; point_rows=[]
    target_road_names={vid:set(roads.loc[roads.geometry.intersects(bd.loc[bd.CPTVID.astype(str)==vid].geometry.iloc[0]),'road_stem']) for vid in targets}
    for station in stations:
        tokens=road_tokens(station['station_name_raw']); matched=[t for t in tokens if t in groups]
        candidate_points=[]
        if len(tokens)>=2 and len(matched)==len(tokens):
            pair_results=[]
            for left,right in itertools.combinations(tokens,2):
                key=tuple(sorted((left,right)))
                if key not in crossing_cache:
                    for token in key:
                        if token not in united: united[token]=shapely.union_all(groups[token].geometry.array)
                    crossing_cache[key]=extract_points(united[key[0]].intersection(united[key[1]]))
                pair_results.extend(crossing_cache[key])
            # For 3+ roads, retain pairwise crossings as unconfirmed candidates;
            # no centroid, arbitrary clustering radius, or chosen first match.
            candidate_points=list({p.wkb:p for p in pair_results}.values())
        possible_villages=set(); unique_interior=set(); boundaries_or_overlaps=0
        for j,point in enumerate(candidate_points,1):
            covered=tree.query(point,predicate='covered_by'); inside=tree.query(point,predicate='within')
            ids=[str(bd.CPTVID.iloc[k]) for k in covered]
            possible_villages.update(ids)
            if len(inside)==len(covered)==1: unique_interior.add(ids[0])
            else: boundaries_or_overlaps+=1
            point_rows.append(dict(station_key=station['station_key'],candidate_index=j,x_3826=point.x,y_3826=point.y,
                covered_village_ids=ids,classification='UNCONFIRMED_GEOMETRIC_CROSSING_NOT_SURVEY_COORDINATE',
                grade_topology_verified=False,may_be_boundary_or_overlap=len(inside)!=1 or len(covered)!=1))
        vd_ids=sorted({str(x) for token in matched if token in vd_groups for x in vd_groups[token].device_id})
        roadids=sorted({str(x) for token in matched for x in groups[token].osm_id})
        target_possible=[targets[vid] for vid in targets if vid in possible_villages]
        target_road_only=[targets[vid] for vid in targets if matched and all(t in target_road_names[vid] for t in tokens)]
        rows.append(dict(**station,road_tokens_relaxed=tokens,matched_road_tokens=matched,
            complete_road_family_name_match=len(tokens)>0 and len(tokens)==len(matched),matched_osm_way_ids=roadids,
            geometric_crossing_candidate_count=len(candidate_points),candidate_village_ids=sorted(possible_villages),
            unique_interior_candidate_village_ids=sorted(unique_interior),ambiguous_or_outside_candidate_count=boundaries_or_overlaps,
            possible_case_villages_from_crossings=target_possible,case_villages_with_all_named_road_families=target_road_only,
            vd_devices_on_same_named_road_families=vd_ids,vd_same_road_name_device_count=len(vd_ids),
            confirmed_survey_longitude=None,confirmed_survey_latitude=None,confirmed_village_id=None,
            actual_survey_vd_spatial_overlap=None,reliable_OSM_station_match=False,
            status='NAME_MATCH_CANDIDATE_ONLY_NEEDS_OFFICIAL_MAP_OR_COORDINATE_REVIEW'))
    write_csv('osm_name_match_candidates.csv',rows)
    write_csv('unconfirmed_geometric_crossings.csv',point_rows,['station_key','candidate_index','x_3826','y_3826','covered_village_ids','classification','grade_topology_verified','may_be_boundary_or_overlap'])
    by_year={y:[r for r in rows if r['year']==y] for y in (113,114)}
    summary=[]
    for y,group in by_year.items():
        vids={v for r in group for v in r['candidate_village_ids']}
        districts=sorted(set(bd.loc[bd.CPTVID.astype(str).isin(vids),'TNAME']))
        summary.append(dict(year=y,station_records=len(group),complete_relaxed_name_match_records=sum(r['complete_road_family_name_match'] for r in group),
            records_with_geometric_crossing_candidates=sum(r['geometric_crossing_candidate_count']>0 for r in group),
            potential_candidate_village_count=len(vids),potential_candidate_districts=districts,
            actual_covered_village_count=None,actual_covered_district_count=None,actual_monitored_road_length_km=None,
            same_road_name_vd_station_records=sum(r['vd_same_road_name_device_count']>0 for r in group),
            same_road_name_unique_vd_devices=len({v for r in group for v in r['vd_devices_on_same_named_road_families']}),
            actual_survey_vd_colocation=None))
    case_rows=[]
    for vid,name in targets.items():
        for y,group in by_year.items():
            found=[r['station_key'] for r in group if name in r['possible_case_villages_from_crossings']]
            road_only=[r['station_key'] for r in group if name in r['case_villages_with_all_named_road_families']]
            case_rows.append(dict(year=y,district='士林區',village=name,village_id=vid,
                confirmed_survey_coverage='UNCONFIRMED',crossing_candidate_station_keys=found,all_road_families_present_station_keys=road_only,
                reason='No verified survey coordinates; absence of name-based candidates does not prove absence of survey coverage'))
    write_csv('case_village_coverage_audit.csv',case_rows)
    save_json(OUT/'analysis/spatial_summary.json',dict(groups=summary,case_villages=case_rows,
        source_roads='data/raw/taiwan-250101-free.shp.zip',road_snapshot='2025-01-01T21:21:00Z',
        current_VD='data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv',current_VD_rows=len(vd),
        VD_source_UpdateTime=sorted(set(vd.source_UpdateTime)),
        normalization='NFKC, whitespace removal, Taipei glyph normalization; remove numbered road sections for relaxed family candidates only',
        no_geocoding=True,no_snapping=True,no_invented_survey_coordinates=True,no_verified_geographic_coverage_claim=True,
        caveat='Geometric crossings may be grade-separated, repeated, shifted, or on village boundaries. Candidates are not confirmed station matching or monitoring coverage.'))
    print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True)
    protect()

if __name__=='__main__': run()
