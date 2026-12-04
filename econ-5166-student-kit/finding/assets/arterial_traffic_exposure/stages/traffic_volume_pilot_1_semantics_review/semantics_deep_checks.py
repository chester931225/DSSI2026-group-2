"""Bounded source-footnote and PCU checks; coefficients only from same113 file.

No new coefficient is fitted, chosen, or transferred across years. A positive
bus count without an explicit bus PCU coefficient makes the conversion NA.
"""
from semantics_supplement import *
def run():
    mapping=list(csv.DictReader((OUT/'official_aggregation_mapping.csv').open(encoding='utf-8-sig')))
    coeff=[];checks=[];bus=[];rawtot=[];closure=[];allnotes=[];rounding=[]
    raw=[r for c in ORDER for r in read(OUT/f'evidence/{c}_raw.json')]
    for meta in [m for c in ORDER for m in read(OUT/f'evidence/{c}_metadata.json')]:
        w=read(OUT/'evidence/workbooks'/str(meta['key']+'.json'));s=w['sheets']['調查'];src=meta['source'];rr=[r for r in raw if r['source']==src]
        for sn,sh in w['sheets'].items():
            for a,c in sh['cells'].items():
                if c['value'] and (('公車' in str(c['value']) and len(str(c['value']))>3) or ('機車比例' in str(c['value'])) or ('二段' in str(c['value']) and len(str(c['value']))>8)):
                    allnotes.append(dict(source=src,sha256=meta['sha256'],sheet=sn,cell=a,text=c['value']))
        for movement,letters,adjust in [('左轉',['D','E','F'],'Q'),('直進',['G','H','I'],'R'),('右轉',['J','K','L'],'S')]:
            for ap in ['A','B','C','D']:
                ar=135+ord(ap)-ord('A');cc=[c+'142' for c in letters];av=adjust+str(ar)
                coeff.append(dict(source=src,sha256=meta['sha256'],movement=movement,approach=ap,coefficient_cells=cc,coefficient_values=[num(value(s,c)) for c in cc],adjustment_cell=av,adjustment_value=num(value(s,av)),footnote_cells=['N140','N141','N142'],footnote_text=[value(s,c) for c in ['N140','N141','N142']],status='PARTIAL_DIRECT_SOURCE_COEFFICIENTS_AND_CACHED_ADJUSTMENT' if all(num(value(s,c)) is not None for c in cc+[av]) else 'UNRESOLVED_SOURCE_COEFFICIENTS_ABSENT',bus_coefficient=None,reason='No positive-bus coefficient assumed. No113 coefficient transferred to114. Original numerical cells and notes are direct evidence; formula/range logic not saved.'))
        local=[r for r in mapping if r['source_file']==src]
        for e in local:
            if e['kind']!='PCU' or e['movement'] not in ['左轉','直進','右轉'] or e['approach'] not in ['A','B','C','D']:continue
            ap=e['approach'];st,en=int(e['start']),int(e['end']);slow=e['display_sheet']=='表(慢)'
            scope=[r for r in rr if r['approach']==ap and r['movement']==e['movement'] and st<=r['start'] and r['end']<=en and r['lane'] in (['劃分島右側','右側慢車道'] if slow else ['一般車道(快車道)','劃分島右側','右側慢車道','劃分島左側','左側慢車道','調撥車道'])]
            cf=next(c for c in coeff if c['source']==src and c['movement']==e['movement'] and c['approach']==ap)
            gs=collections.defaultdict(list)
            for r in scope:gs[(r['lane'],r['vehicle'])].append(r)
            active=[g for k,g in gs.items() if any(r['numeric'] is not None for r in g)]
            components=[r for g in active for r in g];reason=[];res=None
            complete=bool(active) and all(len(g)==(en-st)//15 and all(r['numeric'] is not None for r in g) for g in active)
            if not complete:reason.append('Incomplete native quarter-hour stratum')
            if cf['status'].startswith('UNRESOLVED'):reason.append('Same-file PCU coefficient/adjustment absent')
            if any(r['vehicle']=='公車' and r['numeric'] not in [None,0] for r in components):reason.append('Positive bus count but no explicit bus coefficient; do not set it equal to large coefficient')
            if any(r['vehicle'] not in ['大型車','小型車','機車','公車'] and r['numeric'] not in [None,0] for r in components):reason.append('Unsupported native class')
            if not reason:
                weights=dict(zip(['大型車','小型車','機車'],cf['coefficient_values']));weights['機車']+=cf['adjustment_value']
                res=rounded(sum(r['numeric']*weights[r['vehicle']] for r in components if r['vehicle'] in weights),0)
            official=num(e['official_value']);diff=res-official if res is not None and official is not None else None
            checks.append(dict(id=e['id']+'|SOURCE_COEFFICIENT',source_file=src,source_sha256=meta['sha256'],display_sheet=e['display_sheet'],display_cell=e['display_cell'],approach=ap,movement=e['movement'],start=st,end=en,source_sheet='調查',source_cells=[r['cell'] for r in components],source_values=[r['value'] for r in components],coefficient_evidence=cf,official_value=official,reconstructed_value=res,difference=diff,NA_reason='; '.join(reason) if diff is None else '',arithmetic='CONFIRMED' if diff==0 else 'CONTRADICTED' if diff is not None else 'UNRESOLVED',survey_scope='PARTIAL',count_semantics='PARTIAL',classification_exclusivity='UNRESOLVED',completeness='PARTIAL',cross_year='UNRESOLVED',duplicate_count_risk='PCU weights do not establish unique vehicles',rounding='Candidate nearest integer after same-file annotated weighting; formula absent, disagreement retained'))
            if res is not None:
                perlane=collections.defaultdict(float)
                for r in components:
                    if r['vehicle'] in weights:perlane[r['lane']]+=r['numeric']*weights[r['vehicle']]
                separate=sum(rounded(v,0) for v in perlane.values())
                rounding.append(dict(id=e['id']+'|LANE_ROUNDING',source_file=src,display_sheet=e['display_sheet'],display_cell=e['display_cell'],same_file_coefficient_evidence=cf,unrounded_lane_PCU=dict(perlane),sum_then_round=res,round_lane_then_sum=separate,official_value=official,difference=separate-official if official is not None else None,qualification='PARTIAL',interpretation='Two arithmetic orders tested with unchanged directly saved coefficients. Compatibility is not recovery of an absent official formula; primary single-round disagreement remains recorded.'))
        # Native class total candidate. All populated lane/turn strata included;
        # blank-only groups omitted and explicitly remain scope-uncertain.
        for e in local:
            if e['kind']!='NATIVE_COUNT' or e['movement']!='合計' or e['approach'] not in ['A','B','C','D']:continue
            vehicles=[e['vehicle']]+(['公車'] if e['vehicle']=='大型車' else [])
            scope=[r for r in rr if r['approach']==e['approach'] and r['vehicle'] in vehicles and r['movement'] in ['左轉','直進','右轉'] and int(e['start'])<=r['start'] and r['end']<=int(e['end']) and r['lane'] in (['劃分島右側','右側慢車道'] if e['display_sheet']=='表(慢)' else ['一般車道(快車道)','劃分島右側','右側慢車道','劃分島左側','左側慢車道','調撥車道'])]
            groups=collections.defaultdict(list)
            for r in scope:groups[(r['lane'],r['movement'],r['vehicle'])].append(r)
            active=[g for g in groups.values() if any(r['numeric'] is not None for r in g)]
            chosen=[r for g in active for r in g]
            comp=bool(active) and all(len(g)==(int(e['end'])-int(e['start']))//15 and all(r['numeric'] is not None for r in g) for g in active)
            res=sum(r['numeric'] for r in chosen) if comp else None;off=num(e['official_value']);diff=res-off if res is not None and off is not None else None
            z=dict(id=e['id']+'|RAW_TOTAL',source_file=src,source_sha256=meta['sha256'],source_sheet='調查',source_cells=[r['cell'] for r in chosen],source_values=[r['value'] for r in chosen],display_sheet=e['display_sheet'],display_cell=e['display_cell'],approach=e['approach'],vehicle=e['vehicle'],start=e['start'],end=e['end'],official_value=off,reconstructed_value=res,difference=diff,NA_reason='' if diff is not None else 'Missing native components; no fill0',arithmetic='CONFIRMED' if diff==0 else 'CONTRADICTED' if diff is not None else 'UNRESOLVED',survey_scope='PARTIAL',count_semantics='PARTIAL',classification_exclusivity='UNRESOLVED',completeness='PARTIAL',cross_year='PARTIAL',duplicate_count_risk='Candidate official classification, not independent-vehicle total',definition_evidence='Large candidate includes separately native-labelled bus, tested explicitly; no assertion all other blank strata absent')
            rawtot.append(z)
            if e['vehicle']=='大型車':
                bs=[r for r in chosen if r['vehicle']=='公車'];bus.append(dict(**z,bus_cells=[r['cell'] for r in bs],bus_values=[r['numeric'] for r in bs],bus_subtotal=sum(r['numeric'] for r in bs) if comp else None,bus_PCU_coefficient='UNRESOLVED',physical_class_relationship='PARTIAL: native bus separate; display large total may combine. Lane identity stated for EI089 A/C, not automatically for EI017 D.'))
        # Closure is a tested arithmetic identity, not an invented official rounding rule.
        main=w['sheets']['表'];u,cols,dr=displays(main)
        prop=[c for c in cols if norm(value(main,cn(c)+str(u)))=='比例']
        if len(prop)==3:
            for row,ap,win in dr:
                cells=[cn(c)+str(row) for c in prop];vs=[num(value(main,c)) for c in cells]
                if all(v is not None for v in vs):closure.append(dict(source_file=src,source_sha256=meta['sha256'],cells=cells,values=vs,observed_sum=sum(vs),residual_last=1-vs[0]-vs[1],last_difference=vs[2]-(1-vs[0]-vs[1]),closure_confirmed=abs(sum(vs)-1)<1e-8,official_formula_saved=False,qualification='PARTIAL',interpretation='Closure identity is compatible with residual last category; no claim to recover an absent formula. Not three independently rounded proportions.'))
    table('source_PCU_coefficient_registry.csv',coeff);table('source_PCU_reconstruction_validation.csv',checks)
    table('PCU_rounding_scope_review.csv',rounding)
    table('raw_to_official_class_total_validation.csv',rawtot);table('bus_large_vehicle_review.csv',bus);table('official_percentage_closure_review.csv',closure);table('additional_source_definition_notes.csv',allnotes)
    # Include these directly traceable numeric checks in the required common validation file.
    initial=list(csv.DictReader((OUT/'aggregation_reconstruction_validation.csv').open(encoding='utf-8-sig')))
    initial=[r for r in initial if not r['id'].endswith(('|SOURCE_COEFFICIENT','|RAW_TOTAL'))]
    table('aggregation_reconstruction_validation.csv',initial+checks+rawtot)
    summary=dict(PCU=collections.Counter(r['arithmetic'] for r in checks),raw_totals=collections.Counter(r['arithmetic'] for r in rawtot),positive_bus_matches=sum(r['arithmetic']=='CONFIRMED' and r['bus_subtotal'] not in [None,0] for r in bus),percentage_closure_rows=len(closure),percentage_closed=sum(r['closure_confirmed'] for r in closure))
    save('evidence/deep_summary.json',summary);print(summary)
if __name__=='__main__':run()
