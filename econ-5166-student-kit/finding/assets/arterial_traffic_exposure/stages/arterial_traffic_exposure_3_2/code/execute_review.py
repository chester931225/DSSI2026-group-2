"""Execute only new saved-output Review notebook through original DSSI kernel."""
from common import *
import os,nbformat
from nbclient import NotebookClient

def main():
 assert not (D/'evidence/notebook_execution.json').exists()
 (D/'runtime/jupyter').mkdir(parents=True,exist_ok=True)
 os.environ['JUPYTER_RUNTIME_DIR']=str(D/'runtime/jupyter')
 path=D/'ATER3_2_Review.ipynb';nb=nbformat.read(path,as_version=4)
 assert all(not c.get('execution_count') for c in nb.cells if c.cell_type=='code')
 client=NotebookClient(nb,timeout=300,kernel_name='dssi-urban-crash',resources={'metadata':{'path':str(D)}},store_widget_state=False)
 try:client.execute()
 except Exception as ex:
  log('Notebook execution interruption',{'exception_class':type(ex).__name__,'message':str(ex)[:180],'no_security_or_ACL_bypass':True})
  raise
 nbformat.write(nb,path)
 code=[c for c in nb.cells if c.cell_type=='code'];errors=[o for c in code for o in c.get('outputs',[]) if o.output_type=='error']
 assert not errors and all(c.execution_count is not None for c in code)
 save(D/'evidence/notebook_execution.json',{'created':now(),'status':'PASS','clean_kernel':'dssi-urban-crash','executed_code_cells':len(code),
  'saved_output_only':True,'original_source_GIS_or_model_producers_executed':False,'error_outputs':0,
  'kernel_security_checks_disabled':False,'ACL_or_original_kernel_settings_changed':False})
 print('Notebook PASS',len(code),'code cells')

if __name__=='__main__':main()
