"""Complete field-level provenance; changes metadata only, never data values."""
from pathlib import Path
import sys,json
import pandas as pd
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'finding'))
from unit58_control import OUT,DATA,read,save,write,sha
def run():
    inv=pd.read_csv(OUT/'full_variable_inventory.csv',encoding='utf-8-sig',keep_default_na=False)
    extra=['finding/assets/taipei_gmm_probabilistic_clustering/gmm_posterior_memberships.csv.gz','finding/assets/taipei_gmm_probabilistic_clustering/gmm_classification_uncertainty.csv','finding/assets/taipei_gmm_probabilistic_clustering/gmm_kmeans_village_comparison.csv']
    for src in extra:
        d=pd.read_csv(ROOT/src,nrows=0);new=[]
        for c in d:
            if ((inv.source_path==src)&(inv.original_id==c)).any():continue
            base=inv[inv.preservation_status.eq('Historical diagnostic')].iloc[0].to_dict()
            base.update(original_id=c,source_path=src,source_column=c,source_sha256=sha(ROOT/src),definition='Original GMM OptionC source field; posterior is fitted density membership, entropy/uncertainty not verified truth.',unit='source-defined; see gmm_membership_schema.json',research_dimension='GMM historical diagnostic',join_keys='Original model_id/village_id and membership schema keys; no transfer to U57',pooled_available=True,annual_available=False,original_metadata_json='',proposed_role='Historical diagnostic only; excluded from association core',limitations='Original fitted preprocessing and OptionC diagnostic scope only; no new GMM or external comparison')
            new.append(base)
        if new:inv=pd.concat([inv,pd.DataFrame(new)],ignore_index=True)
    oldschema=read(ROOT/'data/processed/unit57_village_feature_counts.schema.json');defs={c['name']:c for c in oldschema['distribution_columns']}
    cat={'T5':['06–09','09–17','17–19','19–22','22–06'],'C4':['13追撞','16側撞','1–9人車代理','其餘已知有效碼'],'T24':[str(h) for h in range(24)],'WD24':[str(h) for h in range(24)],'WE24':[str(h) for h in range(24)]}
    for period in ['pooled','annual']:
        s=read(DATA/f'taipei_association_{period}_schema.json')
        for c in s['columns']:
            n=c['name']
            if c['association_source_path']=='data/processed/unit57_village_feature_counts.csv':
                if n in defs:c['definition']=defs[n]['definition'];c['unit']=defs[n]['unit'];c['original_definition_metadata']=defs[n]
                c['original_schema']='data/processed/unit57_village_feature_counts.schema.json';c['original_schema_sha256']=sha(ROOT/c['original_schema'])
                fam=n.split('_')[0]
                if n.endswith('_raw'):
                    i=int(n.split('_')[1]);label=cat[fam][i] if fam in cat else (f'T5[{i//4}]×C4[{i%4}]' if fam=='TC20' else f'T5[{i//2}]×intersection[{i%2}]' if fam=='TL10' else f'C4[{i//2}]×intersection[{i%2}]' if fam=='CL8' else f'T5[{i//8}]×C4[{(i//2)%4}]×intersection[{i%2}]')
                    c['cell_label']=label;c['numerator']=n.replace('_raw','_count');c['denominator']=fam+'_n'
                mask=inv.original_id.eq(n)&inv.preservation_status.eq('Materialized')
                inv.loc[mask,'definition']=c['definition'];inv.loc[mask,'unit']=c['unit']
                if 'numerator' in c:inv.loc[mask,'numerator']=c['numerator'];inv.loc[mask,'denominator']=c['denominator']
        write(DATA/f'taipei_association_{period}_schema.json',s)
    reg=read(DATA/'taipei_association_variable_registry.json')
    for period in reg['datasets']:reg['datasets'][period]['columns']=read(DATA/f'taipei_association_{period}_schema.json')['columns']
    write(DATA/'taipei_association_variable_registry.json',reg)
    inv.to_csv(OUT/'full_variable_inventory.csv',index=False,encoding='utf-8-sig')
    inv[['original_id','source_path','source_column','source_sha256','join_keys','preservation_status','pooled_available','annual_available','proposed_role','model_inclusion_approved']].to_csv(OUT/'variable_preservation_mapping.csv',index=False,encoding='utf-8-sig')
    s=read(OUT/'variable_preservation_summary.json');s['inventory_entries']=len(inv);s['by_family_status']=inv.groupby(['research_dimension','preservation_status']).size().reset_index(name='count').to_dict('records');save('variable_preservation_summary.json',s)
    rr=read(OUT/'variable_reference_registry.json')
    more=extra+['finding/assets/taipei_gmm_probabilistic_clustering/gmm_membership_schema.json','finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json']
    for src in more:
        if src not in [v['path'] for v in rr['references']]:rr['references'].append({'path':src,'sha256':sha(ROOT/src),'role':'Complete original fitted model / preprocessing / membership diagnostics; no core association inclusion','restriction':'Original source/fixedZIP rights retained'})
    save('variable_reference_registry.json',rr)
    print({'inventory_entries':len(inv),'GMM_references_added':len(extra),'substantive_changes':0})
if __name__=='__main__':run()
