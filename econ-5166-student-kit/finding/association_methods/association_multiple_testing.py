"""Holm fixed-family correction, retaining unavailable test positions."""
import numpy as np
def holm(pvalues,unavailable_placeholder=True):
    p=np.asarray(pvalues,float);missing=np.isnan(p)
    if np.any((p[~missing]<0)|(p[~missing]>1)) or np.isinf(p).any():raise ValueError('Illegal p-values')
    if missing.any() and not unavailable_placeholder:raise ValueError('Unavailable test must retain declared family position')
    work=np.where(missing,1.,p);order=np.argsort(work,kind='stable');m=len(p);adjusted=np.empty(m);adjusted[order]=np.minimum(1,np.maximum.accumulate((m-np.arange(m))*work[order]));actual=adjusted.copy();actual[missing]=np.nan
    return {'actual_raw':p,'adjustment_inputs':work,'adjusted_actual':actual,'adjusted_with_placeholders':adjusted,'unavailable':missing,'family_size':m,'placeholder_is_not_empirical_p':True}
