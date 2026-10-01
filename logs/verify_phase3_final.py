"""Read-only verification of imported Phase 3 evidence; never trains or predicts."""
from pathlib import Path
import ast,csv,datetime as dt,hashlib,importlib.metadata,json,math,re,subprocess,sys,tempfile,zipfile
import nbformat
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from import_phase3_colab_results import safe_extract,verify_output,digest,read_json
MODELS=('LSTM','GRU','XGBoost','Random Forest')
METRICS=('RMSE','MAE','MAPE','R2','Directional_Accuracy')
ARCHIVE_SHA='60631f76fdccac6322d2d327c1bcdd4364ba4925dd730ed6a6e47ba56b07b8e4'
FREEZE_SHA='bc48b0cbe0ddb452bc339bb23ac318839b6004ef92f465ad2e2c4c148e62b32f'
checks=[]
def gate(value,name):
    if not value: raise AssertionError(name)
    checks.append(name)
def git(*args):
    return subprocess.check_output(['git','-c','safe.directory=E:/Thesis',*args],cwd=ROOT)
def table(path):
    with (ROOT/path).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def stamp(value):return dt.datetime.fromisoformat(value.replace('Z','+00:00'))
def metric(actual,pred,current):
    n=len(actual); error=[p-a for a,p in zip(actual,pred)]
    sq=math.fsum(e*e for e in error); center=math.fsum(actual)/n
    sign=lambda x:(x>0)-(x<0)
    return dict(zip(METRICS,[math.sqrt(sq/n),math.fsum(map(abs,error))/n,
      100*math.fsum(abs(e/a) for e,a in zip(error,actual))/n,
      1-sq/math.fsum((a-center)**2 for a in actual),
      100*sum(sign(a-c)==sign(p-c) for a,p,c in zip(actual,pred,current))/n]))
def fragment(nb,event):
    index=event['cell']; source=''.join(nb['cells'][index]['source']); nodes=ast.parse(source).body
    label=event['fragment']
    if label=='full':return source
    if label=='builder definition only':nodes=[n for n in nodes if isinstance(n,ast.FunctionDef)]
    elif index in (23,33):
        cut=next(i for i,n in enumerate(nodes) if isinstance(n,ast.Assign) and isinstance(n.value,ast.Call)
          and isinstance(n.value.func,ast.Name) and n.value.func.id=='prepare_final_dl_data')
        nodes=nodes[:cut] if label=='internal duration selection only' else nodes[cut:]
    elif index==51:
        cut=next(i for i,n in enumerate(nodes) if isinstance(n,ast.Assign) and any(isinstance(c,ast.Call)
          and isinstance(c.func,ast.Attribute) and c.func.attr=='predict' for c in ast.walk(n.value)))
        nodes=nodes[:cut] if label=='fresh frozen-parameter RF fit only' else nodes[cut:]
    else:raise AssertionError('Unknown execution fragment '+label)
    return ast.unparse(ast.Module(body=nodes,type_ignores=[]))
def main():
    parent=git('rev-parse','HEAD').decode().strip()
    history=git('log','-4','--format=%H %s').decode().splitlines()
    gate([x.split(' ',1)[1] for x in history[:2]]==['Prepare canonical Colab execution for Phase 3','Record Phase 3 environment preflight failure'],'Observed recovery commit subjects')
    snapshot=read_json(ROOT/'logs/sha256_manifest.json')['files']
    inputs={x['path']:x['sha256'] for x in snapshot if x['path']!='working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb'}
    inputs['working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb']='931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f'
    for name,value in inputs.items():gate(digest(ROOT/name)==value,'Immutable SHA '+name)
    for name in ['logs/phase2_validation.json','logs/validate_phase2.py','colab/input_manifest.json','colab/phase3_runtime.py','scripts/import_phase3_colab_results.py']:
        gate((ROOT/name).read_bytes()==git('show',parent+':'+name),'Unchanged control source '+name)
    archive=ROOT/'phase3_output_bundle.zip';gate(digest(archive)==ARCHIVE_SHA,'Returned archive SHA')
    local_manifest=read_json(ROOT/'results/phase3_artifact_manifest.json')
    gate(len(local_manifest['artifacts'])==91,'91 artifact inventory')
    with tempfile.TemporaryDirectory(prefix='nvda-phase3-readonly-') as temp:
        output=safe_extract(archive,temp)
        gate((output/'artifact_manifest.json').read_bytes()==(ROOT/'results/phase3_artifact_manifest.json').read_bytes(),'Archive/local manifest identity')
        importer=verify_output(output,ROOT/'NVidia_stock_history.csv',ROOT/'working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb',digest(ROOT/'colab/input_manifest.json'))
        for name,info in local_manifest['artifacts'].items():gate(digest(ROOT/name)==info['sha256'] and (ROOT/name).stat().st_size==info['bytes'],'Local/archived artifact SHA '+name)
    data=table('results/predictions_final.csv');gate(len(data)==465,'465 prediction rows')
    dates=[x['target_date'] for x in data]
    gate(dates==sorted(set(dates)),'Unique increasing common target dates')
    actual=[float(x['Actual_Close_t_plus_1']) for x in data];current=[float(x['Close_t']) for x in data]
    numeric=[float(x[k]) for x in data for k in ['Close_t','Actual_Close_t_plus_1','Prediction_LSTM','Prediction_GRU','Prediction_XGBoost','Prediction_RandomForest','Prediction_Persistence']]
    gate(all(math.isfinite(x) for x in numeric),'Finite complete shared actual/prediction arrays')
    primary=table('results/metrics_final.csv');base=table('results/baseline_metrics.csv')
    gate(tuple(x['Model'] for x in primary)==MODELS and len(base)==1 and base[0]['Role']=='REFERENCE BASELINE','Exactly four primary rows and separate reference')
    recomputed={}
    for name,column,stored in zip((*MODELS,'Persistence'),['Prediction_LSTM','Prediction_GRU','Prediction_XGBoost','Prediction_RandomForest','Prediction_Persistence'],[*primary,*base]):
        pred=[float(x[column]) for x in data]; recomputed[name]=metric(actual,pred,current)
        for key,value in recomputed[name].items():gate(math.isclose(value,float(stored[key]),rel_tol=1e-9,abs_tol=1e-10),'Independent metric '+name+'/'+key)
    gate(all(float(x['Prediction_Persistence'])==float(x['Close_t']) for x in data),'Persistence equals aligned origin Close')
    freeze=read_json(ROOT/'logs/phase3_model_selection_freeze.json');start=read_json(ROOT/'logs/INFERENCE_STARTED.json');exposed=read_json(ROOT/'logs/FINAL_TEST_EXPOSED.json')
    gate(digest(ROOT/'logs/phase3_model_selection_freeze.json')==FREEZE_SHA and (ROOT/'logs/phase3_model_selection_freeze.sha256').read_text(encoding='utf-8').strip()==FREEZE_SHA,'Expected freeze and sidecar SHA')
    env=read_json(ROOT/'results/environment.json');run=read_json(ROOT/'results/run_manifest.json');hp=read_json(ROOT/'results/hyperparameters_final.json')
    gate(freeze['models']==hp['models']==run['models'],'Identical frozen HP/duration across records')
    gate(freeze['environment_versions']==env['libraries']==run['environment_versions'],'Identical actual resolved library versions')
    freeze_time=stamp(freeze['created_at']);start_time=stamp(start['created_at']);expose_time=stamp(exposed['created_at'])
    gate(freeze_time<start_time<expose_time,'Strict freeze before inference before exposure chronology')
    gate(exposed['freeze_sha256']==start['freeze_sha256']==FREEZE_SHA and not run['post_test_retuning'],'Exposure binds freeze and no retuning declaration')
    context=hashlib.sha256(json.dumps({'inputs':digest(ROOT/'colab/input_manifest.json'),'versions':env['libraries'],'python':env['python'],'gpu':env['gpu'],'seed':42},sort_keys=True).encode()).hexdigest()
    checkpoints={}
    for name in MODELS:
        suffix=name.replace(' ','_')
        selected=read_json(ROOT/f'logs/checkpoints/selection_{suffix}.json');final=read_json(ROOT/f'logs/checkpoints/final_{suffix}.json')
        gate(selected['payload']==freeze['models'][name],'Selected checkpoint equals frozen '+name)
        gate(stamp(selected['created_at'])<freeze_time<stamp(final['created_at'])<start_time,'Selection/final-fit chronology '+name)
        gate(selected['context_sha256']==final['context_sha256']==context and final['payload']['freeze_sha256']==FREEZE_SHA,'Checkpoint context/freeze '+name)
        for cp in [selected,final]:
            for path,value in cp['artifacts'].items():gate(digest(ROOT/path)==value,'Checkpoint artifact '+path)
        checkpoints[name]={'selection_created_at':selected['created_at'],'final_created_at':final['created_at']}
    for name,lower in [('LSTM','lstm'),('GRU','gru')]:
        trials=table(f'results/model_selection/{lower}_trials.csv');best=min(trials,key=lambda x:float(x['score']))
        gate(json.loads(best['hyperparameters'])==freeze['models'][name]['parameters'],'Selected lowest validation MAE trial '+name)
        final_history=table(f'results/model_selection/{lower}_final_history.csv')
        gate(len(final_history)==freeze['models'][name]['selected_epoch'],'Exact frozen final fit epoch count '+name)
    for name,lower in [('XGBoost','xgboost'),('Random Forest','random_forest')]:
        cv=table(f'results/model_selection/{lower}_cv_results.csv');best=max(cv,key=lambda x:float(x['mean_test_score']))
        gate(ast.literal_eval(best['params'])==freeze['models'][name]['parameters'],'Best pretest CV parameters '+name)
        gate(math.isclose(float(best['mean_test_score']),freeze['models'][name]['best_cv_score'],rel_tol=1e-12),'Best CV score '+name)
    canonical=read_json(ROOT/'working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb');executed_path=ROOT/'results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb'
    executed=read_json(executed_path);nbformat.validate(nbformat.from_dict(executed))
    gate([c['source'] for c in canonical['cells']]==[c['source'] for c in executed['cells']],'Executed scientific source identical to canonical')
    trace=executed['metadata']['phase3_execution']['events'];gate(len(trace)==32 and all(e['status']=='COMPLETED' for e in trace),'32 completed canonical events')
    for event in trace:
        text=fragment(canonical,event)
        gate(hashlib.sha256(text.encode()).hexdigest()==event['fragment_sha256'],'Executed fragment SHA '+str(event['cell'])+'/'+event['fragment'])
        begin=stamp(event['started_at']);end=stamp(event['finished_at']);gate(begin<=end<expose_time,'All scientific execution ends before exposure '+str(event['cell']))
        if event['cell'] in [22,42,50] or event['cell']==32 and event['fragment']=='full' or event['fragment']=='internal duration selection only':gate(end<freeze_time,'Selection precedes freeze '+str(event['cell']))
        if event['cell'] in [25,36,45,54] or event['fragment']=='final RF prediction/evaluation only':gate(start_time<=begin,'Primary inference/evaluation after freeze/guard '+str(event['cell']))
    outputs='\n'.join(''.join(o.get('text',[])) for c in executed['cells'] for o in c.get('outputs',[]))
    gate(not re.search(r'Linear Regression|Ridge Regression',outputs),'No stale Linear/Ridge primary output')
    gate(not any(o.get('output_type')=='error' for c in executed['cells'] for o in c.get('outputs',[])),'No executed notebook error output')
    for i,c in enumerate(executed['cells']):
        if c['cell_type']=='code' and c.get('execution_count') is None:gate(not c.get('outputs'),'No stale unexecuted output '+str(i))
    # Container/config loads are read-only; no local framework model reload, fit or prediction.
    structures={}
    for name,lower in [('LSTM','lstm'),('GRU','gru')]:
        with zipfile.ZipFile(ROOT/f'results/models/{lower}.keras') as z:
            gate(z.testzip() is None and {'config.json','metadata.json','model.weights.h5'}<=set(z.namelist()),'Native Keras container CRC '+name)
            config=json.loads(z.read('config.json'));layers=config['config']['layers']
            units=[x['config']['units'] for x in layers if x['class_name']==name]
            gate(units==[freeze['models'][name]['parameters']['units_1'],freeze['models'][name]['parameters']['units_2']],'Saved recurrent architecture '+name)
            gate([x['config']['units'] for x in layers if x['class_name']=='Dense']==[freeze['models'][name]['parameters']['dense_units'],1],'Saved dense architecture '+name)
            gate(layers[0]['config']['batch_shape'][1:]==[60,25],'Saved sequence input shape '+name)
            structures[name]={'format':'.keras','container_and_config_loaded':True,'layers_verified':True}
    xgb=read_json(ROOT/'results/models/xgboost.json')['learner']
    gate(int(xgb['learner_model_param']['num_feature'])==1500,'Saved XGBoost flattened features')
    gate(len(xgb['gradient_booster']['model']['trees'])==freeze['models']['XGBoost']['parameters']['n_estimators'],'Saved XGBoost estimator count')
    gate(run['model_roundtrip_load_checks'] is True,'Recorded Colab model-load checks')
    bootstrap=read_json(ROOT/'logs/bootstrap_resolution.json');failure=read_json(ROOT/'logs/bootstrap_failure.json')
    gate(not bootstrap['failed_after_supported_install'] and stamp(bootstrap['created_at'])<stamp(env['created_at'])<freeze_time,'Historical bootstrap resolution before successful environment')
    gate('Restart session' in failure['error'] and env['status']=='IMPORTS PASS','Bootstrap failure is restart provenance')
    colab=read_json(ROOT/'logs/colab_verification.json')
    gate(colab['status']=='VERIFIED' and colab['freeze_sha256']==FREEZE_SHA and colab['metrics_recomputed'],'Colab verification consistent')
    gate(colab['artifact_count']==90 and local_manifest['artifacts'].get('logs/colab_verification.json') is not None,'90-before-report to 91-final artifact count explained')
    requirement_map={re.sub('[-_.]+','-',line.split('==',1)[0]).lower():line.split('==',1)[1] for line in (ROOT/'results/requirements_frozen.txt').read_text(encoding='utf-8').splitlines() if '==' in line}
    gate(all(requirement_map.get(re.sub('[-_.]+','-',name).lower())==v for name,v in env['libraries'].items()),'Resolved requirements match all recorded libraries')
    for name in ['environment.json','requirements_frozen.txt']:gate((ROOT/'archive/phase3_local_preflight'/name).read_bytes()==git('show',parent+':results/'+name),'Original failed local preflight archived '+name)
    hashes={name:info['sha256'] for name,info in local_manifest['artifacts'].items()}
    report={'phase':3,'status':'PASS','parent_head':parent,'observed_history':history,'input_sha256':inputs,'archive_sha256':ARCHIVE_SHA,'freeze_sha256':FREEZE_SHA,
      'artifact_sha256':hashes,'artifact_count':91,'prediction_rows':465,'date_range':[dates[0],dates[-1]],'metrics_independently_recomputed':recomputed,
      'chronology':{'bootstrap_resolution':bootstrap['created_at'],'environment_ready':env['created_at'],'model_selection_freeze':freeze['created_at'],'inference_started':start['created_at'],'final_test_exposed':exposed['created_at'],'checkpoints':checkpoints},
      'final_test_selection':False,'post_test_retuning':'NO EVIDENCE IN HASHED CHECKPOINTS/TRACE; unchanged source and frozen settings','notebook_events':len(trace),
      'native_container_checks':structures,'native_framework_loads_local':False,'colab_recorded_model_load_checks':True,
      'load_limit':'Local frozen frameworks unavailable; .keras/JSON container/config checks performed. Scalers and RF hash-verified; no unpickling or dependency installation. Colab load checks are provenance, not independent local reload or prediction equivalence.',
      'historical_bootstrap_failure':'Restart request after successful missing-package installation; not a terminal scientific failure. Undated failure interpreted by error text and resolved-run chronology.',
      'colab_verifier_artifact_count_note':'90 artifacts verified before writing its own report; final manifest includes that report and lists 91.',
      'environment':env,'models':freeze['models'],'checks_passed':len(checks),'checks':checks,'training_or_search_rerun':False,'predictions_modified':False,'docx_modified':False,'phase4_started':False}
    p=ROOT/'logs/phase3_local_final_verification.json';p.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'status':'PASS','checks_passed':len(checks),'metrics':recomputed,'freeze_sha256':FREEZE_SHA,'archive_sha256':ARCHIVE_SHA,'artifact_count':91,'parent_head':parent},indent=2))
if __name__=='__main__':main()
