"""Parameter-wide descriptive supplement from saved120 artificial roots; no refitting."""
from chapter7_batch3_control import *
def review():
 rows=[]
 for j in range(4):
  for k,name in enumerate(['N','I','O']):
   dif=[];approx=[];actual=[];hd=[]
   for rep in range(10):
    tag=f'T{j}-{rep:03d}';b=dict(np.load(I/'artificial_fits'/(tag+'-base'+str(k)+'.npz')));r=dict(np.load(I/'artificial_fits'/(tag+'-perturb'+str(k)+'.npz')));step=np.linalg.solve(b['H'],r['delta']);exact=r['theta']-b['theta'];dif.append(step-exact);approx.append(step[6]);actual.append(exact[6]);hd.append(np.linalg.norm(r['H']-b['H'])/np.linalg.norm(b['H']))
   dif=np.array(dif);error=np.array(approx)-np.array(actual);sd=np.std(actual,ddof=1);rows.append(dict(scenario=f'DGP-T{j}',model=name,artificial_reference_cases=10,mean_max_abs_parameter_error=np.max(abs(dif),axis=1).mean(),maximum_abs_parameter_error=abs(dif).max(),JF_RMSE_over_reference_SD=np.sqrt(np.mean(error**2))/sd,JF_MAE_over_reference_SD=np.mean(abs(error))/sd,mean_relative_H_change=np.mean(hd),numeric_failures=0,status='Descriptive parameter-wide supplement; original frozen TC gates unchanged'))
 return pd.DataFrame(rows)
if __name__=='__main__':
 result=review();saved=pd.read_csv(I/'chapter7_temporal_parameter_approximation_validation.csv');assert np.allclose(result.select_dtypes('number'),saved.select_dtypes('number'));print('Parameter-wide saved-root supplement verified, optimizer0')
