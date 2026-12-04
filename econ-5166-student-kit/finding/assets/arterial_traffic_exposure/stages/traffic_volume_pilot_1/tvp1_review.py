"""Recorded Codex visual source review and bounded spatial design checks."""
from tvp1_control import *
import os
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'runtime/matplotlib'))
import pandas as pd,geopandas as gpd
from shapely.geometry import Point,MultiPoint,mapping
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='Microsoft JhengHei'

NOTES={
'TVP1-01':('G1','四個分檔圖示與照片支持同一羅斯福三段／辛亥一段路口複合體；(1)/(2)分別有不同單行及禁轉說明，不能因此直接加總；照片建物、專用道及道路布局跨年相容。'),
'TVP1-02':('G1','民權東路三段東西向、復興北路南北向圖示一致，照片可見相同高架捷運構造與轉角建物；四個共用節點為同一地面交會範圍，保留原兩節點uncertain標記，不當地面真值認證。'),
'TVP1-03':('G2','兩年圖示為中正路／重慶北路T型路口，照片顯示高架及引道；原唯一Node含layer0／bridge／layer2衝突，尚無可靠分層分支歸屬，未把幾何共點升為地面路口真值。'),
'TVP1-04':('G1','兩年五方向布局一致：南京西路東西、重慶北路南北、寧夏路北側偏東；照片與原節點路網保留的偏置交會相容。原註記A含往寧夏路車流、C劃分島外側右轉往寧夏路，必須保留車道層。'),
'TVP1-05':('G1','瑞湖街南北、陽光街東西四向；兩年同一轉角玻璃大樓與標線／號誌配置相容；唯一原共用節點且無分層衝突。'),
'TVP1-06':('G1','忠孝西路一／二段東西、塔城街北、中華一路南，圖示及照片路標相容；四個原共用節點涵蓋分隔車道，ramp_network標記保留，不把線型連接直接解讀為新增實體路口。'),
'TVP1-07':('G1','忠孝東路五段東西、松仁路南、永吉路30巷北；兩年建物、巷口及道路箭頭相容，原共享節點保留該北側小巷。'),
'TVP1-08':('G2','主要路段為木柵二／三段及秀明一路，可排除遠處木柵三／四段與秀明二路候選；但調查北側巷名木柵二段161巷與原OSM一段161巷不一致，保留路口候選1待核。114照片在未套用Office圖形旋轉／EXIF處理的contact中部分倒置；不據此認定原始展示錯誤，不修原檔。'),
'TVP1-09':('G2','兩年五向圖包含八德四段、南港三段雙向、東新街及成美橋，照片轉角及橋頭配置相容；僅兩個命名共用節點不能完整確認東新街／橋頭分支，保留G2，不因兩年圖相似自動判高可信同址。'),
'TVP1-10':('G1','兩年大度路東西、立德路北、無名巷南的圖示及照片相容；原路網候選有相符南側支路與分隔幹道，未為無名巷另造路名；座標為原節點集合。'),
'TVP1-11':('G1','原目錄的復興北路~北安路不足以直接查點；兩年基本表／簡圖改提供大直橋、崇實路、北安路及橋北端照片，對應原北安／崇實的唯一地面交會複合體；橋名與道路名的別名／分支仍保留，沒有拿高架投影交點或VD代替。'),
'TVP1-12':('G1','兩年建國北一路南北、長安東二路東西，照片顯示同一建國高架橋下平面交會及專用道；原三節點分隔車道集合保留，橋上車流與橋下／匝道仍不可混為同一事故單位。')}

def review():
    bind(); records=read('evidence/source_records.json'); identities=read('evidence/identities.json')
    villages=gpd.read_file(ROOT/'data/raw/G97_A_CAVLGE_P.shp'); idcol='CPTVID'
    base={r['village_id']:r for r in csvread(ROOT/'data/processed/taipei_village_base.csv')}
    signals=pd.read_csv(ROOT/'data/raw/號誌路口經緯度一覽20230706.csv',encoding='cp950',sep='\t',dtype='string',keep_default_na=False)
    lon=pd.to_numeric(signals['WGS經度座標'],errors='coerce'); lat=pd.to_numeric(signals['WGS緯度座標'],errors='coerce')
    good=lon.between(121,122)&lat.between(24,26)
    signal_geo=gpd.GeoDataFrame(signals[good].copy(),geometry=gpd.points_from_xy(lon[good],lat[good]),crs=4326).to_crs(3826)
    vd=pd.read_csv(ROOT/'data/processed/unit62a_road_candidate_pilot/current_vd_equipment_locations.csv',dtype='string')
    vdgeo=gpd.GeoDataFrame(vd,geometry=gpd.points_from_xy(pd.to_numeric(vd.x_m),pd.to_numeric(vd.y_m)),crs=3826)
    nodes=pd.read_csv(ROOT/'data/processed/unit62b_intersection_candidates/candidate_topological_junction_nodes.csv',dtype={'node_id':'string'})
    nodegeo=gpd.GeoDataFrame(nodes,geometry=gpd.points_from_xy(nodes.x_m,nodes.y_m),crs=3826)
    evidence=csvread(OUT/'pilot_geographic_evidence_registry.csv'); pairs=[]; geo=[]; integration=[]; bufferfeats=[]; sets={}; visual=[]
    for pid,(grade,note) in NOTES.items():
        d=read('evidence/geography/'+pid+'_candidates.json'); source=[r for r in records if r['pilot_station_id']==pid]
        # All nodes in the visually reviewed, explicitly named complex; never first node.
        selected=[n for n in d['candidate_nodes'] if n['display_complex']==1] if grade=='G1' else []
        chosen_ids=[n['node_id'] for n in selected]
        shape=MultiPoint([(n['x'],n['y']) for n in selected]) if selected else None
        if shape is not None: sets[pid]=shape
        vids=sorted({v for n in selected for v in n['covered_village_ids']})
        cross=dict(pilot_station_id=pid,geographic_qualification=grade,cross_year_qualification='HIGH_CONFIDENCE_SAME_COMPLEX' if grade=='G1' else 'PLAUSIBLE_SAME_SITE_NOT_QUALIFIED',
            high_confidence_same_site=grade=='G1',source_records=[r['station_key'] for r in source],
            selected_original_node_ids=chosen_ids,longitude=selected[0]['longitude'] if len(selected)==1 else None,
            latitude=selected[0]['latitude'] if len(selected)==1 else None,coordinate_source='Existing original OSM node(s), not official survey coordinates' if selected else None,
            geometry_representation='Original node set; no centroid/nearest/first node' if selected else None,
            compatible_village_ids=vids,compatible_districts=sorted({base[v]['district_name'] for v in vids}),
            boundary_status='Multiple compatible villages retained' if len(vids)>1 else 'One village for retained node-set; buffer may cross others' if vids else 'UNASSIGNED',
            review_note=note,reviewer='Codex visual/structured evidence review; student acceptance pending',reviewed_at=now(),
            official_coordinate=False,source_diagram_contacts='evidence/geography/'+pid+'_source_contact.png',source_map='evidence/geography/'+pid+'_map.png')
        pairs.append(cross)
        visual.append(dict(pilot_station_id=pid,source_contact_viewed=True,map_contact_viewed=True,source_years=[113,114],review_note=note,
            caveat='Contact images include first six embedded large images per source; not every embedded object or field survey. No student/human approval implied.'))
        for r in source:
            geo.append(dict(**cross,survey_year=r['year'],station_id_original=r['station_id_raw'],station_name_original=r['station_name_raw'],
                survey_dates=r['dates'],source_file=r['xlsx'],source_file_sha256=sha(SRC/r['xlsx']),candidate_node_count=len(d['candidate_nodes']),candidate_complex_count=len(d['complexes'])))
        if shape is None:
            integration.append(dict(pilot_station_id=pid,radius_m=None,spatial_qualification=grade,status='NO_QUALIFIED_GEOMETRY',reason=note)); continue
        rows=[]
        for radius in (25,50,100):
            buf=shape.buffer(radius); vh=villages[villages.geometry.intersects(buf)]
            near=nodegeo[nodegeo.geometry.intersects(buf)]; other=near[~near.node_id.isin([str(n) for n in chosen_ids])]
            sig=signal_geo[signal_geo.geometry.intersects(buf)]; dev=vdgeo[vdgeo.geometry.intersects(buf)]
            item=dict(pilot_station_id=pid,radius_m=radius,spatial_qualification=grade,geometry_basis='Union of buffers of retained original nodes, EPSG:3826; candidate design only',
                area_m2=buf.area,compatible_village_ids=list(vh[idcol].astype(str)),crosses_village_boundary=len(vh)>1,
                retained_node_ids=chosen_ids,other_original_topology_node_ids=list(other.node_id),other_topology_nodes=len(other),
                signal_source_record_ids=list(sig['流水號']),signal_source_names=list(sig['地點']),signal_source_districts=list(sig['行政區']),
                vd_candidate_device_ids=list(dev.device_id),vd_snapshot='2026-11-11; not historical operation evidence',
                grade_or_network_caution=any(n['candidate_type']!='ordinary_topological_junction' for n in selected) or pid in ('TVP1-03','TVP1-12'),
                status='ILLUSTRATIVE_ONLY_NO_ACCIDENT_ASSIGNMENT',accident_records_read=0)
            integration.append(item); rows.append((radius,buf))
            bufferfeats.append(dict(type='Feature',geometry=mapping(buf),properties=dict(pilot_station_id=pid,radius_m=radius,crs='EPSG:3826',role='Candidate design; not an approved accident catchment')))
        fig,ax=plt.subplots(figsize=(7,6)); x0,y0,x1,y1=rows[-1][1].bounds
        roads=gpd.read_file(ROOT/'data/temp/unit62b/regional_pbf_roads.gpkg',bbox=(x0-30,y0-30,x1+30,y1+30));roads.plot(ax=ax,color='#999999',linewidth=.8)
        villages.cx[x0-30:x1+30,y0-30:y1+30].boundary.plot(ax=ax,color='#336699',linewidth=.6)
        for (radius,buf),color in zip(rows,['#c04020','#c09020','#609030']): gpd.GeoSeries([buf],crs=3826).boundary.plot(ax=ax,color=color,linewidth=1,label=str(radius)+'m')
        ax.scatter([n['x'] for n in selected],[n['y'] for n in selected],s=12,color='black'); ax.set_xlim(x0-30,x1+30);ax.set_ylim(y0-30,y1+30);ax.set_aspect('equal');ax.set_title(pid+' 節點集合緩衝範圍：僅供設計審查');ax.legend();fig.tight_layout()
        fig.savefig(OUT/'evidence/geography'/(pid+'_buffer_design.png'),dpi=140);plt.close(fig)
    for item in integration:
        if item.get('radius_m') is None: continue
        pid=item['pilot_station_id']; buf=sets[pid].buffer(item['radius_m'])
        item['overlapping_other_pilot_buffers']=[other for other,s in sets.items() if other!=pid and buf.intersects(s.buffer(item['radius_m']))]
    grades={r['pilot_station_id']:r['geographic_qualification'] for r in pairs}
    for r in identities: r['spatial_qualification']=grades[r['pilot_station_id']]
    csvout('pilot_station_identity_registry.csv',identities); csvout('pilot_geographic_station_year_registry.csv',geo)
    csvout('pilot_cross_year_matching.csv',pairs);csvout('pilot_spatial_integration_feasibility.csv',integration)
    save('evidence/visual_review.json',visual);save('evidence/geographic_review.json',pairs)
    save('evidence/geography/buffer_design_3826.geojson',dict(type='FeatureCollection',crs=dict(type='name',properties=dict(name='EPSG:3826')),features=bufferfeats))
    # Add the source-diagram evidence and qualification without replacing node evidence.
    evidence=[r for r in evidence if r['evidence_type']!='SURVEY_DIAGRAM_PHOTO_AND_NODE_REVIEW']
    evidence.extend(dict(pilot_station_id=r['pilot_station_id'],evidence_type='SURVEY_DIAGRAM_PHOTO_AND_NODE_REVIEW',qualification=r['geographic_qualification'],
        source_contacts=r['source_diagram_contacts'],source_map=r['source_map'],review_note=r['review_note'],selected_node_ids=r['selected_original_node_ids']) for r in pairs)
    csvout('pilot_geographic_evidence_registry.csv',evidence)
    print('Geography:',collections.Counter(grades.values()),'high-confidence pairs',sum(r['high_confidence_same_site'] for r in pairs))

if __name__=='__main__': review()
