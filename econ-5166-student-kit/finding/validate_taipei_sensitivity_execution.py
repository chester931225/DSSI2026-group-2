"""Unit 4.5 scope gate. Prior fixed versions remain immutable."""
from pathlib import Path
import argparse
import validate_taipei_profiling_execution as previous
s=previous.s
OUT=Path('finding/assets/taipei_preprocessing_spatial_sensitivity')
TEMP=Path('data/temp/unit45_sensitivity')
PROTOCOL=OUT/'clustering_analysis_protocol_approved_v1_0_4_5.json'
APPROVAL=OUT/'unit45_student_approval.json'
PLAN=OUT/'sensitivity_experiment_plan.json'
FIXED44 = {'finding/assets/taipei_cluster_profiling_interpretation/01-cluster-size-and-low-denominator.png': 'b8ac0e7adea5529834337fff7611bed7ce853b25ad8c4c604a364d47814b0db5', 'finding/assets/taipei_cluster_profiling_interpretation/02-raw-profiles-and-city-contrasts.png': '67dd8416a4595e9e4512e019342e83939152027528c4edea70d15cd47281d6b0', 'finding/assets/taipei_cluster_profiling_interpretation/03-a-m03-k3-feature-distributions.png': '6ffdc6e9a5c3826acaab46835e36128fb48e054462798e5bde9e7c5176843af7', 'finding/assets/taipei_cluster_profiling_interpretation/03-a-m04-k2-feature-distributions.png': 'cb8842a89e66d4bc87570464be5810b37e0483d8b814ba3bacf856ae55847cab', 'finding/assets/taipei_cluster_profiling_interpretation/03-b-m04-k2-feature-distributions.png': '8d2c2d2b7f617c820c41e6ca19db8aab0ef498521ac31e844f74342c19ea5868', 'finding/assets/taipei_cluster_profiling_interpretation/04-feature-blocks.png': '77d314a7d33ba5cb4cda79f8bf6cfd9483691065476d8c3d4d4c1477216d9b73', 'finding/assets/taipei_cluster_profiling_interpretation/05-profile-resampling.png': '8b221ed5ee113d15b3c9affb31745f5b051e44e4321a918330f3806d582ea7cd', 'finding/assets/taipei_cluster_profiling_interpretation/06-route-a-cluster-maps.png': '04204da11f5a04a95b25cd9bb4a91a031a9ea85c8bd7ab49a6d4d995946b7b4c', 'finding/assets/taipei_cluster_profiling_interpretation/06-route-b-cluster-maps.png': 'c6091cf67b3f204c9e18491a0abe259317762e6e293d4b594ebd47276299ed79', 'finding/assets/taipei_cluster_profiling_interpretation/07-district-cluster-distribution.png': '3c1c4dff9223ba2e6a59d0a14cbcdd5676c4ecac945ee3b86fd2ab6b235aa35b', 'finding/assets/taipei_cluster_profiling_interpretation/08-village-reliability-maps.png': 'af1d29e5149059a87baa451a69dd6738153b7352b5bc84eaa9cdd2c835c615fd', 'finding/assets/taipei_cluster_profiling_interpretation/09-aligned-ward-profiles.png': '02f50f2a7b945613048e75f671c0e9e97c89a927bac58bcf736c8b53acbbc131', 'finding/assets/taipei_cluster_profiling_interpretation/10-ward-comparison-maps.png': '53f639e8d6c7495bb0e395a9dcd2d864115256a4541348107fff601630fc7e23', 'finding/assets/taipei_cluster_profiling_interpretation/11-interpretability-diagnostics.png': '0b0595bdd795b7400d53994b4862c68556463eb3caf4ee9f51618dba55425fc7', 'finding/assets/taipei_cluster_profiling_interpretation/candidate_interpretation_summary.json': '9bfb71a85941f2b6ceefe3db59b4c7c9d57874296bf86022af37b98aa42d4a07', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_block_diagnostics.json': 'c648cf373da1a85d0cd571ba2e6bc56d6708e850ee72cd1be726ccc5ba4cbc38', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_feature_contrasts.json': '043362114251dbc35789bbee0a59f1db47d9a1e215d6b040d848681946f8361e', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_geographic_distribution.json': 'bd3754d1ca05ff8fd79dde8b9aeaaa67632ae17095c5b7d2c4ec4b9e67c750b7', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_naming_proposals.json': '948689d646dbb2164771e91973fe9e0bf4d99fea1a83b6218e77e35031fdfa8b', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_registry.json': '35bfc11e86a5723618a75d20ad4554fa0f25d5ffab473501e0f370c26816f8cd', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_stability.json': 'ee4f12a2c0685a6465c4e98d4cfe04b846ab9de4e6d2ae895457dc665aa66c88', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_profile_tables.json': '0fe181933160c47a8ca86c6ba7741d04fbe3397a107b0e2c98d53d0df6dc2e3e', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_profiling_reproducibility.json': '5e52aa5f15afc5004e71e4a0bc789360327275abe7dda699f00c3fcd921acd08', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_village_profiles.csv.gz': 'a9bafa389ec1802ca9442a2659e8a05bb52aac15ed15c038c0783bb0438900f2', 'finding/assets/taipei_cluster_profiling_interpretation/cluster_village_reliability.json': '5db5a4733df3019883ac004f6e1bbe34e76c55f28ed6e9381577ac28e57e3489', 'finding/assets/taipei_cluster_profiling_interpretation/clustering_analysis_protocol_approved_v1_0_4_4.json': '2ea38f4de144627f6db4c80b0a00621d97ecff89d0ff046161f474fe92867942', 'finding/assets/taipei_cluster_profiling_interpretation/execution_readiness.json': 'efb8b25d29d837922b5789c1347dab3b9afc7570f0bfefb49243e0fab66533a3', 'finding/assets/taipei_cluster_profiling_interpretation/profile_run_summary.json': '79a6a74231f479dae86254ca44080c8fba6659c62f2f94210f30500891727751', 'finding/assets/taipei_cluster_profiling_interpretation/research_finding_02_candidate.json': 'ca740f6d2d94f5f1ba9b0b2e41877baaee8ecbed503d232934d32063f89eb3b9', 'finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.json': 'dab3d2b69b5c65f7e8492773e2a727eb22cca017d5a22fdaffe285eff6938d0d', 'finding/assets/taipei_cluster_profiling_interpretation/research_framework_revision_v2.md': '135bf1c28da6f9353294535181ea9a0849e9fe07fa386b450b51d0cdc18c0528', 'finding/assets/taipei_cluster_profiling_interpretation/route_b_2024_interpretation_record.json': 'c0c01dfd2fd34bd2c4f938a7e7d095c717ad8c35da2834046e265cab580fc6cc', 'finding/assets/taipei_cluster_profiling_interpretation/track_b_research_plan.json': '057075519c877779d0c3da7a4bc24358a28d55a8d9a5b0909cb4b388e647e58b', 'finding/assets/taipei_cluster_profiling_interpretation/unit44_student_approval.json': 'b08848be2f67234ac738cbf15c2416a44b802ea313ab9e15dc180d4719928591', 'finding/assets/taipei_cluster_profiling_interpretation/unit45_handoff.json': '2165fd992a2be1b5f38e830c1b3de1b54b20d8fc37161100298dde2396022c06', 'finding/assets/taipei_cluster_profiling_interpretation/ward_profile_comparison.json': '0ed42f8289f9141b5ff42f2afed9b57a85818f505dbe5a3d70101265e628f5d6', 'finding/taipei_cluster_profiling_interpretation.ipynb': '5e2ecdd37e8403c6e39e1d919dea355e342b95be4acb41ec7b0a9452a7189af2', 'finding/taipei_cluster_profiling_interpretation_plots.py': '489a4c918cefaca18ef80a4150ef5da8ea089e52fde46f5890afaf4e6ab4f4b3', 'finding/taipei_cluster_profiling_interpretation_support.py': '87ed8fd81ca0feb62839ee17df0569413b3db3f4e207cb669988650f59c4e128', 'finding/taipei_cluster_profiling_research_revision.py': '5330648dc175966d315f09af0ff6a1ba6429959c7faca7d7e45b7eba25efbb3a', 'finding/validate_taipei_profiling_execution.py': '67adb895057846ab42f51eaac915f0be60e76380890d5063b3a38e3b54890d5b', 'finding/verify_taipei_cluster_profiling.py': 'd5890ac478910c81e094fdc728416e504498d5d3fe808961d3802d98641fa2b5'}

def verify44(root):
    for rel,fp in FIXED44.items():s.verify_file(root/rel,fp)
    previous.authorize(root,'4.4')
    return FIXED44.copy()

def protocol(root):
    return {'version':'1.0-4.5','accepted_unit44_technical_report':True,'scheme_c_revision':'2.0',
      'parent_protocol':{'path':previous.PROTOCOL.as_posix(),'sha256':FIXED44[previous.PROTOCOL.as_posix()]},
      'research_revision':{'path':previous.REVISION.as_posix(),'sha256':FIXED44[previous.REVISION.as_posix()]},
      'experiment_plan':{'path':PLAN.as_posix(),'sha256':s.sha(root/PLAN)},
      'authorized_units':['4.5'],'forbidden_units':['4.6','4.7','5','6','7','8'],
      'allowed':'Fixed-K sensitivity with pinned matrices, scoped controlled weights, annual 2024 S1, leave-location-out and historical label correction.',
      'max_total_kmeans_fit_calls':120,'final_model_selection':False,'year_2025_assignment':False,
      'route_order':['B','A'],'B_fit_period':'2024','A_fit_period':'Pooled','sample_weight':None,
      'track_b_actual_analysis':False,'finding02_adoption':False}

def approval(fp):
    return {'date':'2026-11-30','source':'explicit student Unit 4.5 request, sections 1.1-1.3',
      'accepted_unit44_technical_report':True,'scheme_c_maintained':True,'authorized_units':['4.5'],
      'protocol':{'path':PROTOCOL.as_posix(),'sha256':fp},'instructor_approval':False,
      'whole_team_approval':False,'human_unit45_review':'pending','actual_assistance':'Codex; student work and review pending'}

def record(root):
    verify44(root)
    previous.previous.write_once(root/PROTOCOL,protocol(root))
    previous.previous.write_once(root/APPROVAL,approval(s.sha(root/PROTOCOL)))

def authorize(root,unit='4.5',a=None,p=None):
    a,p=a or root/APPROVAL,p or root/PROTOCOL
    s.require(a.is_file(),'Missing Unit 4.5 student approval')
    info=s.read(a);fp=info['protocol']['sha256']
    s.require(info==approval(fp),'Unexpected Unit 4.5 student scope')
    s.verify_file(p,fp)
    addon=s.read(p)
    s.require(addon==protocol(root),'Unit 4.5 protocol content differs')
    s.require(unit in addon['authorized_units'],f'unauthorized unit or chapter {unit}')
    return {'technical_ready':True,'protocol_approved':True,'chapter4_execution_authorized':True,
      'authorized_unit':'4.5','protocol_sha256':fp,'approval_sha256':s.sha(a),'plan_sha256':s.sha(root/PLAN)}

def negative(root):
    altered=root/TEMP/'altered45_protocol.json';obj=s.read(root/PROTOCOL);obj['final_model_selection']=True;s.write(altered,obj)
    cases=[('4.5',root/TEMP/'missing45_approval.json',None,'Missing Unit 4.5 student approval'),
      ('4.5',None,altered,'SHA-256 mismatch'),('4.6',None,None,'unauthorized unit or chapter 4.6'),
      ('6',None,None,'unauthorized unit or chapter 6')]
    result=[]
    for unit,a,p,reason in cases:
        try:authorize(root,unit,a,p)
        except ValueError as e:s.require(reason in str(e),reason);result.append({'unit':unit,'reason':reason,'passed':True})
        else:raise ValueError('Negative authorization test incorrectly passed')
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--unit',default='4.5');a=p.parse_args()
    verify44(a.root);print(authorize(a.root,a.unit));print(negative(a.root))
