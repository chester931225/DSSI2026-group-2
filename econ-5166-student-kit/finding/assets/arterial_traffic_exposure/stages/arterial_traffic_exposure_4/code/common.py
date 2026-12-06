"""New ATER-4/5/6 helpers. No upstream producers imported or executed."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import csv, hashlib, json, os, sys
import pandas as pd
import numpy as np

K=Path(__file__).resolve().parents[4]
R=K.parent
T=K/'data/temp'
D=T/'arterial_traffic_exposure_4'
IDS=['6300600008','6300600011','6300400010','6300400025','6300300012','6300300014','6300300041']
EXPECTED_COUNTS=dict(zip(IDS,[75,153,115,98,40,102,172]))
P=T/'arterial_traffic_exposure_3_3';W=T/'arterial_traffic_exposure_3_4r';C=T/'arterial_traffic_exposure_3_1c'
S32=T/'arterial_traffic_exposure_3_2'
CLASSES=['SELECTED_SURVEY_INTERSECTION','SELECTED_SEGMENT_NON_ENDPOINT','OTHER_ROAD_CANDIDATE',
         'OUTSIDE_SELECTED_SCOPE','AMBIGUOUS','UNMATCHED','INVALID_OR_MISSING_COORDINATE']
FOOT='臺北市警察局交通大隊／交工處／固定里界；©OpenStreetMap contributors / ODbL。工作datum未認證；條件式探索，非交通暴露事故率。'

def now():return datetime.now(ZoneInfo('Asia/Taipei')).isoformat()
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def write(p,s):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def save(p,obj):write(p,json.dumps(obj,ensure_ascii=False,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x))+'\n')
def table(p,df,columns=None):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 if not isinstance(df,pd.DataFrame):df=pd.DataFrame(df,columns=columns)
 data=df.to_csv(index=False,lineterminator='\n').encode('utf-8-sig')
 if p.exists():
  assert p.read_bytes()==data,('Refuse differing existing artifact',p)
 else:
  with p.open('xb') as f:f.write(data)
def load(p,**kwargs):return pd.read_csv(p,dtype={'village_id':str,'village_a':str,'village_b':str},**kwargs)
def arr(v):return json.loads(v) if isinstance(v,str) and v.strip() else []
def pin(p,columns=None,role='read-only research source'):
 return dict(path=Path(p).relative_to(K).as_posix(),bytes=Path(p).stat().st_size,sha256=sha(p),columns=columns,role=role)
def verify_pins(root):
 for row in read(root/'source_input_pins.json')['files']:assert sha(K/row['path'])==row['sha256'],row['path']
def cp(root,num,outputs,next_step,status='PASS',limits=None):
 save(root/f'evidence/CP{num:02}.json',dict(checkpoint=f'CP{num:02}',created=now(),status=status,
  Protocols={p.name:sha(p) for p in sorted(root.glob('*Protocol.json'))},
  source_pins_sha256=sha(root/'source_input_pins.json') if (root/'source_input_pins.json').exists() else None,
  outputs=[dict(path=Path(p).relative_to(root).as_posix(),sha256=sha(p),bytes=Path(p).stat().st_size) for p in outputs],
  next_step=next_step,limits=limits or ['CONDITIONAL_EXPLORATORY; datum/precision not certified','No causal or annual-exposure interpretation'],progress=87,P21='STOP'))
def plots(root):
 os.environ['MPLCONFIGDIR']=str(root/'runtime/matplotlib')
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})
 return plt
def finish(root,fig,name,title,source,registry):
 p=root/'figures'/name;p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists()
 fig.suptitle(title,fontsize=13);fig.text(.01,.015,FOOT,fontsize=7)
 fig.tight_layout(rect=(0,.06,1,.94));fig.savefig(p,dpi=140)
 import matplotlib.pyplot as plt
 plt.close(fig)
 registry.append(dict(figure='figures/'+name,title=title,source_tables=source,publication='REVIEW_AGGREGATE_ONLY',exact_event_points=False,attribution=FOOT))
def summary(root,tables):
 numeric=[];category=[]
 for name,df in tables.items():
  for col,x in df.items():
   if pd.api.types.is_numeric_dtype(x) and not pd.api.types.is_bool_dtype(x) and col not in ['village_id','year','source_year','calendar_year','radius_m']:
    v=x.dropna();numeric.append(dict(table=name,variable=col,N=len(x),valid_N=len(v),missing_N=int(x.isna().sum()),mean=v.mean(),min=v.min(),P25=v.quantile(.25),median=v.median(),P75=v.quantile(.75),max=v.max(),SD=v.std(ddof=1)))
   else:
    v=x.dropna().astype(str)
    for val,n in v.value_counts().head(10).items():category.append(dict(table=name,variable=col,N=len(x),valid_N=len(v),missing_N=int(x.isna().sum()),value=val,count=n,percent_nonmissing=100*n/len(v) if len(v) else None))
 table(root/'numeric_variable_summary.csv',numeric);table(root/'categorical_variable_summary.csv',category)
def notebook(root,name,tables,figs,findings,stage):
 import nbformat as nb
 summary(root,{n:load(root/n) for n in tables})
 bindings={n:sha(root/n) for n in tables+['numeric_variable_summary.csv','categorical_variable_summary.csv']+[x['figure'] for x in figs]}
 cells=[nb.v4.new_markdown_cell(f'''# Background
- **Author**: 謝子詮（既有PROJECT確認）；Codex技術協助，研究接受待學生審查。
- **Created At**: {now()}
- **Research Motivation and Context (why are we interested in the findings?)**: {stage}。讀取本目錄保存表，來源／資料建構見README、Protocol及source_input_pins；精確路徑與SHA綁定如下。只Review彙整輸出，無事件點、來源重算或模型。
- **Main Findings and Takeaways**: {findings}
- **Future Direction**: 待人工研究驗收及另授權正式增量封存。正式87%，P21 STOP。'''),
 nb.v4.new_code_cell('from pathlib import Path\nimport hashlib,json,pandas as pd\nfrom IPython.display import display,Image\nD=Path.cwd()'),
 nb.v4.new_code_cell('EXPECTED='+repr(bindings)+'\nfor n,h in EXPECTED.items():\n    assert hashlib.sha256((D/n).read_bytes()).hexdigest()==h\ntables={}\nfor n in '+repr(tables)+':\n    tables[n]=pd.read_csv(D/n,dtype={"village_id":str,"village_a":str,"village_b":str})\n    print(n,tables[n].shape)\n    display(tables[n].head(10))'),
 nb.v4.new_markdown_cell('## 完整變數摘要\n有效N及缺失、均值／樣本SD／分位；類別比例分母為全部非缺失值，前10類不是分母。本研究依授權不作新檢定／CI。'),
 nb.v4.new_code_cell("display(pd.read_csv(D/'numeric_variable_summary.csv'))\ndisplay(pd.read_csv(D/'categorical_variable_summary.csv'))"),
 nb.v4.new_markdown_cell('## The actual analysis starts below\n所有空間結果都是工作datum下的條件式候選分類；可靠道路匹配資格未取得。數值0是本情境觀測計數，不是真實風險0；NA不是0。')]
 for n in tables:cells += [nb.v4.new_markdown_cell('### '+n),nb.v4.new_code_cell('display(tables['+repr(n)+'])')]
 for row in figs:cells += [nb.v4.new_markdown_cell('### '+row['title']+'\n來源：'+row['source_tables']+'。條件式／描述性，請與Completion Report限制併讀。'),nb.v4.new_code_cell('display(Image(filename=str(D/'+repr(row['figure'])+')))')]
 obj=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'dssi-urban-crash','display_name':'DSSI Urban Crash','language':'python'}})
 p=root/name;assert not p.exists();nb.write(obj,p)
def execute(root,name):
 import nbformat
 from nbclient import NotebookClient
 runtime=root/'runtime/jupyter';runtime.mkdir(parents=True,exist_ok=True);os.environ['JUPYTER_RUNTIME_DIR']=str(runtime)
 p=root/name;obj=nbformat.read(p,4);assert not any(c.get('execution_count') for c in obj.cells if c.cell_type=='code')
 NotebookClient(obj,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(root)}},store_widget_state=False).execute()
 nbformat.write(obj,p)
 cc=[c for c in obj.cells if c.cell_type=='code'];assert all(c.execution_count is not None for c in cc)
 assert not any(o.output_type=='error' for c in cc for o in c.get('outputs',[]))
 save(root/'evidence/notebook_execution.json',dict(status='PASS',clean_kernel='dssi-urban-crash',code_cells=len(cc),embedded_PNGs=sum('image/png' in o.get('data',{}) for c in cc for o in c.outputs),saved_aggregate_results_only=True,security_disabled=False))
def seal(root,stage):
 assert read(root/'independent_verification.json')['status']=='PASS'
 files=[dict(relative_path=p.relative_to(root).as_posix(),sha256=sha(p),bytes=p.stat().st_size) for p in sorted(root.rglob('*')) if p.is_file() and not p.is_relative_to(root/'runtime') and p.name!='output_manifest.json' and '__pycache__' not in p.parts]
 save(root/'output_manifest.json',dict(stage=stage,created=now(),status='TECHNICALLY_VALID_WITH_RESEARCH_LIMITATIONS',files=files,self_excluded=True,progress=87,P21='STOP',Git_writes=False))
