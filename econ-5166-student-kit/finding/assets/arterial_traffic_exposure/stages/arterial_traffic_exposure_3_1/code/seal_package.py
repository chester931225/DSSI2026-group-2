"""Seal only this new finite delivery; never replace old expected seals."""
from control import *
import ast,re,csv,nbformat

def main():
 assert not (OUT/'output_manifest.json').exists()
 assert load(OUT/'independent_verification.json')['status']=='PASS'
 # Review proposal paths and actual contents again after documentation is final.
 for r in rows(OUT/'proposed_git_archive_allowlist.csv'):
  p=OUT/r['source_relative_path'];assert p.stat().st_size==int(r['bytes']) and sha(p)==r['sha256'];assert not (ROOT/r['proposed_archive_relative_path']).exists(),'Unexpected official copy already exists'
 for p in (OUT/'code').glob('*.py'):ast.parse(p.read_text(encoding='utf-8-sig'),filename=p.name)
 master=rows(OUT/'village_traffic_eligibility_456.csv');assert len(master)==456
 # Local report links must resolve; web attributions are not fetched.
 bad=[]
 for p in OUT.glob('*.md'):
  for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
   if target.startswith(('http://','https://','#')):continue
   f=(p.parent/target.split('#')[0].strip('<>'))
   if not f.exists():bad.append({'file':p.name,'target':target})
 assert not bad,bad
 n=nbformat.read(OUT/'ATER3_1_Review.ipynb',as_version=4);assert all(c.execution_count is not None for c in n.cells if c.cell_type=='code')
 assert not git('diff','--name-only').strip() and not git('diff','--cached','--name-only').strip()
 assert git('rev-parse','HEAD').decode().strip()==load(OUT/'protection_baseline.json')['expected_head']
 # Refresh table schema metadata for final extra flags and newly generated diagnostics.
 schemas=[]
 for p in sorted(OUT.glob('*.csv')):
  with p.open(encoding='utf-8-sig',newline='') as f:reader=csv.reader(f);fields=next(reader);count=sum(1 for _ in reader)
  schemas.append({'file':p.name,'rows':count,'columns':fields,'encoding':'UTF-8 BOM','unknown_scalar':'empty => NA, never fill0','JSON_columns':'Lists/dicts are JSON strings; do not split on commas','role':'Traffic-only derived qualification/provenance; original scope remains'})
 schema=load(OUT/'output_schema_registry.json');schema['tables']=schemas;schema['final_schema_updated']=NOW
 # Schema is already in the proposed list; avoid changing an expected after publication plan.
 # Save final supplemental schema as its own local evidence, preserving proposed earlier schema.
 save('evidence/final_output_schema_registry.json',schema)
 save('evidence/final_delivery_check.json',{'created':NOW,'local_markdown_links':'PASS','python_static_parse':'PASS','proposed_files_SHA':'PASS','official_copies_created':0,'Git_HEAD_unchanged':True,'tracked_diff':'','staged_diff':'','Notebook_final_saved':'PASS','final_schema':'evidence/final_output_schema_registry.json','P21':'STOP','formal_progress':87})
 ff=[]
 for p in sorted(OUT.rglob('*')):
  if not p.is_file() or 'runtime' in p.relative_to(OUT).parts or p.name=='output_manifest.json':continue
  ff.append({'relative_path':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
 save('output_manifest.json',{'created':NOW,'scope':'Only ATER3.1 new deliverables excluding self and runtime; not old full seal or a published subset seal','files':ff,'count':len(ff),'total_bytes':sum(r['bytes'] for r in ff),'excluded':'runtime caches/security connection/history files; output_manifest self','proposed_only_no_official_archive_copy':True})
 print({'sealed_files':len(ff),'bytes':sum(r['bytes'] for r in ff),'Git_mutation':False,'P21':'STOP','formal_progress':87})

if __name__=='__main__':main()
