"""Build Unit6.1 scientific figures, review Notebook and narrative from saved evidence.
No estimators or optimizers are called. Real data use is univariate readiness only.
"""
from pathlib import Path
import json,sys,ast,textwrap,importlib.metadata as md
import numpy as np,pandas as pd,nbformat
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from unit61_control import ROOT,OUT,PREV,PROMPT,read,save,sha,checkpoint
from unit61_design import RQ,CORE,A8,C4,FAC,LAND,LABEL

NB='finding/taipei_association_research_design_method_validation.ipynb'
REPORT='report/taipei-association-research-design-method-validation-completion.md'
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10,'figure.dpi':125})

def references():
    rows=[
    {'author':'Papke & Wooldridge','year':'1993 working paper;1996 journal article distinction retained','title':'Econometric Methods for Fractional Response Variables','url':'https://www.nber.org/system/files/working_papers/t0147/t0147.pdf','access':'Primary abstract/search-indexed PDF; landing403, not claimed full paper read','use':'Fractional conditional mean with observed0/1; no ad hoc boundary transformation'},
    {'author':'Mullahy','year':2015,'title':'Multivariate Fractional Regression Estimation of Econometric Share Models','DOI':'10.1515/jem-2012-0006','url':'https://pubmed.ncbi.nlm.nih.gov/30079291/','access':'Primary bibliographic abstract; PMC recaptcha, not full text read','use':'Conditional means for complete share vectors with boundaries; implementation independently numerically verified'},
    {'author':'Conley','year':1999,'title':'GMM estimation with cross sectional dependence','DOI':'10.1016/S0304-4076(98)00084-0','url':'https://www.sciencedirect.com/science/article/pii/S0304407698000840','access':'Primary publisher metadata and abstract','use':'Spatial distance / model-based asymptotic moment inference; not proof of finite-city validity or arbitrary kernel PSD'},
    {'author':'Holm','year':1979,'title':'A simple sequentially rejective multiple test procedure','url':'https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf','access':'Original paper search-indexed text; direct403, not full paper read','use':'Sequential FWER adjustment given valid marginal p-values; no independence requirement'},
    {'author':'Wendland','year':1995,'title':'Piecewise polynomial, positive definite and compactly supported radial functions of minimal degree','DOI':'10.1007/BF02123482','url':'https://eref.uni-bayreuth.de/id/eprint/55365/','access':'Author institution bibliographic record','use':'Compact radial kernel provenance; chosen explicit function and arithmetic tested, no claim all kernels PSD'}]
    save('method_reference_registry.json',{'references':rows,'local_source':'Installed scipy/statsmodels numerical APIs inspected; NB2 _transparams source and internal Poisson initialization recorded','equations':'User supplied formulas + explicit derivation and independent finite-difference validation','limitations':'No fabricated full-text access, page quotes or literature-backed finite-sample coverage claim'})
    return rows

def figures():
    d=read(OUT/'synthetic_plot_data.json');manifest=[]
    def finish(fig,n,title,source,synthetic=True):
        label=LABEL if synthetic else 'Design / readiness evidence — No Taipei association estimates'
        fig.suptitle(title,fontsize=14,y=.985);fig.text(.5,.015,label,ha='center',fontsize=9,color='#9b2226' if synthetic else '#294c60');fig.tight_layout(rect=(0,.045,1,.94));path=OUT/f'{n:02d}-{source}.png';fig.savefig(path,dpi=145);plt.close(fig);manifest.append({'number':n,'path':path.relative_to(ROOT).as_posix(),'title':title,'domain':label,'source':source,'sha256':sha(path),'new_figure':True})
    def diagram(n,title,lines,source):
        fig,ax=plt.subplots(figsize=(11,5));ax.axis('off')
        for i,line in enumerate(lines):ax.text(.04,.88-i*.19,line,va='center',bbox={'boxstyle':'round,pad=.6','facecolor':['#e5f0fa','#e7f3ea','#fff0ce','#f4e8f5'][i%4],'edgecolor':'#789'},fontsize=12,transform=ax.transAxes)
        finish(fig,n,title,source,False)
    diagram(1,'Revision3.0 F+：主要直接關聯與次要分類',[
        '主要方向：完整事故特徵 / 原始分子分母 → 都市環境條件關聯',
        '次要分類：原M03/M04、U57實驗及Findings01–07原範圍保留',
        '本單元：研究設計 + 人工方法驗證；真實關聯與迴歸為0',
        '人工審查後另行授權；Unit6.2–6.5目前False'], 'framework')
    fig,ax=plt.subplots(figsize=(10,5));M=np.array([[1,0,0,0,0],[0,1,0,0,0],[0,1,1,0,0],[0,0,0,1,0],[1,0,0,0,1],[1,1,1,1,1]]);ax.imshow(M,cmap='Blues',vmin=0,vmax=1);ax.set_xticks(range(5),['Description','T5 / A fractions','C4 / location','Burden counts','Clustering limits']);ax.set_yticks(range(6),[f'R3-RQ{i}' for i in range(1,7)]);ax.tick_params(axis='x',rotation=18);finish(fig,2,'六個正式RQ與候選方法對照；方法採用仍待核准','RQ-methods',False)
    q=d['composition_intercepts'];fig,ax=plt.subplots(figsize=(9,4));xx=np.arange(3);ax.bar(xx-.18,q['equal'],.36,label='Equal village');ax.bar(xx+.18,q['weighted'],.36,label='Valid-N weighted');ax.set(xticks=xx,xticklabels=['Category1','Category2','Category3'],ylabel='Intercept predicted share');ax.legend();finish(fig,3,'相同人工組成，兩種估計目標產生不同截距','estimands')
    diagram(4,'比例、計數、面積集中與每事故受傷：不同研究目標',[
        'T / N → 等里fractional；完整互斥向量 → softmax組成',
        'N 或 J → PPML；core5 + 自由log(A)係數 + 行政區FE',
        'N + offset log(tA) → 面積時間集中；非交通暴露風險',
        'J + offset log(Nvalid) → 已知有效事故之平均受傷負擔'], 'outcome-types')
    f=d['fractional'];fig,ax=plt.subplots(figsize=(10,4.5));ax.scatter(f['x'],f['y'],s=15,alpha=.45,label='Observed artificial fraction');ax.scatter(f['x'],f['equal_prediction'],s=16,label='Equal-village fitted');ax.scatter(f['x'],f['weighted_prediction'],s=15,marker='x',label='N-weighted fitted');ax.set(xlabel='Artificial X1 (X2 also varies)',ylabel='Fraction',ylim=(-.03,1.03));ax.legend(ncol=3,fontsize=8);finish(fig,5,'Fractional Logit：保留0與1，不加偽計數','fractional')
    fval=read(OUT/'fractional_response_method_validation.json');fig,ax=plt.subplots(figsize=(8,4));cv=fval['covariance_differences'];ax.bar(['Group vs frequency HC0','Group vs variance HC0'],list(cv.values()),color=['#ba5c39','#327797']);ax.set(ylabel='Maximum absolute covariance difference');finish(fig,6,'人工例點估計相容，不代表權重的covariance可互換','grouped-weights')
    for n,key,labels,title in [(7,'composition5',['06–09','09–17','17–19','19–22','22–06'],'完整T5人工預測：五類閉合'),(8,'composition4',['Rear','Side','Ped proxy','Other valid'],'完整C4人工預測：四類閉合')]:
        q=d[key];fig,ax=plt.subplots(figsize=(10,4.5));pp=np.asarray(q['equal_prediction'])
        for j,lab in enumerate(labels):ax.scatter(q['x'],pp[:,j],s=13,label=lab,alpha=.8)
        ax.set(xlabel='Artificial X1 (other covariate varies)',ylabel='Predicted category share',ylim=(0,1));ax.legend(ncol=len(labels),fontsize=8);finish(fig,n,title,key)
    fig,axs=plt.subplots(1,2,figsize=(11,4.5))
    for ax,key in zip(axs,['composition5','composition4']):
        q=d[key];delta=np.asarray(q['weighted_prediction'])-q['equal_prediction'];ax.boxplot(delta,tick_labels=[f'j{i}' for i in range(delta.shape[1])],showfliers=True);ax.axhline(0,color='grey',lw=.8);ax.set(title=key,ylabel='Weighted − equal fitted share')
    finish(fig,9,'等里與分母加權組成：相同資料、不同目標','composition-weighting')
    ar=d['AME'];fig,axs=plt.subplots(1,2,figsize=(11,4.5))
    for ax,key in zip(axs,['composition5','composition4']):
        z=next(r for r in ar if r['model']==key);ax.bar(np.arange(len(z['analytical_AME'])),z['analytical_AME']);ax.axhline(0,color='grey',lw=.8);ax.set(xlabel='Category',ylabel='Mean derivative per artificial X1 unit',title=f"{key}; sum={z['closure']:.2g}")
    finish(fig,10,'組成AME加總為0；使用完整跨類別Delta covariance','AME-closure')
    q=d['count'];fig,ax=plt.subplots(figsize=(9,4.5));ax.scatter(q['prediction'],q['y'],s=17,alpha=.6);mm=max(q['prediction']+q['y']);ax.plot([0,mm],[0,mm],ls='--',color='grey');ax.set(xlabel='PPML fitted expected count',ylabel='Artificial observed count');finish(fig,11,'PPML人工非負計數與固定offset；非臺北擬合','PPML')
    fig,axs=plt.subplots(1,2,figsize=(11,4.5));axs[0].scatter(q['area_time'],q['prediction'],s=17);axs[0].set(xlabel='Artificial area × years',ylabel='Expected count',title='Area-time offset');axs[1].scatter(q['valid_N'],q['injury_prediction'],s=17);axs[1].set(xlabel='Artificial valid-accident N',ylabel='Expected known injuries',title='Valid-accident offset');finish(fig,12,'Offset固定係數1；不等於觀測權重或交通暴露','offsets')
    fig,ax=plt.subplots(figsize=(9,4));r=np.linspace(0,1.3,250);t=np.maximum(1-r,0);ax.plot(r,t,label='Bartlett');ax.plot(r,t**4*(1+4*r),label='Wendland');ax.set(xlabel='Distance / cutoff',ylabel='Kernel weight',ylim=(-.03,1.05));ax.legend();finish(fig,13,'固定兩種核函數；不按研究效果或SE選擇','kernels')
    z=np.load(OUT/'synthetic_models/C4E.npz');S=z['score'];H=z['H'];coords=np.random.default_rng(61070).uniform(0,3000,(len(S),2));D=np.sqrt(((coords[:,None,:]-coords[None,:,:])**2).sum(2));r=D/1000;t=np.maximum(1-r,0);K=t**4*(1+4*r);B=np.linalg.solve(H,np.eye(len(H)));V=B@(S.T@K@S)@B.T
    fig,ax=plt.subplots(figsize=(8,5));im=ax.imshow(V,cmap='RdBu_r');fig.colorbar(im,ax=ax,label='Full parameter covariance');ax.set(xlabel='Category-major coefficient index',ylabel='Category-major coefficient index');finish(fig,14,'完整組成score sandwich保留跨類別共變異','full-score-covariance')
    sp=[r for r in d['spatial'] if 'SHAC_diag' in r];fig,ax=plt.subplots(figsize=(11,4.5));xx=np.arange(len(sp));ax.bar(xx-.19,[r['HC0_diag'][1] for r in sp],.38,label='HC0');ax.bar(xx+.19,[r['SHAC_diag'][1] for r in sp],.38,label='Wendland1000m');ax.set_xticks(xx,[r['model'] for r in sp],rotation=20,ha='right');ax.set_ylabel('Variance of coefficient index1');ax.legend();finish(fig,15,'相同人工點估計：HC0與空間score covariance比較','covariance-comparison')
    hr=read(OUT/'multiple_testing_synthetic_validation.json')['artificial_example'];fig,ax=plt.subplots(figsize=(10,4));actual=hr.get('adjusted_actual');raw=hr.get('adjustment_inputs');xx=np.arange(11);ax.scatter(xx,raw,label='Adjustment input (slot6 placeholder1)',marker='x');ax.scatter(xx,[np.nan if v is None else v for v in actual],label='Actual adjusted p (slot6 NA)');ax.axhline(.05,color='grey',ls='--');ax.set(xticks=xx,xticklabels=[f'PC{i+1}' for i in xx],ylabel='Artificial p / adjusted p');ax.legend(fontsize=8);finish(fig,16,'Holm固定11位置；未定義檢定保留NA，不縮小家族','Holm')
    hh=pd.read_csv(OUT/'primary_contrast_registry.csv');fig,ax=plt.subplots(figsize=(11,5));lab=[f"{r.contrast_id} {r.hypothesis}: {r.X}" for r in hh.itertuples()];ax.barh(np.arange(11),hh.df,color='#336b87');ax.set_yticks(np.arange(11),lab,fontsize=8);ax.invert_yaxis();ax.set(xlabel='Null restriction degrees of freedom',xlim=(0,4.5));finish(fig,17,'六個H家族、十一核心比較：同模型可共享不同限制','primary-contrasts',False)
    rb=read(OUT/'association_robustness_protocol.json')['matrix'][:5];fig,ax=plt.subplots(figsize=(9,4));ax.barh([r['dimension'] for r in rb],[r['refits'] for r in rb],color='#366f7d');ax.invert_yaxis();ax.set(xlabel='Proposed refit ceiling; not executed');finish(fig,18,'有限單因子敏感度：84次LODO是主要運算與解讀成本','robustness-budget',False)
    diagram(19,'方法失敗時保存原因與降級；不做結果導向補救',[
        '先檢查：授權 / SHA / modelID / 樣本 / 權重 / offset / 預算',
        '再檢查：rank / 類別支持 / score / 曲率 / 收斂 / 預測合法性',
        '推論檢查：完整V / PSD / rank / condition / Wald限制 / Delta',
        '失敗 → 保留NA與理由；合法點估計才可描述；新方法需版本化審查'], 'failure-policy')
    rd=read(OUT/'research_roadmap_revision_3_0_approved.json');fig,ax=plt.subplots(figsize=(10,4));vals=list(rd['approved_chapter_weights'].values());ax.bar(np.arange(10),vals,color=['#356c77']*6+['#c8853c','#c8853c','#bbb','#c8853c']);ax.set(xticks=range(10),xlabel='Chapter',ylabel='Approved planning weight (%)');ax.text(.02,.94,'0–5 total68%; 71% only if proposed Unit6.1 internal3% accepted',transform=ax.transAxes,va='top');finish(fig,20,'新版工作量：權重不是評分、工時或人工驗收比例','roadmap',False)
    save('figure_manifest.json',{'figures':manifest,'count':20,'new_png':20,'real_association_plots':0,'model_figures_explicitly_synthetic':True});return manifest

def notebook():
    figs=read(OUT/'figure_manifest.json')['figures'];nb=nbformat.v4.new_notebook();cells=[]
    def markdown(s):cells.append(nbformat.v4.new_markdown_cell(s))
    def code(s):ast.parse(s);cells.append(nbformat.v4.new_code_cell(s))
    markdown('''# Background

- **Author**: 詹明翰、謝子詮、曾翊涵（預定DA／DE／PM；Codex協助程式、統計與文件；個別人工工作待確認）
- **Created At**: 2026-12-01
- **Research Motivation and Context (why are we interested in the findings?)：** Unit6.1將已核准F+方向轉為可審查方法提案，使用原[data/processed/association/taipei_association_pooled.csv](../data/processed/association/taipei_association_pooled.csv)與[Annual](../data/processed/association/taipei_association_annual.csv)，文件為同目錄pooled／annual documentation.ipynb。真實資料僅欄位、有效樣本、分母、地理資格與單變量摘要；方法驗證完全使用另行生成的人工資料。
- **Main Findings and Takeaways：** 等里fractional、完整T5/C4 softmax與PPML之人工score/Hessian、預測及AME核對完成；空間矩陣與Delta通過列明人工案例，不代表有限臺北市推論條件成立。NB2導數通過，但人工估計未收斂，空間／AME推論降級。計入套件內部初始化後32次估計／34次計費嘗試；真實關聯與擬合0。
- **Future Direction：** 人工核准具體11核心比較、方法／樣本／空間／多重比較／預算與正式協定，再另行授權6.2。此次完成即STOP。''')
    code('''from pathlib import Path
import json,sys,hashlib,importlib.metadata as metadata
import numpy as np,pandas as pd
from IPython.display import display,Image
ROOT=next(p for p in [Path.cwd(),*Path.cwd().parents] if (p/'AGENTS.md').exists() and (p/'data/processed/association').exists())
ASSET=ROOT/'finding/assets/taipei_association_research_design_method_validation'
def j(name): return json.loads((ASSET/name).read_text(encoding='utf-8-sig'))
def show(name,key=None):
    z=j(name);z=z if key is None else z[key]
    if isinstance(z,list): display(pd.DataFrame(z))
    else: display(pd.DataFrame([{'field':k,'value':v} for k,v in z.items()]))
def fig(number):
    f=next(x for x in j('figure_manifest.json')['figures'] if x['number']==number)
    path=ROOT/f['path'];assert hashlib.sha256(path.read_bytes()).hexdigest()==f['sha256'];display(Image(filename=str(path)))
pd.set_option('display.max_rows',1000);pd.set_option('display.max_columns',40);pd.set_option('display.max_colwidth',110)
packages=['numpy','pandas','scipy','statsmodels','matplotlib','sklearn','geopandas','shapely','libpysal','esda','nbformat','nbclient']
display(pd.DataFrame([{'package':p,'version':metadata.version('scikit-learn' if p=='sklearn' else p)} for p in packages]))''')
    code('''# Exact processed inputs; original explicit missing token is NA, not a category or zero.
bindings=j('unit61_checkpoint.json')['fixed_input_SHA']
inputs={}
for period in ['pooled','annual']:
    rel=f'data/processed/association/taipei_association_{period}.csv'
    assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==bindings[rel]
    inputs[period]=pd.read_csv(ROOT/rel,dtype={'village_id':str,'population_district_code':str},na_values=['__MISSING__'])
used=j('unit61_independent_data_verification.json')['used_real_columns']
for period,frame in inputs.items():
    cols=[v for v in used if v in frame];print(period,frame.shape,'actual first ten records; all readiness-used columns')
    display(frame[cols].head(10))
print('Synthetic first ten input observations from cached, hash-bound artificial fixture F01; no fitting')
meta=j('synthetic_models/F01_equal.json');path=ASSET/'synthetic_models/F01_equal.npz';assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['array_sha256']
with np.load(path,allow_pickle=False) as zz:
    display(pd.DataFrame({'synthetic_X1':zz['X'][:,1],'synthetic_X2':zz['X'][:,2],'synthetic_y':zz['y'],'objective_weight':zz['weights']}).head(10))''')
    code('''# All variables used in readiness or numerical evidence, not bivariate associations.
def summaries(frame,label):
    numeric=[];categorical=[]
    for v in frame:
        s=frame[v];isnum=pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s)
        if isnum:
            q=s.quantile([.25,.5,.75],interpolation='linear');numeric.append({'source':label,'variable':v,'N':int(s.notna().sum()),'missing':int(s.isna().sum()),'mean':s.mean(),'min':s.min(),'Q1':q.loc[.25],'median':q.loc[.5],'Q3':q.loc[.75],'max':s.max(),'SD_ddof1':s.std(ddof=1)})
        else:
            valid=int(s.notna().sum())
            for level,count in s.value_counts(dropna=True).head(10).items():categorical.append({'source':label,'variable':v,'valid_N':valid,'missing':int(s.isna().sum()),'level':str(level),'count':int(count),'percent_all_valid':100*count/valid if valid else np.nan})
    return pd.DataFrame(numeric),pd.DataFrame(categorical)
for period,frame in inputs.items():
    nn,cc=summaries(frame[[v for v in used if v in frame]],period);print(period,'numeric / categorical summaries');display(nn);display(cc)
artificial=[]
for path in sorted((ASSET/'synthetic_models').glob('*.npz')):
    meta=j('synthetic_models/'+path.stem+'.json');assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['array_sha256']
    with np.load(path,allow_pickle=False) as z:
        for key in z.files:
            value=z[key]
            if np.issubdtype(value.dtype,np.number):
                flat=value.reshape(-1);q=np.quantile(flat,[.25,.5,.75],method='linear');artificial.append({'fixture':path.stem,'array':key,'shape':str(value.shape),'N':len(flat),'missing':int(np.isnan(flat).sum()),'mean':float(flat.mean()),'min':float(flat.min()),'Q1':q[0],'median':q[1],'Q3':q[2],'max':float(flat.max()),'SD_ddof1':float(flat.std(ddof=1)) if len(flat)>1 else np.nan})
print('Synthetic array summaries; matrix arrays flattened only for provenance summaries, not inferential observations')
display(pd.DataFrame(artificial))''')
    markdown('### The actual analysis starts below\n所有人工圖均標示 **Synthetic Data — Not Taipei Empirical Results**。以下統計結果來自保存人工案例；Notebook只讀取輸出並重新核對SHA，不新增擬合。完整可執行實作與人工驗證在同目錄association_methods及validate_association_methods.py。')
    sections=[
    ('01 Chapter5學生驗收與版本','unit58_final_student_review.json',None,[1],'本次明示採用Chapter5學生驗收。教授／全組驗收未確認；舊Pending留作當時歷史。'),
    ('02 Revision3.0正式RQ','research_framework_revision_3_0_approved.json','RQs',[2],'全研究主要方法與分類子研究主模型不同；原M03/M04不重擬合或改名。'),
    ('03 Finding07限定採用','research_finding_07_approved.json',None,[],'包含原12候選與原始反證；四項U58勘誤沿用。不能推廣為所有分類失敗。'),
    ('04 資料與TL10資格','TL10_denominator_audit.json',None,[],'TL10原定義是時間與地點共同有效。與碰撞有效子集本次恰好重合，並未改成三維共同定義。'),
    ('05 估計目標','association_estimand_registry.json','estimands',[3],'等里和有效事故分母加權是不同目標；有限資料描述不需要假裝里是隨機抽樣。'),
    ('06 Outcome Registry','association_outcome_registry.json','outcomes',[4],'原A8非一個互斥組成；T5/C4完整向量可識別；C之四負擔依賴且非風險。'),
    ('07 X與測量尺度','association_explanatory_registry.json','variables',[],'5核心增量為人口10000、elderly10pp、children5pp、道路5、major10pp；B2與MRT維持限制。'),
    ('08 六H／十一核心比較','association_hypothesis_registry.json','primary_tests',[17],'由前序探索啟發、非獨立預註冊。T5兩年齡各全4係數聯合限制；不挑單一時段替代。'),
    ('09 模型規格與樣本','association_sample_contract.json',None,[],'REG-S1–4與地理S0–3分開；S4必須相同有效樣本估計baseline與加設施版。完整175個modelID見Registry。'),
    ('10 Fractional與OLS','fractional_response_method_validation.json',None,[5],'等里Q=sum[y logμ+(1−y)log(1−μ)]，score=X(y−μ)，H=sumμ(1−μ)XX；OLS僅基準、不保證預測有界。'),
    ('11 Grouped與Quasi','fractional_response_method_validation.json','covariance_differences',[6],'Grouped score=N X(y−μ)，不是等里目標。freq/var/trial點估計在此例相容，但covariance不全相同；Pearson scale不是另一個完整似然。'),
    ('12 等里完整組成','multivariate_fractional_method_validation.json','tests',[7,8],'Q=sum_i sum_j p_ij logπ_ij；score=vec[X(p−π)]；H_jk=sumπ_j(δ_jk−π_k)XX。category-major固定順序；T5日間／C4Other為reference。零格保留，不加epsilon。'),
    ('13 加權組成與獨立參考','composition_gradient_hessian_validation.json',None,[9],'權重N乘在完整目標／score／H。人工grouped與3986事件展開的category likelihood預測差約2.41e−9；這只驗證加權目標，不證明等里可用事件權重取代。'),
    ('14 AME與完整Delta','association_marginal_effect_validation.json','model_results',[10],'dπ_j/dx=π_j(β_j−sumπ_lβ_l)，全部類別AME總和0；平均權重與估計權重分開。完整Jacobian傳播跨類別V；pp局部導數不等於非線性有限改變。'),
    ('15 PPML與負擔','count_model_method_validation.json',None,[11],'logμ=Xβ+offset；score=X(Y−μ)，H=sumμXX。PPML只依均值條件，Poisson變異等均值不是穩健均值估計必要假設。'),
    ('16 NB2失敗辨識','unit61_validation_incidents.json',None,[],'新模型預設logalpha、擬合後為alpha，統一自然alpha座標後完整導數核對通過。但保存NB2人工擬合未收斂，未提供NB2空間／AME推論。沒有新增優化器搜索。內部Poisson起始擬合另計1次。'),
    ('17 Offset與共同分母','common_denominator_model_protocol.json',None,[12],'總量用自由gamma logA；集中用固定log(tA)；受傷比用logNvalid。面積固定係數1是實質限制，不消除共同1/A；原始量替代不能把代數等價改寫算獨立穩健。'),
    ('18 空間地理與核函數','spatial_geometry_readiness.json','outcome_blind_neighbor_statistics',[13],'沿用原EPSG3826 representative points與四W；只讀距離鄰居支持，未建真實殘差。500/1000/2000m未用真實效果挑選。'),
    ('19 完整score sandwich','spatial_hac_synthetic_validation.json','models',[14,15],'V=H^−1[sum_ijK_ij s_i s_j′]H^−T；不多乘／除N。人工8種相容模型驗證，NB2另列受阻；矩陣計算不證明456里有限城市漸近推論合理。'),
    ('20 推論與Wald','statistical_inference_protocol.json',None,[],'只有合法完整參數V與滿rank限制才計Wald；不能pinv、clip eigen或把負變異改0。組成AME因閉合有已知rank缺一，不將其當全J獨立檢定。'),
    ('21 Holm與探索','multiple_testing_synthetic_validation.json',None,[16],'11位置固定，未定義保留NA、只在校正計算內用顯示的保守1；Holm無法修復無效空間p。6.2預計180組／360係數摘要，未在此執行。'),
    ('22 有限穩健性矩陣','association_robustness_protocol.json','matrix',[18],'175未來fit上限含18資料條件式替代與4需再驗證NB；非全部已可執行。LODO不是預測CV，年度不是912獨立樣本，不做全排列。'),
    ('23 停止與失敗規則','model_failure_policy.json','rules',[19],'rank、separation、零分母、非收斂、曲率、covariance、限制與授權各自記錄。新增規格需版本與核准，不能為顯著性補救。'),
    ('24 預算與新版Roadmap','research_roadmap_revision_3_0_approved.json',None,[20],'原核准0–5規劃68%；71%須內部6.1權重3%另核准。34計費嘗試=32實際估計（含解析OLS與內部Poisson）+2估計前拒絕；31數值優化。'),
    ('25 方法決策與正式提案','method_validation_decision_matrix.json','methods',[],'建議等里fractional＋T5完整softmax、C4補充、PPML；Wendland1000僅提案。NB2未收斂、12區cluster與有限空間推論條件均另列。'),
    ('26 獨立核對與可恢復性','unit61_independent_numerical_verification.json','tests',[],'數值核對採中心差分、closed form、獨立套件與nested loop；資料核對另立93項。驗證曾發現NB參數座標與NA token讀取問題，修正讀法，不改資料／容許值。'),
    ('27 人工方法審查與STOP','protocol_proposal_SHA.json',None,[],'正式協定只有proposed_v1_0。具體模型、11H、樣本、空間與推論、多重比較、預算及6.2授權待人工決定。保存交付後停止；教師與全組核准未推定。')]
    for title,file,key,images,prose in sections:
        markdown('## '+title+'\n\n'+prose);code(f"show({file!r}, {key!r})"+''.join(f'\nfig({num})' for num in images))
    refs=read(OUT/'method_reference_registry.json')['references'];markdown('## 方法來源與實際閱讀範圍\n\n'+'\n\n'.join(f"[{r['author']} ({r['year']}) — {r['title']}]({r['url']})。{r['access']}；用途：{r['use']}。" for r in refs)+'\n\n閱讀範圍據實登錄；完整數值方法不以文獻名稱取代本單元獨立驗證。')
    nb.cells=cells;nb.metadata={'kernelspec':{'name':'dssi-urban-crash','display_name':'DSSI Urban Crash','language':'python'},'language_info':{'name':'python','version':sys.version.split()[0]},'unit61':{'review_only':True,'fit_calls':0,'true_associations':0,'stop':True}}
    for c in cells:
        if c.cell_type=='code':
            parsed=ast.parse(c.source);assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in ['fit','fit_predict','fit_transform','corr','corrcoef','pearsonr','spearmanr'] for n in ast.walk(parsed))
    nbformat.write(nb,ROOT/NB);save('notebook_build_metadata.json',{'path':NB,'research_sections':28,'code_cells':sum(c.cell_type=='code' for c in cells),'figures_expected':20,'Background_template_retained':True,'clean_execution':'Pending','actual_research_fits':0,'synthetic_fits_this_review':0})
    checkpoint('14_notebook_and_figures_prepared',['clean-kernel execution','final independent audit','report/PROJECT/manifest/STOP'])

def mdtable(rows,cols=None):
    frame=pd.DataFrame(rows)
    if cols is not None:frame=frame[cols]
    def val(x):
        if isinstance(x,(list,dict)):x=json.dumps(x,ensure_ascii=False)
        return str(x).replace('|','／').replace('\n',' ')
    return '| '+' | '.join(frame.columns)+' |\n| '+' | '.join(['---']*len(frame.columns))+' |\n'+'\n'.join('| '+' | '.join(val(x) for x in row)+' |' for row in frame.itertuples(index=False,name=None))+'\n'

def report():
    methods=read(OUT/'method_validation_decision_matrix.json');models=read(OUT/'association_model_specification_registry.json')['models'];pc=pd.read_csv(OUT/'primary_contrast_registry.csv').to_dict('records');budget=pd.read_csv(OUT/'chapter6_model_budget.csv').to_dict('records');numer=read(OUT/'unit61_independent_numerical_verification.json');data=read(OUT/'unit61_independent_data_verification.json');ar=read(OUT/'association_marginal_effect_validation.json')['model_results'];sp=read(OUT/'spatial_hac_synthetic_validation.json')['models'];execution=read(OUT/'notebook_execution_analysis.json') if (OUT/'notebook_execution_analysis.json').exists() else {'clean_kernel':'Pending'}
    parts=['# Unit 6.1 — Association Research Design & Statistical Method Validation Completion Report\n\n2026-12-01；繁體中文；Mode A；**本單元交付完成即STOP。Unit6.2–6.5及真實直接關聯仍未授權。**\n',
    '''## A. Executive Summary

**Unit6.1研究契約提案與人工方法驗證完成；具備討論及另行授權6.2的技術條件，但正式Chapter6統計契約尚未核准。** Revision3.0 F+、六個RQ、新題目及Chapter5最終學生驗收依本次明示採用；教授／全組最終核准未確認。Finding07附原實驗範圍採用，原01–06與所有舊Pending保留。

建議以等里Fractional Logit描述原單一比例，以完整T5 softmax處理年齡之聯合時間輪廓、C4作完整補充，負擔採PPML；總量自由估log(A)係數、面積集中固定log(tA)、每有效事故受傷固定log(Nvalid)三者不可混稱風險。等里與分母加權目標各自定義，後者僅補充。

完整組成之點估計、score／Hessian、零格、參照不變、閉合、AME與跨類別Delta核對通過人工案例；相容SpatialHAC arithmetic通過八種人工模型／目標。建議Wendland1000m為待核准候選、500／2000m有限敏感度，Bartlett僅保存合法性比較。**數值驗證不等於有限臺北市之模型式空間推論假設成立。** 95%CI、Wald與Holm11都須合法矩陣及另行核准。

NB2完整自然alpha導數核對通過，但人工模型未收斂，未提供NB2空間／AME不確定性，保持降級，不搜索新優化器。GLM固定alpha不代替估alpha。OLS只作有界比例之線性基準；12區cluster及HC1不能直接充作可靠空間推論。若實際fit或covariance失敗，只有合法點估計與有限期間描述可保留，CI／p留NA。

未來提案175個不重複研究模型：6.3為32、6.4為16、6.5最多127，含18資料資格條件式空間替代及4需再驗證NB2；另63covariance-only運算，皆未執行。核心7模型共享11限制，不為每個限制重fit。主要成本為84LODO、年度與來源／樣本審核、獨立驗證及敘事，不虛構工時。原核准規劃68%保持；71%只是6.1內部3%權重獲採用後的情境。

計入套件內部Poisson初始化：34次保守計費嘗試＝32次實際估計（含解析OLS與內部初始化）＋2次估計前拒絕；31次數值優化。沒有額外空間fit，真實相關／VIF／B對A,C散點／模型／殘差計算均0。具體Outcome／X／11H、FE／樣本／權重、完整組成、PPML／NB／offset、核函數／頻寬、推論／多重比較、預算與正式協定仍須學生人工核准；此次不開始6.2。
''',
    '## B. Research Framework and Findings\n\n正式題目為「都市空間異質性與交通事故型態之關聯：以臺北市行政里為例」，核准限學生本次指令。F+以連續事故特徵與環境直接關聯為主；原M03/M04在分類子研究內保持主／對照及名稱。TrackA/B共用資料，不是獨立驗證。\n\n'+'\n'.join(f'{i+1}. {q}' for i,q in enumerate(RQ))+'\n',
    '### 表1 — Research Approval Status\n\n'+mdtable([
    {'item':'U58／Chapter5學生驗收','previous':'Pending','current':'Approved','scope':'本次明示；教授／全組未確認'},
    {'item':'Revision3.0／六RQ／題目','previous':'direction / proposals','current':'Student approved','scope':'方向、問題、題目；非全部方法'},
    {'item':'Finding01–06','previous':'respective approvals','current':'Preserved','scope':'原樣本／模型／方法及限制'},
    {'item':'Finding07','previous':'unnumbered candidate','current':'Qualified student approved','scope':'原U57固定456里／期間／12候選'},
    {'item':'具體Chapter6統計協定／6.2執行','previous':'False','current':'False','scope':'待人工審查；STOP'}]),
    '''Finding07保留概念一致性與跨面向資訊保留取捨、子樣本／事件／年度／平滑可靠性差別及K2穩定反證，不能推廣為所有分群失敗或把年度弱單歸有限N／真實改變。四勘誤正確值：M03 residual **0.276797746%**、TC20K3 **1.254306451%**、T5K3 collision loss **24.940075580pp**、location loss **14.638940762pp**。原報告不覆寫。

1,937起始前序檔、689歷史expected逐檔保持；U58manifest121筆及原U57manifest亦核對。PROJECT為唯一獲授權的前序更新例外；觀測baseline沒有取代歷史expected。所有原1,357來源－欄位條目完整參照，833既有欄union／兩表各829欄不變；新增／刪除研究變數0。
''',
    '## C. Estimands and Research Hypotheses\n\n### 表2 — Estimand Comparison\n\n'+mdtable(read(OUT/'association_estimand_registry.json')['estimands']),
    '### 表3 — Outcome Registry\n\n'+mdtable(read(OUT/'association_outcome_registry.json')['outcomes'],['outcome','numerator','denominator','validity','model_family','role']),
    '### 表4 — Explanatory Variable Registry\n\n'+mdtable(read(OUT/'association_explanatory_registry.json')['variables'],['variable','unit','reporting_increment','role','limitation']),
    '### 表5 — Primary Hypothesis Registry\n\n'+mdtable(pc,['contrast_id','hypothesis','outcome','X','model_id','null_restriction','df']),
    '''固定6家族／11比較為非方向性候選，由前序探索啟發，非獨立事前確認。T5每個年齡用完整4係數限制，不改為挑單一時段。6.2提案15X×(8A＋4C)＝180問題，Pearson／Spearman共360係數摘要，不當360獨立假說；另105組X共線描述、共享分母與區間／區內檢查、完整T5/C4輪廓，最多19個指定核心散點panel。此次全部未計。
''',
    '## D. Model Design\n\n### 表6 — Model Specification（主要7模型；完整175列見JSON）\n\n'+mdtable([m for m in models if m['role']=='primary'],['model_id','outcome','X','objective_weight','offset','free_area_term','district_FE','covariance','role']),
    '''REG-S1為單X、S2為核心5、S3為核心5＋行政區FE、S4為有限設施；REG與地理S0–S3不同。原碼排序首區作reference，截距加11虛擬變數；LODO重建缺席區dummy。rank或區內常數先登錄，不任意刪X；FE不等於去除所有空間相依或因果混淆。

原比例以各自T/N、N>0，原A8不是八類multinomial；T5五時段長3/8/2/3/8h，06–09不同原早尖峰07–09，非通勤。完整C4保留Other所有已知類、未知15不納Other。T24／TC20／TCL40等留補充完整描述，不擴大正式高維模型。

主樣本保留全部合法正分母里，不全域complete case，不補缺失、不把0改NA或傷者NA填0。2025零事故里仍保留在計數樣本，比例與valid-N offset各自排除；Annual912不是獨立912里。S4保存全樣本baseline與相同有效樣本的baseline／加設施版。N≥10／20只作各outcome分母之敏感度。

Fractional：μ=logistic(Xβ＋區FE)；完整組成π_j=softmax(Xβ_j)，referenceβ=0；PPML總量logμ=Xβ＋γlogA＋區FE；集中logμ=log(tA)＋Xβ＋區FE；受傷比logμ_J=logNvalid＋Xβ＋區FE。所有具體方程仍提案。
''',
    '## E. Composition Model Validation\n\n### 表7 — Composition Method Validation\n\n'+mdtable(read(OUT/'multivariate_fractional_method_validation.json')['tests']),
    '''等里目標為Σ_iΣ_j p_ijlogπ_ij；trial加權為乘N_i。非reference score為w_iX_i(p_ij−π_ij)，H_jk=Σ_iw_iπ_ij(δ_jk−π_ik)X_iX_i′；使用category-major順序。T5 reference為日間09–17，C4為Other。穩定logsumexp，不向零格加epsilon，不合併類別。沒有全樣本類別、rank或separation失敗均保留原因。

人工案例涵蓋intercept closed form、相等／不等N、二類與fractional比較、J3/4/5、零格、reference／類別順序、有限差分、closure、事件展開點估計參考與失敗案例。加權C4與3,986筆人工事件展開預測最大差約2.4052e−9；不能因此把事件加權當等里目標。

### 表8 — Marginal Effect Validation（人工，非臺北效果）

'''+mdtable([{'model':r['model'],'analytical_effect':r['analytical_AME'],'numeric_error':r['numerical_error'],'closure':r['closure'],'Delta_variance':r['Delta_variance'],'status':'Pass within synthetic fixture'} for r in ar]),
    '''Fractional導數μ(1−μ)β；composition導數π_j(β_j−Σπ_lβ_l)；count導數μβ。組成全類AME和0，Delta使用完整參數Jacobian與跨類V。平均權重與目標函數權重分開；報告增量的局部pp導數不等同非線性有限改變。count報exp(βΔ)及條件期望計數百分差，非個人風險。
''',
    '## F. Count Model Validation\n\n'+mdtable(read(OUT/'count_model_method_validation.json')['tests']),
    '''PPML score=X(Y−μ)、H=ΣμXX，固定offset不加觀測事故權重。人工截距均數、零計數、合法非負、offset單位／截距等價、有效事故offset與導數皆核對。完整NB2 score／H包含alpha；最初獨立物件在logalpha座標、保存結果在alpha，改用同一自然alpha座標後通過；未放寬原1e−6／1e−5容許值，也未重fit。

**NB2人工擬合有未收斂警告，故本單元不推薦其正式空間推論，亦不以固定alpha GLM冒充估alpha成功。** 保存alpha約0.83233只屬未通過收斂資格的人工輸出。未來4個NB候選須再驗證，且需明確使用保存的matched PPML起始beta＋固定正alpha起點，避免預算外隱藏Poisson refit。

R1以密度X與自由logA描述總量，R2以面積時間offset描述集中，R3原P／L／Lmajor與自由A為有限函數形式對照。共同1/A、人口分母、J=Nvalid×mean與巢狀Lmajor/L均保留；offset不能消除所有機械關聯。logP−logA等代數等價改寫不算獨立穩健。自由gamma vs1只補充診斷，不依結果切換研究目標。
''',
    '## G. Spatial Inference Validation\n\n### 表9 — Spatial Covariance Validation（人工）\n\n'+mdtable(sp),
    '### 表10 — Spatial Method Options\n\n'+mdtable([
    {'method':'Wendland1000m','benefit':'compact PSD kernel candidate','assumptions':'valid score and weak spatial process / asymptotic approximation','technical_status':'8 compatible synthetic model/objective fixtures; NB2 withheld','cost':'covariance only','recommendation':'primary proposal; pending'},
    {'method':'Bartlett500/1000/2000m','benefit':'bounded conventional comparison','assumptions':'radial2D PSD not guaranteed; check every V','technical_status':'kernel boundary / same-point tested; invalid V blocks p','cost':'covariance only','recommendation':'bounded comparison; no clipping'},
    {'method':'HC0/HC1','benefit':'independent-row benchmark','assumptions':'does not handle spatial cross-products','technical_status':'artificial HC0 equivalence / HC1 design only','cost':'14runs proposal','recommendation':'not labeled spatial robust'},
    {'method':'12district cluster','benefit':'within-district score aggregation','assumptions':'few independent clusters questionable','technical_status':'no validated small-cluster production inference here','cost':'7runs conditional','recommendation':'limited sensitivity only'},
    {'method':'descriptive point only','benefit':'preserves valid observed-period projection','assumptions':'legal finite point estimate','technical_status':'fallback after inference failure','cost':'no extra fit','recommendation':'no SE/CI/p if invalid'}]),
    '''沿用原EPSG3826代表點、456個ID與Queen／Queen-like／KNN4／KNN8，不修幾何、不重估座標。僅按500／1000／2000m計outcome-blind鄰居資格。距離是代表點歐氏距離，非邊界或交通網距離；原Queen有3孤立里與4連通成分。

使用未正規化sum-score：V=H⁻¹[Σ_ijK_ij s_i s_j′]H⁻ᵀ，不額外乘除N。檢查shape、finite、對稱、非負variance、PSD、rank及condition；不pinv、clip eigen或負variance歸0。完整參數V需可逆；組成AME全J閉合造成的已知rank不足，不拿來逆出全J獨立檢定。T5 Wald用非reference4限制的滿rank矩陣。

驗證包含對角K=HC0、獨立雙迴圈outer products、相同點／cutoff／遠點、排列／單位不變、各score、fullH、負特徵值／奇異／病態／不對稱拒絕與AME Delta。這些是算式資格，無法建立有限456里／單市／12區之coverage或一致性。核函數與頻寬不依真實效果、p或SE選擇。
''',
    '## H. Multiple Testing and Robustness\n\n### 表11 — Robustness Matrix\n\n'+mdtable(read(OUT/'association_robustness_protocol.json')['matrix']),
    '''Holm提案固定11比較、FWER .05，條件是原模型式p值有效；可以相依，不能修復無效空間p。NA檢定原位置保留，校正內用明示保守1作placeholder，actual／adjusted仍NA；不縮小家族或替換T5全域假說。補充／探索分開，180組探索不自動變正式p家族；FDR需另定家族與相依條件。

未來殘差Moran：Queen主、其餘三W對照；按實際模型樣本取誘導子圖並重row-standardize，孤立0權重與成分、ID對應完整保存。不造鄰居、不自動做iid殘差置換推論。3scalar＋T5全5closure殘差＋3counts共11向量×4W＝44診斷提案，不把5組成殘差當獨立證據。

LODO對7主模型逐12區共84次，重建dummy、固定研究概念，非預測CV或12個獨立CI。Annual各年度真B1、固定B2/B3與晚期MRT限制並列；不能以一個p<.05另一個>.05推差異。S1–S3只用既有相容分子／分母／面積／環境；完整T5/C4只有S0。R20只用現成C、排明確True10留Unknown418。不做全排列／結果挑規格。

### 表12 — Model Failure Policy

'''+mdtable(read(OUT/'model_failure_policy.json')['rules']),
    '## I. Workload and Final Method Recommendation\n\n### 表13 — Future Model Budget\n\n'+mdtable(budget),
    '### 表14 — Method Recommendation\n\n'+mdtable(methods['methods']),
    '### 表15 — Pending Human Decisions\n\n'+mdtable([{'decision':x,'suggested_choice':'審閱proposed_v1_0與具體Registry後採決','supporting_evidence':'人工方法／原資料資格／反證完整保存','limitation':'無真實直接關聯；不代表模型假設或有限空間推論成立','approval_required':True} for x in methods['pending']]),
    '''合計175fit為有界上限，含18來源資格條件式及4NB方法條件式，非全部已可進入正式研究。63covariance-only已含7個主模型×2kernels×3bands共42、HC0／HC1共14、12districtcluster共7；點估計不隨covariance改變。未來實作每fit需唯一modelID、精確樣本／X／offset／weights與輸入SHA，停止／失敗也留記錄；不為每個hypothesis、AME或頻寬重fit。

本次34保守計費嘗試的明細：fractional9、composition17、count8（含原NB內部Poisson1）、額外Spatialfit0。2次composition在類別／rank檢查即拒絕，32次實際估計含解析OLS1；其餘31數值優化。NB內部初始化事後由保存呼叫與已安裝原始碼確認並補登，未假稱事前個別instrument。未重做已保存模型。技術驗證不以成功收斂次數當研究成功率。
''',
    '## J. Technical Delivery and Human Review\n\n### 表16 — Final Execution Status\n\n'+mdtable([
    {'status':'Chapter5學生驗收／F+／01–07','result':'Approved within respective scopes; teacher/team unconfirmed'},
    {'status':'Existing variables deleted / new substantive','result':'0 /0'},
    {'status':'New clustering / original refits','result':'0 /0'},
    {'status':'Synthetic estimator calls / charged attempts','result':'32 /34 (2precheck rejections;31optimizer invocations)'},
    {'status':'Real correlations / models / residuals','result':'0 /0 /0'},
    {'status':'Numerical checks / data+authorization checks','result':f"{numer['test_count']} /{data['count']} (including21 authorization negatives)"},
    {'status':'Composition method / SpatialHAC','result':'Numerical fixtures qualified; model-based substantive inference and adoption pending; NB2 spatial withheld'},
    {'status':'Final statistical protocol approved /6.2 execution','result':'False /False'},
    {'status':'Git writes / live remote','result':'0 /Unverified; no fetch'},
    {'status':'Human review / next action','result':'Pending /STOP'}]),
    '### 正式Notebook乾淨執行\n\n'+mdtable([execution]),
    f'''\n正式[Notebook](../{NB})保留教師Background順序、套件、原處理層實際前十筆、所有使用變數摘要及The actual analysis starts below。28研究章節／20新PNG；乾淨review只讀輸出，fit0；不產生HTML或安裝環境。原資料以既有`__MISSING__`token讀為NA；首次一般讀法未識別此token導致資格斷言失敗，修正讀法後重核，資料bytes不變。類別摘要分母為全部非缺失，SD ddof1、linear quantile。

獨立數值以closed form、中心差分、獨立套件與巢狀雙迴圈核對，不以重叫同helper自證。另直接讀CSV逐里核對T/N、九組成closure／年度加總、NA、樣本與21授權拒絕。原Validator不改、3,033斷言通過後僅舊Git-session guard觸發；因學生已提交U58至新HEAD，該歷史guard不等於資料失敗，另用本次Git baseline核對。舊expected未換成新觀測hash。

Method Helpers在`finding/association_methods/`，不含import-time資料讀取或fit；人工runner不讀真實事故／環境資料。NPZ明示人工且不可pickle載入；保存完整score、H、參數、預測、case、warnings及ledger。固定數值容許誤差不放寬，NB參數座標錯配與其未收斂分別記錄。

PROJECT只更新首組focus／constraints與追加Unit6.1歷史／資料索引／貢獻待確認；保留原題目歷史、所有舊內容與三共同作者。DA詹明翰、DE謝子詮、PM曾翊涵為預定工作責任，不推定個別人工完成。Git維持`main`與本次起始`f5ccbd666e4e8da9cc443bef6c3414f291f7c277`，stage空；學生本機已提交U58不代表已驗證即時遠端推送。本次不fetch或stage／commit／push／reset／換分支。

ModeA既有Windows DSSI kernel，無套件／環境／ACL／安全變更；FullModeB／跨機器未驗證，原固定ZIP及授權依賴保持。完整[方法提案](../finding/assets/taipei_association_research_design_method_validation/chapter6_association_protocol_proposed_v1_0.json)、[交接](../finding/assets/taipei_association_research_design_method_validation/unit62_handoff.json)、[manifest](../finding/assets/taipei_association_research_design_method_validation/delivery_manifest.json)列精確SHA。manifest自身與兩份同內容敘述報告排除以免循環；其餘正式程式／Notebook／JSON／CSV／NPZ／PNG及PROJECT逐檔bytes／SHA。

### 78項驗收

''']
    if (OUT/'unit61_acceptance_review.json').exists():parts.append(mdtable(read(OUT/'unit61_acceptance_review.json')['criteria']))
    parts.append('\n### 方法來源與查閱範圍\n\n'+'\n\n'.join(f"[{r['author']} ({r['year']})]({r['url']})：{r['use']}。實際查閱：{r['access']}。" for r in read(OUT/'method_reference_registry.json')['references']))
    parts.append('\n\n**保存交付即STOP。學生先審閱Notebook、Finding07、11比較、目標／樣本／方程／完整組成、NB失敗、空間推論、Holm與模型預算，再核准正式協定及是否另授權6.2。** 學生自行VS Code檢閱／stage／commit／push；建議訊息：`Complete Unit 6.1 association design and statistical method validation`。Codex未執行Git寫入、真實關聯或後續研究。\n')
    txt='\n'.join(parts);(ROOT/REPORT).write_text(txt,encoding='utf8');(OUT/'unit61_completion_report.md').write_text(txt,encoding='utf8')

def build():references();figures();notebook();report();print('Built20figures, review Notebook and report draft; clean execution pending')
if __name__=='__main__':build()
