"""Versioned research direction, approvals and independently computed U57 errata."""
import numpy as np
import pandas as pd
from unit58_control import ROOT,OUT,U57,read,save,sha,checkpoint,FP
OLD_RQ='finding/assets/taipei_final_cluster_selection_delivery/research_question_evidence_mapping.json'
CORE=['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio']
PENDING=['正式題目','Revision3.0完整方法契約','RQ最終措辭及編號','H6方向／估計目標','Outcome／Explanatory Registry','樣本／缺失／權重','模型方程式與組成識別','推論／多重比較','行政區固定效果與空間穩健策略','年度及敏感度規格','新Finding及Chapter5最終人工驗收','Unit6.1執行']
def run():
    prior='finding/assets/taipei_gmm_probabilistic_clustering/research_framework_revision_v2_1.json'
    modelpath='finding/assets/taipei_final_cluster_selection_delivery/final_cluster_model_registry.json'
    models=read(ROOT/modelpath)['models']
    for k,h in FP.items():assert models[k]['model_fingerprint']==h
    save('original_model_fingerprint_audit.json',{'expected':FP,'actual':{k:models[k]['model_fingerprint'] for k in FP},'refits':0,'source':modelpath,'source_sha256':sha(ROOT/modelpath)})
    framework={'version':'3.0-direction-and-handoff-v1','parent':prior,'parent_sha256':sha(ROOT/prior),'parent_content_preserved':True,'direction':'Option F+','direction_approved':True,'full_method_contract_approved':False,'purpose':'以完整連續事故時間／地點／碰撞組成與觀測負擔研究都市環境的直接條件關聯；目前僅資料與方法可行性稽核。','TrackA':'次要描述：保留Chapter3–5事故空間異質、原五模型、GMM診斷、U57與群間外部比較。','TrackB':'主要研究方向：都市環境與原始連續事故特徵；不依clusterID；尚未執行。','shared_source_warning':'TrackA／B共享事故與環境資料，不是獨立驗證。','clustering_substudy':{'primary':'A-M03-K3','comparison':'A-M04-K2','names_unchanged':True,'whole_study_primary_statistical_model':False},'new_substantive_variables':0,'deleted_variables':0,'pending':PENDING,'no_causal_or_prediction':True,'unit61_execution_authorized':False}
    save('research_framework_revision_3_0.json',framework)
    save('research_track_role_amendment.json',{k:framework[k] for k in ['TrackA','TrackB','shared_source_warning','clustering_substudy']})
    save('dataset_role_amendment.json',{'A':'原始事故比例及各自分子分母：未來outcome候選；A8非全部A。','B1':'人口三核心解釋候選；設籍存量非暴露。','B2':'原固定快照、辨識面積與Q/L/U：受限補充；不採5.3A條件pilot。','B3':'OSM道路兩核心；設施條件補充，MRT2026時點較晚。','C':'四核心及原補充傷亡／密度／R20：觀測負擔outcome候選，非暴露風險。','U57':'完整既有分布及joint作outcome候選；sqrt／平滑／labels僅歷史分群診斷。','all_model_inclusion_approved':False})
    save('research_title_proposals.json',{'historical_original':'都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群分析為例','previous_proposal':'都市空間異質性與交通事故型態之關聯：以臺北市行政里的分群與關聯分析為例','revision3_proposal':'都市空間異質性與交通事故型態之關聯：以臺北市行政里為例','english_proposal':'Urban Spatial Heterogeneity and Traffic Accident Patterns: A Village-Level Analysis of Taipei City','final_approved':False})
    newrq={'R3-RQ1':'行政里事故組成呈現何種空間異質性？','R3-RQ2':'都市環境與事故時間分布有何直接關聯？','R3-RQ3':'都市環境與地點／碰撞組成有何直接關聯？','R3-RQ4':'都市環境與觀測事故／受傷負擔有何直接關聯？','R3-RQ5':'描述性事故分類可壓縮哪些資訊及有何限制？','R3-RQ6':'上述描述及關聯對年度、測量、空間及方法有何敏感性？'}
    targets=[['R3-RQ1'],['R3-RQ5'],['R3-RQ5','R3-RQ2','R3-RQ3','R3-RQ4'],['R3-RQ6'],[],[],['R3-RQ2','R3-RQ3','R3-RQ4','R3-RQ6']]
    rows=[]
    for q,ts in zip(read(ROOT/OLD_RQ)['questions'],targets):
        rows.append({'old_RQ':q['id'],'original_question_exact':q['original_research_question'],'proposed_RQ_ids':' / '.join(ts) or 'Historical deferred; retained','proposed_questions':' / '.join(newrq[t] for t in ts),'existing_evidence':'Chapter3–5／U57；原RQ3歷史檔not_yet_analyzed屬當時狀態，現5.2–5.6已描述完成。' if q['id']=='RQ3' else q['completed_analysis'],'remaining_work':'正式直接關聯及方法均待Unit6.1授權' if ts else '環境獨立分群／Prediction維持暫緩，不刪原問題。','original_source':OLD_RQ,'original_source_sha256':sha(ROOT/OLD_RQ),'new_numbering_approved':False})
    pd.DataFrame(rows).to_csv(OUT/'research_question_crosswalk.csv',index=False,encoding='utf-8-sig')
    save('proposed_research_questions.json',{'proposals':newrq,'final_wording_numbering_approved':False,'old_RQs_unchanged':True})
    checkpoint('03_f_plus_direction',['qualified approvals and errata','inventory and data','methods','verification','handoff'])
    preserved='finding/assets/taipei_external_profiles_research_findings/approved_findings_01_04_preserved.json'
    save('original_findings_01_04_role_registry.json',{'source':preserved,'source_sha256':sha(ROOT/preserved),'original_content':read(ROOT/preserved),'role_amendments':{'01':'核心描述：空間異質','02':'次要分類：原RouteB年度範圍','03':'次要分類：原M03多面向壓縮','04':'次要方法診斷：原GMM OptionC'},'approval_text_or_numbers_changed':False})
    for i,title in [(5,'事故型態分群呈現部分人口結構與道路環境差異，但外部輪廓仍受到地理異質性及資料品質限制。'),(6,'不同事故型態呈現不同觀測事故負擔，但差異主要呈現在事故與受傷數量，且事故空間密度的排序取決於衡量方式。')]:
        src=f'finding/assets/taipei_external_profiles_research_findings/research_finding_{i:02d}_final_candidate.json'
        save(f'research_finding_{i:02d}_approved.json',{'finding_id':f'{i:02d}','version':'Unit58 qualified student adoption','title':title,'student_approved':True,'scope':'qualified_original_model_scope','original_candidate_source':src,'source_sha256':sha(ROOT/src),'original_candidate_content':read(ROOT/src),'research_role':'TrackA secondary original-model evidence','qualifications':['原M03/M04固定樣本、來源與分母；不移植U57','完整分布重疊、區內異質、B2方向未辨識與時點限制','A/C同來源；等里與聚合estimand不同；非風險、機制、因果或獨立驗證'],'teacher_whole_team_acceptance':'Unconfirmed','old_pending_records_preserved':True})
    save('unit57_methodological_finding_candidate.json',{'number':None,'student_approved':False,'candidate':'多面向分類的概念清楚度、共同資訊保留及事件／年度可靠性須分層評估；完整曲線先於硬標籤解釋。','support':'U57完整12候選與signed loss、年度、平滑及事件擾動','counter':'K2子樣本較穩、C4/T5較清楚、原M03/M04仍具壓縮價值；無讀者或Chapter6比較','not_finding07':True})
    errata()
    checkpoint('04_findings_errata',['full variable inventory','measurement','pooled annual layers','methods','verification','handoff'])
    h6=[('主要道路比例','追撞／路口附近比例'),('道路密度','路口附近比例'),('人口密度','人車碰撞代理比例'),('年齡結構','事故時間分布'),('道路環境','事故及受傷負擔'),('人口密度','事故面積集中')]
    save('chapter6_hypothesis_candidates.json',{'candidates':[{'id':f'H6-{i+1}','explanatory_dimension':a,'outcome_dimension':b,'motivation':'原都市空間異質研究動機；學生本次已討論候選','chapter3_source':'finding/assets/taipei_spatial_heterogeneity_analysis/spatial_tables.json','chapter5_source':'finding/assets/taipei_external_profiles_research_findings/hypothesis_integrated_evidence.csv','chapter5_source_status':'Exploratory group evidence, not continuous association','unit57_source':'finding/assets/taipei_clustering_design_reassessment/unit57_research_questions_and_answers.json','independent_preregistration':False,'formal_direction':None,'test_tails':None,'p_value_family':None,'approved':False} for i,(a,b) in enumerate(h6)],'status':'exploration-informed candidate questions; no formal H0/H1'})
    save('chapter6_model_specification_candidates.json',{'candidate_specs':{'1':'單一解釋變數原始關聯','2':'原五核心條件關聯','3':'核心＋行政區固定效果','4':'合理交通設施補充'},'pending':PENDING+['每Outcome是否同X','共同分母／組成共線','年度口徑及matched sample','非線性／交互作用是否必要'],'equations_approved':False,'actual_runs':0})
    names=['研究架構與方法','資料來源適用性','資料工程','事故描述與空間異質','描述性分群','外部比較與架構轉換','直接關聯','整合證據','Prediction暫緩','最終交付']
    ow=[4,15,15,11,11,17,15,4,0,8];nw=[5,12,15,12,9,15,20,5,0,7]
    roadmap=[{'chapter':i,'role':n,'previous_weight_percent':ow[i],'proposed_weight_percent':nw[i],'existing_work_retained':i<=5,'additional_work':'U58版本化修訂與稽核' if i<=5 else '未授權；Unit6.1–6.5設計／探索／組成／負擔／空間年度；7整合、9交付' if i!=8 else 'Deferred','status':'原技術成果保留；人工驗收另列' if i<=5 else 'Pending authorization'} for i,n in enumerate(names)]
    save('research_roadmap_revision_3_0.json',{'chapters':roadmap,'weights_final_approved':False,'chapter6_units':['6.1 Association Research Design','6.2 Correlation & Exploratory Association','6.3 Accident Composition Modeling','6.4 Accident Burden Modeling','6.5 Spatial & Temporal Robustness'],'chapter7':['一致','互補','矛盾','分類與測量限制','最終Findings','描述性治理意涵'],'execution_authorized':False})
    save('research_workload_reassessment.json',{'previous_roadmap_technical_percent':73,'proposed_weighted_frontload_percent':sum(nw[:6]),'conditional_on':'Chapter0–5必要修訂已完成，資料稽核實際狀態另核對','not_hours_or_grade_or_human_acceptance':True,'new_weights_pending':True,'remaining_work':'Unit6.1正式資料角色、方法、推論與多重比較；其後實際研究另授權；FullModeB及人工驗收未驗證','precise_hours_estimated':False})
    (OUT/'research_framework_revision_3_0.md').write_text('# Research Framework Revision 3.0 — F+方向與待決契約\n\n'+ '\n\n'.join(f'**{k}**：{v}' for k,v in framework.items())+'\n\n原題目與RQ歷史保留；完整方法、題目與Unit6.1執行未核准。',encoding='utf-8')
def errata():
    z=np.load(U57/'common_evaluation_arrays.npz',allow_pickle=False)
    ids=z['ids'].astype(str)
    meta=pd.read_csv(ROOT/'finding/assets/taipei_final_cluster_selection_delivery/final_pooled_cluster_assignments.csv',dtype={'village_id':str}).set_index('village_id').loc[ids]
    cand=pd.read_csv(U57/'candidate_model_assignments.csv',dtype={'village_id':str})
    def labels(mid):
        if mid=='A-M03-K3':return meta.primary_label.to_numpy()
        q=cand[cand.model_id.eq(mid)].set_index('village_id').loc[ids]
        return q['cluster'].to_numpy() if 'cluster' in q else q['label'].to_numpy()
    def retention(mid,space):
        a=z[space];l=labels(mid); grand=np.average(a,axis=0); t=np.square(a-grand).sum()
        b=sum((l==k).sum()*np.square(np.average(a[l==k],axis=0)-grand).sum() for k in np.unique(l))
        return float(b/t)
    matrix=pd.read_csv(U57/'information_retention_matrix.csv');loss=pd.read_csv(U57/'information_loss_comparison.csv')
    rows=[]
    for mid,space,old in [('A-M03-K3','Joint_residual','0.284%'),('U57-TC20-K3','Joint_residual','1.249%')]:
        v=retention(mid,space)*100
        # Locate the independent machine-table field without assuming display rounding.
        q=matrix[matrix.model_id.eq(mid)&matrix.evaluation_space.eq(space)]
        c='retention' if 'retention' in q else 'BSS_TSS'
        assert np.isclose(v,float(q[c].iloc[0])*100,atol=1e-9)
        rows.append({'indicator':mid+' '+space+' retention','conflicting_narrative':old,'verified_value':v,'unit':'percent','source':'information_retention_matrix.csv','space':space,'formula':'100 × sum(n_g ||mean_g−mean||²) / sum(||x−mean||²)','N':456,'cause':'舊敘述中殘留近似值；機器表與獨立平方和核對一致','impact':'數值引用修正；不改低保留／資訊取捨結論'})
    for space,old in [('Collision','24.932pp'),('Location','14.627pp')]:
        v=100*(retention('A-M03-K3',space)-retention('U57-T5-K3',space))
        q=loss[loss.candidate.eq('U57-T5-K3')&loss.reference.eq('A-M03-K3')&loss.evaluation_space.eq(space)]
        assert np.isclose(v,float(q.loss_pp.iloc[0]),atol=1e-9)
        rows.append({'indicator':'T5 K3 loss '+space,'conflicting_narrative':old,'verified_value':v,'unit':'pp','source':'information_loss_comparison.csv','space':space,'formula':'100 × (reference BSS/TSS − candidate BSS/TSS), same K3','N':456,'cause':'舊敘述中殘留近似值；機器表與獨立平方和核對一致','impact':'數值引用修正；不改重大碰撞／地點資訊損失結論'})
    report=ROOT/'report/taipei-clustering-design-reassessment-completion.md'
    save('unit57_numerical_errata.json',{'entries':rows,'historical_report':report.relative_to(ROOT).as_posix(),'historical_report_sha256':sha(report),'report_left_unchanged':True,'array_sha256':sha(U57/'common_evaluation_arrays.npz'),'matrix_sha256':sha(U57/'information_retention_matrix.csv'),'loss_sha256':sha(U57/'information_loss_comparison.csv'),'source_scale':'456 matched villages; U57 primary fixed raw evaluation spaces','refits':0,'original_conclusions_changed':False})
    text='# Unit5.7 Completion Report Errata — 2026-12-01\n\n原報告保持；此為版本化引用勘誤。獨立由固定共同矩陣、原labels及另一式平方和核對，fit=0。\n\n|指標|舊敘述|核對值|單位|\n|---|---|---|---|\n'+''.join(f"|{r['indicator']}|{r['conflicting_narrative']}|{r['verified_value']:.9f}|{r['unit']}|\n" for r in rows)+'\n原因為舊敘述近似值未同步，非機器表計算錯誤。樣本、尺度、K與方法相同，不改原推薦與限制。其他引用應以完整機器表為準。\n'
    (OUT/'unit57_completion_report_errata.md').write_text(text,encoding='utf-8')
if __name__=='__main__':run()
