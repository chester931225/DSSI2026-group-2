"""Build review notebooks without fitting or repeating completed research."""
import ast,json,sys
import nbformat as nb
import pandas as pd
from unit58_control import ROOT,OUT,DATA,U57,read,save,sha
AUTHORS='詹明翰、謝子詮、曾翊涵；Codex協助程式／稽核，個別人工貢獻待確認'
REL=OUT.relative_to(ROOT).as_posix()
def md(t):return nb.v4.new_markdown_cell(t)
def code(t):ast.parse(t);return nb.v4.new_code_cell(t)
def notebook(cells,path):
    n=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'},'language_info':{'name':'python','version':'3.12.2'}});nb.write(n,ROOT/path)
def init():
    return """from pathlib import Path
import sys,json,hashlib
import numpy as np,pandas as pd
from IPython.display import display,Image,Markdown
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').is_file() and (p/'templates').is_dir())
sys.path.insert(0,str(ROOT/'finding'));sys.path.insert(0,str(ROOT/'data/code'))
from unit58_association_preparation import csv
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def pinned(relative,expected):
    path=ROOT/relative
    assert digest(path)==expected,relative
    return path
pd.set_option('display.max_rows',None)
pd.set_option('display.max_columns',20)
"""
def summarycode():
    return """# 全部使用欄位；年度／ID／旗標依意義列為類別，百分比分母為全部非缺失。
def summaries(frame,schema):
    categorical=[c['name'] for c in schema['columns'] if c.get('analytical_role') in ['identifier','metadata'] or c['name']=='year' or str(frame[c['name']].dtype) in ['boolean','string']]
    numeric=[n for n in frame if n not in categorical]
    q=frame[numeric].astype(float).describe(percentiles=[.25,.5,.75]).T.rename(columns={'count':'N','25%':'Q1','50%':'median','75%':'Q3','std':'SD_ddof1'})
    q['missing_N']=frame[numeric].isna().sum()
    display(q)
    rows=[]
    for n in categorical:
        s=frame[n];N=int(s.notna().sum())
        for k,v in s.value_counts(dropna=True).head(10).items():rows.append({'variable':n,'category':str(k),'count':int(v),'percent_all_valid':100*v/N,'valid_N':N,'missing_N':int(s.isna().sum())})
    display(pd.DataFrame(rows))
    return {'numeric_variables':len(numeric),'categorical_variables':len(categorical),'all_columns':len(frame.columns)}
"""
def build():
    paths={p:f'data/processed/association/taipei_association_{p}.csv' for p in ['pooled','annual']}
    hashes={p:sha(ROOT/v) for p,v in paths.items()};schemahash={p:sha(DATA/f'taipei_association_{p}_schema.json') for p in paths}
    cells=[md('# Background\n\n- **Author**: '+AUTHORS+'\n- **Created At**: 2026-12-01\n- **Research Motivation and Context (why are we interested in the findings?)：**\n  依Unit5.8明示採F+方向，完整保留原變數，稽核原始量與方法可行性，為待授權的6.1設計提供可審查資料。\n- **Main Findings and Takeaways：**\n  Pooled456×829、Annual912×829；原494欄union完整保留，共833唯一既有欄union；實質新增／刪除0。四勘誤獨立核對。比例／計數API可用，完整組成等里估計與空間HAC仍待驗證。\n- **Future Direction：**\n  人工審閱後另授權Unit6.1；本Notebook不執行相關、VIF、真實研究迴歸或分群。Findings05／06僅原模型有條件採用。'),md('# Load packages here'),code(init()),md('# Load input data here and please finish all the data manipulation here.\n\n所有觀測資料只讀新processed資料，沒有全域complete-case或低N排除。audit JSON／CSV為前序或本單元證據表，並非額外模型資料。完整處理在data/code。先顯示兩表實際前十筆。')]
    inputcode=f"PATHS={paths!r}\nEXPECTED={hashes!r}\nSCHEMA_SHA={schemahash!r}\nframes={{}};schemas={{}}\nfor period,relative in PATHS.items():\n    sp=f'data/processed/association/taipei_association_{{period}}_schema.json'\n    schema=json.loads(pinned(sp,SCHEMA_SHA[period]).read_text(encoding='utf-8'))\n    frames[period]=csv(pinned(relative,EXPECTED[period]),schema);schemas[period]=schema\n    print(period,frames[period].shape,'actual first ten rows')\n    display(frames[period].head(10))\n"
    cells += [code(inputcode),md('## Summary statistics for every variable used\n\n固定有限母體；SD ddof1、linear quantile，未知不補0。所有數值／類別欄均列出，沒有以效果篩選。'),code(summarycode()+"\nfor period,frame in frames.items():\n    print(period);print(summaries(frame,schemas[period]))"),md('### The actual analysis starts below\n\n以下只有架構、資料契約、描述性缺口及人工API可行性成果審查；推論方法與Chapter6未核准。')]
    # Final delivery/checkpoint/manifests and execution receipts are deliberately not notebook inputs.
    evidence=['unit58_student_approval.json','unit57_final_student_review.json','research_framework_revision_3_0.json','research_question_crosswalk.csv','research_title_proposals.json','research_track_role_amendment.json','dataset_role_amendment.json','research_finding_05_approved.json','research_finding_06_approved.json','unit57_numerical_errata.json','variable_preservation_summary.json','association_source_suitability_registry.json','accident_denominator_registry.csv','population_measurement_contract.json','road_network_measurement_contract.json','accident_burden_measurement_contract.json','composition_closure_audit.json','shared_denominator_registry.json','offset_readiness_registry.json','pooled_annual_reconciliation.json','chapter3_eda_coverage_audit.json','chapter3_supplementary_descriptive_evidence.json','chapter6_method_feasibility_registry.json','spatial_method_feasibility.json','synthetic_method_smoke_tests.json','research_roadmap_revision_3_0.json','chapter6_hypothesis_candidates.json','chapter6_model_specification_candidates.json','unit58_independent_verification.json','unit58_synthetic_contract_tests.json','unit58_negative_authorization_tests.json','missing_research_inputs.json','figure_manifest.json']
    bindings={REL+'/'+n:sha(OUT/n) for n in evidence}
    cells.append(code(f"EVIDENCE_SHA={bindings!r}\nASSET=ROOT/{REL!r}\ndef evidence(name):\n    relative={REL!r}+'/'+name\n    p=pinned(relative,EVIDENCE_SHA[relative])\n    return pd.read_csv(p,encoding='utf-8-sig') if name.endswith('.csv') else json.loads(p.read_text(encoding='utf-8'))\ndef show(name,key=None):\n    x=evidence(name)\n    if key is not None:x=x[key]\n    display(x if isinstance(x,pd.DataFrame) else pd.DataFrame(x) if isinstance(x,list) and x and isinstance(x[0],dict) else x)\nFIGURES=evidence('figure_manifest.json')['figures']\ndef figure(file):\n    entry=next(f for f in FIGURES if f['path'].endswith('/'+file))\n    display(Image(filename=str(pinned(entry['path'],entry['sha256']))))\n"))
    sections=[
      ('Student Authorization','方向F+、05/06有條件採用與方法／執行核准分開。',"show('unit58_student_approval.json')",[]),
      ('Unit 5.7 Final Review','技術接受；原報告、模型、Pending歷史保持。',"show('unit57_final_student_review.json')",[]),
      ('Research Framework Revision 3.0','已核准方向，完整研究方法尚待學生審查。',"show('research_framework_revision_3_0.json')",['01-framework.png']),
      ('Track A and Track B','TrackB不依clusterID；兩軌同來源，不是獨立驗證。',"show('research_track_role_amendment.json');show('dataset_role_amendment.json')",['03-roles.png']),
      ('Research Question Crosswalk','原RQ逐字保留；新編號及題目都屬候選。原RQ3歷史not_yet_analyzed不是目前狀態，5.2–5.6已有描述比較。',"show('research_question_crosswalk.csv');show('research_title_proposals.json')",['02-RQ.png']),
      ('Research Findings Registration','01–04原核准內容完整保留；05/06原模型限定採用，U57候選未編號／未核准。',"display([{k:evidence(f'research_finding_{i:02d}_approved.json')[k] for k in ['finding_id','title','student_approved','scope','qualifications','teacher_whole_team_acceptance']} for i in [5,6]])",['14-findings-roadmap.png']),
      ('Unit 5.7 Numerical Errata','同456里與固定空間，另一式SS核對；只修正版本化引用，不覆寫原報告。',"show('unit57_numerical_errata.json','entries')",[]),
      ('Full Variable Inventory','833個跨期唯一既有欄全部實體整合；原source supplementary、joint conditional、GMM及labels精確參照保留，模型納入全部未核准。',"show('variable_preservation_summary.json')",['04-preservation.png']),
      ('Source Suitability','觀測、發布、包裝、取得日不混同；原來源權利與ModeA依賴保持。',"show('association_source_suitability_registry.json','sources')",['05-periods.png']),
      ('Accident Numerator and Denominator Audit','各比例0≤T≤N，N0保留NA。原S0共44212，受傷有效44211；不是官方唯一事故ID。',"show('accident_denominator_registry.csv')",['07-denominators.png']),
      ('Population Measurement Audit','12／24月人口存量平均；年齡分子分母為person-month stocks，同期和之比。',"show('population_measurement_contract.json')",[]),
      ('Road Network Measurement Audit','保留原道路L、majorL與固定A；零major保留，OSM不是速度／流量。',"show('road_network_measurement_contract.json')",[]),
      ('Accident Burden Measurement Audit','J/Nvalid不同於J/N；N/(tA)是面積集中，不是暴露風險。死亡口徑不能相加。',"show('accident_burden_measurement_contract.json')",[]),
      ('Composition Closure','T5/T24/C4/TC20及其他5家族閉合。TC20時間邊際與T5有效分母不同，不能強迫一致。',"show('composition_closure_audit.json','families')",['11-count-ratio.png']),
      ('Common Denominator Audit','只記數學結構，沒有算真實B與A/C相關。',"show('shared_denominator_registry.json','groups')",['10-shared-denominator.png']),
      ('Variable Scale and Offset Readiness','分母正值資格核對；log0不可用。沒有選offset或假定單位係數適當。',"show('offset_readiness_registry.json','candidates')",[]),
      ('Association Pooled Data Layer','固定456里；S0；原始量與品質全部保留，無label依賴。',"print(frames['pooled'].shape);assert len(frames['pooled'])==456;assert frames['pooled'].village_id.is_unique",['12-integration.png']),
      ('Association Annual Data Layer','912里年；2025零事故里保留；固定B2/B3重複不代表年度觀測。',"print(frames['annual'].shape);assert not frames['annual'].duplicated(['village_id','year']).any();display(frames['annual'].loc[frames['annual'].observed_accident_count.eq(0),['village_id','year','standard_village_name','observed_accident_count','morning_peak_ratio']])",[]),
      ('Data Quality and Reconciliation','比率採加總分子／分母，未平均年度比率；路寬三里NA保留。',"show('pooled_annual_reconciliation.json','measurements')",['06-completeness.png']),
      ('Chapter 3 Supplementary Evidence','優先沿原23圖與U57完整曲線；新補十二區24h兩種權重與Other原碼，不增加環境關聯分析。',"show('chapter3_supplementary_descriptive_evidence.json')",['08-Other.png','09-district-hourly.png','04-hourly-original.png','08-T5-profiles.png','10-C4-profiles.png','05-joint-original.png']),
      ('Statistical Method Feasibility','10次人工資料fit，不是實際研究；頻數／變異數／trials權重與等里估計不可互換。',"show('chapter6_method_feasibility_registry.json','methods');show('synthetic_method_smoke_tests.json','tests')",['13-methods.png']),
      ('Spatial Method Feasibility','原Queen三孤里／四分量；Queen-like／KNN4／KNN8已連通。沒有新搜尋距離門檻，12區推論仍待決。',"show('spatial_method_feasibility.json')",[]),
      ('Research Roadmap','68%僅新版建議權重0–5合計，不是時間、評分或最終人工驗收。',"show('research_roadmap_revision_3_0.json','chapters')",[]),
      ('Chapter 6 Pending Decisions','H6源自既有探索，未獨立預註冊；方向、方程、p-family與6.1執行皆未核准。',"show('chapter6_hypothesis_candidates.json','candidates');show('chapter6_model_specification_candidates.json')",[]),
      ('Independent Verification','獨立Validator重讀source flags／saved S0，另一式重建數值；不是重新呼叫處理Helper。',"show('unit58_independent_verification.json','checks');show('unit58_synthetic_contract_tests.json','cases');show('unit58_negative_authorization_tests.json','cases')",[]),
      ('Limitations','原固定ZIP／來源權利／歷史界差、B2未知、B3晚期快照、設籍非暴露及有限事故N不因新資料層而消失。FullModeB及跨機器未驗證。',"show('missing_research_inputs.json')",[]),
      ('Human Review Handoff','F+方向與05/06限定採用已登錄；題目、完整Rev3方法、H6、推論／空間／多重比較與6.1執行待人工決策。\n\n**STOP：沒有授權Unit6.1或Chapter6，沒有Git寫入。**',"assert not evidence('unit58_student_approval.json')['unit61_execution_authorized'];print('STOP; new authorization required for Unit6.1')",[])
    ]
    for i,(title,prose,src,imgs) in enumerate(sections,1):
        cells.extend([md(f'## {i}. {title}\n\n{prose}'),code(src+'\n'+''.join(f"figure({n!r})\n" for n in imgs))])
    notebook(cells,'finding/taipei_research_framework_transition_pre_association_audit.ipynb')
    save('notebook_input_bindings.json',{'data_paths':paths,'data_expected_sha256':hashes,'schema_expected_sha256':schemahash,'evidence_expected_sha256':bindings,'no_fit_or_network_or_GIS':True,'synthetic_API_tests_not_repeated':True})
    processing=[md('# README\n\n- **Author**: '+AUTHORS+'\n- **Created At**: 2026-12-01\n- **Last Modified At**: 2026-12-01\n\n## What does this file do?\n\n從原Final S0按里／年一對一identity接既有U57分布與日曆。原始定義、NA、0、品質與固定快照保留；不選模、不建新實質變數。\n\n## What does this file take?\n\n原Final annual／pooled及schema、Feature Registry、U57 counts與calendar；下方精確path／SHA。上游五十來源沿原Registry expected核對。\n\n## What does this file output?\n\n兩份association CSV、各schema、variable registry及data manifest，皆在data/processed/association。文件：各CSV同名_documentation.ipynb。role=analysis preparation，非train/test；模型未授權。\n\n正式建置已由本Helper執行；乾淨review從原輸入完整重建至記憶體，比對現有saved bytes與值，不覆寫既有成果。需要建立於空的新namespace時，明示呼叫prepare(write_outputs=True)；寫入原檔會被拒絕。'),code(init())]
    sources=read(DATA/'taipei_association_data_manifest.json')['source_inputs']
    processing.append(code(f"SOURCE_EXPECTED={sources!r}\nfor relative,expected in SOURCE_EXPECTED.items():pinned(relative,expected)\ndisplay(pd.DataFrame([{{'path':p,'sha256':h}} for p,h in SOURCE_EXPECTED.items()]))"))
    processing.append(code("from unit58_association_preparation import prepare\nreconstructed,_=prepare(write_outputs=False)\nprint({k:v.shape for k,v in reconstructed.items()})"))
    processing.append(code(inputcode+"\nfor period in frames:\n    pd.testing.assert_frame_equal(reconstructed[period],frames[period],check_dtype=False,rtol=1e-13)\n    print(period,'source-to-saved-file read-back equality confirmed')"))
    processing.append(md('來源皆保持；saved schemas記錄每欄精確來源／單位／缺失／keys，metadata enrichment只補原U57及GMM脈絡。全部舊檔hash另由獨立Validator核對。無套件／安全／Git設定變更。'))
    notebook(processing,'data/code/prepare_taipei_association_datasets.ipynb')
    for period,path in paths.items():
        cells=[md('# Data Description\n\n- Author: '+AUTHORS+'\n- Date first created: 20261201\n- Background: 原始連續事故與都市環境的分析前準備；尚未核准模型。\n- Unit of observation: '+('固定里，456列' if period=='pooled' else '固定里－年，912列')+'\n- Sample period: 2024–2025；固定S0。\n- Known issues: B2/B3固定快照、MRT2026、人口非暴露、事故來源與各分母；NA不補0、無事故里保留。\n- Definition for each variable: 下方完整schema逐829欄；原始來源與單位不變。\n- Data path: `'+path+'`\n- Source data: 原Final '+period+'、U57 counts／calendar，精確來源見schema及input SHA表。\n- Processing code: `data/code/prepare_taipei_association_datasets.ipynb`／unit58_association_preparation.py／unit58_metadata_enrichment.py\n- Role: analysis preparation；非train/test。\n- Verification status: 下方saved-file重開與鍵／分子分母核對。\n- SHA-256: `'+hashes[period]+'`\n- Downstream analysis input: `'+path+'`'),code(init()),md('## Change for Your Own Data\n\n本文件已綁定精確版本，不選glob或最新檔。'),code(f"PATH={path!r}\nEXPECTED={hashes[period]!r}\nSP='data/processed/association/taipei_association_{period}_schema.json'\nschema=json.loads(pinned(SP,{schemahash[period]!r}).read_text(encoding='utf-8'))\ndf=csv(pinned(PATH,EXPECTED),schema)\ndisplay(pd.DataFrame([{{k:c.get(k) for k in ['name','definition','unit','dtype','association_source_path','association_source_column','model_inclusion_approved']}} for c in schema['columns']]))"),md('## Summary'),code("print(df.shape);display(pd.DataFrame([{'path':p,'sha256':h} for p,h in schema['source_inputs'].items()]))"),md('### Sample'),code('display(df.head(10))'),md('### Summary Stats'),code(summarycode()+"\nprint(summaries(df,schema))"),md('### Assertions'),code(f"assert len(df)=={456 if period=='pooled' else 912}\nassert list(df)==[c['name'] for c in schema['columns']]\nassert not df.duplicated({['village_id'] if period=='pooled' else ['village_id','year']!r}).any()\nassert df.specification.eq('S0').all()\nfor n in df:\n    if n.endswith('_ratio') and n.removesuffix('_ratio')+'_numerator' in df:\n        stem=n.removesuffix('_ratio');N=df[stem+'_denominator'];T=df[stem+'_numerator']\n        assert ((T>=0)&(T<=N)).all()\n        assert np.allclose(df[n].to_numpy(float), (T/N.where(N>0)).to_numpy(float),equal_nan=True)\nassert digest(ROOT/PATH)==EXPECTED\nprint('Saved file, keys, schema, scales and raw ratio contracts confirmed; no model approval.')")]
        # The JSON metadata files have this exact beside-data document as shared documentation.
        if period=='pooled':
            meta={f'data/processed/association/{n}':sha(DATA/n) for n in ['taipei_association_variable_registry.json','taipei_association_data_manifest.json']}
            cells.extend([md('### Associated metadata files\n\n兩schema分別於兩資料文件核對；registry與data manifest於此獨立重開，並非模型規格核准。'),code(f"METADATA_SHA={meta!r}\nfor relative,expected in METADATA_SHA.items():\n    obj=json.loads(pinned(relative,expected).read_text(encoding='utf-8'))\n    print(relative,list(obj))\n    if 'outputs' in obj:\n        for rec in obj['outputs']:assert digest(ROOT/rec['path'])==rec['sha256']\n    if 'datasets' in obj:\n        for rec in obj['datasets'].values():assert rec['rows'] in [456,912]\n")])
        notebook(cells,f'data/processed/association/taipei_association_{period}_documentation.ipynb')
    print('Built formal analysis, processing and two beside-data documents; AST precheck passed.')
if __name__=='__main__':build()
