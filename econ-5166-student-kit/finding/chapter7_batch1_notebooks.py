"""Template-conforming five notebooks. All are saved-output review, never fit."""
from chapter7_batch1_control import *
import nbformat as nb

AUTHOR='詹明翰、謝子詮、曾翊涵（共同作者；Codex協助程式、統計、圖表與核對；個別人工工作未確認）'
DOC='data/processed/chapter7_focused_analysis/chapter7_focused_analysis_documentation.ipynb'
PRODUCER='data/code/prepare_chapter7_focused_analysis.ipynb'
DEFS={'village_id':'原固定行政里碼，類別ID；與原S0／B1／B3一對一配對','district_name':'原行政區中文名，類別','standard_village_name':'原標準里名，類別；非跨區唯一key','population_district_code':'原人口行政區代碼，類別；完整樣本FE基準63000010','population_density':'原登記人口／固定km²；展示+10000人/km²，非流動人口暴露','elderly_ratio':'原高齡登記人口比；展示+.10，比例0–1','children_ratio':'原幼年登記人口比；展示+.05，比例0–1','osm_road_density':'原15類effective road km／固定km²；展示+5','osm_major_road_ratio':'原六類major effective L／同一effective L；展示+.10','fixed_area_km2':'原固定geometry面積km²；不使用AREA重修界，logA可自由估計','osm_road_length_km':'原effective聯集道路長度km','osm_major_road_length_km':'原六類major effective聯集km','osm_inclusive_road_length_m':'原inclusive道路聯集m，不做共界effective扣除','osm_inclusive_major_road_length_m':'原六類major inclusive道路聯集m','period':'pooled或年度，類別；不可當連續數值','period_years':'pooled=2，年度=1；offset及觀測期間單位','observed_accident_count':'原S0事故紀錄總件數；包含未知位置，合法零保留','location_valid_count':'原intersection_valid=True之件數V=I+O，不依碰撞類別篩選','intersection_count':'原有效intersection=True件數I；含路口附近，非OSM點配對','nonintersection_count':'原有效intersection=False件數O；未知不得歸入','location_unknown_count':'原位置無效件數=N-V，獨立保留','injuries_observed_sum':'已知合法受傷和，觀測人次而非獨立人數；不代表完整嚴重度','injuries_valid_accident_count':'原受傷合法事故件數；pooled44211，與總事故44212分開','J_VB1':'原INT-S1普通拓樸NodeJ、VB-S1，不是實體路口真值','U_VB1':'原不確定NodeU、VB-S1；理由含通行、height及Way表示','compatible_road_length_km':'原同快照15類inclusive聯集km；JF分母，正值456里','junction_frequency':'J_VB1／相容inclusive km；展示+1節點/km','junction_frequency_JU':'(J_VB1+U_VB1)／相容inclusive km；替代測量，不是真值上界','uncertainty_share':'U/(J+U)，不是誤判率','intersection_ratio':'I/V；V=0為NA，只排除該fraction，count零保留','accidents_per_year_fixed_km2':'原N／(period_years×固定km²)；空間集中描述，非交通暴露風險','injuries_per_valid_accident':'原受傷觀測和／受傷有效事故；分母0時NA','year':'2024/2025年度類別，人口用實際年、道路固定快照','record_id':'原source record ID；須和source_year共同唯一','source_year':'原來源年，類別key','accident_date':'原觀測日期YYYY-MM-DD；僅作來源配對／未分析時間型態','accident_position_code':'原事故位置編碼，類別，未知保持原缺失','accident_position_valid':'原位置碼合法旗標，類別Boolean','intersection':'原位置是否路口及附近旗標；無效位置不當False觀測','intersection_valid':'原路口分類合法旗標，類別Boolean'}

BOOT='''from pathlib import Path
import json, hashlib
import numpy as np
import pandas as pd
from IPython.display import display, Image
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').is_file() and (p/'templates').is_dir())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def checked_csv(rel,expected,**kwargs):
    p=ROOT/rel
    assert p.is_file() and sha(p)==expected,rel
    return pd.read_csv(p,**kwargs)
def checked_json(rel,expected):
    p=ROOT/rel;assert sha(p)==expected,rel
    return json.loads(p.read_text(encoding='utf-8'))
pd.set_option('display.max_columns',40)
pd.set_option('display.max_rows',100)
print('Mode A: saved-output review; fit0 / covariance0 / MC0 / bootstrap0. Full Mode B unverified.')
'''
STATS='''categorical={'village_id','district_name','standard_village_name','population_district_code','period','year','record_id','source_year','accident_date','accident_position_code','accident_position_valid','intersection','intersection_valid'}
def complete_summary(d,title):
    numeric=[];categories=[]
    for col in d.columns:
        x=d[col];valid=x.dropna();missing=int(x.isna().sum())
        if col not in categorical and pd.api.types.is_numeric_dtype(x) and not pd.api.types.is_bool_dtype(x):
            numeric.append(dict(variable=col,N=len(valid),missing_N=missing,mean=valid.mean(),minimum=valid.min(),P25=valid.quantile(.25,interpolation='linear'),median=valid.quantile(.5,interpolation='linear'),P75=valid.quantile(.75,interpolation='linear'),maximum=valid.max(),SD_ddof1=valid.std(ddof=1)))
        else:
            for value,count in valid.value_counts(dropna=True).head(10).items():categories.append(dict(variable=col,category=str(value),count=int(count),percent_all_nonmissing=100*count/len(valid),nonmissing_N=len(valid),missing_N=missing))
    print(title,'all actually used/read columns; categorical percentages denominator=all nonmissing')
    display(pd.DataFrame(numeric));display(pd.DataFrame(categories))
for name,d in datasets.items():complete_summary(d,name)
'''

def code(s):return nb.v4.new_code_cell(s)
def md(s):return nb.v4.new_markdown_cell(s)
def emit(rel,cells):
    n=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'},'language_info':{'name':'python'},'chapter7_review':{'mode':'A saved-output','fit_calls':0,'formal_inference':False,'Full_Mode_B_verified':False}});nb.write(n,ROOT/rel)

def data_cells(datafiles):
    lines=['datasets={}']
    for r in datafiles:
        rel=r['path'];opts="dtype={'village_id':str,'population_district_code':str,'record_id':str,'source_year':str,'period':str},float_precision='round_trip'"
        lines.append(f"datasets[{Path(rel).stem!r}]=checked_csv({rel!r},{r['sha256']!r},{opts})")
        lines.append(f"assert datasets[{Path(rel).stem!r}].shape==({r['rows']},{r['columns']})")
        lines.append(f"print({rel!r},'N={r['rows']}; SHA={r['sha256']}');display(datasets[{Path(rel).stem!r}].head(10))")
    return [code('\n'.join(lines)),code(STATS)]

def result_cell(rel):
    path=ROOT/rel
    return code(f"result=checked_csv({rel!r},{sha(path)!r})\nprint({Path(rel).name!r},'saved actual result; full file in linked artifact');display(result)")

def main_notebooks():
    val=read(DESIGN/'chapter7_data_preparation_validation.json');files=val['data_files'];rootrel=lambda p:p.relative_to(ROOT).as_posix()
    cfg=[
        ('finding/taipei_focused_road_network_research_design.ipynb','Unit7.1 — 聚焦道路研究設計','道路總量、功能與交會結構是否提供不同資訊；先核對來源、支持與分母再估計。','六設計滿秩；路長差僅浮點精度；位置有效44197；131支持里標準化。正式推論不合格。',range(1,8),[
            ('來源與道路口徑','原15類及major六類保持；相容inclusive與原effective長度逐里比較，未重跑GIS。','chapter7_road_length_reconciliation.csv'),
            ('道路分布','全部456里，不刪高U或高leverage。描述不是人口抽樣推論。','chapter7_road_network_descriptive_statistics.csv'),
            ('完整環境配對','相關只描述道路與原控制；沒有新增Outcome關聯檢定。','chapter7_environmental_correlations.csv'),
            ('數值設計資格','原五X、FE與可選自由面積；原尺度、展示增量、zscore條件數分開。VIF不自動刪變數。','chapter7_design_matrix_diagnostics.csv'),
            ('JF剩餘變異','X-only投影2次另記，非事故模型；低相關不保證效度。','chapter7_X_only_projection_ledger.csv'),
            ('位置分母','原S0；未知獨立；A8/TL10/daily皆逐項核對。','chapter7_outcome_denominator_audit.csv'),
            ('支持度','同區控制距離及局部JF端點事前凍結；131里11區、JF+1支持257里。','chapter7_topology_support_diagnostics.csv'),
            ('已凍結規格','本輪是受前序啟發的聚焦探索延伸，非原始預註冊；73實際模型，7精確重用。','chapter7_model_specification_registry.csv'),
            ('預算與停止','78規格、12條件修復、90真實嘗試、12人工小測試上限；不是必須用滿。','chapter7_model_budget.csv')],DESIGN),
        ('finding/taipei_road_network_structure_accident_burden.ipynb','Unit7.2 — 道路網絡結構與事故負擔','JF是否在原道路量與功能之外保留額外條件關聯；量與集中、有效事故負擔分開。','JF+1：N+3.0091%、受傷+3.3344%；原RD仍正。JU敏感度重要；不作因果或風險。',range(8,14),[
            ('模型與樣本','四個topology模型與原四baseline：同樣本／y／weight／offset；全部數值合格，正式SE/CI/p NA。','chapter7_burden_model_results.csv'),
            ('完整效果與單位','CMR=exp增量係數；局部AME不是有限變化。受傷為觀測人次；rate與count分開。','chapter7_burden_effect_registry.csv'),
            ('同樣本比較','相對變化在近零或轉向時抑制；係數差不能證明機制或中介。','chapter7_burden_baseline_topology_comparison.csv'),
            ('共同支持標準化','只在凍結131里。P25至P75的N平均差+9.0672件／里／兩年；不是實際兩組或介入。','chapter7_burden_support_standardization.csv'),
            ('替代測量','JU不是上界，N每節點CMR1.056263，相較J1.030091；每有效事故RD微幅轉向。','chapter7_burden_measurement_sensitivity.csv'),
            ('年度','真年度人口與事件，固定道路；一年count AME不直接等於兩年AME。','chapter7_burden_annual_comparison.csv'),
            ('全部刪區效果','N的JF AME2.080768–3.578801件，12/12正；有限範圍不是CI。','chapter7_burden_lodo_results.csv'),
            ('殘差空間描述','原四W，Pearson殘差Moran不含置換p；沒有由此取得推論資格。','chapter7_burden_residual_diagnostics.csv')],BURDEN),
        ('finding/taipei_intersection_nonintersection_accident_burden.ipynb','Unit7.3 — 路口與非路口事故負擔','較高路口比例對應哪一類事故件數變化；三獨立count與fraction的研究目標分開。','JF+1：I+4.2389%、O+0.9717%、fraction+1.6515pp。O刪區一次反向且JU明顯增幅，不能宣稱完全穩健。',range(14,23),[
            ('三位置件數模型與baseline','V=I+O為原觀測恆等式；六獨立模型數值合格，預測不強迫閉合。','chapter7_location_count_model_results.csv'),
            ('完整條件效果','CMR與count AME各存原五X、JF；每里每兩年，非個人風險。','chapter7_location_count_effect_registry.csv'),
            ('完整baseline/topology比較','原樣本、y、weight及offset一致；與fraction研究目標不完全相同。','chapter7_location_baseline_topology_comparison.csv'),
            ('既有fraction精確重用','原REG-S3、JF及JU fraction均直接重用，新增bridge fit0；含五人口／道路X完整結果。','chapter7_location_fractional_model_reference.csv'),
            ('Count–Composition Bridge','兩件數可皆增但I相對較大；不能說O下降或已辨識事故移轉。','chapter7_count_composition_bridge.csv'),
            ('逐里非加總與比例差','μV−μI−μO最大絕對差8.468022件；總量校準不代表逐里閉合；等里fraction與count implied ratio有別。','chapter7_location_model_additivity_diagnostics.csv'),
            ('支持標準化','凍結131支持里，只改JF端點，其餘X與分母保持。','chapter7_location_support_standardization.csv'),
            ('替代定義反證','O J CMR1.009717，JU1.048001；這是測量敏感度，不能用高一致排名忽略。','chapter7_location_measurement_sensitivity.csv'),
            ('年度反證','O 2024JF CMR1.000674、2025 1.018742；fraction455/456樣本區別保持。','chapter7_location_annual_comparison.csv'),
            ('全部刪區反證','O JF刪北投反向；MR fraction僅7/12同向，不刪不利區。','chapter7_location_lodo_results.csv'),
            ('殘差診斷','原W描述Moran，無置換p，未新算covariance。','chapter7_location_residual_diagnostics.csv')],LOCATION)]
    for rel,title,motivation,findings,figs,sections,folder in cfg:
        cells=[md(f'# Background\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-03\n- **Research Motivation and Context (why are we interested in the findings?)：** {motivation}\n- **Main Findings and Takeaways：** {findings}\n- **Future Direction：** 審查Units7.1–7.3與反證；7.4／7.5只有提案、7.7另授權；本輪交付即STOP，進度75%。'),code(BOOT),md('## 資料、樣本與實際前十筆\n\n下列為精確processed輸入；SHA變更即停止。原S0、固定里界與來源時點保持；合法零值保留，比例只排除自己的零分母。模型與診斷來自已封存結果，review不執行模型。')]
        cells+=data_cells(files if folder==DESIGN else files[:2]);cells.append(md('### The actual analysis starts below\n\n本Notebook依教師欄位順序呈現實際結果。學生明示正式推論資格未建立，因此本輪不套預設HC1、星號或95%CI；所有正式SE／CI／Wald／p為NA。這是有界條件描述，不是因果、顯著性或交通風險。'))
        for heading,prose,file in sections:
            cells.append(md('## '+heading+'\n\n'+prose));cells.append(result_cell(rootrel(folder/file)))
        for n in figs:
            figfolder=DESIGN if n<=7 else BURDEN if n<=13 else LOCATION;image=figfolder/f'F{n:02d}.png'
            from chapter7_batch1_delivery import TITLES
            cells.extend([md(f'## F{n:02d} — {TITLES[n]}\n\n樣本與單位見圖及上列實際表；原456里保留，F12只用事前131支持里。圖為已封存科學繪圖，沒有正式CI，線段若為刪區範圍不可當CI。'),code(f"image=ROOT/{rootrel(image)!r}\nassert sha(image)=={sha(image)!r}\ndisplay(Image(filename=str(image)))")])
        report=folder/({'DESIGN':'chapter7_research_design_completion.md'}.get('DESIGN') if folder==DESIGN else 'chapter7_road_network_burden_completion.md' if folder==BURDEN else 'chapter7_location_burden_completion.md')
        cells.append(md('## 研究解讀、限制與交接\n\n'+report.read_text(encoding='utf-8')+'\n\n[整合報告](../report/chapter7_batch1_completion_report.md)。完整模型比較、單位、反證及未執行的未來提案以該報告與registry為準。三共同作者與職責不代表各人已完成手工作業；教授／全組與本批次學生驗收Pending。'))
        emit(rel,cells)

def documentation():
    val=read(DESIGN/'chapter7_data_preparation_validation.json');files=val['data_files'];schema=[]
    for r in files:
        df=pd.read_csv(ROOT/r['path'],dtype={'village_id':str,'population_district_code':str,'record_id':str,'source_year':str,'period':str})
        assert all(c in DEFS for c in df.columns)
        for c in df.columns:schema.append(dict(data_path=r['path'],column=c,stored_dtype=str(df[c].dtype),definition=DEFS[c],missing_N=int(df[c].isna().sum()),role='Analysis data' if 'mapping' not in r['path'] else 'Source lineage audit, not a new accident outcome'))
        write((ROOT/r['path']).with_suffix('.schema.json'),{'data_path':r['path'],'ordered_columns':list(df.columns),'rows':r['rows'],'SHA':r['sha256'],'definitions':{c:DEFS[c] for c in df.columns},'key':['record_id','source_year'] if 'mapping' in r['path'] else ['village_id','period']})
    csv('chapter7_data_dictionary.csv',schema)
    sources=['data/processed/association/taipei_association_pooled.csv','data/processed/association/taipei_association_annual.csv','data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_features.csv','data/processed/chapter6_association/taipei_topology_supplementary_layer.csv','data/processed/taipei_crashes_2024_2025_standardized.csv','data/processed/taipei_crash_spatial_assignment_2024_2025.csv','data/processed/unit65b_inference/taipei_daily_village_sufficient_statistics.csv']
    source_docs=['data/processed/association/taipei_association_pooled_documentation.ipynb','data/processed/association/taipei_association_annual_documentation.ipynb','data/processed/unit62b_intersection_candidates/candidate_taipei_village_junction_documentation.ipynb','data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb','data/processed/taipei_crashes_2024_2025_standardized_documentation.ipynb','data/processed/taipei_crash_spatial_assignment_2024_2025_documentation.ipynb','data/processed/unit65b_inference/taipei_daily_sufficient_statistics_documentation.ipynb']
    assert all((ROOT/q).is_file() for q in source_docs)
    lineage='\n'.join(f'- Input key / path: `{p}`；SHA `{sha(ROOT/p)}`；Documentation: `{doc}`' for p,doc in zip(sources,source_docs))
    outputs='\n'.join(f"- `{r['path']}`：{r['rows']}×{r['columns']}；Role analysis / source audit；重開核對通過；SHA `{r['sha256']}`" for r in files)
    definition='\n'.join(f'- **{k}**：{v}' for k,v in DEFS.items())
    cells=[md(f'# Data Description\n- Author: {AUTHOR}\n- Date first created: 20261203\n- Background: 隔離的道路與位置件數分析層；保留全部原資料。\n- Unit of observation: pooled里、年度×里、source事件key三表。\n- Sample period: 2024–2025；道路2025-01-01固定快照，原人口真年度。\n- Known issues: OSM Node非真值、來源時點與無暴露限制；位置未知保留；count零合法，fraction零分母NA。FullModeB未驗證。\n- Data path / downstream input / verification / SHA:\n{outputs}\n- Source data:\n{lineage}\n- Processing code: [{PRODUCER}](../../code/prepare_chapter7_focused_analysis.ipynb)；實際producer `data/code/chapter7_batch1_preparation.py`。\n- Role: analysis；mapping為來源稽核，非新研究Outcome。\n\n## Definition for each variable\n{definition}'),code(BOOT),md('## Sample\n\n三個精確輸入，keys與schema獨立。百分比的分母為全部非缺失；ID／Boolean／年度依類別摘要。')]
    cells+=data_cells(files)
    checks='''p,a,s=list(datasets.values())
assert len(p)==456 and len(a)==912 and len(s)==44212
assert not p.village_id.duplicated().any()
assert not a.duplicated(['village_id','period']).any()
assert not s.duplicated(['record_id','source_year']).any()
for d in [p,a]:
    assert (d.location_valid_count==d.intersection_count+d.nonintersection_count).all()
    assert (d.observed_accident_count==d.location_valid_count+d.location_unknown_count).all()
    assert (d.compatible_road_length_km>0).all()
assert p.observed_accident_count.sum()==44212
assert p.injuries_valid_accident_count.sum()==44211
assert p.injuries_observed_sum.sum()==58663
print('Exact keys, positive road denominators, location identities and original burden totals passed; no file rewritten.')'''
    cells.extend([md('## Assertions'),code(checks)]);emit(DOC,cells)
    readinputs=['inputs={}']
    for rel in sources:readinputs.append(f"inputs[{rel!r}]=checked_csv({rel!r},{sha(ROOT/rel)!r},nrows=10,dtype=str);print({rel!r});display(inputs[{rel!r}])")
    cells=[md(f'# README\n\n- **Author**: {AUTHOR}\n- **Created At**: 2026-12-03\n- **Last Modified At**: 2026-12-03\n\n## What does this file do?\n\n建立新隔離分析層；本Notebook為已執行producer的Mode A saved-output review，不重跑已完成處理。實際程式 `data/code/chapter7_batch1_preparation.py` 使用精確S0事件主鍵配對、原有效位置Boolean，產出pooled／annual里件數並對原A8、TL10與daily充分統計核對。來源檔不改寫；原路長與拓樸只重用保存值，無GIS／PBF重算。\n\n## What does this file take?\n\n每來源key為下列完整路徑，來源對應原同名documentation及歷史manifest，精確SHA在讀取前固定：\n{lineage}\n\n## What does this file output?\n\n{outputs}\n\n共同文件 `{DOC}`，下游三研究Notebook只讀這些exact processed path。\n\n## 實際轉換與停止規則\n\n1. 來源record_id＋source_year一對一配對eligible_s0，保留44,212件。\n2. 有效位置True分I／O，未知獨立；已知受傷和及有效事故分開。\n3. 依里與年度整數加總、未觀測count補合法0；用每個Outcome自己的分母，fraction N0為NA。\n4. 一對一合併原人口／道路與已驗收J／U／相容inclusive L；不重估原特徵。\n5. 核對來源、原A8/TL10與daily；CSV以17位有效數存、重開round_trip核對SHA／keys／數值。\n6. 原producer exclusive-create且已有readiness guard；正常review不覆寫，完整跨機器Mode B尚未驗證。'),code(BOOT),code('\n'.join(readinputs)),md('## 實際輸出重開、前十筆與完整摘要')]
    cells+=data_cells(files);cells.extend([md('## 實際驗證紀錄'),code(f"validation=checked_json({(DESIGN/'chapter7_data_preparation_validation.json').relative_to(ROOT).as_posix()!r},{sha(DESIGN/'chapter7_data_preparation_validation.json')!r});display(validation)"),code(checks),md('## 資料與重現性限制\n\n原B1並非流動人口、道路與面積非VKT、原Node非實體路口真值；受傷和不是獨立人數。日期僅作lineage與精確對帳，本輪未新作時間研究。原source權利／ZIP依賴保持，沒有新來源。ModeA實際saved檔核對，FullModeB未驗證。')]);emit(PRODUCER,cells)

def project():
    change=read(DESIGN/'PROJECT_change_record.json')
    if not (DESIGN/'PROJECT_initial_encoding_record.json').exists():write(DESIGN/'PROJECT_initial_encoding_record.json',change)
    before=(DESIGN/'PROJECT_before_chapter7_batch1.bin').read_bytes();text=before.decode('utf-8');original=list(change['replacements'])
    newer=['| Current task / target variables | Chapter7 Batch1：7.1–7.3聚焦道路密度、主要道路比與拓樸J/L之事故負擔及位置件數；73新模型數值合格、正式推論NA。Roadmap4.0正式進度75%；本批次技術交付待學生審查，交付即STOP。 |','| Assignment constraints | 原Chapter6的174有效Model ID、222真實嘗試、14,000 MC與11項正式NA保持。Chapter7獨立上限78規格、12修復、90真實optimizer及12小型人工測試；實際73真實＋4人工、修復0。無新MC／bootstrap／covariance搜尋／Finding／Git寫入；7.4–7.8及Chapter8／9未授權。 |']
    replacements=dict(zip(original,newer))
    for old,new in replacements.items():assert text.count(old)==1;text=text.replace(old,new,1)
    append='\n\n## Chapter7 Batch1 — 學生正式決策與技術交付（2026-12-03）\n\n學生接受Chapter6 Orange限制，有條件驗收6.4／6.5A與6.5／6.5B；原11項正式SE／CI／Wald／p仍NA。結束空間推論方法搜尋，6.5C不啟動。Roadmap4.0：0–6章75%、第7章15%、第8／9章各5%；舊88%歷史保留，正式75%保持。\n\n本輪7.1–7.3：道路分母核對、來源位置分母建置、73新模型及4小型人工方法測試、22圖、三研究Notebook、處理與共用資料文件、完整反證及交接完成；修復／失敗0。JF與I較明顯，O受JU／刪區影響；沒有正式顯著性、因果或暴露風險結論。原正式中英文題目保持，聚焦新題只供Chapter8審查。\n\n[整合報告](report/chapter7_batch1_completion_report.md)／[研究設計](finding/taipei_focused_road_network_research_design.ipynb)／[道路負擔](finding/taipei_road_network_structure_accident_burden.ipynb)／[位置負擔](finding/taipei_intersection_nonintersection_accident_burden.ipynb)／[最終交接](finding/assets/taipei_focused_road_network_research_design/chapter7_batch1_student_decision_handoff.json)。正式推論NA；學生本批次驗收Pending，進度75%；7.4–7.8／Chapter8–9未執行。\n\n### Data Artifacts — Chapter7 Batch1\n\n| Data file | Documentation | Producing notebook / code | Role | Definition | Validation | SHA-256 |\n| --- | --- | --- | --- | --- | --- | --- |\n'
    val=read(DESIGN/'chapter7_data_preparation_validation.json')
    for r in val['data_files']:
        append+=f"| [{Path(r['path']).name}]({r['path']}) | [共用資料文件]({DOC}) | [處理Notebook]({PRODUCER})／[實際producer](data/code/chapter7_batch1_preparation.py) | {'source lineage audit' if 'mapping' in r['path'] else 'analysis'} | {r['rows']}×{r['columns']}；原S0位置件數／原道路與人口，來源期及分母分開 | 精確key／原分母／重開SHA已核對 | `{r['sha256']}` |\n"
    append+='\n### Key Contributions — Chapter7 Batch1（Pending）\n\n| Name | Contribution | Commit reference |\n| --- | --- | --- |\n| 詹明翰／謝子詮／曾翊涵（共同作者；DA／DE／PM預定責任，個別人工工作未確認）；Codex協助 | 本輪隔離資料、方法／模型、反證、圖表、Notebook、獨立核對與交接；教授／全組及學生最終驗收未自動核准 | 待提交；學生VS Code自行檢閱／stage／commit／push；Codex無Git寫入 |\n\n本批次保存交付即STOP。候選海報不是新Finding；7.4／7.5三範圍僅提案；7.7時間推論另授權。\n'
    (ROOT/'PROJECT.md').write_bytes((text+append).encode('utf-8'));write(DESIGN/'PROJECT_change_record.json',{'starting_SHA':hashlib.sha256(before).hexdigest(),'replacements':replacements,'append_text':append,'only_two_current_rows_and_append':True,'encoding_correction':'Initial new text corrupted during shell transport; restored exact starting bytes and rebuilt only two current rows plus this append; initial change record retained'})

if __name__=='__main__':
    if '--project' in sys.argv:project()
    if '--docs' in sys.argv:documentation()
    if '--notebooks' in sys.argv:main_notebooks()
