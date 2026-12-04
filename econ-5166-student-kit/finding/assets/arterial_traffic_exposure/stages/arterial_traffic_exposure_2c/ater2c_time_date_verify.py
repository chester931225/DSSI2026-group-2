"""Independent original Excel dates and quarter clocks; finalize new package seal."""
from ater2c_common import *
from ater2c_verify import original_book
from datetime import datetime,timedelta
from decimal import Decimal,ROUND_HALF_EVEN
import zipfile,xml.etree.ElementTree as ET
def minute(v):
 if v is None:return None
 if ':' in str(v):
  h,m=map(int,str(v).strip().split(':'));return h*60+m
 return int((Decimal(v)*Decimal(1440)).quantize(Decimal(1),rounding=ROUND_HALF_EVEN))%1440
def main():
 result=read(OUT/'independent_verification.json');assert result['status']=='PASS';cache={};dates=[];timechecks=[];errors=[]
 meta=read(OUT/'evidence/source_metadata.json')
 for m in meta:
  source=m['source'];cache[source]=original_book(ACQ/source);basic=cache[source]['基本'];raw=basic.get('B6');date=None
  with zipfile.ZipFile(ACQ/source) as z:
   root=ET.fromstring(z.read('xl/workbook.xml'));pr=root.find('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}workbookPr');date1904=pr is not None and pr.get('date1904') in ['true','1']
  try:date=((datetime(1904,1,1) if date1904 else datetime(1899,12,30))+timedelta(days=float(raw))).date().isoformat()
  except (ValueError,TypeError):
   nums=re.findall(r'\d+',raw or '')
   if len(nums)>=3:
    year,month,day=map(int,nums[:3]);date=datetime(year+1911 if year<1911 else year,month,day).date().isoformat()
  ok=date in m['dates'];dates.append(dict(source_file=source,source_sha256=m['source_sha256'],date_sheet='基本',date_cell='B6',raw_value=raw,workbook_date1904=date1904,parsed_date=date,recorded_dates=m['dates'],printed_weekday=basic.get('C6'),source_weekday_conflicts=m['weekday_conflicts'],matches=ok))
  if not ok:errors.append('Original date '+source)
 for r in rows(OUT/'directional_vehicle_proxy_qualification.csv'):
  if not r['value'] or r['metric']=='OFFICIAL_APPROACH_PCU':continue
  s=cache[r['source_file']]['調查'];cells=j(r['source_cells']);rownums=[re.search(r'\d+',a)[0] for a in cells];starts=[minute(s.get('B'+n)) for n in rownums];ends=[minute(s.get('C'+n)) for n in rownums];ok=sorted(starts)==list(range(int(r['start']),int(r['end']),15)) and all(b-a==15 for a,b in zip(starts,ends));timechecks.append(dict(source_metric_id=r['source_metric_id'],source_file=r['source_file'],source_sha256=r['source_sha256'],source_cells=cells,source_start_cells=['B'+n for n in rownums],source_end_cells=['C'+n for n in rownums],original_start_values=[s.get('B'+n) for n in rownums],original_end_values=[s.get('C'+n) for n in rownums],parsed_starts=starts,parsed_ends=ends,window=r['window'],eight_nonoverlapping_quarters=ok))
  if not ok:errors.append('Original clock '+r['source_metric_id'])
 table('evidence/independent_original_date_checks.csv',dates);table('evidence/independent_original_clock_checks.csv',timechecks);save('evidence/independent_time_date_verification.json',dict(completed=now(),status='PASS' if not errors else 'FAIL',date_sources=len(dates),complete_native_window_checks=len(timechecks),errors=errors,source_read_scope='Same100 frozen books only; original XML B6/date system and original B/C clock cells; no new station-year review or source processing.'))
 assert not errors,errors
 result['additional_original_time_date_verification']=dict(date_sources=len(dates),eight_quarter_windows=len(timechecks),status='PASS',evidence='evidence/independent_time_date_verification.json');result['completed']=now();save('independent_verification.json',result)
 # Actual source SHA remains in frozen pins; never replace expected with current.
 report=(OUT/'ATER_2C_Completion_Report.md').read_text('utf8');addition='\n最終補充：另由原XML的基本B6及工作簿日期系統核對100份調查日期，並直接由調查B/C時格核對960個完整原生窗的八個不重疊15分鐘；結果PASS。Notebook的sandbox安全connection檔曾遇WinError5，後經自動審查核准使用原DSSI本機kernel完成保存結果審閱，未停用安全檢查或更改原設定。\n'
 # Derive checked-window count rather than hardcoding expected number.
 addition=addition.replace('960個',str(len(timechecks))+'個')
 if '最終補充：另由原XML' not in report:(OUT/'ATER_2C_Completion_Report.md').write_text(report+addition,'utf8')
 for link in re.findall(r'\]\(([^)]+)\)',report):
  if not link.startswith(('http:','https:','#')):assert (OUT/link.strip('<>')).exists(),link
 log('final_time_date_readback','PASS',dict(date_sources=len(dates),original_complete_windows=len(timechecks),no_new_station_year=True,finalized=True))
 ff=[dict(path=f.relative_to(OUT).as_posix(),bytes=f.stat().st_size,sha256=sha(f)) for f in sorted(OUT.rglob('*')) if f.is_file() and 'runtime' not in f.relative_to(OUT).parts and '__pycache__' not in f.relative_to(OUT).parts and f.name!='output_manifest.json'];save('output_manifest.json',dict(scope='ATER-2C new independent package only; original expected source seals unchanged',excluded=['runtime','__pycache__','output_manifest.json'],files=ff));print('Original date/clock supplement PASS',len(dates),len(timechecks),'sealed files',len(ff))
if __name__=='__main__':main()
