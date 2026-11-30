"""Read-only scope audit of additional historical alignment omissions; no Ward refits."""
from pathlib import Path
import pandas as pd
import taipei_preprocessing_spatial_sensitivity_support as study
s,OUT=study.s,study.OUT

def inspect(root):
    models={};rows=[]
    for route in ['B','A']:
        folder=root/study.gate.previous.previous.OUT/study.p43.CUTS[route]
        f=pd.read_csv(folder/'stability_cluster_assignments.csv.gz',dtype={'village_id':str},keep_default_na=False)
        f['model_id']=f.experiment_id.str.extract(r'([AB]-M0[34]-K[0-9]+)')
        f['family']=f.experiment_id.str.extract(r'-(init1|init50|fixed|refit|ward_sub|ward_full)-')
        diag=s.read(folder/'experiment_diagnostics.json')
        for (mid,family),g in f.groupby(['model_id','family'],sort=False):
            k=int(mid.rsplit('K',1)[1]);bad=g[g.aligned_label.lt(0)]
            if not len(bad):continue
            experiment=[];matched={i:0 for i in range(k)};attempts={i:0 for i in range(k)}
            for eid,sub in g.groupby('experiment_id',sort=False):
                cp=diag[eid]['compare']
                for group in cp['groups']:
                    label=group['reference_label']
                    if not group['absent_reference']:attempts[label]+=1
                    if group['original_label'] is not None:matched[label]+=1
                if sub.aligned_label.lt(0).any():
                    experiment.append({'experiment_id':eid,'sample_id':sub.sample_id.iloc[0],'reference_id':sub.reference_id.iloc[0],
                      'requested_k':k,'effective_k':diag[eid]['effective_k'],'unmapped_rows':int(sub.aligned_label.lt(0).sum()),
                      'map_original_to_reference':cp['map_original_to_reference'],'contingency':cp['table'],
                      'unmatched_original':cp['unmatched_original'],'unmatched_reference':cp['unmatched_reference']})
            models[mid+'/'+family]={'unmapped_rows':len(bad),'affected_experiments':experiment,
              'reference_group_included_attempts':attempts,'reference_group_positive_matches':matched,
              'reference_kind':'Full-sample Ward partition' if family=='ward_sub' else 'Unit4.2 K-means reference',
              'reason':'Positive-overlap-only Hungarian mapping; zero-overlap optimal pairs are not forced. Effective K remains requested K.'}
            rows+=bad[['experiment_id','reference_id','village_id','sample_id','original_label','reference_label','aligned_label','model_id','family']].to_dict('records')
    s.require(len(rows)==2853,'expanded historical omissions count')
    affected={key:v['unmapped_rows'] for key,v in models.items() if key.split('/')[0] in study.TIER1+study.TIER2}
    s.require(affected=={'B-M04-K3/ward_sub':348,'A-M03-K3/ward_sub':697},'expanded detailed-candidate scope')
    current=s.read(root/OUT/'sensitivity_comparison_metrics.json')
    s.require(sum(v['unmapped_rows'] for v in current.values())==0,'Current sensitivity alignment issue')
    note={'status':'Affected Ward-subsample interpretation stopped; pending student review',
      'fixed_Kmeans_known_233_preserved':True,'all_family_unmapped_rows':len(rows),'all_family_model_audit':models,
      'additional_families_beyond_fixed_233':len(rows)-233,'detailed_candidates_affected_in_Ward_subsamples':affected,
      'seven_detailed_candidates_fixed_Kmeans_omissions':0,'unit45_81_comparisons_unmapped_rows':0,
      'action':'Do not use affected Ward-subsample matched-only profiles, Jaccard summaries or complete-alignment claims to support research robustness. No new corrected Ward research inference is made in this unit.',
      'unaffected_scope':['Frozen Unit4.2 K-means references','The seven candidates fixed-Kmeans subsampling alignment',
        'Unit4.5 81 comparisons','Full-sample Ward comparisons retained with their existing algorithmic limits'],
      'no_upstream_overwrite':True,'no_ward_refit':True,
      'next_review':'Student must review the scope of the historical correction; a separate authorized review would be needed for any new affected Ward-subsample interpretation.'}
    study.save(root,'unit43_ward_alignment_scope_notice.json',note)
    study.p43.gz_csv(root/OUT/'historical_all_family_unmapped_rows.csv.gz',pd.DataFrame(rows))
    print({'historical_total':len(rows),'major_Ward_sub_affected':affected,'unit45_unmapped':0},flush=True)
    return note

if __name__=='__main__':inspect(Path(__file__).resolve().parents[1])
