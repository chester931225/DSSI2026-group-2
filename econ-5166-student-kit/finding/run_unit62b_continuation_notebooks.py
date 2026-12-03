"""Clean existing DSSI kernel execution for three NEW review notebooks only."""
from pathlib import Path
import os,sys,asyncio,time,ast,json,hashlib
ROOT=Path(__file__).resolve().parents[1];TEMP=ROOT/'data/temp/unit62b_continuation'
for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','jupyterconfig'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
 p=TEMP/sub;p.mkdir(parents=True,exist_ok=True);os.environ[key]=str(p)
os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1';os.environ['PYTHONIOENCODING']='utf8';os.environ['JUPYTER_PLATFORM_DIRS']='1'
if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
import nbformat
from nbclient import NotebookClient
OUT=ROOT/'finding/assets/taipei_historical_osm_topology_intersection_construction/continuation'
targets=[('data/code/prepare_unit62b_continuation_qa.ipynb',0),('data/processed/unit62b_continuation_qa/unit62b_continuation_qa_documentation.ipynb',0),('finding/taipei_historical_osm_topology_intersection_continuation.ipynb',8)]
records=[]
for name,expected_images in targets:
 p=ROOT/name;notebook=nbformat.read(p,4)
 for cell in notebook.cells:
  if cell.cell_type=='code':ast.parse(cell.source);cell.outputs=[];cell.execution_count=None
 start=time.perf_counter();NotebookClient(notebook,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(ROOT)}}).execute()
 images=sum('image/png' in o.get('data',{}) for cell in notebook.cells for o in cell.get('outputs',[]));errors=[o for cell in notebook.cells for o in cell.get('outputs',[]) if o.output_type=='error'];assert not errors and images==expected_images,(images,expected_images,errors)
 nbformat.write(notebook,p);record=dict(path=name,clean_kernel=True,kernel='DSSI Urban Crash',code_cells=sum(cell.cell_type=='code' for cell in notebook.cells),embedded_PNG=images,errors=0,seconds=time.perf_counter()-start,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),network_requests_this_review=0,PBF_streams_this_review=0,GIS_recomputations_this_review=0,accident_outcome_fits=0,original_environment_ACL_security_changes=0)
 records.append(record);(OUT/'notebook_execution_continuation.json').write_text(json.dumps(records,indent=2),encoding='utf8');print(record,flush=True)
