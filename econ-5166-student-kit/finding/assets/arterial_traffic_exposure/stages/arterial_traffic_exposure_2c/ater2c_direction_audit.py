"""Original basic-sheet direction evidence; diagram grid is not geographic coords."""
from ater2c_common import *
from ater2c_ooxml import ci,value
import math
def main():
 meta=read(OUT/'evidence/source_metadata.json');rr=[];sel={r['station_year_key']:r for r in rows(OUT/'central_corridor_selection.csv')};manual=read(OUT/'evidence/visual_source_review.json') if (OUT/'evidence/visual_source_review.json').exists() else {};reviewed=set(manual.get('viewed_source_keys',[]));exceptions=manual.get('approach_azimuth_overrides',{});excluded=manual.get('excluded_source_approaches',{})
 for m in meta:
  w=read(OUT/'evidence/workbooks'/(m['key']+'.json'));s=w['sheets'].get('基本',{});cs=s.get('cells',{});letters=collections.defaultdict(list)
  for a,c in cs.items():
   row=int(re.search(r'\d+',a)[0])
   if ci(a)>=7 and row<=12 and c['value'] in list('ABCDEF'):letters[c['value']].append(a)
  north=[a for a,c in cs.items() if int(re.search(r'\d+',a)[0])<=12 and ci(a)>=7 and c['value'] in ['N','↑','Ｎ']];north_ok=any(cs[a]['value'] in ['N','Ｎ'] for a in north) and any(cs[a]['value']=='↑' for a in north)
  pos={ap:(sum(ci(a) for a in aa)/len(aa),sum(int(re.search(r'\d+',a)[0]) for a in aa)/len(aa)) for ap,aa in letters.items()};cx=sum(x for x,y in pos.values())/len(pos) if pos else None;cy=sum(y for x,y in pos.values())/len(pos) if pos else None
  for ap in m.get('approaches',[]):
   if ap['road_family'] not in j(sel[m['station_year_key']]['corridors']):continue
   aa=ap['approach'];azi=None
   if north_ok and aa in pos:
    x,y=pos[aa];azi=math.degrees(math.atan2((cx-x)*40,(y-cy)*15))%360
   override=exceptions.get(m['key']+'|'+aa)
   if override is not None:azi=override['azimuth']
   block=excluded.get(m['key']+'|'+aa);row=dict(station_year_key=m['station_year_key'],site_proxy=m['site_proxy'],calendar_year=m['station_year_key'].split('@@')[-1],source_key=m['key'],source_file=m['source'],source_sha256=m['source_sha256'],source_sheet='基本',approach=aa,road_original=ap['road'],road_family=ap['road_family'],approach_road_header_cells=ap['header_cells'],north_original_cells={a:cs[a]['value'] for a in north},diagram_approach_letter_cells=letters.get(aa,[]),incoming_diagram_azimuth=azi,azimuth_method='Source north-up diagram cardinal layout only, with40:15 display-cell aspect; approximate operational orientation, NOT station coordinates or surveyed bearing. Unique local path approach match required within50deg.',source_photos_reviewed=m['key'] in reviewed,source_contact=m['contact'],PDF_status=m['pdf_status'],definition_notes=m.get('notes',{}),orientation_status='SOURCE_DIAGRAM_OPERATIONAL_SUPPORT' if azi is not None and m['key'] in reviewed and not block else 'UNRESOLVED',excluded_reason=block,official_counting_line=None,official_coordinate=None,scope='General-lane action header only; arrows do not establish all lanes, full inlet, unique vehicle or synchronized count')
   rr.append(row)
 table('central_corridor_direction_review.csv',rr);print('Directions',len(rr),'supported',sum(r['orientation_status']=='SOURCE_DIAGRAM_OPERATIONAL_SUPPORT' for r in rr),'unviewed',sum(not r['source_photos_reviewed'] for r in rr))
if __name__=='__main__':main()
