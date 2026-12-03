"""Execute just the new saved-result review notebook; never fit or re-estimate."""
import os,sys,asyncio,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TEMP=ROOT/'data/temp/unit65a_review'
for key,sub in [('JUPYTER_RUNTIME_DIR','runtime'),('JUPYTER_CONFIG_DIR','config'),('IPYTHONDIR','ipython'),('MPLCONFIGDIR','mpl'),('TEMP','runtime'),('TMP','runtime')]:
    p=TEMP/sub;p.mkdir(parents=True,exist_ok=True);os.environ[key]=str(p)
os.environ['JUPYTER_PATH']=str(ROOT/'.venv/share/jupyter');os.environ['PYTHONDONTWRITEBYTECODE']='1'
if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
import nbformat
from nbclient import NotebookClient
from unit65a_control import OUT,sha,write,read
path=ROOT/'finding/taipei_ppml_numerical_remediation_final_qualification.ipynb'
ledger_before=sha(OUT/'attempt_ledger.json');cov_before=sha(OUT/'covariance_operation_ledger.json');n=nbformat.read(path,4);start=time.perf_counter()
NotebookClient(n,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(ROOT)}}).execute()
nbformat.write(n,path)
errors=[o for c in n.cells if c.cell_type=='code' for o in c.get('outputs',[]) if o.output_type=='error']
assert ledger_before==sha(OUT/'attempt_ledger.json') and cov_before==sha(OUT/'covariance_operation_ledger.json')
record={'path':path.relative_to(ROOT).as_posix(),'clean_kernel':True,'kernel':'DSSI Urban Crash','code_cells':sum(c.cell_type=='code' for c in n.cells),'PNG':sum('image/png' in o.get('data',{}) for c in n.cells for o in c.get('outputs',[])),'errors':len(errors),'seconds':time.perf_counter()-start,'SHA':sha(path),'mode':'Mode A saved-output review','fit_calls':0,'new_covariance_evaluations':0,'new_Moran_evaluations':0,'original_packages_environment_ACL_security_changes':False,'Full_Mode_B_verified':False}
if (OUT/'notebook_execution.json').exists():
    history=read(OUT/'notebook_execution_history.json') if (OUT/'notebook_execution_history.json').exists() else []
    history.append(read(OUT/'notebook_execution.json'));write(OUT/'notebook_execution_history.json',history)
write(OUT/'notebook_execution.json',record);print(record)
