"""Bind Unit 4.4 profiling to the approved research revision and frozen inputs."""

import argparse
from pathlib import Path

import validate_taipei_stability_execution as previous

s = previous.s
OUT = Path('finding/assets/taipei_cluster_profiling_interpretation')
TEMP = Path('data/temp/unit44_profiling')
APPROVAL = OUT/'unit44_student_approval.json'
PROTOCOL = OUT/'clustering_analysis_protocol_approved_v1_0_4_4.json'
REVISION = OUT/'research_framework_revision_v2.json'
TRACK = OUT/'track_b_research_plan.json'
FROZEN = 'route_b_2024_interpretation_record.json'
APPROVAL_ID = 'student-review-2026-11-30-unit-4.4'
DETAILED = {'B':['B-M04-K2','B-M03-K2','B-M04-K3'],
            'A':['A-M03-K3','A-M04-K2','A-M03-K2','A-M04-K3']}
FOCUS = ('B-M04-K2','A-M03-K3','A-M04-K2')
DENIED = ['4.5','4.6','4.7','5','6','7','8']
FIXED43 = {
    "finding/assets/taipei_cluster_stability_algorithm_comparison/01-initialization.png":  "b536a177fae203cac6cb670a1cb3151987a64bbc2e1df089c1bd508f0def28ee",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/02-subsample-and-refit.png":  "07db8dc78535efcc76b0d96d970126ab5ea7c1957e4a0b1f463e72d60055f25c",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/03-group-and-village.png":  "3ef3e5a22489047eb5675797596ec6d9f23822636469eb3545169bb28e0d70b7",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/04-village-distance-quality.png":  "18507de54d16c351d318408f99c5535b8702ab793cf2fb46a6cc5f3d0cc43f31",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/05-coassignment.png":  "2d63a53125168a40a0199a12c6c16034be57ac42e63a554e8b803911d2a2bf85",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/06-ward-dendrogram.png":  "a3ad0803c24c0d737f4f381dc53f841170f96b0065d8b49d4720cc3b6224839f",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/07-algorithm-overlap.png":  "f05da31754c6512c0f13f38020546a432836e4b44dd3c37f9269ac3385db2f6b",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/08-algorithm-quality-and-stability.png":  "c381deb0161dbeab5ef5628747b09405d18b243260410290adf624921591b791",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/09-accident-profiles.png":  "9f7fbf08e619d525e5cf02124db576c9a2a13641ec32cc4f9752a4b8e7311b56",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/10-research-blocks.png":  "91bc631f1291d9a716a7e63d5b0a380be1a96b0ffa8f8ceb720001fac84c915d",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/11-candidate-evidence.png":  "fadc26ba53ada470a63d188812258de9217862785706b641cdbcf44f3e0cbaca",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/algorithm_comparison_metrics.json":  "c79399db8f7c33838b4f1fb1da37688b278209537ba5714f0076586766056944",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/array_manifest.json":  "5503cd5b42d630a15d68667d8c09c9d99d122c8389b7955921ef2722db7fd8e3",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/cluster_level_stability.json":  "da4ff51508e48f38f23d37b26a48182196c7cc14ad172fe6eb04dfbdeca4f8f8",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/coassignment_matrices.npz":  "2f2e1ad290ee5028e5f625c0519b2b7ea0d15c6f43f1dc7948892ab59eecc409",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/experiment_diagnostics.json":  "3f414dbedb38ef9844b45030d61d2c82c2d043c40f564a33f63975dcab2621e0",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/experiment_states.json":  "6e7b08ab571faa26a81a8b81c35e0c1cf4673f8e343bd2b8f328af900dac67c8",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/initialization_stability_results.csv.gz":  "f86c381d85c2979014bfda39b9e1fd549182c6159ddad3a460c9e46417e2f553",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/pairwise_stability.csv.gz":  "fb0b64dbe87747d373a7e17c20bdae8122153b089c7dcc63a0acfefa21497799",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/refitted_preprocessing.json":  "3b43dfedd017a7f9df789ccd58b0304b659a3c44237a7c50a9b88a870fd5caa0",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/stability_cluster_assignments.csv.gz":  "870577170dd03aa97b577be852a611f1f2a8e6be05732202cec4b97511f608d4",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/subsampling_stability_results.csv.gz":  "3dde53e1457bcaf3549b6eca5ed960860f730f455e6e9b9a26d13bab64dba839",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/village_level_stability.csv":  "bee7e1215c9ca6272d036c0305ac9c6a5abd5ccfa8cd15c42ea7f32f6a9062c7",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/ward_linkage_matrices.npz":  "8c49e4228cb63b47875135d04d6719192aa4547b8d2cb8294c80e1810f4f76bb",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/A_pooled/ward_model_registry.json":  "b92734d0f7991ebd9e32a393faf3b8628d2a96a6094bea901350a40704909ef6",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/algorithm_comparison_metrics.json":  "eea188b551a38cb16c793872e88893731f678bde442b3a18ee7bdc7948e1b9a7",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/array_manifest.json":  "cc91ddbddc80e76f1584e1bb4af877473f486916a2dd33603dac62afbfeaf451",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/cluster_level_stability.json":  "211f5647e362e04118c3ba6b029b19eded8052f3374d6a8bc4b0bec8bb620c6b",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/coassignment_matrices.npz":  "c79a117b23be911ff19cddb5a6e551e0d73f7091578c9a0d46c2438299d00eca",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/experiment_diagnostics.json":  "e0090e3fc6a9e213ee8ad8c41b5927d8ad1ed9a208a6f5701e4c417a93e82b09",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/experiment_states.json":  "d36b27d20ebe48884cb9548d22b9e5659109ec93ebc7ee96d03ed4138f45d18d",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/initialization_stability_results.csv.gz":  "33b430eda08834725d5a80069f328c13ae4403491796bc7c371e2025d6dfc855",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/pairwise_stability.csv.gz":  "1cb82081ecd8eb9d3921acd3e5a9fde0de3c2c4cd7f09f63fad48d3f62788505",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/refitted_preprocessing.json":  "6ee6f9227e8c2444a5f2fc27b6146f62e241c03c1f4e776aed48b369ca721b6f",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/stability_cluster_assignments.csv.gz":  "1add1cc11bf621c88014f0c48355ecd67b8658b99cb3efc557fa29d4e35c6c48",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/subsampling_stability_results.csv.gz":  "29a9d652f501ed982f7d40ffe1983c16b6c4ff44565783317b750c86483e48d2",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/village_level_stability.csv":  "eca3361b12fd2077700fb2dfe83adcac5c739a17f6b900a0babf82fffac73e08",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/ward_linkage_matrices.npz":  "6d4692cd48dbc28ad5e40b086db4590c8d81d4315666a3b7303ff7e55948473f",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/B_2024/ward_model_registry.json":  "1a8f61f29e24b81b76ef4707fd7864b8419cfe84065062d3f08c67b70456be49",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/candidate_stability_recommendations.json":  "1755007a2b2ad1062aba51fcd46cd081edb1435f95a8e21036667ca775428e19",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/clustering_analysis_protocol_approved_v1_0_4_3.json":  "92c94ca2059b9305f79c91cac304fa7bb4c7cd3d5691e308b788fd862af39e13",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/execution_readiness.json":  "df24330ed3c34c73619fe8bdc56f789a39546ac0718e6cdde956b0e12aa0336a",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/route_b_2024_stability_record.json":  "a6e1d1667e0c00092b3ea85462bfc342ea8df9cf42fa1dfd0244faffc96a0bea",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/stability_experiment_plan.json":  "8c62ae0c13c4c67129d71946049328b836fecc11a5436c133d25325a3f40c93f",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/stability_experiment_registry.json":  "75a70834b5ab1ee85751a1d811bde6ca88fe7e9a93551a7fb53e48a28b34707e",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/stability_reproducibility.json":  "8d92d8406ce1c7b70446ff3b17d9e74520034d01c1944b9c617b613d28816b4e",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/stability_summary_tables.json":  "c9bbec2fdd1ef5bca2a0ccd29bd1af86452e7e12a15140ab2b120048f0ffa980",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/subsampling_registry.json":  "ea433ea329edec453934a3a99bd5e58099d27cab5c96a70f806b19537414168a",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/unit43_student_approval.json":  "b5e05e3c15e5df91ae1478e4916b6d4ce653aaf921aaad91bf457f8aa01e1921",
    "finding/assets/taipei_cluster_stability_algorithm_comparison/unit44_handoff.json":  "01916e8b69b8c91a6eddfdd617ee30d9fb3f3ac10a5755434f9a04a6a9a99d2f",
    "finding/taipei_cluster_stability_algorithm_comparison.ipynb":  "1e431c8b8598080e58c074e760be3dd2d76ecfcae931e4cd943d32b6ee632c8b",
    "finding/taipei_cluster_stability_algorithm_comparison_plots.py":  "dd386ae2619951eef93594a49c6b16fd5e88b004401e4afb4d4b64e4aca3dcd1",
    "finding/taipei_cluster_stability_algorithm_comparison_summary.py":  "7a6d2f3767edf628cb096a17bc02083debf323e8a40327125f218eca38f07303",
    "finding/taipei_cluster_stability_algorithm_comparison_support.py":  "e880ac6de5b059042556dc3dda7c538c8e7e3ebdeb6271170fdffb3f6a381da8",
    "finding/validate_taipei_stability_execution.py":  "2401da0e49b3b002a8a1cd44a77f6261e8f2d75f4911636472b503a7cef464e7",
    "finding/verify_taipei_cluster_stability.py":  "f33a93ff5a14a01bfa6521f20c7bdff5916510e04ebb3ede5e490e847c14e4b2"
}
OLD_TITLE = '都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群分析為例'
NEW_TITLE = '都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群與關聯分析為例'
OLD_EN = 'Urban Spatial Heterogeneity and Traffic Accident Patterns: A Clustering-Based Analysis of Taipei City'
NEW_EN = 'Urban Spatial Heterogeneity and Traffic Accident Patterns: A Clustering and Association Analysis of Taipei City'
RQ7 = '都市環境特徵與交通事故組成及事故負擔之間具有哪些直接統計關聯？這些關聯是否對不同年度、空間配對規格及統計模型具有穩健性？'
CHAPTERS = ['Project Setup','Data Validation','Data Engineering','Exploratory Data Analysis',
            'Accident Pattern Clustering','Cluster-based External Comparison','Direct Association Analysis',
            'Integrated Research Findings','Prediction（暫緩）','Research Delivery']
FUTURE_6 = ['Association Research Design','Correlation & Exploratory Association','Accident Composition Modeling',
            'Accident Burden Modeling','Spatial & Temporal Robustness']
FUTURE_7 = ['Cross-track Evidence Integration','Integrated Findings & Implications']
DECISIONS = ['接受 Unit 4.3 技術審查結果。','確認採用方案 C 雙軌研究架構。',
             '授權建立版本化研究計畫修訂。','授權執行 Unit 4.4 群組輪廓、空間分布及研究解讀。']


def bind(path, fixed):
    return {'path':path.as_posix(), 'sha256':fixed[path.as_posix()]}


def verify43(root):
    for rel,fp in FIXED43.items():
        s.verify_file(root/rel,fp)
    out = root/previous.OUT
    b = s.read(out/'route_b_2024_stability_record.json')
    fp = b.pop('canonical_sha256')
    summary = s.read(out/'stability_summary_tables.json')
    s.require(fp == s.digest(b) == summary['frozen_b_canonical_sha256'] and b['route']=='B' and b['period']=='2024'
              and b['fixed_before_route_a_fit'] and b['route_results']==summary['routes']['B'] and
              summary['frozen_b_file_sha256']==s.sha(out/'route_b_2024_stability_record.json'),
              'Unit 4.3 frozen B versions')
    h = s.read(out/'unit44_handoff.json')
    s.require(h['unit']=='4.4' and h['unit43_local_technical_ready'] and not h['execution_authorized'],
              'Unit 4.3 historical handoff status')
    for file, expected in s.read(out/'stability_reproducibility.json')['result_hashes'].items():
        s.require(FIXED43[(previous.OUT/file).as_posix()]==expected, 'Unit 4.3 report/verify agreement')
    return summary


def track_plan():
    return {
        'track':'B','objective':RQ7,'candidate_question_id':'RQ7','status':'planning_only','chapter_6_execution_authorized':False,
        'units':{f'6.{i}':v for i,v in enumerate(FUTURE_6,1)},
        'core_explanatory':['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio'],
        'outcome_candidates':{'dataset_A':'A1/A2 feature-specific numerators and valid denominators',
                              'dataset_C':'observed crash counts, burden counts and descriptive area densities, subject to definitions and coverage'},
        'supplementary':['B2 identified zoning, quality bounds and coverage as supplements','Other quality-verified B3 infrastructure'],
        'hypotheses_candidate_after_data_access':[
            'Road density and major road share may relate to the composition of observed collision and location patterns.',
            'Resident age-group composition may show associations with some recorded accident patterns, with no resident attribution.',
            'Associations may differ by year, matched sample specification and weighting policy.'],
        'models_for_unit61':{
            'proportions_equal_village':'Consider fractional logit/quasibinomial on valid village proportions with equal village contributions.',
            'proportions_denominator_weighted':'Consider grouped binomial/quasibinomial or beta-binomial using successes / feature-specific valid denominators. Evaluate overdispersion.',
            'burden_counts':'Consider Poisson and negative binomial, compare dispersion and fitted zeros. Only documented observation time or area may offset a relevant descriptive count estimand. Never use residence as traffic exposure.',
            'dependencies':'Village-year repeat observations, season/period choices and defensible spatial residual diagnostics. Evaluate spatially robust uncertainty or dependence models if justified.',
            'robustness':'Compare 2024, 2025 and pooled estimands, S0/S1 and authorized supplementary specifications; inspect time coverage and stable definitions.',
            'multiplicity':'Predefine outcome families, confirmatory/exploratory distinctions, FDR or other adjustments in 6.1. Avoid significance-driven unlimited search.',
        },
        'limits':['Candidate hypotheses drafted after data access; no preregistration claim','No causality or personal risk',
                  'Household registration is not traffic exposure','No B2 coverage requirement for primary model',
                  'Preserve selection independence of Track A; no cluster labels as necessary inputs',
                  'Outcome counts by place do not identify residents; do not treat density as personal risk'],
    }


def amendment(summary):
    picked = {}
    for route, m in [('B','B-M04-K2'),('A','A-M04-K2'),('A','A-M03-K3')]:
        row=summary['routes'][route]['models'][m]
        picked[m]={'silhouette':row['internal']['silhouette']['mean'],
                   'fixed_subsample_ari_median':row['families']['fixed']['reference']['ari']['median'],
                   'ward_subsample_ari_median':row['families']['ward_sub']['reference']['ari']['median'],
                   'location_share_common_bss_median':(row['families']['fixed']['blocks'] or {}).get('Location',{}).get('share_of_full_bss',{}).get('median')}
    return {
        'version':'2.0','date':'2026-11-30','student_decision':'好，改採方案C','plan_status':'student_adopted_team_and_instructor_pending',
        'existing_work_protection':'Retain Chapter 0–4.3 fixed deliverables, all original RQs and titles, all historical project records and Finding 01.',
        'old_framework':{'core':'D original, accident clustering then group external comparison',
                         'former_chapters_6_7':'Independent urban environment clustering and dual-clustering association retained as optional non-core history'},
        'original_title':{'zh':OLD_TITLE,'en':OLD_EN},
        'revised_title_proposal':{'zh':NEW_TITLE,'en':NEW_EN,'status':'pending team and instructor review'},
        'supporting_unit43':{'results':bind(previous.OUT/'stability_summary_tables.json',FIXED43),'evidence':picked,
                             'interpretation':'Stable accident descriptions have clear weighting and algorithm limits; independent direct analysis complements the typology.'},
        'tracks':{'A':{'name':'Clustering Analysis','chapters':[4,5],'position':'Data-driven descriptive typology',
                       'routes':{'A':'2024–2025 pooled', 'B':'2024-only fitting, future 2025 frozen-model assignment'}},
                  'B':{'name':'Direct Association Analysis','chapter':6,'candidate_rq_id':'RQ7','candidate_rq':RQ7,'analysis_authorized':False}},
        'integration_chapter':7,'chapters':dict(enumerate(CHAPTERS)),
        'chapter6_units':{f'6.{i}':x for i,x in enumerate(FUTURE_6,1)},
        'chapter7_units':{f'7.{i}':x for i,x in enumerate(FUTURE_7,1)},
        'frozen_selection':'Finalize Track A in authorized Unit 4.7 independently of Track B. Subsequent changes require a new version and student authorization.',
        'execution_scope':'Unit 4.4 only; no Chapter 5–8 analysis and no Unit 4.5–4.7.',
        'pending':'Team and instructor approval of research change and title; formal hypotheses/models/multiplicity at Unit 6.1; student review of Unit 4.4.',
    }


def protocol(rev_hash,plan_hash):
    p42=previous.previous
    return {'approval_id':APPROVAL_ID,'version':'1.0-4.4','parents':[p42.parent.original_reference(),
            bind(p42.parent.APPROVED,p42.FIXED41),bind(p42.ADDENDUM,previous.FIXED42),bind(previous.PROTOCOL,FIXED43)],
            'amendment':{'path':REVISION.as_posix(),'sha256':rev_hash},
            'planning_contract':{'path':TRACK.as_posix(),'sha256':plan_hash},
            'accepted_unit43_completion_report':True,'authorized_units':['4.4'],'unauthorized_units':DENIED,
            'routes':previous.PERIODS,'route_order':list(previous.PERIODS),'candidate_k':previous.MODEL_K,
            'detailed':DETAILED,'focus':FOCUS,'method':'Reuse fixed labels and centroids, summarize Dataset A and static geography; no fitting.',
            'thresholds':{'stability':[.75,.90],'min_denominator':[5,10],'margin':'within-model bottom decile',
                          'overlap_histogram':'20 equal bins on raw probability [0,1]'},
            'finding_status':'Candidate only; pending student review','final_selection_deferred':True}


def approval(file_hash):
    return {'approval_id':APPROVAL_ID,'date':'2026-11-30','source':'explicit student request, Unit 4.4 §1.1–1.2',
            'scheme_c':'好，改採方案C','decisions':DECISIONS,'accepted_unit43_completion_report':True,
            'protocol':{'path':PROTOCOL.as_posix(),'sha256':file_hash},'authorized_units':['4.4'],
            'unauthorized_units':DENIED,'whole_team_approval':False,'instructor_approval':False,'current_student_review':'pending'}


def record(root):
    summary=verify43(root)
    from taipei_cluster_profiling_research_revision import render
    previous.write_once(root/REVISION, amendment(summary))
    previous.write_once(root/TRACK,track_plan())
    render(root, s.read(root/REVISION))
    previous.write_once(root/PROTOCOL,protocol(s.sha(root/REVISION),s.sha(root/TRACK)))
    previous.write_once(root/APPROVAL,approval(s.sha(root/PROTOCOL)))


def authorize(root, unit='4.4', a=None, p=None):
    a,p = a or root/APPROVAL,p or root/PROTOCOL
    s.require(a.is_file(),'Missing Unit 4.4 student approval')
    info=s.read(a)
    digest=info['protocol']['sha256']
    s.require(info==approval(digest),'Unexpected Unit 4.4 approval record')
    s.verify_file(p,digest)
    addon=s.read(p)
    s.require(addon==s.prep.audit.clean(protocol(s.sha(root/REVISION),s.sha(root/TRACK))), 'Unit 4.4 approved scope or revision differs')
    s.require(unit in addon['authorized_units'], f'unauthorized unit or chapter {unit}')
    return digest


def validate(root, unit='4.4', a=None,p=None):
    root=Path(root).resolve()
    digest=authorize(root,unit,a,p)
    summary=verify43(root)
    s.require(s.read(root/REVISION)==s.prep.audit.clean(amendment(summary)) and s.read(root/TRACK)==track_plan(),'Scheme C contract')
    parent, loaded, manifest, matrices=previous.validate(root,'4.3')
    s.require(parent['authorized_unit']=='4.3' and parent['technical_ready'] and parent['protocol_approved']
              and parent['chapter4_execution_authorized'],'preserved Unit 4.3 gate')
    return {'technical_ready':True,'protocol_approved':True,'chapter4_execution_authorized':True,'authorized_unit':'4.4',
            'approval_sha256':s.sha(root/APPROVAL),'protocol_sha256':digest,'research_revision_sha256':s.sha(root/REVISION),
            'source_hashes':parent['source_hashes']|FIXED43,'full_mode_b_reproduction_verified':False}, loaded, manifest, matrices, summary


def negative(root):
    alter=root/TEMP/'altered_protocol.json'
    a=s.read(root/PROTOCOL); a['final_selection_deferred']=False; s.write(alter,a)
    tested=[]
    for unit, ap, p, reason in [('4.4',root/TEMP/'absent_approval.json',None,'Missing Unit 4.4 student approval'),
                                ('4.4',None,alter,'SHA-256 mismatch'),('4.5',None,None,'unauthorized unit or chapter 4.5'),
                                ('6',None,None,'unauthorized unit or chapter 6')]:
        check=previous.previous.parent.readiness.gated(lambda:validate(root,unit,ap,p)[0])
        s.require(not check['chapter4_execution_authorized'] and reason in check['reason'],reason)
        tested.append({'unit':unit,'reason':reason,'passed':True})
    return tested


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--unit',default='4.4')
    p.add_argument('--record-student-approval',action='store_true')
    arg=p.parse_args()
    if arg.record_student_approval:
        s.require(arg.unit=='4.4','Authorization is for Unit 4.4')
        record(arg.root)
    evidence,*_=validate(arg.root,arg.unit)
    evidence['negative_tests']=negative(arg.root)
    previous.write_once(arg.root/OUT/'execution_readiness.json',evidence)
    print({k:v for k,v in evidence.items() if k!='source_hashes'})


if __name__=='__main__':
    main()
