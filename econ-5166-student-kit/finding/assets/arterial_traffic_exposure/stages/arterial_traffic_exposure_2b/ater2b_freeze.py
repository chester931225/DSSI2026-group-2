"""Freeze eight expansion corridors, two section tests and Roosevelt recovery <=60."""
from ater2b_common import *
def main():
 assert not (OUT/'corridor_expansion_protocol.json').exists()
 ranking=rows(OUT/'corridor_candidate_ranking.csv');options={r['road_family']:r for r in read(OUT/'candidate_triple_options.json')};site={r['site_proxy']:r for r in rows(A1/'survey_site_proxy_inventory.csv')};survey={r['station_key']:r for r in rows(ACQ/'survey_station_inventory.csv')}
 prior=rows(A2/'village_case_readiness.csv');covered_v={r['village_id'] for r in prior if r['case_readiness']=='LIMITED_NATIVE_PROXY_CASE_CANDIDATE'};covered_d={'大安區','大同區'};used_sites=set();chosen=[];remaining=[r for r in ranking if r['eligible_for_fixed_expansion']=='True']
 while remaining:
  def score(r):
   o=options[r['road_family']];ds=set(o['potential_districts']);vs=set(o['potential_villages']);ss=set(o['site_proxies'])
   return (int(r['road_family']=='中山北路' and not chosen),len(ds-covered_d),len(ss),len(o['shared_years']),len(vs-covered_v),int(r['priority_requested']=='True'),-len(ss&used_sites),o['ordinary_node_support'],-o['candidate_max_network_span_m'])
  remaining.sort(key=lambda r:(tuple(-x for x in score(r)),r['road_family']));r=remaining.pop(0);o=options[r['road_family']]
  r['expansion_selection_order']=len(chosen)+1;r['selection_marginal_score']=list(score(r));r['selected_for_detail']=len(chosen)<8
  if len(chosen)<8:
   chosen.append(r);covered_v.update(o['potential_villages']);covered_d.update(o['potential_districts']);used_sites.update(o['site_proxies'])
  else:r['exclusion_or_defer_reason']='ELIGIBLE_BUT_OUTSIDE_FROZEN_EIGHT_CORRIDOR_BUDGET'
  if len(chosen)==8:
   # Freeze remaining ranking against the final selected metadata footprint.
   remaining.sort(key=lambda q:(tuple(-x for x in score(q)),q['road_family']))
   for k,q in enumerate(remaining,len(chosen)+1):q.update(expansion_selection_order=k,selection_marginal_score=list(score(q)),selected_for_detail=False,exclusion_or_defer_reason='ELIGIBLE_BUT_OUTSIDE_FROZEN_EIGHT_CORRIDOR_BUDGET')
   break
 chosen_names={r['road_family'] for r in chosen};selection=collections.OrderedDict();corridors=[]
 def add(s,years,purpose,batch,corridor):
  for y in years:
   rr=[survey[k] for k in j(site[s]['source_records']) if survey[k]['calendar_year']==y];assert rr,(s,y)
   key=s+'@@'+y
   if key not in selection:selection[key]=dict(station_year_key=key,site_proxy=s,station_code=s.split('|')[1],category=site[s]['category'],calendar_year=y,catalogue_records=[r['station_key'] for r in rr],source_files=[x for r in rr for x in j(r['saved_paths'])],corridors=[],purposes=[],first_batch=batch)
   selection[key]['corridors'].append(corridor);selection[key]['purposes'].append(purpose)
 for i,r in enumerate(chosen,1):
  o=options[r['road_family']];batch='A' if i<=3 else 'B'
  corridors.append(dict(corridor=r['road_family'],selection_order=i,batch=batch,site_proxies=o['site_proxies'],years=o['shared_years'],score=r['selection_marginal_score'],metadata_potential_districts=o['potential_districts'],metadata_potential_villages=o['potential_villages']))
  for s in o['site_proxies']:add(s,o['shared_years'],'EXPANSION_CORRIDOR',batch,r['road_family'])
 # Roosevelt alternative is a distinct northern subcorridor, chosen without EI089.
 # Existing EI051/EI077 results are carried forward only; no free detailed rereview.
 recovery=[('EI071',['2024']),('I005',['2024']),('EI116',['2024','2025']),('EI089',['2024','2025'])]
 for code,years in recovery:
  candidates=[s for s in site if s.split('|')[1]==code and s.startswith('intersections|') and '羅斯福路' in j(site[s]['road_families']) and set(years)<=set(j(site[s]['years']))]
  assert len(candidates)==1,(code,candidates)
  add(candidates[0],years,'ROOSEVELT_SPLIT_REVIEW' if code=='EI089' else 'ROOSEVELT_ALTERNATIVE','R','羅斯福路')
 # A001 is the only direct Dadu road-name section. A019 is a separately labelled
 # bridge comparator with both road-section/intersection name evidence; never urban surface by fiat.
 for code in ['A001','A019']:
  ss=[s for s in site if s.startswith('road_sections|'+code+'|')];assert len(ss)==1
  add(ss[0],['2024','2025'],'ROAD_SECTION_DIRECTION_SCOPE','S',site[ss[0]]['original_names'])
 assert 6<=len(corridors)<=10 and len(selection)<=60,len(selection)
 selected=list(selection.values());sources={}
 for r in selected:
  for f in r['source_files']:
   p=ACQ/f;sources[str(p.relative_to(ROOT))]=dict(sha256=sha(p),bytes=p.stat().st_size)
   if p.suffix=='.xlsx':
    for z in sorted(p.with_suffix('.files').rglob('*')):
     if z.is_file():sources[str(z.relative_to(ROOT))]=dict(sha256=sha(z),bytes=z.stat().st_size)
 for r in ranking:
  if r['road_family'] in chosen_names:r.update(selected_for_detail=True,batch='A' if int(r['expansion_selection_order'])<=3 else 'B',exclusion_or_defer_reason='FROZEN_SELECTED_NO_FAILURE_REPLACEMENT')
  elif r['eligible_for_fixed_expansion']!='True':r['selected_for_detail']=False
 table('corridor_candidate_ranking.csv',ranking);table('corridor_expansion_selection.csv',selected);save('selected_corridors.json',corridors)
 save('corridor_expansion_protocol.json',dict(task='ATER-2B',created=now(),predecessor_acceptance='Student accepts ATER-2 bounded engineering and limitations; all predecessor outputs immutable',screen=read(OUT/'screen_complete.json'),input_pins=read(OUT/'screen_input_pins.json'),sources=sources,
  ranking_rule='All202 city Expanded8 families screened. Same-year connected surface metadata, prefer3 independent candidate node sets. Zhongshan first if eligible; sequential marginal new districts, site count, shared-year count, marginal villages, requested priority, fewer shared sites, ordinary node support, shorter span; final Unicode family-name tie. No traffic quantities or accident data used. Both-year presence not mandatory.',
  candidate_duplicate_policy='Catalogue proxies sharing original intersection Nodes cannot count as distinct selected cross-sections. All source identities retained, no traffic merged.',
  corridor_cap=8,user_corridor_cap=10,station_year_cap=60,planned_unique_station_years=len(selected),planned_workbooks=sum(f.endswith('.xlsx') for r in selected for f in r['source_files']),selected_corridors=corridors,
  selection_sha256=sha(OUT/'corridor_expansion_selection.csv'),ranking_sha256=sha(OUT/'corridor_candidate_ranking.csv'),
  batch_order=['A: first3 expansion corridors','B: remaining5 only if BatchA gate passes','S: A001 Dadu and A019 Jingmei Creek Bridge limited section review','R: fixed Roosevelt alternatives and EI089 split rereview'],
  general_stop_gate='If at least2 of first3 expansion corridors have no same-year pair with both usable operational identity and any complete comparable native small/motorcycle stratum after bounded review, stop all remaining expansion/section detail; preserve failed attempts and unspent reservations. Targeted Roosevelt topology diagnosis and fixed recovery may still report limitations without expanding stations.',
  cost_policy='Reserve unique full-site-proxy@@calendar-year before any detailed source workbook/PDF/HTM read. All split files for same station-year cost1. Repeated use across corridors not a new independent observation; detailed rereview of old station-year costs1. Pure carry-forward of already qualified ATER2 small-vehicle metric/path does not cost a new review. No source values outside selection.',
  metrics=['NATIVE_GENERAL_THROUGH_SMALL','NATIVE_GENERAL_THROUGH_ORDINARY_MOTORCYCLE','OFFICIAL_APPROACH_PCU'],windows=[[420,540],[1020,1140]],
  ordinary_motorcycle='Source header機車 under general-lane straight action only, separate from機車二段, special lanes and bicycle. Native action count may contain first-leg movement of later two-stage turn; no independent vehicle/trajectory claim, never add二段.',
  paths='Original directed Node edges, original names/classes/grade/access. Strict saved result, evidence-backed connector result and manual-pending alternatives kept separately. A shortest route is candidate only. No invented edge, snapping, grade mixing or conservation.',
  Roosevelt_alternative='2024 EI071, I005寧波西街, EI116;2025 EI116 alone may remain unresolved. EI051/EI077 original results retained, no EI089 dependency for alternative northern subcorridor.',
  Roosevelt_split='Only file-specific direction/lane/action with direct evidence may qualify; neither sum nor select file by plausible volume. Unique combined endpoint remains unresolved if counting line unclear.',
  local_PBF_reextract='Allowed only original historical PBF, local ROI around EI051/EI089 +/-250m; preserve all local highway ways and tags, Nodes and restriction relations. Original cache untouched; no download or package install.',
  definitions={'Base6':BASE,'Expanded8':EXP,'Urban_surface_candidate':'Unchanged ATER2 primary/secondary surface core; trunk/link not automatically adopted'},
  formal_progress_percent=87,P21_STOP=True,forbidden=['external acquisition/payment/API/contact','accident Outcome/residuals or matching','models/prediction/MC/bootstrap','AADT/VKT/annual exposure/accident rate','original files/Dataset/PROJECT/Git/progress mutation','final village case selection']))
 print('Frozen',len(corridors),'corridors',len(selected),'stationyears',len(sources),'sourcefiles',flush=True)
 for c in corridors:print(c['batch'],c['corridor'],c['years'],[s.split('|')[1] for s in c['site_proxies']],flush=True)
if __name__=='__main__':main()
