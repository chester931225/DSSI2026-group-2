"""Versioned final interpretation and required sixteen tables; no estimation."""
import re,sys,shutil
import numpy as np,pandas as pd,nbformat
from chapter6_batch_control import *
from chapter6_batch_delivery import asset,notebook,LABEL,T5,C4
from chapter6_batch_models import load_model,model_path

REPORTS={'6.3':'taipei-accident-composition-conditional-association-completion.md',
 '6.4':'taipei-accident-burden-conditional-association-completion.md',
 '6.5':'taipei-spatial-inference-robustness-analysis-completion.md'}
INTEGRATED='taipei-chapter6-association-batch-completion.md'
def fmt(x):
    if x is None or isinstance(x,float) and not np.isfinite(x):return 'NA'
    if isinstance(x,(list,dict)):return str(x).replace('|','／').replace('\n',' ')
    if isinstance(x,(float,np.floating)):return f'{x:.6g}'
    return str(x).replace('|','／').replace('\n',' ')
def md(d):
    return '| '+' | '.join(map(str,d.columns))+' |\n| '+' | '.join(['---']*len(d.columns))+' |\n'+'\n'.join('| '+' | '.join(fmt(v) for v in r)+' |' for r in d.itertuples(index=False,name=None))+'\n'
def effects(mid):return pd.read_csv(model_path(mid).with_name(mid+'_effects.csv'))
def val(mid,var,component=None):
    e=effects(mid);e=e[(e.variable==var)&(e.component.isna() if component is None else e.component==component)];assert len(e)==1;return float(e.iloc[0].AME)
def collect():
    states=[]
    for u in ['63','64','65']:states+=read(OUT/f'unit{u}_model_status.json')
    state={m['model_id']:m for m in states};e=pd.concat([pd.read_csv(asset(u)/'effect_estimates.csv') for u in ['6.3','6.4','6.5']],ignore_index=True)
    return state,e
def stage_history():
    folder=OUT/'gate_history';folder.mkdir(exist_ok=True)
    for unit in ['6.3','6.4']:
        f=asset(unit)
        for source,name in [(f/'delivery_manifest.json',f'unit{unit}_manifest_at_gate.json'),(ROOT/'finding'/f'{DIRS[unit]}.ipynb',f'unit{unit}_notebook_at_gate.ipynb')]:
            p=folder/name
            if not p.exists():p.write_bytes(source.read_bytes())
    write(OUT/'display_and_IO_errata.json',{'estimates_refitted':0,'original_helper_changed':False,
        'primary_display_fix':'Approved primary_models entries are dictionaries. Initial figure selection compared model_id to dictionaries and produced empty primary panels; now explicitly extract7 IDs and assert15 effect rows. Final panels redrawn from saved estimates.',
        'first_covariance_entrypoint':'Stopped before any covariance operation on same ID-type mismatch; corrected before63-position registry ran',
        'IO_lock':'Preoptimizer ledger replace for S2-T5 failed once; pending row archived, optimizer not invoked until successful ledger persistence. Bounded IO-only retries added, no ACL changes.',
        'synthetic_history':'Original8 post-fit reporting failures retained; explicit additional8 used. Same-step Decimal nonfit audit resolves weighted-T5 float64 central-difference cancellation without relaxed tolerance.'})

def required_tables():
    state,e=collect();f=OUT/'integrated_tables';f.mkdir(exist_ok=True);tables=[]
    led=read(OUT/'fit_attempt_ledger.json');cov=read(OUT/'covariance_operation_ledger.json');mor=pd.read_csv(OUT/'residual_Moran_44.csv')
    budgets=[]
    for unit,cap in [('6.3',32),('6.4',12),('6.5',127)]:
        z=[r for r in led if r['budget']=='core' and r['specification']['unit']==unit]
        budgets.append({'scope':'Core '+unit,'cap':cap,'attempts':len(z),'qualified':sum(r['status']=='completed' for r in z),'failed_or_blocked':sum(r['status']!='completed' for r in z)})
    budgets += [{'scope':'Topology separate','cap':4,'attempts':3,'qualified':3,'failed_or_blocked':0},
      {'scope':'Synthetic original','cap':8,'attempts':8,'qualified':0,'failed_or_blocked':8},
      {'scope':'Synthetic extra explicitly authorized','cap':8,'attempts':8,'qualified':8,'failed_or_blocked':0},
      {'scope':'Covariance positions','cap':63,'attempts':63,'qualified':sum(r.get('numerical_valid',False) for r in cov),'failed_or_blocked':sum(not r.get('numerical_valid',False) for r in cov)},
      {'scope':'Moran positions','cap':44,'attempts':44,'qualified':int(mor.I.notna().sum()),'failed_or_blocked':int(mor.I.isna().sum())}]
    tables.append(('Budget reconciliation',pd.DataFrame(budgets)))
    tables.append(('Seven primary models and actual samples',pd.DataFrame([{'model_id':mid,'N':state[mid]['N'],'q':state[mid]['parameters'],'rank_X':state[mid]['design_rank'],'outcome_mean':state[mid]['outcome_mean'],
      'point_qualified':state[mid]['diagnostics']['finite_reliable_point'],'score_per_weight':state[mid]['diagnostics']['score_max_per_weight'],'formal_inference':False} for mid in primary_ids()])))
    cols=['model_id','variable','increment','component','N','AME','finite_reliable_point']
    tables.append(('Primary proportion AMEs (pp, equal village)',e[e.model_id.isin(primary_ids()[:3])&e.variable.isin(['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio'])][cols]))
    tables.append(('Complete T5 age AMEs (five components, pp)',e[(e.model_id=='M-T5-S3-E')&e.variable.isin(['elderly_ratio','children_ratio'])][cols]))
    tables.append(('Complete C4 supplementary AMEs (all components, pp)',e[(e.model_id=='M-C4-S3-E')&e.variable.isin(['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio'])][cols]))
    top=e[e.model_id.isin(['F-intersection_ratio-S3-E','EXT-I2-intersection','EXT-I3-intersection','EXT-I2-JU-intersection'])&e.variable.isin(['osm_road_density','osm_major_road_ratio','osm_junction_nodes_per_road_km','osm_junction_node_density','osm_junction_nodes_per_road_km_JU_sensitivity'])]
    tables.append(('Topology same456 comparison; point only',top[cols]))
    burden=e[e.model_id.isin(primary_ids()[4:])&e.variable.isin(['population_density','elderly_ratio','children_ratio','osm_road_density','osm_major_road_ratio'])].copy()
    burden=burden.rename(columns={'CMR':'optimizer_endpoint_CMR_DIAGNOSTIC_ONLY','AME':'optimizer_endpoint_AME_DIAGNOSTIC_ONLY'});burden['accepted_CMR']=np.nan
    tables.append(('Primary burden endpoints failed qualification; no accepted CMR',burden[['model_id','variable','N','finite_reliable_point','accepted_CMR','optimizer_endpoint_CMR_DIAGNOSTIC_ONLY','optimizer_endpoint_AME_DIAGNOSTIC_ONLY']]))
    rows=[]
    for mid in ['P-N-freeA-S3','P-J-freeA-S3','P-N-areaTime-S3','P-J-validN-S3','P-N-freeA-S2','P-J-freeA-S2']:
        m=state[mid];z=e[(e.model_id==mid)&(e.variable=='log_fixed_area')]
        rows.append({'model_id':mid,'N':m['N'],'outcome_mean':m['outcome_mean'],'offset':m['offset'],'free_area':m['free_area_term'],
          'point_qualified':m['diagnostics']['finite_reliable_point'],'gamma_endpoint':float(z.iloc[0].beta_increment) if len(z) else None,'gamma_equals1_test':'NA; primary failed / no admissible covariance'})
    tables.append(('Area and valid-N offset contracts; free-area qualifications',pd.DataFrame(rows)))
    tables.append(('Numerical versus substantive covariance qualifications',pd.DataFrame(read(OUT/'substantive_inference_qualification.json'))[['model_id','N','point_qualified','numerical_covariance_qualified','substantive_inference_qualified','formal_SE_CI_p']]))
    tests=pd.read_csv(OUT/'primary11_Wald_Holm.csv');tables.append(('Fixed eleven restrictions and Holm family (NA retained)',tests[['contrast_id','hypothesis','model_id','X','df','numerical_covariance_valid','substantive_inference_qualified','Wald','raw_p','Holm_adjusted_p','family_size']]))
    ranges=pd.read_csv(asset('6.5')/'LODO_descriptive_ranges.csv')
    choose=((ranges.parent=='F-rear_end_ratio-S3-E')&(ranges.variable=='osm_major_road_ratio'))|((ranges.parent=='F-intersection_ratio-S3-E')&ranges.variable.isin(['osm_major_road_ratio','osm_road_density']))|((ranges.parent=='F-pedestrian_collision_ratio-S3-E')&(ranges.variable=='population_density'))|((ranges.parent=='M-T5-S3-E')&ranges.variable.isin(['elderly_ratio','children_ratio']))
    tables.append(('LODO finite deletion ranges, not confidence intervals',ranges[choose].drop(columns='meaning')))
    annual=pd.read_csv(asset('6.5')/'Annual_comparisons.csv');annual=annual[annual.variable.isin(['osm_major_road_ratio','osm_road_density','population_density'])&annual.component.isna()]
    tables.append(('Annual actual models; failed baselines not replaced',annual[['model_id','variable','N','AME','finite_reliable_point','parent_point_qualified','AME_difference']]))
    tables.append(('Sensitivity budgets and qualification (not success confirmations)',pd.read_csv(asset('6.5')/'robustness_budget_qualification.csv')))
    rq=[]
    answers=[('H6-1','major→rear/intersection',f"追撞AME {val('F-rear_end_ratio-S3-E','osm_major_road_ratio'):.4f}pp；路口 {val('F-intersection_ratio-S3-E','osm_major_road_ratio'):.4f}pp／major+10pp",'Qualified descriptive association; no formal inference'),
      ('H6-2','RD→intersection',f"AME {val('F-intersection_ratio-S3-E','osm_road_density'):.4f}pp／RD+5",'Qualified descriptive association; no formal inference'),
      ('H6-3','population density→pedestrian proxy',f"AME {val('F-pedestrian_collision_ratio-S3-E','population_density'):.4f}pp／+10000",'Qualified descriptive association; no formal inference'),
      ('H6-4','two ages→complete T5','完整五類局部AME見表4；各自全4係數限制保持','Full composition point estimates; no global inference'),
      ('H6-5','roads→N/J total','三個主要PPML均未達原分數門檻，不以S2或LODO替代主模型','Blocked main burden conclusion'),
      ('H6-6','population density→concentration','P-N-areaTime-S3未達原分數門檻，沒有合格主要集中效果','Blocked main concentration conclusion')]
    for H,question,answer,status in answers:rq.append({'H':H,'question':question,'actual_answer':answer,'status':status,'causal_claim':False,'formal_p':None})
    tables.append(('Research question evidence and counterevidence',pd.DataFrame(rq)));write(OUT/'research_question_evidence_matrix.json',rq)
    candidates=[{'candidate':'E62-A','assessment':'保留有界條件描述候選','support':'major與追撞正、與路口負；RD與路口正，完整反向結果保留','counterevidence':'拓樸加入後major／RD係數改變，不能解釋為機制或中介；正式推論NA','Finding_approved':False},
       {'candidate':'E62-B','assessment':'保留有界條件描述候選','support':'人口密度與人車代理條件AME為正','counterevidence':'集中主要PPML不合格；同源／共同面積與生態限制保持','Finding_approved':False},
       {'candidate':'E62-C','assessment':'保留完整時間輪廓候選','support':'兩年齡的完整T5 AME與有限年度／刪區／低N反證保存','counterevidence':'局部條件AME不是原四分位端點差；全域推論NA，時間不等於通勤','Finding_approved':False},
       {'candidate':'E62-D','assessment':'主要負擔條件研究仍受阻','support':'原未調整探索保存，部分補充點合格','counterevidence':'主要PPML與多數敏感度未合格，不能宣稱調整後負擔關聯成立','Finding_approved':False}]
    tables.append(('E62-A–D reassessment, no new Finding number',pd.DataFrame(candidates)));write(OUT/'exploratory_finding_candidate_reassessment.json',candidates)
    limitations=[('Numerical estimation','原BFGS與門檻不改；48個真實估計未達資格，不重跑或自動補救'),('Inference','數值PSD不是可靠coverage證明；正式SE／CI／p皆NA'),('Spatial support','1000m有23無鄰居里，Wendland非對角和中位約1.150；207里小於1'),('Fixed city','456固定里不是隨機抽樣；未建立可靠increasing-domain／依賴範圍依據'),('Twelve districts','FE不消除區內相依；cluster矩陣rank不足，不用小G未驗證修正'),('Exposure','人口／面積／道路不是車流、VKT或行人暴露，不作個人風險'),('Composition','T5/C4閉合、未知15不入Other、時段長度不同，參照不是刪類別'),('Burden','J為已知受傷和，Nvalid44211；N／J／J除N衍生相依，主模型不合格'),('Sources','B2受限觀測分區、B3固定快照、MRT2026後期；未新增資料'),('Topology','原Node非實體路口真值；J/L為inclusive道路分母，JU不是上界'),('Robustness','年度／LODO／低N／GEO改變投影或樣本，不是獨立確認或預測CV'),('Reproducibility','ModeA；原固定ZIP／權利依賴與Windows kernel流程保持，FullModeB未驗證')]
    tables.append(('Research and reproducibility limitations',pd.DataFrame(limitations,columns=['dimension','actual_limit'])))
    for i,(title,frame) in enumerate(tables,1):frame.to_csv(f/f'table_{i:02d}.csv',index=False)
    assert len(tables)==16
    return state,e,tables

def report_and_notebook_text(state,e,tables):
    total_good=sum(m['diagnostics']['finite_reliable_point'] for m in state.values());total=len(state)
    major=val('F-rear_end_ratio-S3-E','osm_major_road_ratio');rd=val('F-intersection_ratio-S3-E','osm_road_density');ped=val('F-pedestrian_collision_ratio-S3-E','population_density')
    elder=[val('M-T5-S3-E','elderly_ratio',j) for j in range(5)];child=[val('M-T5-S3-E','children_ratio',j) for j in range(5)]
    ir=val('EXT-I2-intersection','osm_junction_nodes_per_road_km');newrd=val('EXT-I2-intersection','osm_road_density');newmajor=val('EXT-I2-intersection','osm_major_road_ratio');ju=val('EXT-I2-JU-intersection','osm_junction_nodes_per_road_km_JU_sensitivity')
    title='Chapter 6 — Conditional Association, Spatial Inference & Robustness Batch Completion Report'
    overview=f"""# {title}

2026-12-03；繁體中文；Mode A。**已完成授權範圍的估計嘗試、資格審查與交付，整體Yellow；主要負擔效果與正式空間推論仍受阻。保存交付即STOP，不開始Chapter7。**

核心171次、獨立拓樸3次，共174次真實模型估計，{total_good}個符合原數值資格、{total-total_good}個未達原門檻。原8次人工封存錯誤計費保留，依新增授權另8次驗證完成；沒有把失敗當免費重跑。原6H／11比較／7主模型／REG-S3／171＋4上限及原829欄資料保持。

三個主要比例與完整T5數值合格。等里局部AME：RD+5 km/km²對路口比例為{rd:+.4f}pp；major+10pp對追撞為{major:+.4f}pp；人口密度+1萬人/km²對人車代理為{ped:+.4f}pp。這是控制原五X與行政區後的有限期間條件描述，不是因果或個人風險。

高齡比+10pp的完整T5 AME依06–09／09–17／17–19／19–22／22–06為{[round(x,4) for x in elder]}pp；幼年比+5pp為{[round(x,4) for x in child]}pp。均為局部導數乘展示增量，不能當整個分組的實際移轉或通勤目的。

拓樸EXT-I2的J/L+1節點/km對路口比例AME為{ir:+.4f}pp，RD為{newrd:+.4f}pp、major為{newmajor:+.4f}pp；JU/L敏感度為{ju:+.4f}pp。原RD主模型不變；不同點估計不能識別機制、中介或新增獨立驗證。

道路密度對路口AME在2024為+2.1478pp、2025為+2.7815pp；刪一區範圍+2.0859至+3.1948pp。major對追撞刪區範圍+0.5271至+0.8961pp。相對地，高齡比的深夜AME刪區範圍-0.5621至+1.1940pp，12次中只有9次保持主值方向；晚峰也有一次方向改變。不能宣稱完整時間輪廓每個成分均穩定。這些有限範圍不是信賴區間。

三個主要PPML均未通過原score／總權重≤1e-7門檻，未重擬、未換最佳化器、未放寬容許值。其端點只保存診斷，不能當合格CMR、負擔或集中效果；合格S2／年度／刪區規格不替代主模型。數值近似接近門檻也不自動改判Pass。

63個共變異數位置：36實際算式評估、32矩陣數值合法、4個12區cluster秩不足；27個位置因主要PPML不合格受阻。另32份完整Delta算式保存，組成AME閉合的預期秩不足不當成參數矩陣失效、不強制反轉。44個Moran位置中32可作描述、12因父模型不合格為NA；無置換p。未建立足以支持單一固定城市可靠空間漸近推論的實質依據，全部11個正式Wald／SE／CI／p保持NA。Holm仍固定11，內部placeholder1不是實測p或「無關聯」。

正式已驗收進度維持74%。6.3技術成果可對應79%規劃節點；主要負擔與實質推論受阻，**不將83%／88%登錄為無保留研究完成或人工驗收**。新結果學生／教授／全組審查Pending；不核准Finding08或Chapter7/9。

"""
    body=overview
    for i,(name,frame) in enumerate(tables,1):body+=f'## Table {i} — {name}\n\n'+md(frame)+'\n'
    body+="""## 技術與研究解讀

全部模型一個初始值、一次原BFGS或核准OLS解析估計；失敗保留，無結果導向重跑。等里與分母加權目標不同，所有模型的主要AME平均仍等里，另存分母平均。有限變化與全市／區內支持超出數亦已保存；展示增量不代表觀測範圍內的因果介入。

LODO只比較保留樣本的投影；主模型不合格時，不用刪區模型改名補成主研究。年度模型使用真年度B1、重複固定B2/B3，2025零事故里在計數中保留，在自己N0比例中排除；不是912獨立里。原S1–S3的18個資料資格通過，估計資格另列；沒有重跑GIS或補造joint組成。R20只移除明確True10、保留Unknown418。

本輪既有Helper保持原SHA。最初人工封存呼叫端錯誤、加權T5浮點差分取消誤差、Ledger寫入前暫時鎖定及主要模型圖表ID型別修正均留版本紀錄；這些修正未新增真實擬合、未替換數值門檻或研究問題。繪圖曾有字型快取權限提示，使用工作區暫存字型設定；無套件／原環境／ACL／安全變更。

獨立Validator從原source數值、逐列score、跨類別Hessian及covariance／Delta／Moran不同算式核對，未重叫生產Helper當獨立證據。實際驗證總數、Notebook clean kernel／PNG／error與逐檔SHA以最終清冊為準。ModeA本機可核對，FullModeB／跨機器未驗證，原ZIP與來源權利限制保持。

## 交付與人工決策

三份正式Notebook、三份單元報告、本整合報告、3分鐘摘要、50項資格矩陣、全部模型與分母／sample／score／H／完整AME Jacobian、失敗Ledger、原11限制與NA原因、Checkpoint及Manifest一併交付。

下一步是審閱合格比例／組成的實質意義、拓樸有限補充與全部反證，及主要PPML／空間推論的受阻原因。如需修改數值實作或重估，另定方法驗證、停止規則與新預算；本輪不自行補跑。新Finding、Chapter7整合與Chapter9最終交付均未授權。

三共同作者與DA詹明翰／DE謝子詮／PM曾翊涵預定職責保持；Codex協助實作、統計、圖表與核對，不冒充各人實際人工工作。Git只讀，HEAD與stage狀態見最終稽核，cached origin不是即時push證據。學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Chapter 6 association batch with numerical and inference qualifications`。

**最終B27交付即STOP；不是已核准研究結論或全面模型成功。**
"""
    (ROOT/'report'/INTEGRATED).write_text(body,encoding='utf8')
    for unit in ['6.3','6.4','6.5']:
        mids=[mid for mid,m in state.items() if m['unit']==unit];good=sum(state[mid]['diagnostics']['finite_reliable_point'] for mid in mids)
        intro={'6.3':f'32核心＋3拓樸均數值合格；RD對路口AME{rd:+.4f}pp、major對追撞{major:+.4f}pp、人口密度對人車代理{ped:+.4f}pp。完整T5高齡／幼年各五類保持；拓樸IR AME{ir:+.4f}pp。SE／CI／p因Unit6.5實質推論資格不足保留NA。',
           '6.4':'12次中5次合格、7次未達門檻，三個主要PPML均未合格。原量、area/time／valid-N offset及自由γ契約保持；端點CMR只供診斷，不能當主要研究結果。S2等補充合格不替代原REG-S3。NB2暫緩，沒有重跑。',
           '6.5':'127敏感度均依原ID嘗試，86合格、41未合格。63cov位置、44Moran位置及固定11限制完整保留。32cov數值合法、4cluster秩不足、27父模型受阻；實質推論皆未有足夠支持。全部正式檢定NA，不解讀為無關聯。'}[unit]
        selected={'6.3':[2,3,4,5],'6.4':[1,6,7],'6.5':[8,9,10,11,12,13,14,15]}[unit]
        text=f'# Unit {unit} — {DIRS[unit]} Completion Report\n\n2026-12-03；繁體中文；Mode A。**技術範圍交付，研究資格逐項揭露；最終B27後STOP。**\n\n{intro}\n\n實際{len(mids)}次估計，{good}數值合格、{len(mids)-good}未合格；未將已完成嘗試冒充方法成功。原數值容許值、一次BFGS／解析OLS、分母與無免費重跑政策保持。\n\n'
        for j in selected:text+=f'## Table {j+1} — {tables[j][0]}\n\n'+md(tables[j][1])+'\n'
        text+=f'\n[正式Notebook](../finding/{DIRS[unit]}.ipynb)／[整合報告]({INTEGRATED})。全參數、完整分子分母／sample順序、score、Hessian、原量綱轉換、AME Jacobian、有限變化支持旗標與失敗紀錄見`finding/assets/taipei_chapter6_association_execution/`。\n\n正式進度74%保持，新Finding與學生／教授／全組驗收Pending；Codex無Git寫入，學生自行VS Code提交。ModeA本機，FullModeB未驗證；來源時點、共同分母、缺交通暴露及生態解讀限制不解除。\n'
        (ROOT/'report'/REPORTS[unit]).write_text(text,encoding='utf8');(asset(unit)/f'unit{unit.replace(".","")}_completion_report.md').write_text(text,encoding='utf8')
    short=f"""# Chapter 6 — 3分鐘研究摘要

本輪以臺北市456里、2024–2025原觀測紀錄，檢視都市環境與事故組成的條件關聯，分群仍保留為補充描述。控制五項核心X與行政區後，道路密度每增加5 km/km²，路口事故比例的等里局部AME為{rd:+.2f}個百分點；主要道路比例增加10個百分點，追撞比例為{major:+.2f}個百分點；人口密度每增加1萬人/km²，人車碰撞代理比例為{ped:+.2f}個百分點。這些是局部條件描述，不是個人風險或因果效果。

完整時間輪廓也有差別。高齡比增加10個百分點，晨間06–09約{elder[0]:+.2f}pp、日間09–17約{elder[1]:+.2f}pp、深夜約{elder[4]:+.2f}pp；幼年比增加5個百分點，晨間約{child[0]:+.2f}pp、晚峰約{child[2]:+.2f}pp、深夜約{child[4]:+.2f}pp。五類完整保存，各X的五類AME和為0，不能只取最明顯時段命名為通勤。

新道路拓樸作有限補充：每公里普通交會Node增加1，路口比例AME約{ir:+.2f}pp；加入後原RD AME約{newrd:+.2f}pp、major約{newmajor:+.2f}pp。JU定義敏感度約{ju:+.2f}pp。Node不是實體路口真值，係數改變不能證明中介或事故機制。

年度與刪區也不能一概稱穩健。道路密度對路口的AME，2024約+2.15pp、2025約+2.78pp，刪一區約+2.09至+3.19pp；但高齡比的深夜AME刪區範圍約-0.56至+1.19pp，方向會變。有限範圍不是信賴區間。

結果有兩個關鍵受阻。第一，三個主要負擔PPML均未達原數值門檻，不能報主要負擔或集中效果；合格補充模型不替換主模型。第二，空間矩陣的數值合法性不足以建立單一固定城市可靠的漸近推論。雖然32個候選共變異數通過數值檢查，正式SE、CI、p與11項Holm實值仍為NA；這不等於沒有關聯。有限刪區、年度、低分母、空間配對與R20反證均保存，且逐項標示估計資格。

全批174次真實模型嘗試，{total_good}合格、{total-total_good}未合格。沒有重跑失敗模型、改原假說、換頻寬找顯著性或新增Finding。正式已驗收進度保持74%。下一步先人工審閱條件組成線索、拓樸限制、主要負擔與空間推論受阻原因；如需重估須另定方法與預算。本批交付後STOP，不自行進入Chapter7。
"""
    (OUT/'chapter6_three_minute_summary.md').write_text(short,encoding='utf8');(ROOT/'report/taipei-chapter6-three-minute-summary.md').write_text(short,encoding='utf8')
    notes={
      '01-primary-scalar-AME.png':f'路口RD AME {rd:+.4f}pp、追撞major {major:+.4f}pp、人車代理人口密度 {ped:+.4f}pp。主三比例全部N456，原五X及區FE；正式推論NA。',
      '05-T5-full-AME.png':f'高齡+10pp完整向量{[round(x,3) for x in elder]}pp；幼年+5pp為{[round(x,3) for x in child]}pp；不是原四分位差。',
      '10-topology-supplement.png':f'原路口RD AME {rd:+.4f}pp；EXT-I2 RD {newrd:+.4f}pp、IR {ir:+.4f}pp、major {newmajor:+.4f}pp；同456里，不作機制辨識。',
      '01-primary-CMR.png':'主要三PPML均未達原1e-7分數門檻。灰叉只顯示失敗最佳化端點，不是合格研究效果；沒有CI／p。',
      '02-primary-absolute-AME.png':'主要三PPML均未達原分數門檻，所有灰叉僅數值診斷，不供絕對效果結論。',
      '01-spatial-support.png':'1000m有23里無其他代表點；鄰居中位11而Wendland非對角和中位約1.150，207里小於1。沒有因效果換頻寬。',
      '06-Moran-four-W.png':'32項描述值可用，12個負擔位置因父模型不合格為NA。Queen與其他W是原固定圖，不增加鄰接消除孤立點；無置換p。',
      '15-fixed11-inference-status.png':'全部11位置保留；PC05／06各df4；Wald／SE／CI／p／Holm實測值皆NA，內部placeholder1不是資料結果。'}
    for unit in ['6.3','6.4','6.5']:
        notebook(unit,notes)
        path=ROOT/'finding'/f'{DIRS[unit]}.ipynb';n=nbformat.read(path,as_version=4)
        n.cells[0].source=n.cells[0].source.replace('- Main Findings and Takeaways:', '- Main Findings and Takeaways: '+({'6.3':f'RD→路口{rd:+.4f}pp；major→追撞{major:+.4f}pp；人口密度→人車代理{ped:+.4f}pp。','6.4':'主要三PPML未達原數值門檻，12次中5合格、7未合格；不當主效果結論。','6.5':'127次敏感度86合格、41未合格；32cov數值合法，正式11項推論皆NA。'}[unit]))
        n.cells.append(nbformat.v4.new_markdown_cell('## 最終批次資格更新（B27交付範圍）\n'+intro+'\n\n完整資格以本批整合報告及50項驗收矩陣為準。原階段Green／Yellow只表示當時技術閘門，未核准人工研究結論。最終交付即STOP。'))
        if unit in ['6.3','6.5']:
            n.cells.append(nbformat.v4.new_markdown_cell('## 年度與刪區的實際反證\nRD對路口AME：2024 +2.1478pp、2025 +2.7815pp，刪區範圍+2.0859至+3.1948pp。高齡比的深夜AME刪區範圍-0.5621至+1.1940pp，12次中9次與主值同方向；晚峰有一次反向。不能宣稱完整輪廓所有成分皆穩定；範圍不是CI。'))
        nbformat.write(n,path)
    checkpoint('B25','Sixteen required tables, four reports, actual-effect three-minute summary and final notebook qualifications prepared',completed_units=['6.3','6.4','6.5 execution scope; substantive limitations retained'])
    print('Integrated reports16tables and final notebook text written; no fits')

def run():
    stage_history();state,e,tables=required_tables();report_and_notebook_text(state,e,tables)
if __name__=='__main__':run()
