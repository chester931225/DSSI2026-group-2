"""Explicit user-specified group contrasts using independently verified saved summaries."""
from common import *
import math,shutil

def main():
 a=pd.read_csv(D/'candidate_population_comparison.csv');idx=a.set_index(['group','variable']);rows=[]
 pairs=[('A','UPDATED_114','NON_CANDIDATE_342',False),('B','ORIGINAL_104','NEW_10',False),
        ('C','ORIGINAL_104','UPDATED_114',True),('D1','ORIGINAL_104','ALL_456',True),
        ('D2','NEW_10','ALL_456',True),('D3','UPDATED_114','ALL_456',True)]
 for label,x,y,overlap in pairs:
  for variable in a.variable.unique():
   q=idx.loc[(x,variable)];r=idx.loc[(y,variable)];sd=math.sqrt((q.SD**2+r.SD**2)/2)
   rows.append({'comparison':label,'group':x,'reference':y,'variable':variable,'group_N_valid':q.N_valid,'reference_N_valid':r.N_valid,
     'group_mean':q.Mean,'reference_mean':r.Mean,'group_SD':q.SD,'reference_SD':r.SD,'mean_difference_group_minus_reference':q.Mean-r.Mean,
     'SMD_disjoint_groups':(q.Mean-r.Mean)/sd if not overlap and sd>0 else np.nan,'overlapping_populations':overlap,
     'SMD_reference_rule':'Direct disjoint descriptive contrast' if not overlap else 'NA here; original104/updated114 named-complement SMD remains in originalregistry',
     'p_value':np.nan,'no_test_or_case_selection':True})
 out('direct_research_group_comparison.csv',rows)
 report=D/'ATER_3_2_Completion_Report.md';old=sha(report)
 shutil.copyfile(report,D/'evidence/report_before_final_documentation.md')
 report.write_text(report.read_text(encoding='utf-8')+'\n最後文件補充：[直接群體比較](direct_research_group_comparison.csv)明列A114對342、B原104對新增10、C原104對114及D各群體對全456的均值／SD／差。只有互斥群體列直接描述性SMD，重疊比較不列直接SMD，原各自補集SMD另存。未加檢定、門檻或排名。[AM字典補充](integration_dictionary_exact_AM_addendum.csv)補列本輪可選AM欄位，與主字典及最後schema併讀；沒有新增觀測。重現末段另依序執行code/final_dictionary_scope.py及code/compare_scopes.py，再製作最後封存提案與seal。\n',encoding='utf-8')
 save(D/'evidence/direct_group_comparison_audit.json',{'created':now(),'rows':len(rows),'source_summary_sha256':sha(D/'candidate_population_comparison.csv'),
  'comparisons':'Pre-specified userA/B/C/D, no residual-driven group definition','before_report_sha256':old,'final_report_sha256':sha(report),
  'original_group_Q_models_unchanged':True})
 print('Saved explicitA/B/C/D group contrasts; no inference or source changes')

if __name__=='__main__':main()
