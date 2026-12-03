"""Final typography refresh and contact-sheet visual QA, saved results only."""
from chapter6_batch_delivery import *
from chapter6_batch_robustness_delivery import figures as figures65

def run():
    # Only redraw: no numerical estimation or original source preparation.
    for unit,fn in [('6.3',figures63),('6.4',figures64)]:
        f=asset(unit);fn(f,pd.read_csv(f/'effect_estimates.csv'))
    f=asset('6.5')
    figures65(f,pd.read_csv(f/'all_sensitivity_effect_comparisons.csv'),pd.read_csv(f/'covariance_63_qualification.csv'),pd.read_csv(f/'LODO_descriptive_ranges.csv'),pd.read_csv(f/'model_eligibility_qualification.csv'))
    temp=ROOT/'data/temp/chapter6_visual_QA';temp.mkdir(parents=True,exist_ok=True);sheets=[]
    for unit in ['6.3','6.4','6.5']:
        paths=sorted(asset(unit).glob('*.png'));cols=3;rows=int(np.ceil(len(paths)/cols));fig,axes=plt.subplots(rows,cols,figsize=(18,rows*3.8))
        for ax,p in zip(axes.flat,paths):ax.imshow(plt.imread(p));ax.set_title(p.name,fontsize=8);ax.set_axis_off()
        for ax in list(axes.flat)[len(paths):]:ax.set_axis_off()
        fig.tight_layout();p=temp/f'unit{unit}_contact.png';fig.savefig(p,dpi=120);plt.close(fig);sheets.append(str(p))
    write(OUT/'visual_review_inventory.json',{'figures':{unit:[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in sorted(asset(unit).glob('*.png'))] for unit in ['6.3','6.4','6.5']},'contact_sheets':sheets,'fit_calls':0,'reason':'Final log tick text uses ASCII numeric format to remove missing mathematical minus glyph; substantive plot data unchanged'})
    print('Visual refresh',sum(len(list(asset(u).glob('*.png'))) for u in ['6.3','6.4','6.5']),'PNGs; no fits; contacts',sheets)
if __name__=='__main__':run()
