from common import *
from shapely import wkt
import geopandas as gp

def main():
 assert (D/'evidence/CP07.json').exists() and not (D/'evidence/CP08.json').exists()
 plt=plots(D);figs=[]
 sens=load(D/'spatial_match_distance_sensitivity.csv');main=sens.loc[sens.geometry_scope.eq('MAIN')]
 totals=main.pivot_table(index='radius_m',columns='spatial_class',values='event_count',aggfunc='sum').reindex(columns=CLASSES)
 table(D/'spatial_sensitivity_city_case_totals.csv',totals.reset_index())
 events=load(D/'micro_accident_event_registry.csv');time=load(D/'accident_exact_time_window_registry.csv');v=load(D/'accident_event_vehicle_registry.csv')
 back=load(D/'case_accident_background_registry.csv');rec=load(D/'village_accident_reconciliation.csv')
 veh=[]
 indicators=['first_party_civilian_small','first_party_ordinary_motorcycle','any_civilian_small','any_ordinary_motorcycle','both_small_and_ordinary_motorcycle']
 for vid in IDS:
  z=v.loc[v.village_id.eq(vid)]
  for col in indicators:veh.append(dict(village_id=vid,indicator=col,True_count=int(z[col].eq(True).sum()),False_count=int(z[col].eq(False).sum()),Unknown_count=int(z[col].isna().sum()),all_event_denominator=len(z),interpretation='First-party-implied lower bound only' if col.startswith('any_') else 'All-party simultaneous involvement unknown' if col.startswith('both_') else 'Official accident code subgroup; not native lane/action equivalent'))
 table(D/'vehicle_qualification_summary.csv',veh)
 tg=time.groupby(['village_id','source_year','time_class','daytype']).agg(events=('event_key','size'),exact_AM=('exact_AM_07_09','sum'),exact_PM=('exact_PM_17_19','sum')).reset_index()
 table(D/'time_qualification_summary.csv',tg)
 roads=load(D/'selected_original_edge_registry.csv');sites=load(D/'selected_survey_intersection_registry.csv')
 g=gp.read_file(K/'data/raw/G97_A_CAVLGE_P.shp',columns=['CPTVID','geometry']);g['village_id']=g.CPTVID.astype(str)
 def draw(ax,ids):
  subset=g.loc[g.village_id.isin(ids)]
  subset.plot(ax=ax,color='#f5dfba',edgecolor='#555555',linewidth=.8)
  ed=roads.loc[roads.village_id.isin(ids)&roads.geometry_scope.eq('MAIN')]
  for x in ed.effective_geometry_wkt:
   geo=wkt.loads(x)
   if geo.is_empty:continue
   for ln in ([geo] if geo.geom_type=='LineString' else list(geo.geoms)):ax.plot(*ln.xy,color='#1479a8',lw=2)
  bb=subset.total_bounds;ax.set_xlim(bb[0]-70,bb[2]+70);ax.set_ylim(bb[1]-70,bb[3]+70)
  use=sites.loc[sites.x_m.between(bb[0]-70,bb[2]+70)&sites.y_m.between(bb[1]-70,bb[3]+70)]
  ax.scatter(use.x_m,use.y_m,s=12,c='#be4c36',label='原Node候選，非官方座標')
  ax.set_aspect('equal');ax.set_xlabel('EPSG:3826 easting (m)');ax.set_ylabel('northing (m)')
 fig,ax=plt.subplots(1,3,figsize=(13,6))
 for a,ids,title in zip(ax,[IDS[:2],IDS[2:4],IDS[4:]],['A：承德','B：民權東','C1／D：和平東']):draw(a,ids);a.set_title(title)
 finish(D,fig,'01_selected_roads_surveys.png','七里原道路／里界／調查Node候選（無事故點）','selected_original_edge_registry.csv; selected_survey_intersection_registry.csv',figs)
 fig,ax=plt.subplots(1,2,figsize=(11,5));draw(ax[0],IDS[:2]);draw(ax[1],IDS[4:]);ax[0].set_title('原有效邊與里界');ax[1].set_title('MAIN範圍；STRICT子集另表')
 finish(D,fig,'02_original_edges_boundaries.png','研究道路與里界：雙向幾何不重複當事故','selected_original_edge_registry.csv',figs)
 fig,ax=plt.subplots(figsize=(7,5));draw(ax,IDS[2:4]);ax.set_title('同名平行車道／跨路口／共界皆須保留歧義\nNode只是原複合體候選；圖中不含個別事故')
 finish(D,fig,'03_ambiguity_geometry_example.png','既有道路／路口幾何的歧義審查範例','selected_survey_intersection_registry.csv; original fixed boundaries',figs)
 def flow(name,title,items,source):
  fig,ax=plt.subplots(figsize=(11,4));ax.axis('off')
  for i,txt in enumerate(items):
   x=.03+i*.97/len(items);ax.text(x,.55,txt,transform=ax.transAxes,ha='left',va='center',fontsize=10,bbox=dict(boxstyle='round',fc='#e7eff5',ec='#52758b'))
  finish(D,fig,name,title,source,figs)
 flow('04_frozen_matching_flow.png','先metadata及規格，後條件式候選分類',['CRS／精度\n未認證','先凍結\n10/20/30m','全候選\n不強派最近','每事件／情境\n互斥分類','可靠歸屬\n未授予'],'ATER_4_Spatial_Matching_Protocol.json')
 fig,ax=plt.subplots(figsize=(11,5));totals.plot.bar(stacked=True,ax=ax);ax.set(xlabel='條件式搜索半徑（m）',ylabel='原755操作性事件件數');ax.legend(fontsize=7,loc='upper left',bbox_to_anchor=(1,1))
 finish(D,fig,'05_distance_sensitivity.png','距離擴大也增加多候選；沒有依結果選主要距離','spatial_sensitivity_city_case_totals.csv',figs)
 fig,axes=plt.subplots(1,3,figsize=(14,5))
 for rad,ax in zip([10,20,30],axes):
  q=main.loc[main.radius_m.eq(rad)].pivot(index='village_name',columns='spatial_class',values='event_count').reindex(columns=CLASSES)
  q.plot.barh(stacked=True,ax=ax,legend=False);ax.set(title=f'{rad}m：條件式',xlabel='事件件數',ylabel='行政里')
 axes[-1].legend(CLASSES,fontsize=6,loc='upper left',bbox_to_anchor=(1,1))
 finish(D,fig,'06_exclusive_spatial_classes.png','七里互斥空間候選分類（每情境各755）','spatial_match_distance_sensitivity.csv',figs)
 flow('07_event_reconciliation_flow.png','755操作性事件保留原里、原年及原研究鍵',['S0原44212\n只篩七里','七里755\n未重新歸里','755第一當事人\n原列逐筆核對','755有效受傷分母\n1031受傷人次'],'village_accident_reconciliation.csv')
 flow('08_event_party_structure.png','第一當事人與全部涉及：未取得完整事件連結',['原研究鍵\n來源SHA＋列','第一當事人\n原列直接連結','其餘當事人\n無官方事件ID','任一涉及\n僅已知陽性下限'],'accident_person_event_linkage_audit.csv')
 z=pd.DataFrame(veh).groupby('indicator')[['True_count','False_count','Unknown_count']].sum()
 fig,ax=plt.subplots(figsize=(11,5));z.plot.barh(stacked=True,ax=ax,color=['#2e8b7c','#79a6bf','#c8c8c8']);ax.set(xlabel='755事件：True／False／Unknown的件數',ylabel='事故代碼子群；any僅陽性下限')
 finish(D,fig,'09_vehicle_qualification.png','車種未知不補0；事故代碼組與原生直進事件僅部分相容','vehicle_qualification_summary.csv',figs)
 fig,ax=plt.subplots(1,2,figsize=(11,4));time.time_class.value_counts().sort_index().plot.bar(ax=ax[0]);ax[0].set(xlabel='原T5',ylabel='事件件數')
 ax[1].bar(['方向未知','可確認方向'],[755,0],color=['#aaa','#2e8b7c']);ax[1].set(ylabel='資格計數（非真實流向數）');ax[1].text(.5,.75,'AM07–09與T1 06–09分開\n全年同鐘點 ≠ 調查日同步',transform=ax[1].transAxes,ha='center')
 finish(D,fig,'10_time_direction_qualification.png','時間可建構，行駛方位仍未確認','accident_exact_time_window_registry.csv; accident_direction_qualification_registry.csv',figs)
 table(D/'figure_registry.csv',figs)
 report=f'''# ATER-4 — Micro-level Spatial Matching and Accident Data Construction

更新：{now()}。固定七里事件及條件式空間診斷完成。技術驗證以最後independent_verification.json為準；本輪不是已認證道路事故歸屬。

## 1. 事前凍結與來源

學生提交0af02e5c164d46e58818705a32e98cdcd7134dda的448新增、3導航、451blob及本機SHA皆相符；開始時唯讀ls-remote確認origin/main相同。原正式1084檔／246072546bytes核對；Git無寫入。來源／保護見git_preflight及pins，原expected均未改。

有限查閱[官方資料頁](https://data.taipei/dataset/detail?id=2f238b4f-1b27-4085-93e9-d684ef0e2735)、[中央目錄](https://data.gov.tw/dataset/130110)及其112.7.1後適用代碼表，仍未找到明確datum或實際定位精度。新官方PDF與原本機碼表SHA完全相同。依學生即時補充授權，使用Unit2.2已保存工作投影，不宣稱EPSG:4326已獲認證；**PRIMARY_DISTANCE_UNRESOLVED，可靠道路歸屬資格未取得**。CP02早於本輪微觀資料建構，不依事故數選規格。查核範圍有限，不斷言其他官方文件不存在。

## 2. 原事件與分母

{rec.to_markdown(index=False)}

755件與原背景逐里、逐年及傷亡對帳；受傷觀測人次1031、有效分母755。原record_id由來源年／SHA／原CSV邏輯列構成，僅為操作性第一當事人研究事件，不是官方事故ID。保留原重複診斷，不按時間或座標去重，不重新歸里。所有755均有既有工作坐標，不等於755個位置均已認證。

## 3. 空間分類與敏感度

{totals.reset_index().to_markdown(index=False)}

每情境互斥分類合755；龍門STRICT另對相同172件做範圍比較，不加入755分母。選定道路及原Node僅用接受Plan A原範圍；對所有原Node候選取半徑聯集，不造中心點。原OSM SHP只提供相鄰競爭幾何，包含支路／服務道路等原類別，不為增加匹配數事後刪除候選。多路、分離／平行原線、grade／匝道、原共界及調查複合體衝突均保留。距離擴大增加候選，也可能使原單一候選變歧義，並非可靠配對減少的實證。候選分類不代表確定道路歸屬；原事故I/O/U位置欄與新調查路口附近分類另存，不能互換。非選定道路也只稱OTHER_ROAD_CANDIDATE，不升格OTHER_CONFIRMED_ROAD。

## 4. 時間、車種、方向

07≤時間<09、17≤時間<19由實際小時分鐘建立，T5與原日曆日期不變；辦公日型只沿原保存731日曆，不冒稱所有產業或學校。官方B01/B02/B03/B11/B12/B13為明列民用小客／小貨子群，C03/C04/C05為普通重／輕型機車子群；軍車、特種、大型重機、慢車分開，未知代碼NA。這些事故子群與交通一般車道直進僅PARTIAL相容，不因字面相近宣稱完全相同。

第一當事人車種749件可判、6件原空白；民用小型276、普通機車407。無官方事件ID或既有已認證全當事人連結，未以日期坐標硬接：任一涉及僅在第一當事人已知陽性時為True下限，其餘Unknown；共同涉及全部Unknown。不能把已知部分的100%當全體比例。第一當事人不是責任人。

原資料沒有可靠方位欄，755件均DIRECTION_UNKNOWN；行動狀態直行／轉彎不是東西南北。物理道路附近事件不能稱北／西／東向事故。全年同鐘點也不是調查日同步，不能把年度事故除以單次兩小時代理。EI022／EI064D語意與原unadjusted_count_proxy NA、W14、C1 76天及D MAIN/STRICT限制保持。

## 5. 重現、隱私、技術與銜接

preflight → bounded fetch（首次）→ freeze → construct → matching → present → execute_review → verify → closeout。先保存原授權與CRS補充，原兄弟來源及pins不可省略；完成檔拒絕差異覆寫。在受控獨立副本重建，不呼叫舊producer。Review Notebook只讀保存彙整表／圖，不讀原事件或重新GIS。10圖不含事故點；原事件鍵、時間／精確坐標、候選逐筆表及原GIS皆HOLD，僅本機。圖保留來源及OSM ODbL署名。

研究資格不足不是事件建構技術失敗；獨立PASS後以TECHNICALLY_VALID_WITH_RESEARCH_LIMITATIONS本地seal，依授權進入ATER5，不解除datum／方向／全當事人限制。原研究／模型／PROJECT／AGENTS／ignore、Git及舊seal保持。正式87%，P21 STOP，Yellow／B及Orange維持。
'''
 write(D/'ATER_4_Completion_Report.md',report)
 notebook(D,'ATER4_Review.ipynb',['village_accident_reconciliation.csv','spatial_sensitivity_city_case_totals.csv','vehicle_qualification_summary.csv','time_qualification_summary.csv','selected_case_analysis_unit_registry.csv'],figs,'755操作性事件對帳；datum／精度未認證；空間分類僅條件式；全涉及者與行向限制保留。','ATER-4')
 cp(D,8,[D/'ATER_4_Completion_Report.md',D/'ATER4_Review.ipynb',D/'figure_registry.csv'],'Clean saved-output Notebook review, independent verification, local seal')
 print('CP08 complete: 10 aggregate-only figures and Review Notebook prepared')
if __name__=='__main__':main()
