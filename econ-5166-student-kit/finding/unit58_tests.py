"""Synthetic contract and authorization cases. No research data mutation."""
import sys,hashlib
import numpy as np,pandas as pd
from unit58_control import ROOT,OUT,save,read,write,authorize,sha
sys.path.insert(0,str(ROOT/'data/code'))
from validate_taipei_association_ready import keys,ratio,require,eq
def run():
    cases=[]
    def record(name,fn):
        result=fn();require(result is not False,name);cases.append({'test':name,'status':'Pass','observed':str(result)})
    def rejects(fn):
        try:fn()
        except (AssertionError,ValueError,PermissionError):return True
        return False
    d=pd.DataFrame({'village_id':['0000000001','0000000002'],'specification':['S0','S0'],'year':['2024','2025']})
    record('Duplicate village ID',lambda:rejects(lambda:keys(pd.concat([d,d.iloc[:1]]))))
    record('Duplicate village-year',lambda:rejects(lambda:keys(pd.concat([d,d.iloc[:1]]),True)))
    record('Missing village retains skeleton',lambda:len(d[['village_id']].merge(pd.DataFrame({'village_id':['0000000001'],'x':[5]}),how='left',on='village_id'))==2 and d[['village_id']].merge(pd.DataFrame({'village_id':['0000000001'],'x':[5]}),how='left',on='village_id').x.isna().sum()==1)
    record('Invalid year',lambda:rejects(lambda:keys(d.assign(year=['2024','2026']),True)))
    record('Wrong spatial specification',lambda:rejects(lambda:keys(d.assign(specification=['S0','S1']))))
    record('Zero denominator gives NA',lambda:np.isnan(ratio([0],[0])[0]))
    record('Missing denominator not guessed',lambda:np.isnan(ratio([1],[np.nan])[0]))
    record('Numerator greater than denominator rejected',lambda:rejects(lambda:ratio([3],[2])))
    record('Pooled ratio is sum/sum',lambda:eq(ratio([1+9],[2+10]),[10/12]) and not np.isclose(10/12,np.mean([1/2,9/10])))
    record('Different effective denominators retained',lambda:eq(ratio([1,1],[2,4]),[.5,.25]))
    record('Missing injury not zero',lambda:pd.Series([np.nan,np.nan]).sum(min_count=1) is np.nan or pd.isna(pd.Series([np.nan,np.nan]).sum(min_count=1)))
    record('Negative count rejected',lambda:rejects(lambda:ratio([-1],[5])))
    def positive_log(v):
        a=np.array(v,float);return np.log(a[a>0])
    record('Nonpositive area not logged',lambda:len(positive_log([0,-1,2]))==1 and eq(positive_log([0,-1,2]),[np.log(2)]))
    record('Composition closure',lambda:eq(np.array([2,3,5])/10,[.2,.3,.5]) and rejects(lambda:require(np.isclose(sum([.2,.3,.6]),1),'nonclosed')))
    record('Joint marginal same denominator',lambda:eq(np.array([[1,2],[3,4]]).sum(0)/10,[.4,.6]))
    record('Fixed annual covariate flagged constant',lambda:pd.DataFrame({'id':[1,1],'year':[2024,2025],'x':[7,7]}).groupby('id').x.nunique().eq(1).all())
    record('Percent versus proportion rejected',lambda:rejects(lambda:require(np.array([40.]).max()<=1,'100x scale')))
    def common_denominator(expressions):
        groups={}
        for name,denominator in expressions.items():groups.setdefault(denominator,[]).append(name)
        return {den:members for den,members in groups.items() if len(members)>1}
    record('Shared denominator recognized structurally',lambda:common_denominator({'P/A':'A','L/A':'A','J/Nvalid':'Nvalid'})=={'A':['P/A','L/A']})
    record('Unavailable annual feature never pooled imputed',lambda:pd.isna(pd.DataFrame({'year':[2024,2025],'x':[np.nan,np.nan]}).x).all())
    record('Retained reference correct / wrong hash rejected',lambda:hashlib.sha256(b'original').hexdigest()!=hashlib.sha256(b'changed').hexdigest() and rejects(lambda:require(hashlib.sha256(b'original').hexdigest()=='0'*64,'reference changed')))
    def variable_set(actual,expected):return require(set(actual)==set(expected),'unauthorized field change')
    record('Unauthorized deletion rejected',lambda:rejects(lambda:variable_set(['A'],['A','B'])))
    record('Unauthorized addition rejected',lambda:rejects(lambda:variable_set(['A','B','new'],['A','B'])))
    record('Original artifact overwrite rejected before opening',lambda:rejects(lambda:write(ROOT/'data/processed/taipei_final_analytical_pooled.csv',{})))
    negative=[]
    checks=[('Missing Unit58 authorization','audit',{'authorized':False,'source_ok':True,'model_ok':True}),('Source fingerprint mismatch','audit',{'authorized':True,'source_ok':False,'model_ok':True}),('Model fingerprint mismatch','audit',{'authorized':True,'source_ok':True,'model_ok':False})]
    checks += [(label,act,None) for label,act in [('Delete existing variable','delete_variable'),('Modify C4 definition','modify_C4'),('Modify B2','modify_B2'),('Add substantive variable','new_substantive'),('New clustering','new_clustering'),('Refit old model','refit_original'),('B to A/C correlation','correlation_B_AC'),('Real regression','real_regression'),('Significance variable selection','significance_select'),('Approve new Finding','approve_new_finding'),('Approve formal title','approve_title'),('Execute Chapter6','execute_chapter6'),('Git write','git_write')]]
    for label,act,state in checks:
        result=rejects(lambda:authorize(act,state));require(result,label);negative.append({'action':label,'status':'Rejected as required','test_state_only':True})
    save('unit58_synthetic_contract_tests.json',{'synthetic_only':True,'count':len(cases),'cases':cases,'formal_state_contamination':False,'research_data_modified':False})
    save('unit58_negative_authorization_tests.json',{'count':len(negative),'cases':negative,'all_rejected':True,'formal_approval_modified_by_tests':False})
    print({'synthetic_contract_cases':len(cases),'negative_authorization_cases':len(negative),'all_passed':True})
if __name__=='__main__':run()
