"""Summarize existing Unit 4.5 labels; no additional fitting."""
from pathlib import Path
import numpy as np
import pandas as pd
import taipei_preprocessing_spatial_sensitivity_support as st
s,OUT=st.s,st.OUT

def enrich(root):
    out=root/OUT;reg=s.read(out/'sensitivity_experiment_registry.json')['experiments']
    comparisons=s.read(out/'sensitivity_comparison_metrics.json');profiles=s.read(out/'sensitivity_cluster_profiles.json')
    block=s.read(out/'sensitivity_block_diagnostics.json');models=s.read(out/'sensitivity_model_registry.json')
    assignment=pd.read_csv(out/'sensitivity_assignments.csv.gz',dtype={'village_id':str})
    matrix=s.read(out/'sensitivity_matrix_registry.json')['matrices'];old=root/st.gate.previous.OUT
    prior=s.read(old/'candidate_interpretation_summary.json');profile_evidence={};locations={};extra={}
    for e in reg:
        eid=e['experiment_id'];p=profiles[eid];cmp=comparisons[eid]
        match={int(ref):p['groups'][int(original)] for original,ref in cmp['map_original_to_reference'].items()}
        if e['reference_model_id']=='A-M03-K3':
            checks={}
            criteria={0:[('side_collision_ratio',6,1),('late_night_ratio',2,-1)],
                      1:[('rear_end_ratio',5,1),('intersection_ratio',4,-1)],
                      2:[('rear_end_ratio',5,-1),('weekend_ratio',3,1)]}
            for label,items in criteria.items():
                evidence=[]
                for name,j,direction in items:
                    if label not in match or len(match)!=3:evidence.append({'feature':name,'preserved':None,'reason':'unmatched cluster'});continue
                    value=match[label]['raw_mean'][j];others=[match[z]['raw_mean'][j] for z in match if z!=label]
                    gap=value-(max(others) if direction>0 else min(others))
                    evidence.append({'feature':name,'value':value,'signed_gap_to_nearest_other_pp':100*gap,'direction_expected':direction,'preserved':bool(gap*direction>0)})
                checks[label]={'evidence':evidence,'both_preserved':all(v['preserved'] is True for v in evidence)}
            profile_evidence[eid]={'aligned_cluster_evidence':checks,'ari':cmp['ari'],'agreement':cmp['aligned_agreement'],
              'cluster_jaccard':[g['jaccard'] for g in cmp['groups']],
              'limitation':'Profile directions are descriptive inputs to the clustering; no independent validation or universal names.'}
        if e['reference_model_id'] in ['A-M04-K2','B-M04-K2']:
            data={'route':e['route'],'name':e['name'],'ari':cmp['ari'],'mapping':cmp['map_original_to_reference'],
              'location_share_common_A1_bss':block[eid]['common_S0_A1_unweighted']['Location']['share_of_bss'],
              'location_share_native_unweighted_bss':block[eid]['native_unweighted'].get('Location',{}).get('share_of_bss')}
            if len(match)==2:
                for name,j in [('broad',4),('strict',9)]:
                    lo,hi=(match[g]['raw_mean'][j] for g in [0,1])
                    data|={name+'_aligned0':lo,name+'_aligned1':hi,name+'_signed_gap_pp':100*(hi-lo)}
                data['weighted_broad_signed_gap_pp']=100*(match[1]['weighted_ratio'][4]-match[0]['weighted_ratio'][4])
                data['s0_broad_signed_gap_pp']=100*(match[1]['s0_raw_mean'][4]-match[0]['s0_raw_mean'][4])
            locations[eid]=data
        if e['name']=='leave_location_out':
            m=matrix[e['candidate_matrix_key']];x=np.array(m['derived_values'])/m['parameters']['root_weights']
            a=assignment[assignment.experiment_id.eq(eid)].set_index('village_id').loc[m['village_ids']]
            extra[eid]={'space':'common seven-dimensional frozen unweighted S0 StandardScaler',
              'reference':st.k42.metrics(x,a.reference_label.to_numpy(int),e['k'])[0],
              'alternative':st.k42.metrics(x,a.original_label.to_numpy(int),e['k'])[0],
              'not_model_selection':'No direct ranking against different-dimensional native scores.'}
    pairs={}
    for name,left,right in [('raw_scale_vs_standard','M01','raw'),('compatible_standard_vs_no_scale','reference','M10'),('compatible_standard_vs_robust','reference','M05')]:
        a=assignment[assignment.experiment_id.eq('A-M03-K3__'+('raw' if left=='reference' else left))].set_index('village_id')
        b=assignment[assignment.experiment_id.eq('A-M03-K3__'+right)].set_index('village_id')
        y=a.reference_label.to_numpy(int) if left=='reference' else a.original_label.to_numpy(int)
        cmp,_=st.p43.alignment(y,b.original_label.to_numpy(int),3);pairs[name]=cmp
    integrated={}
    for mid in st.TIER1+st.TIER2:
        rows=[(e,comparisons[e['experiment_id']]) for e in reg if e['reference_model_id']==mid]
        families={}
        for e,v in rows:families.setdefault(e['changed_factor'],[]).append({'name':e['name'],'ari':v['ari'],'nmi':v['nmi'],
          'agreement':v['aligned_agreement'],'min_jaccard':min(g['jaccard'] for g in v['groups'] if g['jaccard'] is not None)})
        established=prior[mid]
        integrated[mid]={'unit44_interpretability':established,'method_families':families,'membership_assessment':'方法敏感；須依家族條件解讀',
          'profile_assessment':'M03 K3 standard-scaled seven/eight-dimensional temporal/collision profiles require explicit examination; M04 K2 location contrast persists under S1 and thresholds but depends on feature definition/weighting.',
          'not_final_selection':True,'counter_evidence_preserved':True}
    st.save(root,'sensitivity_profile_robustness.json',{'M03_K3':profile_evidence,'M04_K2_location':locations,
      'common_seven_evaluation':extra,'scaling_pair_comparisons':pairs,'integrated_candidates':integrated,
      'threshold_refit_contract':'Use pinned Unit3.6 refit matrices: T0 smoothing priors retained, scaler refitted to retained sample. This is not a prior-plus-scaler refit.',
      'location_out_M04_weight_global_ratio_to_original_remainder':21/16})
    finding=s.read(out/'research_finding_02_evidence_addendum.json')
    finding['signed_aligned_location_evidence']=locations
    finding['assessment']='Supported with qualification; membership is method-dependent'
    finding['counter_evidence_summary_zh']='改為 A2、特徵等權或移除路口後，兩群成員顯著改變；嚴格路口定義亦改變成員，不能將原分類宣稱為跨定義通用。'
    st.save(root,'research_finding_02_evidence_addendum.json',finding)
    print('M03 directions', {k.rsplit('__',1)[1]:[v['both_preserved'] for v in r['aligned_cluster_evidence'].values()] for k,r in profile_evidence.items()})
    return profile_evidence,locations

if __name__=='__main__':enrich(Path(__file__).resolve().parents[1])
