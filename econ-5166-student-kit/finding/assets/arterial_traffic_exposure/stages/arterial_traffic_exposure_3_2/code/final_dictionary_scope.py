"""Document new optional AM fields not present when the first dictionary was built."""
from common import *

def main():
 existing=pd.read_csv(D/'integration_data_dictionary.csv');known=set(zip(existing.table,existing.column));extra=[]
 for name in ['village_master_456.csv','village_year_accident_background.csv','village_exact_AM_accident_background.csv','traffic_accident_comparability_registry.csv']:
  a=pd.read_csv(D/name,low_memory=False)
  for c in a:
   if (name,c) not in known:
    extra.append({'table':name,'column':c,'rows':len(a),'N_nonmissing':int(a[c].notna().sum()),'N_missing':int(a[c].isna().sum()),
     'dtype':str(a[c].dtype),'source_binding':'source_input_pins_exact_AM_addendum.json + exact_AM_audit.py; existing temporal/source metadata preserved',
     'definition':'OriginalA1 S0 exact07-09 village incident aggregate / its validity metadata, or the existing source comparability flag; not T1=06-09, not road accident counts or exposure',
     'unit':'Accident-event count for *_accidents / morning_peak_numerator / hour*_count; boolean/text for status/definition; NA retained',
     'read_with_main_dictionary':'integration_data_dictionary.csv; this is documentation only, no new values or qualification'})
 out('integration_dictionary_exact_AM_addendum.csv',extra)
 save(D/'evidence/dictionary_final_scope.json',{'created':now(),'main_dictionary_rows':len(existing),'newly_documented_columns':len(extra),
  'primary_dictionary_not_overwritten':True,'scope':'Companion documentation for optional AM audit columns; final output_schema_registry lists every saved table column'})
 print('Final dictionary companion saved',len(extra),'columns')

if __name__=='__main__':main()
