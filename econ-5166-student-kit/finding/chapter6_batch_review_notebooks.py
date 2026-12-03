"""Clean-kernel review of explicitly named saved-result notebooks. No model calls."""
import os,sys,asyncio,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TEMP=ROOT/'data/temp/chapter6_batch_review'
for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','config'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
    p=TEMP/sub;p.mkdir(parents=True,exist_ok=True);os.environ[key]=str(p)
os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1'
if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
import nbformat
from nbclient import NotebookClient
from chapter6_batch_control import OUT,write,sha,read
allowed=['data/code/prepare_chapter6_topology_supplementary_layer.ipynb',
 'data/processed/chapter6_association/taipei_topology_supplementary_layer_documentation.ipynb',
 'finding/taipei_accident_composition_conditional_association.ipynb',
 'finding/taipei_accident_burden_conditional_association.ipynb',
 'finding/taipei_spatial_inference_robustness_analysis.ipynb']
paths=sys.argv[1:]
if not paths:raise SystemExit('Supply explicit notebook paths')
records=read(OUT/'notebook_execution.json') if (OUT/'notebook_execution.json').exists() else []
for rel in paths:
    assert rel in allowed,rel
    path=ROOT/rel;n=nbformat.read(path,as_version=4);t=time.perf_counter()
    NotebookClient(n,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(ROOT)}}).execute()
    nbformat.write(n,path)
    errors=[o for c in n.cells if c.cell_type=='code' for o in c.get('outputs',[]) if o.output_type=='error']
    row={'path':rel,'clean_kernel':True,'code_cells':sum(c.cell_type=='code' for c in n.cells),
         'PNG':sum('image/png' in o.get('data',{}) for c in n.cells for o in c.get('outputs',[])),
         'errors':len(errors),'seconds':time.perf_counter()-t,'sha256':sha(path),'review_fit_calls':0,
         'packages_environment_ACL_security_changed':False}
    records=[r for r in records if r['path']!=rel]+[row];write(OUT/'notebook_execution.json',records);print(row,flush=True)
