"""Contextual PDF-cell validation and fixed-table, rather than peak duplicate, PCU read."""
from ater2_common import *
from ater2_ooxml import workbook,displays,value,resolved,cn,num,norm as no,interval
def main():
 if (OUT/'display_refinement_complete.json').exists():
  assert '--layout-revision' in __import__('sys').argv
  save('evidence/display_first_contextual_pass.json',read(OUT/'display_refinement_complete.json'))
 qq=rows(OUT/'directional_traffic_qualification.csv');meta=read(OUT/'evidence/source_metadata.json');checks=[];amend=[]
 for m in meta:
  w=workbook(ACQ/m['source']);s=w['sheets']['表'];unit,cols,dr=displays(s)
  pcols=[c for c in cols if no(value(s,cn(c)+str(unit-1)))=='PCU' and no(resolved(s,cn(c)+str(unit-2))[0])=='合計'];assert len(pcols)==1
  bound=min(row for row,ap,win in dr if ap=='合計')
  pdf={}
  for tab in read(OUT/('evidence/pdf/'+m['key']+'_tables.json')):
   rr=tab['rows']
   if len(rr)<7 or len(rr[0])<18:continue
   unitrows=[k for k,row in enumerate(rr) if any('PHF' in str(c) for c in row)]
   if not unitrows:continue
   ui=unitrows[0];phf=next(i for i,c in enumerate(rr[ui]) if 'PHF' in str(c))
   pc=[i for i,c in enumerate(rr[ui-1]) if i<phf and 'PCU' in str(c)]
   if not pc:continue
   col=max(pc);lastap=None
   for ri,pr in enumerate(rr[ui+1:],ui+1):
    lead=str(pr[0] or '').strip()
    if lead.startswith('合計'):break
    ap=re.match(r'^([ABCD])(?:\s|$)',lead)
    if ap:lastap=ap[1]
    win=interval(' '.join(str(x or '') for x in pr[:2]))
    if lastap not in list('ABCD') or not win:continue
    pdf[(lastap,*win)]=dict(page=tab['page'],table=tab['table'],row=ri,column=col,raw=pr[col],value=num(str(pr[col]).replace(',','')),row_text=pr)
  for q in qq:
   if q['source_file']!=m['source'] or q['metric']!='OFFICIAL_APPROACH_PCU':continue
   cells_=[];vals=[];pr=[]
   start=int(q['start']);end=int(q['end'])
   for a,b in [(start,start+60),(start+60,end)]:
    rr=[row for row,ap,win in dr if ap==q['approach'] and win==[a,b] and row<bound];assert len(rr)==1
    c=cn(pcols[0])+str(rr[0]);v=num(value(s,c));cells_.append(c);vals.append(v);proof=pdf.get((q['approach'],a,b))
    pr.append(proof)
    checks.append(dict(source=m['source'],sha256=m['sha256'],display_sheet='表',display_cell=c,approach=q['approach'],start=a,end=b,xlsx_value=v,pdf_reference=proof,pdf_value=proof['value'] if proof else None,status='EXACT_CONTEXTUAL_CELL' if proof and v is not None and v==proof['value'] else 'NA_OR_MISMATCH'))
   html=read(OUT/('evidence/html/'+m['key']+'_'+str(list(w['sheets']).index('表')+1)+'.json'))
   hm=[num(html.get(c,{}).get('attrs',{}).get('x:num',html.get(c,{}).get('text','')))==v for c,v in zip(cells_,vals)]
   pm=[p is not None and p['value']==v for p,v in zip(pr,vals)]
   good=all(v is not None for v in vals) and all(hm) and all(pm)
   if not q['value']:amend.append(dict(id=q['id'],previous_NA_reason=q['NA_reason'],reason='Same printed peak window duplicated a fixed-hour label; fixed table now identified by row preceding first 合計. No source or window change.',new_source_cells=cells_))
   q.update(value=sum(vals) if good else None,source_cells=cells_,source_values=vals,html_match=hm,pdf_match=pm,pdf_evidence_strength='Original direction + regular fixed-hour row + total-PCU header column in PDF; no number-only matching',arithmetic_qualification='CONFIRMED_DISPLAY_READ' if good else 'UNRESOLVED',NA_reason='' if good else 'Cross-format contextual mapping unresolved')
 table('directional_traffic_qualification.csv',qq);table('official_PCU_cross_format_validation.csv',checks)
 save('evidence/display_parser_revision.json',amend)
 save('display_refinement_complete.json',dict(completed=now(),contextual_PDF_checks=len(checks),exact=sum(r['status']=='EXACT_CONTEXTUAL_CELL' for r in checks),unresolved=sum(r['status']!='EXACT_CONTEXTUAL_CELL' for r in checks),parser_duplicate_labels_corrected=len(amend),sources_changed=False))
 print(read(OUT/'display_refinement_complete.json'))
if __name__=='__main__':main()
