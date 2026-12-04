"""Existing source diagrams/photos and original OSM node evidence; no geocoding."""
from tvp1_control import *
from tvp1_extract import val,ref
import math
import os
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'runtime/matplotlib'))
import pandas as pd,numpy as np,geopandas as gpd
from shapely.geometry import Point,MultiPoint,mapping
from PIL import Image,ImageDraw,ImageFont
import zipfile,io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='Microsoft JhengHei'

def run():
    records=read('evidence/source_records.json'); requested={r['pilot_station_id']:set() for r in records}; identity=[]
    for r in records:
        b=read(r['workbook_json']); bs=b['sheets']['基本']; approaches=[]
        for c in range(2,9):
            from tvp1_extract import colname
            letter=val(bs,colname(c)+'13'); road=val(bs,colname(c)+'14')
            if str(letter) in list('ABCDEFGH') and road not in (None,'','-'):
                approaches.append(dict(approach=letter,road=road,lanes=val(bs,colname(c)+'15'),
                    source_cells=[colname(c)+'13',colname(c)+'14',colname(c)+'15']))
                requested[r['pilot_station_id']].add(family(road))
        identity.append(dict(pilot_station_id=r['pilot_station_id'],survey_year=r['year'],station_id_original=r['station_id_raw'],
            station_name_original=r['station_name_raw'],source_xlsx=r['xlsx'],source_file_sha256=b['source_sha256'],
            source_dates=r['dates'],printed_weekday_conflicts=r['printed_weekday_conflicts'],
            basic_date_cell=val(bs,'B6'),weather=val(bs,'B7'),approaches=approaches,
            district_text=None,notes=[v['value'] for a,v in bs['cells'].items() if a.startswith('B') and 24<=ref(a)[0]<=30 and v['value']],
            diagram_path=r['diagram'],photo_contact=None))
    allfamilies=set().union(*requested.values()); ways={}; node_ways=collections.defaultdict(set); xy={}
    with (ROOT/'data/temp/unit62b/regional_ways.jsonl').open(encoding='utf-8') as f:
        for line in f:
            w=json.loads(line); tags=w['tags']; fams={family(tags.get(k,'')) for k in ['name','name:zh','alt_name','official_name']}
            matches=fams&allfamilies
            if not matches: continue
            ways[w['way_id']]=dict(**w,matched_families=sorted(matches))
            for n,coord in zip(w['node_ids'],w['coordinates_lonlat']): node_ways[n].add(w['way_id']); xy[n]=coord
    nodes={int(r['node_id']):r for r in csvread(ROOT/'data/temp/unit62b/regional_graph_node_diagnostics.csv')}
    transformer=__import__('pyproj').Transformer.from_crs(4326,3826,always_xy=True)
    villages=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp'); assert villages.crs.to_epsg()==3826
    base={r['village_id']:r for r in csvread(ROOT/'data/processed/taipei_village_base.csv')}
    print('Boundary columns',list(villages.columns),flush=True)
    idcol=next(c for c in villages.columns if c.upper()=='CPTVID')
    evidence=[]; station_geo=[]; features=[]
    for pid,required in requested.items():
        candidates=[]
        for n,ww in node_ways.items():
            fam=set().union(*(set(ways[w]['matched_families']) for w in ww))&required
            if len(fam)<2 or n not in nodes or int(nodes[n]['physical_branch_count'])<3: continue
            xx,yy=transformer.transform(*xy[n]); d=nodes[n]
            candidates.append(dict(node_id=n,longitude=xy[n][0],latitude=xy[n][1],x=xx,y=yy,
                matched_families=sorted(fam),way_ids=sorted(ww),road_names=sorted({ways[w]['tags'].get('name','') for w in ww}),
                highway_classes=sorted({ways[w]['tags']['highway'] for w in ww}),
                tags={str(w):{k:v for k,v in ways[w]['tags'].items() if k in ('name','highway','bridge','tunnel','layer','oneway','junction')} for w in ww},
                physical_branch_count=int(d['physical_branch_count']),grade_signatures=d['grade_signatures'],candidate_type=d['candidate_type'],
                uncertainty_reason=d['uncertainty_reason']))
        # Candidate clustering is a display device, never an automatic survey point.
        clusters=[]; pending=list(range(len(candidates)))
        while pending:
            group=[pending.pop(0)]; changed=True
            while changed:
                changed=False
                for j in list(pending):
                    if any(math.hypot(candidates[j]['x']-candidates[k]['x'],candidates[j]['y']-candidates[k]['y'])<=80 for k in group):
                        group.append(j); pending.remove(j); changed=True
            clusters.append(group)
        for ix,group in enumerate(clusters,1):
            for j in group: candidates[j]['display_complex']=ix
        for c in candidates:
            pt=Point(c['x'],c['y']); hits=villages[villages.geometry.covers(pt)]
            c['covered_village_ids']=list(hits[idcol].astype(str)); c['distance_to_nearest_village_boundary_m']=float(villages.geometry.boundary.distance(pt).min())
            evidence.append(dict(pilot_station_id=pid,evidence_type='ORIGINAL_SHARED_NODE_CANDIDATE',**c,
                qualification='Unconfirmed until survey diagram/approach and topology review; no nearest/first node chosen'))
            features.append(dict(type='Feature',geometry=mapping(Point(c['longitude'],c['latitude'])),properties=dict(pilot_station_id=pid,node_id=c['node_id'],display_complex=c['display_complex'],status='CANDIDATE_NOT_OFFICIAL_SURVEY_COORDINATE')))
        source=[r for r in records if r['pilot_station_id']==pid]
        save('evidence/geography/'+pid+'_candidates.json',dict(required_road_families=sorted(required),candidate_nodes=candidates,complexes=clusters,
            clustering_rule='80m single linkage for candidate display only; no centroid or nearest-node coordinate assignment'))
        # Local road map includes full nearby structure and retained fixed boundaries.
        if candidates:
            bb=MultiPoint([(c['x'],c['y']) for c in candidates]).bounds
            margin=150; bounds=(bb[0]-margin,bb[1]-margin,bb[2]+margin,bb[3]+margin)
            roads=gpd.read_file(ROOT/'data/temp/unit62b/regional_pbf_roads.gpkg',bbox=bounds)
            fig,ax=plt.subplots(figsize=(8,6)); roads.plot(ax=ax,color='#aaaaaa',linewidth=.8)
            villages.cx[bounds[0]:bounds[2],bounds[1]:bounds[3]].boundary.plot(ax=ax,color='#336699',linewidth=.6)
            for c in candidates: ax.scatter(c['x'],c['y'],color='#c04020',s=20); ax.annotate(str(c['node_id']), (c['x'],c['y']),fontsize=5)
            ax.set_xlim(bounds[0],bounds[2]); ax.set_ylim(bounds[1],bounds[3]); ax.set_aspect('equal')
            ax.set_title(pid+' 原始OSM共用節點候選（未指定調查點）'); fig.tight_layout()
            target=OUT/'evidence/geography'/(pid+'_map.png'); fig.savefig(target,dpi=150); plt.close(fig)
        # Pair contact: source top-right diagram plus all embedded large photos.
        width=1800; panels=[]
        for r in source:
            diagram=Image.open(OUT/r['diagram']).convert('RGB'); diagram.thumbnail((850,450))
            panel=Image.new('RGB',(900,1050),'white'); draw=ImageDraw.Draw(panel)
            draw.text((8,5),str(r['year'])+' '+r['station_id_raw'],fill='black'); panel.paste(diagram,(0,30))
            photos=[]
            with zipfile.ZipFile(SRC/r['xlsx']) as z:
                for m in z.namelist():
                    if m.startswith('xl/media/'):
                        try:
                            im=Image.open(io.BytesIO(z.read(m)))
                            if im.width>=300 and im.height>=200: photos.append((m,im.convert('RGB').copy()))
                        except Exception: pass
            for i,(name,im) in enumerate(photos[:6]):
                im.thumbnail((440,260)); x=(i%2)*450; y=460+(i//2)*195
                im.thumbnail((440,180)); panel.paste(im,(x,y+15)); draw.text((x,y),Path(name).name,fill='black')
            panels.append(panel)
            for row in identity:
                if row['source_xlsx']==r['xlsx']: row['photo_contact']='evidence/geography/'+pid+'_source_contact.png'
        contact=Image.new('RGB',(1800,1050*math.ceil(len(panels)/2)),'white')
        for i,panel in enumerate(panels): contact.paste(panel,((i%2)*900,(i//2)*1050))
        contact.save(OUT/'evidence/geography'/(pid+'_source_contact.png'))
        station_geo.append(dict(pilot_station_id=pid,required_road_families=sorted(required),candidate_node_count=len(candidates),candidate_complex_count=len(clusters),
            all_families_present_complexes=[i+1 for i,g in enumerate(clusters) if required.issubset(set().union(*(set(candidates[j]['matched_families']) for j in g)))],
            map='evidence/geography/'+pid+'_map.png' if candidates else None,contact='evidence/geography/'+pid+'_source_contact.png'))
    csvout('pilot_station_identity_registry.csv',identity); csvout('pilot_geographic_evidence_registry.csv',evidence)
    save('evidence/identities.json',identity); save('evidence/geographic_candidates.json',station_geo)
    save('evidence/geography/original_node_candidates.geojson',dict(type='FeatureCollection',features=features))
    print(json.dumps(station_geo,ensure_ascii=False,indent=2))

if __name__=='__main__': run()
