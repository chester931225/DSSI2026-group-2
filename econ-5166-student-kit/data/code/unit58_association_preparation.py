"""Identity joins of frozen, existing S0 measurements; never modifies a source."""
from pathlib import Path
import sys,json
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'finding'))
from unit58_control import OUT,DATA,U57,read,write,save,sha,checkpoint,authorize
from unit58_framework import CORE
FAMILIES={'T5':5,'T24':24,'C4':4,'TC20':20,'TL10':10,'CL8':8,'TCL40':40,'WD24':24,'WE24':24}
def csv(path,schema=None):
    p=ROOT/path if not Path(path).is_absolute() else Path(path)
    df=pd.read_csv(p,dtype=str,keep_default_na=False,na_values=['__MISSING__'],encoding='utf-8-sig')
    if schema:
        for c in schema['columns']:
            n=c.get('name',c.get('column_name'));typ=c.get('dtype','string')
            if typ in ['Int64','Float64','int64','float64']:df[n]=pd.to_numeric(df[n],errors='raise').astype(typ)
            elif typ=='boolean':df[n]=df[n].map({'True':True,'False':False}).astype('boolean')
            else:df[n]=df[n].astype('string')
    return df
def metadata_family(c):
    src=' '.join(c.get('source_dataset',[]))
    return next((name for tag,name in [('dataset_b1','B1'),('dataset_b2','B2'),('dataset_b3','B3'),('dataset_a','A'),('dataset_c','C')] if tag in src),'Identifiers / metadata')
def prepare(write_outputs=True):
    authorize('materialize_existing')
    inputs={}
    reg=read(ROOT/'data/processed/taipei_feature_registry.json')
    for p,h in reg['source_inputs'].items():
        assert sha(ROOT/p)==h,p
        inputs[p]=h
    frames={};scs={}
    for period in ['pooled','annual']:
        path=f'data/processed/taipei_final_analytical_{period}.csv'
        sc=read(ROOT/f'data/processed/taipei_final_analytical_{period}_schema.json');d=csv(path,sc)
        d=d.loc[d.specification.eq('S0')].copy().sort_values(['village_id']+(['year'] if period=='annual' else [])).reset_index(drop=True)
        inputs[path]=sha(ROOT/path);inputs[f'data/processed/taipei_final_analytical_{period}_schema.json']=sha(ROOT/f'data/processed/taipei_final_analytical_{period}_schema.json')
        frames[period]=d;scs[period]=sc
    upath='data/processed/unit57_village_feature_counts.csv';u=csv(upath)
    for c in u:
        if c.endswith(('_count','_n')):u[c]=pd.to_numeric(u[c]).astype('Int64')
        if c.endswith('_raw'):u[c]=pd.to_numeric(u[c].replace('',pd.NA)).astype('Float64')
    calpath='data/processed/unit57_calendar_observation_summary.csv';cal=csv(calpath)
    inputs[upath]=sha(ROOT/upath);inputs[calpath]=sha(ROOT/calpath)
    newcols=[c for c in u if c not in frames['pooled'].columns and c not in ['period']]
    calcols=[c for c in cal if c not in frames['pooled'].columns and c not in newcols and c!='period']
    lineage={}
    for period,d in frames.items():
        if period=='pooled':uu=u[u.period.eq('Pooled')].copy();cc=cal[cal.period.eq('Pooled')].copy();key=['village_id']
        else:
            uu=u[u.period.ne('Pooled')].copy();uu['year']=pd.to_numeric(uu.period).astype('Int64')
            cc=cal[cal.period.ne('Pooled')].copy();cc['year']=pd.to_numeric(cc.period).astype('Int64');key=['village_id','year']
        assert not uu.duplicated(key).any() and not cc.duplicated(key).any()
        assert set(map(tuple,d[key].values))==set(map(tuple,uu[key].values))
        out=d.merge(uu[key+newcols],on=key,validate='one_to_one',how='left').merge(cc[key+calcols],on=key,validate='one_to_one',how='left')
        # Calendar fields already existed as numbers. Restore those declared counts/rates.
        for c in calcols:out[c]=pd.to_numeric(out[c].replace('',pd.NA)).astype('Float64' if any(t in c for t in ['share','ratio','per_']) else 'Int64')
        assert len(out)==(456 if period=='pooled' else 912)
        assert not any(t in c.lower() for c in out for t in ['cluster_label','posterior','hellinger','silhouette','scaler'])
        frames[period]=out
        cols={c['name']:c for c in scs[period]['columns']}
        definitions=[]
        for c in out:
            if c in cols:
                q=dict(cols[c]);q['association_proposed_role']=('core_explanatory_candidate' if c in CORE else 'original_'+q.get('analytical_role','metadata'));src=f'data/processed/taipei_final_analytical_{period}.csv'
            else:
                src=upath if c in newcols else calpath
                fam=c.split('_')[0]
                q={'name':c,'dtype':str(out[c].dtype),'definition':f'Identity of existing {c}; exact categories and count/denominator definitions in Unit57 schema.','unit':'fraction' if c.endswith('_raw') or 'share' in c else 'accident' if c.endswith(('_count','_n')) else 'calendar measurement','source_dataset':[src],'source_column':[c],'missing_policy':'N=0 raw proportion NA; missing retained; no imputation','association_proposed_role':'existing_complete_distribution_outcome_candidate' if c.endswith('_raw') else 'existing_count_denominator_or_calendar_diagnostic','family':fam}
            q['association_source_path']=src;q['association_source_sha256']=inputs[src];q['association_source_column']=c;q['model_inclusion_approved']=False
            definitions.append(q)
        schema={'version':'Unit58 identity-integration v1','dataset_path':f'data/processed/association/taipei_association_{period}.csv','rows':len(out),'primary_key':key,'specification':'S0','period':period,'columns':definitions,'csv':{'encoding':'utf-8-sig','missing_sentinel':'__MISSING__','float_format':'%.17g','keep_default_na':False},'source_inputs':inputs,'no_new_substantive_variables':True,'no_fitted_transforms':True,'no_cluster_dependency':True,'annual_environment_warning':'B1 genuine annual 12-month stocks; B2/B3 identical snapshots repeated, MRT2026 post-period; 912 rows are not independent villages','producer':'data/code/prepare_taipei_association_datasets.ipynb','helper':'data/code/unit58_association_preparation.py','documentation':f'data/processed/association/taipei_association_{period}_documentation.ipynb'}
        lineage[period]=schema
        if write_outputs:
            path=DATA/f'taipei_association_{period}.csv'
            if path.exists():
                old=csv(path,schema);pd.testing.assert_frame_equal(out.reset_index(drop=True),old,check_dtype=False,rtol=1e-13)
            else:out.to_csv(path,index=False,encoding='utf-8-sig',na_rep='__MISSING__',float_format='%.17g')
            write(DATA/f'taipei_association_{period}_schema.json',schema)
            reopened=csv(path,schema);pd.testing.assert_frame_equal(out,reopened,check_dtype=False,rtol=1e-13)
            checkpoint('08_pooled_layer' if period=='pooled' else '09_annual_layer',['inventory and measurement','method feasibility','verification','handoff'])
    if write_outputs:
        write(DATA/'taipei_association_variable_registry.json',{'version':'U58','datasets':{k:{'path':s['dataset_path'],'rows':s['rows'],'key':s['primary_key'],'columns':s['columns']} for k,s in lineage.items()},'model_inclusion_approved':False})
        write(DATA/'taipei_association_data_manifest.json',{'source_inputs':inputs,'outputs':[{ 'path':f'data/processed/association/taipei_association_{p}.csv','sha256':sha(DATA/f'taipei_association_{p}.csv'),'rows':len(d),'columns':len(d.columns)} for p,d in frames.items()],'research_models_fit':0,'clustering_refits':0,'data_ready_does_not_approve_models':True})
        inventory(reg,frames,lineage)
        from unit58_metadata_enrichment import run as enrich_metadata
        enrich_metadata()
    return frames,lineage
def inventory(reg,frames,lineage):
    rows=[];schemas={k:{c['name']:c for c in s['columns']} for k,s in lineage.items()}
    def row(name,source,definition,**kwargs):
        base={'original_id':name,'source_path':source,'source_sha256':sha(ROOT/source),'source_column':name,'definition':definition,'unit':kwargs.pop('unit','See exact source schema'),'research_dimension':kwargs.pop('family','historical / technical'),'numerator':kwargs.pop('numerator','not applicable or original source metadata'),'denominator':kwargs.pop('denominator','not applicable or original source metadata'),'measurement_period':kwargs.pop('measurement_period','See original source period / year'),'spatial_specification':'Original fixed456 / source-specific; no rematch','eligibility':'Preserve original; no global complete-case deletion','missing_rule':'Preserve source NA; no imputation','zero_rule':'Observed zero retained; NA distinct','existing_role':'Original source role','proposed_role':'Retain for design; not automatically included','pooled_available':False,'annual_available':False,'limitations':'Original measurement/source/sample limitations retained','preservation_status':'Retained by reference','model_inclusion_approved':False,'join_keys':'source-defined; see reference registry','substantive_addition':False}
        base.update(kwargs);rows.append(base)
    # Registry union includes period-specific columns absent from the other period.
    for c in reg['features']:
        n=c['column_name'];avail=[p for p,d in frames.items() if n in d];src=f'data/processed/taipei_final_analytical_{avail[0]}.csv' if avail else c['source_dataset'][0]
        fam=metadata_family(c);variants=c.get('dataset_variants',{})
        md=next((v for v in variants.values() if isinstance(v,dict)),{})
        stem=n.removesuffix('_ratio')
        row(n,src,c['definition'],unit=c.get('unit'),family=fam,numerator=stem+'_numerator' if stem+'_numerator' in frames['pooled'] else c.get('numerator','see source definition'),denominator=stem+'_denominator' if stem+'_denominator' in frames['pooled'] else c.get('denominator','see source definition'),measurement_period=json.dumps(c.get('temporal_reference',{}),ensure_ascii=False),existing_role=c.get('analytical_role'),proposed_role='core_explanatory_candidate' if n in CORE else c.get('analytical_role'),pooled_available='pooled' in avail,annual_available='annual' in avail,missing_rule=c.get('missing_policy'),zero_rule=c.get('zero_policy'),limitations='; '.join(c.get('interpretation_limitations',[])),preservation_status='Materialized' if avail else 'Retained by reference',join_keys='specification=S0; village_id; year for annual',original_metadata_json=json.dumps(c,ensure_ascii=False))
    names={r['original_id'] for r in rows}
    for period,s in lineage.items():
        for c in s['columns']:
            n=c['name']
            if n in names:continue
            names.add(n);fam=c.get('family','calendar')
            row(n,c['association_source_path'],c['definition'],unit=c.get('unit'),family=fam,denominator=fam+'_n' if n.endswith('_raw') else 'not applicable',pooled_available=True,annual_available=True,preservation_status='Materialized',join_keys='period=Pooled/2024/2025; village_id',proposed_role=c['association_proposed_role'])
    references=[('data/processed/taipei_crashes_2024_2025_standardized.csv','Restricted','Original event record_id+source_year; no official unique accident ID'),('data/processed/taipei_crash_spatial_assignment_2024_2025.csv','Restricted','record_id+source_year; eligible_s0/village_id_s0; saved S0–S3 assignments'),('finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv','Historical diagnostic','village_id; frozen original model labels and reliability'),('finding/assets/taipei_clustering_design_reassessment/candidate_model_assignments.csv','Historical diagnostic','model_id+village_id; 12 main U57 models'),('finding/assets/taipei_clustering_design_reassessment/conditional_accident_relationships.csv','Retained by reference','original group / period / condition keys'),('finding/assets/taipei_clustering_design_reassessment/time_collision_location_triple_diagnostics.csv','Retained by reference','original period / group / condition keys')]
    for source,status,key in references:
        d=csv(source);scpath=ROOT/source.replace('.csv','_schema.json');metadata={c['name']:c for c in read(scpath)['columns']} if scpath.exists() else {}
        for n in d:
            c=metadata.get(n,{})
            row(n,source,c.get('definition','Existing source field; retain original stored value and source-defined conditioning; not a new association outcome.'),family='Event/source supplementary' if source.startswith('data/') else 'Clustering / joint diagnostic',unit=c.get('unit','original scale'),preservation_status=status,join_keys=key,pooled_available='final_pooled' in source,annual_available='source_year' in d.columns,proposed_role='source supplementary by reference; no default model inclusion',original_metadata_json=json.dumps(c,ensure_ascii=False))
    df=pd.DataFrame(rows)
    df.to_csv(OUT/'full_variable_inventory.csv',index=False,encoding='utf-8-sig')
    df[['original_id','source_path','source_column','source_sha256','join_keys','preservation_status','pooled_available','annual_available','proposed_role','model_inclusion_approved']].to_csv(OUT/'variable_preservation_mapping.csv',index=False,encoding='utf-8-sig')
    # Preserve complete existing feature registries and matrix diagnostics by exact reference.
    refs=['data/processed/taipei_feature_registry.json','finding/assets/taipei_population_road_network_comparison/unit52_variable_registry.json','finding/assets/taipei_land_use_transportation_facilities_comparison/unit53_variable_registry.json','finding/assets/taipei_external_profiles_research_findings/variable_registry.json','finding/assets/taipei_external_comparison_robustness/robustness_case_registry.json','finding/assets/taipei_clustering_design_reassessment/candidate_feature_registry.json','finding/assets/taipei_clustering_design_reassessment/candidate_feature_denominator_registry.csv','finding/assets/taipei_clustering_design_reassessment/common_evaluation_arrays.npz','finding/assets/taipei_spatial_heterogeneity_analysis/spatial_weights.json']
    existing=[p for p in refs if (ROOT/p).exists()]
    save('variable_reference_registry.json',{'references':[{'path':p,'sha256':sha(ROOT/p),'role':'complete original definitions/axes/conditioning; retained, not automatically materialized','restriction':'Original fixed ZIP and source rights retained'} for p in existing],'required_registry_expected':refs,'missing_registry_paths':[p for p in refs if not (ROOT/p).exists()],'supplementary_accident_fields':'Full standardized source columns retained by reference, no new village-level summaries','matrix_features':'U57 common_evaluation_arrays.npz retains original signed joint residuals and fitted transformations as historical diagnostics only','original_substantive_deleted':0,'new_substantive_added':0})
    save('variable_preservation_summary.json',{'inventory_entries':len(df),'counting_unit':'source-field entry; repeated names across source tables are distinct provenance entries','by_family_status':df.groupby(['research_dimension','preservation_status']).size().reset_index(name='count').to_dict('records'),'materialized_unique_union':len(set(frames['pooled'])|set(frames['annual'])),'deleted':0,'added_substantive':0,'added_technical_columns':0,'all_original494_registry_fields_preserved':set(c['column_name'] for c in reg['features']).issubset(set(df.original_id)),'model_inclusion_approved':False})
    checkpoint('05_full_variable_registry',['measurement','methods','verification','handoff'])
if __name__=='__main__':
    d,s=prepare();print({k:v.shape for k,v in d.items()})
