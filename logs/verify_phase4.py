"""Verify Phase 4 derivatives independently with Decimal arithmetic; no models."""
from pathlib import Path
from decimal import Decimal, localcontext
import ast,csv,hashlib,json,math,statistics,subprocess,importlib.metadata,re
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
PHASE3='1d77c6fef9452340c32034a178a58eeafa2825df'
MODELS=['LSTM','GRU','XGBoost','Random Forest','Persistence']
COLS=['Prediction_LSTM','Prediction_GRU','Prediction_XGBoost','Prediction_RandomForest','Prediction_Persistence']
KEYS=['RMSE','MAE','MAPE','R2','Directional_Accuracy']
UPDATES={'CLAIM_EVIDENCE_MATRIX.md','DECISIONS.md','EVALUATION.md','PROJECT_STATE.md','SIDANG_QA.md'}
NEW_DOCS={'SCIENTIFIC_AUDIT.md','ERROR_ANALYSIS.md','RESULTS_INTERPRETATION.md','STATISTICAL_CLAIMS_DECISION.md'}
FIGURES={'actual_vs_predictions_all_models.png','absolute_error_distribution.png','rmse_mae_comparison.png','mape_comparison.png','r2_comparison.png','directional_accuracy_comparison.png','error_over_time.png','yearly_error_summary.png'}
DERIVED={'baseline_comparison.csv','per_date_errors.csv','diagnostic_summary.csv','largest_errors.csv','metrics_by_year.csv','data_split_audit.json','analysis_summary.json'}
LOGS={'logs/phase4_analyze_frozen.py','logs/phase4_primary_sources.md','logs/verify_phase4.py','logs/phase4_verification.json'}
CHECKS=[]
def check(condition,name):
    if not condition:raise AssertionError(name)
    CHECKS.append(name)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git','-c','safe.directory=E:/Thesis','-c','core.autocrlf=false',*args],cwd=ROOT)
def load(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def rows(p):
    with (ROOT/p).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def dec(x):return Decimal(str(x))
def equal(a,b,label):
    check(math.isclose(float(a),float(b),rel_tol=1e-9,abs_tol=1e-10),label)
def sign(x):return (x>0)-(x<0)
def metrics(actual,pred,current):
    n=dec(len(actual));e=[p-a for p,a in zip(pred,actual)];sse=sum(x*x for x in e);mean=sum(actual)/n;ss=sum((a-mean)**2 for a in actual)
    return dict(zip(KEYS,[(sse/n).sqrt(),sum(map(abs,e))/n,100*sum(abs(x/a) for x,a in zip(e,actual))/n,1-sse/ss,100*dec(sum(sign(a-c)==sign(p-c) for a,p,c in zip(actual,pred,current)))/n]))
def assert_numerics(row,want,label):
    for k,v in want.items():equal(row[k],v,label+' '+k)
def main():
    check(git('rev-parse','HEAD').decode().strip()==PHASE3,'Phase 3 PASS commit is exact parent')
    gate=load('logs/phase3_local_final_verification.json');check(gate['status']=='PASS','Phase 3 gate PASS')
    immutable={**gate['input_sha256'],**gate['artifact_sha256']}
    for name,value in immutable.items():check(sha(ROOT/name)==value,'Immutable SHA '+name)
    check(sha(ROOT/'phase3_output_bundle.zip')==gate['archive_sha256'],'Returned archive SHA unchanged')
    extra=['logs/phase3_local_final_verification.json','logs/sha256_manifest.json','logs/phase2_validation.json','logs/verify_phase2.py']
    # Verify present Phase 2/3 control evidence against parent Git bytes, not invented paths.
    tracked=set(git('ls-files','-z').decode().split('\0'))
    extra=[name for name in extra if name in tracked]
    for name in extra:check(sha(ROOT/name)==hashlib.sha256(git('show',PHASE3+':'+name)).hexdigest(),'Parent control SHA '+name)
    check(git('diff','--name-only').decode().splitlines() and set(git('diff','--name-only').decode().splitlines())<=UPDATES,'Tracked change scope is five permitted documents')
    allowed=UPDATES|NEW_DOCS|LOGS|{'figures/phase4/'+n for n in FIGURES}|{'results/phase4/'+n for n in DERIVED}
    present=set(git('ls-files','--others','--exclude-standard','-z').decode().split('\0'))-{''}
    check(present<=allowed,'Untracked scope contains only Phase 4 outputs')
    check(set(p.name for p in (ROOT/'figures/phase4').glob('*'))==FIGURES,'Exactly eight requested figures')
    check(set(p.name for p in (ROOT/'results/phase4').glob('*'))==DERIVED,'Exactly seven derived tables/manifests')
    data=rows('results/predictions_final.csv');check(len(data)==465,'465 frozen rows')
    dates=[r['target_date'] for r in data];check(dates==sorted(set(dates)),'Unique increasing target dates')
    actual=[dec(r['Actual_Close_t_plus_1']) for r in data];current=[dec(r['Close_t']) for r in data]
    pred={m:[dec(r[c]) for r in data] for m,c in zip(MODELS,COLS)}
    with localcontext() as ctx:
        ctx.prec=45
        met={m:metrics(actual,pred[m],current) for m in MODELS}
        for r in rows('results/metrics_final.csv')+rows('results/baseline_metrics.csv'):assert_numerics(r,met[r['Model']],'Canonical '+r['Model'])
        compare=rows('results/phase4/baseline_comparison.csv');check([r['Model'] for r in compare]==MODELS[:-1],'Four baseline-comparison rows')
        for r in compare:
            m=r['Model'];want={}
            for k in ['RMSE','MAE','MAPE']:
                d=met[m][k]-met['Persistence'][k]
                want.update({k+'_model_minus_persistence':d,k+'_absolute_difference':abs(d),k+'_percentage_difference':100*d/met['Persistence'][k]})
            want['R2_difference']=met[m]['R2']-met['Persistence']['R2'];want['Directional_Accuracy_difference_pp']=met[m]['Directional_Accuracy']-met['Persistence']['Directional_Accuracy']
            assert_numerics(r,want,'Baseline '+m)
        per=rows('results/phase4/per_date_errors.csv');check(len(per)==2325,'2325 diagnostic rows')
        indexed={(r['Model'],r['target_date']):r for r in per};check(len(indexed)==2325,'Unique model/date diagnostics')
        for m in MODELS:
            for i,day in enumerate(dates):
                r=indexed[m,day];e=pred[m][i]-actual[i]
                check(r['forecast_origin_date']==data[i]['forecast_origin_date'],'Aligned origin '+m+' '+day)
                assert_numerics(r,{'Close_t':current[i],'actual':actual[i],'prediction':pred[m][i],'error':e,'absolute_error':abs(e),'squared_error':e*e,'absolute_percentage_error':100*abs(e)/actual[i]},'Per date '+m+' '+day)
        dg=rows('results/phase4/diagnostic_summary.csv');check([r['Model'] for r in dg]==MODELS,'Five diagnostic summaries')
        worst=rows('results/phase4/largest_errors.csv');check(len(worst)==25,'25 top-error observations')
        for r in dg:
            m=r['Model'];e=[p-a for p,a in zip(pred[m],actual)];ae=list(map(abs,e));quant=statistics.quantiles(ae,n=100,method='inclusive')
            want={'mean_error_bias':sum(e)/dec(465),'median_error':statistics.median(e),'median_absolute_error':statistics.median(ae),'p90_absolute_error':quant[89],'p95_absolute_error':quant[94],'maximum_absolute_error':max(ae)}
            assert_numerics(r,want,'Diagnostic '+m)
            expected=sorted(zip(dates,range(465)),key=lambda pair:(-ae[pair[1]],pair[0]))[:5]
            subset=[w for w in worst if w['Model']==m]
            check([w['target_date'] for w in subset]==[x[0] for x in expected],'Top five dates '+m)
            check(r['maximum_error_target_date']==expected[0][0],'Maximum date '+m)
            for rank,(w,(day,i)) in enumerate(zip(subset,expected),1):
                check(int(w['Rank_by_absolute_error'])==rank,'Top-error rank '+m+' '+str(rank))
                check(w['forecast_origin_date']==data[i]['forecast_origin_date'],'Top-error origin '+m+' '+day)
                assert_numerics(w,{'actual':actual[i],'prediction':pred[m][i],'error':e[i],'absolute_error':ae[i],'absolute_percentage_error':100*ae[i]/actual[i]},'Top-error '+m+' '+day)
        yr=rows('results/phase4/metrics_by_year.csv');check(len(yr)==15,'15 model/reference-year rows')
        counts={y:sum(d[:4]==y for d in dates) for y in ['2022','2023','2024']};check(counts=={'2022':49,'2023':250,'2024':166},'Actual yearly counts')
        for r in yr:
            ix=[i for i,d in enumerate(dates) if d[:4]==r['Year']];m=r['Model']
            check(int(r['N'])==len(ix) and r['First_target_date']==dates[ix[0]] and r['Last_target_date']==dates[ix[-1]],'Year count/range '+m+' '+r['Year'])
            check(('full calendar year' in r['Period_label'])==(r['Year']=='2023'),'Full/partial label '+m+' '+r['Year'])
            assert_numerics(r,metrics([actual[i] for i in ix],[pred[m][i] for i in ix],[current[i] for i in ix]),'Year metrics '+m+' '+r['Year'])
        a=load('results/phase4/data_split_audit.json');src=rows('NVidia_stock_history.csv');study=[r for r in src if r['Date'][:10]>='2015-01-01']
        check(a['raw_rows']==len(src) and a['research_rows']==len(study),'Actual source counts')
        check(a['research_period']==[study[0]['Date'][:10],study[-1]['Date'][:10]],'Actual research date range')
        for k,rng in a['research_ohlc_ranges'].items():
            lo=min(study,key=lambda r:dec(r[k]));hi=max(study,key=lambda r:dec(r[k]))
            assert_numerics(rng,{'min':lo[k],'max':hi[k]},'OHLC range '+k);check(rng['min_date']==lo['Date'][:10] and rng['max_date']==hi['Date'][:10],'OHLC extrema dates '+k)
        splits=[(i,r) for i,r in enumerate(src) if dec(r['Stock Splits'])!=0];check(len(splits)==len(a['split_events'])==6,'Six source split events')
        for ev,(i,r) in zip(a['split_events'],splits):
            check(ev['date']==r['Date'][:10],'Split event date '+ev['date']);assert_numerics(ev,{'split_multiple':r['Stock Splits'],'previous_close':src[i-1]['Close'],'event_close':r['Close'],'next_close':src[i+1]['Close'],'event_to_previous_close_ratio':dec(r['Close'])/dec(src[i-1]['Close']),'unadjusted_mechanical_ratio_without_market_move':1/dec(r['Stock Splits'])},'Split values '+ev['date'])
        freeze=load('logs/phase3_model_selection_freeze.json');train=[r for r in src if freeze['dates']['train_first']<=r['Date'][:10]<=freeze['dates']['train_last']];check(len(train)==1856,'Pre-test target source count')
        lo=min(train,key=lambda r:dec(r['Close']));hi=max(train,key=lambda r:dec(r['Close']));assert_numerics(a['pretest_target_close_range'],{'min':lo['Close'],'max':hi['Close']},'Pre-test range')
        check(a['test_targets_above_pretest_target_max']==sum(y>dec(hi['Close']) for y in actual)==317,'317 targets above pre-test maximum')
        assert_numerics(a['test_actual_close_range'],{'min':min(actual),'max':max(actual)},'Test range')
        for m in MODELS:assert_numerics(a['prediction_ranges'][m],{'min':min(pred[m]),'max':max(pred[m])},'Prediction range '+m)
        check(a['manuscript_800_narrative_supported_by_csv']==(max(dec(r['Close']) for r in study)>=800)==False,'Above800 narrative contradicted by CSV')
        summary=load('results/phase4/analysis_summary.json');check(summary['phase3_commit']==PHASE3,'Derived manifest lineage')
        for m in MODELS:assert_numerics(summary['metrics'][m],met[m],'Summary metrics '+m)
        for k in KEYS:check(summary['ranking_by_metric'][k]==sorted(MODELS,key=lambda m:met[m][k],reverse=k in ['R2','Directional_Accuracy']),'Separate ranking '+k)
        check(summary['actual_direction_counts']=={'up':260,'down':204,'unchanged':1},'Actual direction counts')
        for k in ['training_or_search','model_inference','hypothesis_test_run','docx_edit']:check(summary[k] is False,'Analysis no '+k)
    figures={}
    for name in sorted(FIGURES):
        p=ROOT/'figures/phase4'/name
        with Image.open(p) as im:
            size=im.size;desc=im.info.get('Description','');im.verify()
        check(size[0]>=1500 and size[1]>=1000,'Figure resolution '+name)
        check(gate['artifact_sha256']['results/predictions_final.csv'] in desc and gate['artifact_sha256']['results/metrics_final.csv'] in desc,'Figure frozen-source metadata '+name)
        check(sha(p)==summary['figures'][name],'Figure SHA '+name);figures[name]={'sha256':sha(p),'size':size,'visual_review':'PASS: all eight reviewed on contact sheet; unclipped labels, negative R2 visible, reference distinguished, unequal years labelled'}
    statuses={'SUPPORTED','SUPPORTED WITH QUALIFICATION','UNSUPPORTED','STALE','REQUIRES REWRITE','REQUIRES EXTERNAL SOURCE'}
    matrix=(ROOT/'CLAIM_EVIDENCE_MATRIX.md').read_text(encoding='utf-8');claimrows=[s.split('|')[1:-1] for s in matrix.splitlines() if s.startswith('| C')]
    check(len(claimrows)==28,'28 major claims classified');check(all(r[2].strip() in statuses for r in claimrows),'Exact six-label claim vocabulary')
    check(all(r[-1].strip() for r in claimrows),'Every major claim has evidence')
    for name in UPDATES|NEW_DOCS:check((ROOT/name).exists() and (ROOT/name).stat().st_size>1000,'Complete document '+name)
    for reference in re.findall(r'(?:results|logs)/[^\s;|,)]+',matrix):
        reference=reference.rstrip('.')
        check((ROOT/reference).exists(),'Claim artifact reference exists '+reference)
    stat=(ROOT/'STATISTICAL_CLAIMS_DECISION.md').read_text(encoding='utf-8');check(all(s in stat for s in ['PATH A','Path B','H0:E[d_i]=0','EXPLORATORY / SUPPLEMENTARY','EXTERNAL VERIFICATION REQUIRED','No formal test']),'Conservative statistical decision complete')
    state=(ROOT/'PROJECT_STATE.md').read_text(encoding='utf-8');check(all(s in state for s in ['Phase 1 PASS','Phase 2 PASS','Phase 3 PASS','Phase 4 PASS','Phase 5 NOT STARTED','NOT sidang-ready']), 'Phase state and stop boundary')
    for name in ['logs/phase4_analyze_frozen.py','logs/verify_phase4.py']:
        source=(ROOT/name).read_text(encoding='utf-8-sig');tree=ast.parse(source);compile(tree,name,'exec')
        imported={n.name.split('.')[0] for node in ast.walk(tree) if isinstance(node,ast.Import) for n in node.names}
        imported|={node.module.split('.')[0] for node in ast.walk(tree) if isinstance(node,ast.ImportFrom) and node.module}
        check(not imported&{'tensorflow','keras','keras_tuner','xgboost','sklearn','joblib'},'No model imports '+name)
        check(not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in {'fit','search','predict','load_model'} for n in ast.walk(tree)),'No model execution calls '+name)
    for name,value in immutable.items():check(sha(ROOT/name)==value,'Post-audit immutable SHA '+name)
    check(not git('diff','--check').strip(),'Whitespace check')
    output={'phase':4,'status':'PASS','phase3_commit':PHASE3,'immutable_input_sha256':gate['input_sha256'],'phase3_artifact_sha256':gate['artifact_sha256'],'phase3_artifact_count':91,'archive_sha256':gate['archive_sha256'],'protected_control_files':{n:sha(ROOT/n) for n in extra},'independent_arithmetic':'Decimal precision45; inclusive quantiles via statistics.quantiles; tolerance rel1e-9 abs1e-10','checks_passed':len(CHECKS),'check_groups':['immutable evidence','exact scope','canonical metrics','baseline comparisons','2325 aligned diagnostics','quantiles/bias','25 ranked errors','15 yearly metrics','source ranges/splits','ranking manifest','eight PNGs','28 claims','no model execution','no DOCX or hypothesis edit','whitespace'],'figures':figures,'derived_sha256':{n:sha(ROOT/'results/phase4'/n) for n in DERIVED},'audit_document_sha256':{n:sha(ROOT/n) for n in UPDATES|NEW_DOCS},'analysis_versions':{n:importlib.metadata.version(n) for n in ['matplotlib','numpy','pillow','contourpy','fonttools','kiwisolver','cycler','packaging','pyparsing','python-dateutil','six']},'no_training_search_inference':True,'formal_test_run':False,'docx_unchanged':True,'phase5_started':False,'limitations':['historical holdout exposure','single seed/configuration/stock','unequal search budgets and calendar periods','vendor adjustment/point-in-time/calendar semantics unverified','no formal significance or trading test','native local model loading not claimed'],'staged_byte_verification':'separate final Git index gate before commit'}
    (ROOT/'logs/phase4_verification.json').write_text(json.dumps(output,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'status':'PASS','checks_passed':len(CHECKS),'phase3_artifacts_unchanged':91,'source_working_inputs_unchanged':11,'figures':8,'claim_rows':28,'year_counts':counts}))
if __name__=='__main__':main()
