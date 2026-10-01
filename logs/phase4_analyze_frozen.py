"""Phase 4 descriptive analysis/figures from immutable evidence; no model execution."""
from pathlib import Path
import csv,datetime as dt,hashlib,json,math,platform,statistics,subprocess
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
ROOT=Path(__file__).resolve().parents[1]
PHASE3='1d77c6fef9452340c32034a178a58eeafa2825df'
MODELS=['LSTM','GRU','XGBoost','Random Forest','Persistence']
COLS=['Prediction_LSTM','Prediction_GRU','Prediction_XGBoost','Prediction_RandomForest','Prediction_Persistence']
KEYS=['RMSE','MAE','MAPE','R2','Directional_Accuracy']
COLORS=['#2563eb','#db2777','#d97706','#7c3aed','#15803d']
LABELS=['LSTM','GRU','XGBoost','Random Forest','Persistence\nREFERENCE BASELINE']
OUT=ROOT/'results/phase4';FIG=ROOT/'figures/phase4'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def write_json(path,value):path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
def save_rows(name,rows):
    with (OUT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def q(values,p):
    values=sorted(values);position=(len(values)-1)*p;lo=int(math.floor(position));hi=int(math.ceil(position))
    return values[lo]+(position-lo)*(values[hi]-values[lo])
def metrics(actual,pred,current):
    n=len(actual);errors=[p-a for a,p in zip(actual,pred)];sq=math.fsum(e*e for e in errors);mean=math.fsum(actual)/n
    denom=math.fsum((a-mean)**2 for a in actual);sign=lambda x:(x>0)-(x<0)
    return dict(zip(KEYS,[math.sqrt(sq/n),math.fsum(map(abs,errors))/n,100*math.fsum(abs(e/a) for e,a in zip(errors,actual))/n,
      1-sq/denom if n>1 and denom>0 else None,100*sum(sign(a-c)==sign(p-c) for a,p,c in zip(actual,pred,current))/n]))
def price_range(rows,column='Close'):
    lo=min(rows,key=lambda r:float(r[column]));hi=max(rows,key=lambda r:float(r[column]))
    return {'min':float(lo[column]),'min_date':lo['Date'][:10],'max':float(hi[column]),'max_date':hi['Date'][:10]}
def main():
    current_head=subprocess.check_output(['git','-c','safe.directory=E:/Thesis','rev-parse','HEAD'],cwd=ROOT).decode().strip()
    assert current_head==PHASE3,'Phase 3 PASS commit must exist before audit'
    gate=json.loads((ROOT/'logs/phase3_local_final_verification.json').read_text(encoding='utf-8'));assert gate['status']=='PASS'
    for name,value in {**gate['input_sha256'],**gate['artifact_sha256']}.items():assert sha(ROOT/name)==value,name
    prediction_path=ROOT/'results/predictions_final.csv';data=read(prediction_path);assert len(data)==465
    dates=[dt.date.fromisoformat(r['target_date']) for r in data];actual=[float(r['Actual_Close_t_plus_1']) for r in data];current=[float(r['Close_t']) for r in data]
    pred={name:[float(r[column]) for r in data] for name,column in zip(MODELS,COLS)}
    errors={name:[p-a for p,a in zip(pred[name],actual)] for name in MODELS}
    ae={name:list(map(abs,errors[name])) for name in MODELS}
    metric={name:metrics(actual,pred[name],current) for name in MODELS}
    stored=read(ROOT/'results/metrics_final.csv')+read(ROOT/'results/baseline_metrics.csv')
    for row in stored:
        assert all(math.isclose(float(row[k]),metric[row['Model']][k],rel_tol=1e-9,abs_tol=1e-10) for k in KEYS)
    OUT.mkdir(parents=True,exist_ok=True);FIG.mkdir(parents=True,exist_ok=True)
    compare=[]
    for name in MODELS[:-1]:
        row={'Model':name}
        for k in ['RMSE','MAE','MAPE']:
            diff=metric[name][k]-metric['Persistence'][k];row[k+'_model_minus_persistence']=diff
            row[k+'_absolute_difference']=abs(diff);row[k+'_percentage_difference']=100*diff/metric['Persistence'][k]
        row['R2_difference']=metric[name]['R2']-metric['Persistence']['R2']
        row['Directional_Accuracy_difference_pp']=metric[name]['Directional_Accuracy']-metric['Persistence']['Directional_Accuracy']
        compare.append(row)
    save_rows('baseline_comparison.csv',compare)
    per_date=[];diagnostics=[];largest=[]
    for name in MODELS:
        role='REFERENCE BASELINE' if name=='Persistence' else 'PRIMARY MODEL'
        for i,r in enumerate(data):
            per_date.append({'Model':name,'Role':role,'forecast_origin_date':r['forecast_origin_date'],'target_date':r['target_date'],
              'Close_t':current[i],'actual':actual[i],'prediction':pred[name][i],'error':errors[name][i],'absolute_error':ae[name][i],
              'squared_error':errors[name][i]**2,'absolute_percentage_error':100*ae[name][i]/actual[i]})
        worst=sorted(range(len(data)),key=lambda i:(-ae[name][i],dates[i]))[:5]
        diagnostics.append({'Model':name,'Role':role,'N':len(data),'mean_error_bias':math.fsum(errors[name])/len(data),
          'median_error':statistics.median(errors[name]),'median_absolute_error':statistics.median(ae[name]),
          'p90_absolute_error':q(ae[name],.90),'p95_absolute_error':q(ae[name],.95),'maximum_absolute_error':ae[name][worst[0]],'maximum_error_target_date':dates[worst[0]].isoformat()})
        for rank,i in enumerate(worst,1):largest.append({'Model':name,'Role':role,'Rank_by_absolute_error':rank,'target_date':dates[i].isoformat(),
          'forecast_origin_date':data[i]['forecast_origin_date'],'actual':actual[i],'prediction':pred[name][i],
          'error':errors[name][i],'absolute_error':ae[name][i],'absolute_percentage_error':100*ae[name][i]/actual[i]})
    save_rows('per_date_errors.csv',per_date);save_rows('diagnostic_summary.csv',diagnostics);save_rows('largest_errors.csv',largest)
    year_rows=[];years=sorted({d.year for d in dates});assert years==[2022,2023,2024]
    for year in years:
        ix=[i for i,d in enumerate(dates) if d.year==year]
        label='full calendar year within test coverage' if year==2023 else 'partial period'
        for name in MODELS:
            year_rows.append({'Model':name,'Role':'REFERENCE BASELINE' if name=='Persistence' else 'PRIMARY MODEL','Year':year,
              'Period_label':label,'First_target_date':dates[ix[0]].isoformat(),'Last_target_date':dates[ix[-1]].isoformat(),'N':len(ix),
              **metrics([actual[i] for i in ix],[pred[name][i] for i in ix],[current[i] for i in ix])})
    save_rows('metrics_by_year.csv',year_rows)
    source=read(ROOT/'NVidia_stock_history.csv');study=[r for r in source if r['Date'][:10]>='2015-01-01'];assert len(study)==2430
    split_events=[]
    for i,row in enumerate(source):
        multiple=float(row['Stock Splits'])
        if multiple:
            event={'date':row['Date'][:10],'split_multiple':multiple,'research_period':row['Date'][:4]>='2015',
              'previous_close':float(source[i-1]['Close']) if i else None,'event_close':float(row['Close']),
              'next_close':float(source[i+1]['Close']) if i+1<len(source) else None}
            event['event_to_previous_close_ratio']=event['event_close']/event['previous_close'] if i else None
            event['unadjusted_mechanical_ratio_without_market_move']=1/multiple
            split_events.append(event)
    train_dates=json.loads((ROOT/'logs/phase3_model_selection_freeze.json').read_text(encoding='utf-8'))['dates']
    train_targets=[r for r in source if train_dates['train_first']<=r['Date'][:10]<=train_dates['train_last']];assert len(train_targets)==1856
    premax=max(float(r['Close']) for r in train_targets)
    data_audit={'raw_rows':len(source),'research_rows':len(study),'research_period':[study[0]['Date'][:10],study[-1]['Date'][:10]],
      'research_close_range':price_range(study),'research_ohlc_ranges':{k:price_range(study,k) for k in ['Open','High','Low','Close']},
      'split_events':split_events,'pretest_target_close_range':price_range(train_targets),
      'test_actual_close_range':{'min':min(actual),'max':max(actual)},'test_targets_above_pretest_target_max':sum(a>premax for a in actual),
      'prediction_ranges':{name:{'min':min(pred[name]),'max':max(pred[name])} for name in MODELS},
      'internal_adjustment_inference':'Consistent with historical split-adjustment: research-period split boundaries do not show the mechanical 1/4 or 1/10 price collapse. This does not independently certify vendor, dividend adjustment or all raw-price conventions.',
      'manuscript_800_narrative_supported_by_csv':max(float(r['Close']) for r in study)>=800}
    write_json(OUT/'data_split_audit.json',data_audit)
    ranking={k:sorted(MODELS,key=lambda n:metric[n][k],reverse=k in ['R2','Directional_Accuracy']) for k in KEYS}
    # Every plotted number comes from frozen predictions/metrics; no hardcoded result scores.
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':12,'axes.labelsize':10,'figure.facecolor':'white','axes.spines.top':False,'axes.spines.right':False})
    footer='Frozen H+1 test: '+dates[0].isoformat()+' to '+dates[-1].isoformat()+' | n='+str(len(data))+' | Persistence = REFERENCE BASELINE'
    made=[]
    def save(fig,name):
        fig.text(.01,.015,footer,fontsize=8,color='#475569');fig.tight_layout(rect=[0,.055,1,1])
        fig.savefig(FIG/name,dpi=170,metadata={'Description':'Predictions SHA-256 '+sha(prediction_path)+'; metrics SHA-256 '+sha(ROOT/'results/metrics_final.csv')})
        plt.close(fig);made.append(name)
    fig,ax=plt.subplots(figsize=(13,6));ax.plot(dates,actual,color='#111827',lw=2,label='Actual Close_(t+1)')
    for name,color in zip(MODELS,COLORS):ax.plot(dates,pred[name],color=color,lw=1.2,ls='--' if name=='Persistence' else '-',label=name+(' (REFERENCE BASELINE)' if name=='Persistence' else ''))
    ax.set(title='Actual versus frozen forecasts',xlabel='Target date',ylabel='Recorded Close units');ax.legend(fontsize=8,ncol=2);ax.grid(alpha=.18)
    save(fig,'actual_vs_predictions_all_models.png')
    fig,ax=plt.subplots(figsize=(11,6));boxes=ax.boxplot([ae[n] for n in MODELS],tick_labels=LABELS,patch_artist=True,showfliers=True)
    for box,color in zip(boxes['boxes'],COLORS):box.set_facecolor(color);box.set_alpha(.5)
    ax.set(title='Absolute forecast-error distribution',ylabel='Absolute error in recorded Close units');ax.grid(axis='y',alpha=.2);save(fig,'absolute_error_distribution.png')
    def bar_panel(ax,key,title):
        bars=ax.bar(LABELS,[metric[n][key] for n in MODELS],color=COLORS)
        ax.axhline(0,color='#64748b',lw=.8);ax.set_title(title);ax.grid(axis='y',alpha=.2);ax.tick_params(axis='x',labelsize=8)
        ax.bar_label(bars,fmt='%.3f' if key=='R2' else '%.2f',padding=3,fontsize=8)
        low=min(metric[n][key] for n in MODELS);high=max(metric[n][key] for n in MODELS);span=max(high-low,high,.1)
        ax.set_ylim(min(0,low)-(.15*span if low<0 else 0),high+.16*span)
    fig,axes=plt.subplots(1,2,figsize=(14,6));bar_panel(axes[0],'RMSE','RMSE (lower is better)');bar_panel(axes[1],'MAE','MAE (lower is better)')
    for ax in axes:ax.set_ylabel('Recorded Close units')
    save(fig,'rmse_mae_comparison.png')
    for key,title,ylabel,name in [('MAPE','MAPE (lower is better)','MAPE (%)','mape_comparison.png'),('R2','R2 (higher is better)','R2','r2_comparison.png'),('Directional_Accuracy','Directional Accuracy (higher is better)','Directional Accuracy (%)','directional_accuracy_comparison.png')]:
        fig,ax=plt.subplots(figsize=(11,6));bar_panel(ax,key,title);ax.set_ylabel(ylabel);save(fig,name)
    fig,ax=plt.subplots(figsize=(13,6))
    for name,color in zip(MODELS,COLORS):ax.plot(dates,errors[name],label=name+(' (REFERENCE BASELINE)' if name=='Persistence' else ''),color=color,lw=1,ls='--' if name=='Persistence' else '-')
    ax.axhline(0,color='black',lw=.8);ax.set(title='Signed error over time: prediction minus actual',xlabel='Target date',ylabel='Signed error in recorded Close units');ax.legend(fontsize=8,ncol=2);ax.grid(alpha=.18);save(fig,'error_over_time.png')
    fig,axes=plt.subplots(2,3,figsize=(15,9));x=list(range(len(years)));year_labels=[str(y)+('\nfull year' if y==2023 else '\npartial')+'\nn='+str(next(r['N'] for r in year_rows if r['Year']==y)) for y in years]
    for ax,key in zip(axes.flat,KEYS):
        for j,(name,color) in enumerate(zip(MODELS,COLORS)):
            vals=[next(r[key] for r in year_rows if r['Model']==name and r['Year']==year) for year in years]
            ax.bar([i+(j-2)*.15 for i in x],vals,width=.15,color=color,label=name+(' (REFERENCE BASELINE)' if name=='Persistence' else ''))
        ax.set_xticks(x,year_labels);ax.set_title(key.replace('_',' '));ax.axhline(0,color='#64748b',lw=.7);ax.grid(axis='y',alpha=.2)
    axes.flat[-1].axis('off');axes.flat[-1].legend(handles=[Patch(facecolor=c,label=n+(' (REFERENCE BASELINE)' if n=='Persistence' else '')) for n,c in zip(MODELS,COLORS)],loc='center',fontsize=9)
    fig.suptitle('Yearly test metrics: unequal periods explicitly labelled',fontsize=14);save(fig,'yearly_error_summary.png')
    summary={'phase':4,'analysis_status':'COMPUTED','phase3_commit':PHASE3,'predictions_sha256':sha(prediction_path),'metrics_sha256':sha(ROOT/'results/metrics_final.csv'),
      'metrics':metric,'baseline_comparisons':compare,'diagnostics':diagnostics,'yearly_metrics':year_rows,'largest_errors':largest,'ranking_by_metric':ranking,
      'data_audit':data_audit,'actual_direction_counts':{'up':sum(a>c for a,c in zip(actual,current)),'down':sum(a<c for a,c in zip(actual,current)),'unchanged':sum(a==c for a,c in zip(actual,current))},
      'definitions':{'error':'prediction - actual','absolute_percentage_error':'100 * abs(prediction-actual)/actual','percentile':'linear interpolation at (n-1)*p, matching inclusive/linear quantiles','baseline_difference':'model minus Persistence; positive error difference is worse, positive R2/DA difference is better; MAPE/DA absolute differences are percentage points','R2_period':'null if fewer than two observations or zero actual variance; otherwise within-period mean denominator'},
      'figures':{name:sha(FIG/name) for name in made},'analysis_runtime':{'python':platform.python_version(),'matplotlib':matplotlib.__version__},
      'training_or_search':False,'model_inference':False,'hypothesis_test_run':False,'docx_edit':False}
    for name,value in {**gate['input_sha256'],**gate['artifact_sha256']}.items():assert sha(ROOT/name)==value,'Changed frozen evidence '+name
    write_json(OUT/'analysis_summary.json',summary)
    print(json.dumps({k:summary[k] for k in ['phase','analysis_status','baseline_comparisons','diagnostics','yearly_metrics','largest_errors','ranking_by_metric','data_audit','actual_direction_counts','figures','analysis_runtime']},indent=2))
if __name__=='__main__':main()
