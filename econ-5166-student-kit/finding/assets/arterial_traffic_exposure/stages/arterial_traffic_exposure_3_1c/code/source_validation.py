"""Independent original-XML/HTML eight-cell readback and source-scope caveats."""
from common import *
from decimal import Decimal
import zipfile,xml.etree.ElementTree as ET,posixpath
from ooxml import html_grid,ci,cn
def main():
 assert not (O/'native_source_validation.csv').exists()
 ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'};rr=[];reviewed=[];caveat=[];meta={m['key']:m for b in 'ABCD' if (O/f'evidence/source_metadata_{b}.json').exists() for m in load(O/f'evidence/source_metadata_{b}.json')};manual=load(O/'evidence/visual_review.json')
 for batch in 'ABCD':
  p=O/f'evidence/native_{batch}.csv'
  if not p.exists():continue
  for r in rows(p):
   src=K/r['source_file'];pinned(src);z=zipfile.ZipFile(src);ss=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else [];wb=ET.fromstring(z.read('xl/workbook.xml'));rels={x.attrib['Id']:x.attrib['Target'] for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))};s=next(x for x in wb.find('s:sheets',ns) if x.attrib['name']=='調查');target=rels[s.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']];member=target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/'+target);root=ET.fromstring(z.read(member));cells={x.attrib['r']:x for x in root.findall('.//s:sheetData/s:row/s:c',ns)}
   def val(a):
    c=cells.get(a)
    if c is None:return None
    v=c.find('s:v',ns)
    return ss[int(v.text)] if c.attrib.get('t')=='s' and v is not None else ''.join(c.find('s:is',ns).itertext()) if c.attrib.get('t')=='inlineStr' else v.text if v is not None else None
   def minute(v):
    if v is None:return None
    if re.fullmatch(r'\d{1,2}:\d{2}',v):hh,mm=map(int,v.split(':'));return hh*60+mm
    return int((Decimal(v)*1440).quantize(Decimal(1)))%1440
   proof=[];total=Decimal(0);complete=yes(r['native_complete']);html=next((x for x in meta[r['source_key']]['HTML_refs'] if x['sheet']=='調查'),None);grid=html_grid(K/html['relative_path']) if html else {}
   for i,(a,expected) in enumerate(zip(j(r['source_cells']),j(r['source_values']))):
    actual=val(a);assert actual==expected;row=int(re.search(r'\d+',a)[0]);start=minute(val('B'+str(row)));end=minute(val('C'+str(row)));assert [start,end]==j(r['source_intervals'])[i]
    dec=Decimal(actual) if actual not in [None,''] and cells[a].attrib.get('t')!='e' else None
    if dec is not None:total+=dec
    h=grid.get(a);hv=(h or {}).get('attrs',{}).get('x:num');text=(h or {}).get('text','');hmatch=None
    if dec is not None and h:
     try:hmatch=Decimal(str(hv if hv is not None else text.replace(',','')))==dec
     except Exception:hmatch=dec==0 and text in ['-','－','–','—']
    proof.append({'cell':a,'original_xml_value':actual,'start':start,'end':end,'HTML_equal_or_zero_format':hmatch})
   if complete:
    assert len(proof)==8 and [x['start'] for x in proof]==list(range(int(r['start']),int(r['end']),15)) and abs(float(total)-float(r['value']))<1e-9
   rr.append({'canonical_source_id':r['canonical_source_id'],'station_year_key':r['station_year_key'],'source_sha256':r['source_sha256'],'source_sheet':'調查','source_cells':j(r['source_cells']),'proof':proof,'native_complete':complete,'independent_Decimal_sum':float(total) if complete else None,'eight_intervals_verified':complete,'HTML_matching_numeric_cells':sum(x['HTML_equal_or_zero_format'] is True for x in proof),'HTML_unmatched_or_missing_numeric_cells':sum(x['HTML_equal_or_zero_format'] is not True for x in proof) if complete else None,'NA_reason':r['NA_reason'],'not_an_official_full_display_scope_verification':True})
   blocked=manual.get('excluded_source_metric_approaches',{}).get(r['source_key']+'|'+r['approach']+'|'+r['metric'])
   if blocked:
    caveat.append({'canonical_source_id':r['canonical_source_id'],'source_key':r['source_key'],'approach':r['approach'],'metric':r['metric'],'window':r['window'],'reason':blocked,'source_saved_value_preserved':True,'unadjusted_count_proxy':None,'scope_comparison_qualified':False});r['unadjusted_count_proxy']='';r['unadjusted_count_NA_reason']=blocked;r['scope_caveat']=blocked
   else:r['scope_caveat']=''
   reviewed.append(r)
 table('native_source_validation.csv',rr);table('reviewed_native_sources.csv',reviewed);table('native_source_semantic_caveats.csv',caveat,['canonical_source_id','source_key','approach','metric','window','reason','source_saved_value_preserved','unadjusted_count_proxy','scope_comparison_qualified'])
 # The group-qualification table is written once by scope_consistency.py after final integration.
 strict=rows(O/'updated_comparison_qualification.csv');save('evidence/source_validation_complete.json',{'sources':len(rr),'complete_eight_cell_sources':sum(r['native_complete'] for r in rr),'incomplete_source_rows':sum(not r['native_complete'] for r in rr),'validated_original_cells':sum(len(r['proof']) for r in rr),'HTML_unmatched_complete_cells':sum(r['HTML_unmatched_or_missing_numeric_cells'] or 0 for r in rr),'source_scope_caveat_rows':len(caveat),'updated_strict_cross_year_Urban_pairs':len({r['logical_pair_id'] for r in strict if r['version']=='Urban_surface_candidate' and r['Q_type']=='Q2' and yes(r['qualified'])})});print(load(O/'evidence/source_validation_complete.json'))
if __name__=='__main__':main()
