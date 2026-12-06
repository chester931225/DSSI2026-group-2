"""Pure new review helpers. Static saved geometry/outputs only; no old producers."""
from pathlib import Path
import json,hashlib,collections
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import geopandas as gp
from shapely import wkt
plt.rcParams.update({'font.family':['Microsoft JhengHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':10})
FOOT='既有臺北市研究／交工處及固定456里界；©OpenStreetMap contributors / ODbL。指定日原生事件代理，非完整交通暴露；Outcome-aware目的性案例。'

def finish(root,fig,name,title,sources,registry):
 fig.suptitle(title,fontsize=14);fig.text(.01,.012,FOOT,fontsize=8)
 fig.tight_layout(rect=(0,.05,1,.94));p=root/'figures'/name;p.parent.mkdir(exist_ok=True);assert not p.exists();fig.savefig(p,dpi=135);plt.close(fig)
 registry.append({'figure':'figures/'+name,'title':title,'source_tables':sources,'attribution':FOOT,'accident_event_points':False,'new_spatial_matching':False})

def polygons(k,master):
 g=gp.read_file(k/'data/raw/G97_A_CAVLGE_P.shp',columns=['CPTVID','geometry']);g['village_id']=g.CPTVID.astype(str)
 assert len(g)==456 and g.crs.to_epsg()==3826
 return g.merge(master,on='village_id',validate='one_to_one')

def map_ids(ax,g,ids,title,roads=None,label=False):
 g.plot(ax=ax,color='#eeeeee',edgecolor='#c2c2c2',linewidth=.2)
 sub=g.loc[g.village_id.isin(ids)]
 if len(sub):sub.plot(ax=ax,color='#e79237',edgecolor='#533c13',linewidth=.7)
 if roads is not None:
  for geo in roads:
   if geo.is_empty:continue
   if geo.geom_type=='LineString':ax.plot(*geo.xy,color='#167ca6',lw=1)
   elif hasattr(geo,'geoms'):
    for ln in geo.geoms:
     if ln.geom_type=='LineString':ax.plot(*ln.xy,color='#167ca6',lw=1)
 if label:
  for _,r in sub.iterrows():
   pt=r.geometry.representative_point();ax.text(pt.x,pt.y,r.village_name,fontsize=7)
 ax.set(title=title,xlabel='TWD97 / TM2 Easting (m)',ylabel='TWD97 / TM2 Northing (m)');ax.set_aspect('equal')

def summarize(root,tables):
 numeric=[];categorical=[]
 for name,df in tables:
  for col in df:
   x=df[col];num=pd.to_numeric(x,errors='coerce')
   isnum=pd.api.types.is_numeric_dtype(x) and not pd.api.types.is_bool_dtype(x) and col not in ['village_id','village_a','village_b','year','calendar_year']
   if isnum:
    v=num.dropna();numeric.append(dict(table=name,variable=col,N=len(x),valid_N=len(v),missing_N=x.isna().sum(),mean=v.mean(),min=v.min(),P25=v.quantile(.25),median=v.median(),P75=v.quantile(.75),max=v.max(),SD=v.std(ddof=1)))
   else:
    vals=x.dropna().astype(str);n=len(vals)
    for value,count in vals.value_counts().head(10).items():categorical.append(dict(table=name,variable=col,N=len(x),valid_N=n,missing_N=x.isna().sum(),value=value,count=count,percent_nonmissing=100*count/n if n else None,denominator='all nonmissing, not top10 subtotal'))
 pd.DataFrame(numeric).to_csv(root/'numeric_variable_summary.csv',index=False,encoding='utf-8-sig')
 pd.DataFrame(categorical).to_csv(root/'categorical_variable_summary.csv',index=False,encoding='utf-8-sig')

def notebook(root,k,name,tables,figs,findings):
 import nbformat as nbf
 nb=nbf.v4.new_notebook();cells=[]
 cells.append(nbf.v4.new_markdown_cell(f'''# Background
- **Author**: 學生署名待確認；Codex技術協助
- **Created At**: {__import__('datetime').date.today()}
- **Research Motivation and Context (why are we interested in the findings?)**: {name}，依使用者固定規格進行Outcome-aware目的性案例設計；輸入為本目錄已保存CSV，來源／Protocol／SHA見README與source_input_pins.json。僅Review保存結果，不重新配對、不執行模型、GIS或原始事件。
- **Main Findings and Takeaways**: {findings}
- **Future Direction**: 待學生接受；不執行ATER-4／5／6。正式87%，P21 STOP。
'''))
 cells.append(nbf.v4.new_code_cell("from pathlib import Path\nimport hashlib,json,pandas as pd\nfrom IPython.display import display,Image\nD=Path.cwd()\n"))
 bindings={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in tables+['numeric_variable_summary.csv','categorical_variable_summary.csv']+[r['figure'] for r in figs]}
 cells.append(nbf.v4.new_code_cell('EXPECTED='+repr(bindings)+"\nfor name,h in EXPECTED.items():\n    assert hashlib.sha256((D/name).read_bytes()).hexdigest()==h\ntables={}\nfor name in "+repr(tables)+":\n    tables[name]=pd.read_csv(D/name,dtype={'village_id':str,'village_a':str,'village_b':str})\n    print(name, tables[name].shape)\n    display(tables[name].head(10))"))
 cells.append(nbf.v4.new_markdown_cell('## 完整變數摘要\n數值含有效N、NA、均值、樣本SD及四分位；類別列前10項，比例分母是全部非缺失值。研究設計不作檢定／CI。'))
 cells.append(nbf.v4.new_code_cell("display(pd.read_csv(D/'numeric_variable_summary.csv'))\ndisplay(pd.read_csv(D/'categorical_variable_summary.csv'))"))
 cells.append(nbf.v4.new_markdown_cell('## The actual analysis starts below\n以下逐表核對已保存篩選／方案結果；重複里對、時窗與來源均不是獨立樣本。'))
 for n in tables[1:]:cells.append(nbf.v4.new_code_cell("print("+repr(n)+")\ndisplay(tables["+repr(n)+"])"))
 for r in figs:
  cells.append(nbf.v4.new_markdown_cell('### '+r['title']+'\n來源：'+r['source_tables']+'。圖示目的為比較資料資格／研究範圍，未呈現任何新微觀事故結果。'))
  cells.append(nbf.v4.new_code_cell('display(Image(filename=str(D/'+repr(r['figure'])+')))'))
 nb['cells']=cells;nb.metadata.kernelspec={'display_name':'DSSI Urban Crash','language':'python','name':'dssi-urban-crash'}
 path=root/name;assert not path.exists();nbf.write(nb,path)

def execute(root,name):
 import os,nbformat
 from nbclient import NotebookClient
 runtime=root/'runtime/jupyter';runtime.mkdir(parents=True,exist_ok=True);os.environ['JUPYTER_RUNTIME_DIR']=str(runtime)
 path=root/name;nb=nbformat.read(path,as_version=4)
 assert all(not c.get('execution_count') for c in nb.cells if c.cell_type=='code')
 client=NotebookClient(nb,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(root)}},store_widget_state=False)
 client.execute();nbformat.write(nb,path)
 cc=[c for c in nb.cells if c.cell_type=='code'];assert all(c.execution_count is not None for c in cc)
 return {'status':'PASS','clean_kernel':'dssi-urban-crash','executed_code_cells':len(cc),'errors':sum(o.output_type=='error' for c in cc for o in c.get('outputs',[])),'saved_output_only':True,'old_producers_GIS_models_events_executed':False,'security_checks_disabled':False,'ACL_or_kernel_configuration_changes':False}

