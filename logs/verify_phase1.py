from pathlib import Path
import ast,hashlib,json,re,subprocess
R=Path.cwd(); L=R/'logs'
docs=['README.md','PROJECT_STATE.md','PHASES.md','RESEARCH_CONTRACT.md','DECISIONS.md','FILE_PROVENANCE.md','DATA_DICTIONARY.md','EXPERIMENT_PROTOCOL.md','EVALUATION.md','LEAKAGE_CHECKLIST.md','CLAIM_EVIDENCE_MATRIX.md','REFERENCES_AUDIT.md','CODE_WALKTHROUGH.md','PAPER_WALKTHROUGH.md','SIDANG_QA.md']
for n in docs:
    p=R/n; tx=p.read_text(encoding='utf-8-sig')
    for old,new in [('cell13','cell 13'),('cell14','cell 14'),('cell12','cell 12'),('cell15','cell 15'),('cell20','cell 20'),('cell43','cell 43'),('cell46','cell 46'),('cell51','cell 51'),('cell62','cell 62'),('cell65','cell 65'),('cells12','cells 12'),('cells21','cells 21'),('Fixed25','Fixed 25'),('code25','code 25'),('source19','source 19'),('code19','code 19'),('old19','old 19'),('count25','count 25'),('features25','features 25'),('RandomSearch8','RandomSearch with 8'),('TimeSeriesSplit5','TimeSeriesSplit with 5 folds'),('Phase1','Phase 1'),('Phase2','Phase 2')]:
        tx=tx.replace(old,new)
    lines=tx.splitlines(); expanded=[]
    for i,line in enumerate(lines):
        expanded.append(line)
        if line.startswith('#') and i+1<len(lines) and lines[i+1].strip():expanded.append('')
    p.write_text('\n'.join(expanded)+'\n',encoding='utf-8')
script=L/'inspect_phase1.py'
tx=script.read_text(encoding='utf-8-sig')
tx=tx.replace("files = sorted(p for p in ROOT.iterdir() if p.is_file() and p.suffix.lower() in {'.ipynb','.docx','.csv','.zip','.html','.md'} and p.name != 'README.md')","files = sorted(ROOT/n for n in expected + ['SOP Jur TI-20260916T171732Z-1-001.zip'] if (ROOT/n).is_file())")
tx=tx.replace("            paras=[''.join(q.itertext()) for q in []]\n","")
script.write_text(tx,encoding='utf-8')
checks={}
manifest=json.loads((L/'sha256_manifest.json').read_text(encoding='utf-8'))['files']
checks['source_and_working_sha256']=all(hashlib.sha256((R/r['path']).read_bytes()).hexdigest()==r['sha256'] for r in manifest)
checks['exact_working_directory']=sorted(p.name for p in (R/'working').iterdir())==['ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb','SKRIPSI_MASTER_WORKING.docx']
checks['working_copy_equality']=(R/manifest[-2]['path']).read_bytes()==(R/'ML_Algoritma_Prediksi_NVDA_Fixed.ipynb').read_bytes() and (R/manifest[-1]['path']).read_bytes()==(R/'SKRIPSI_FINAL_v5.docx').read_bytes()
nbfiles=['Salinan_dari_ML_Algoritma_Prediksi_NVDA(1).ipynb','ML_Algoritma_Prediksi_NVDA_Fixed.ipynb','working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb']
nbstats={}
for n in nbfiles:
    nb=json.loads((R/n).read_text(encoding='utf-8-sig')); assert isinstance(nb['cells'],list) and nb['nbformat']==4
    nbstats[n]={'nbformat':nb['nbformat'],'cells':len(nb['cells']),'code_cells':sum(c['cell_type']=='code' for c in nb['cells'])}
checks['notebook_json_parse']=True
checks['fifteen_documents_present']=all((R/n).is_file() and len((R/n).read_text(encoding='utf-8'))>200 for n in docs)
dirs=['source/notebooks','source/manuscripts','source/data','source/references','source/sop','source/figures_legacy','working','results','figures','logs','archive']
checks['eleven_directories']=all((R/d).is_dir() for d in dirs)
checks['source_directories_reserved']=all(sorted(p.name for p in (R/d).iterdir())==['.gitkeep'] for d in dirs[:6])
contract=(R/'RESEARCH_CONTRACT.md').read_text(encoding='utf-8')
checks['frozen_contract_fields']=all(s in contract for s in ['NVIDIA/NVDA daily data','Close_(t+1)','H+1','LSTM','GRU','XGBoost','Random Forest','RMSE','MAE','MAPE','R2','Directional Accuracy','Close_t -> Close_(t+1)','NOT YET APPROVED AS PRIMARY COMPARISON TARGET'])
checks['phase_boundary']=all(s in (R/'PROJECT_STATE.md').read_text(encoding='utf-8') for s in ['Phase 1','NOT sidang-ready','Phase 2 NOT STARTED'])
decisions=(R/'DECISIONS.md').read_text(encoding='utf-8')
checks['decision_format']=all(decisions.count('### '+s)==6 for s in ['Evidence','Alternatives','Decision','Consequences','Status'])
fixed=json.loads((R/'ML_Algoritma_Prediksi_NVDA_Fixed.ipynb').read_text(encoding='utf-8'))
old=json.loads((R/'Salinan_dari_ML_Algoritma_Prediksi_NVDA(1).ipynb').read_text(encoding='utf-8'))
def source(nb,i):
    s=nb['cells'][i]['source'];return ''.join(s) if isinstance(s,list) else s
def literal(nb,i,name):
    for a in ast.walk(ast.parse(source(nb,i))):
        if isinstance(a,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in a.targets):return ast.literal_eval(a.value)
checks['static_feature_split_window']=len(literal(fixed,13,'FEATURE_COLS'))==25 and literal(fixed,13,'SPLIT_RATIO')==.8 and literal(fixed,14,'SEQ_LEN')==60
checks['static_targets']=all(s in source(fixed,12) for s in ["df['Target_Close'] = df['Close'].shift(-1)","df['Target_Close'] - df['Close']"]) and 'y_train_flat = train_scaled[:, CLOSE_IDX]' in source(old,14) and 'data[i-seq_len:i]' in source(old,14).replace(' ','')
checks['test_stopping_evidence']='eval_set=[(X_test_flat, y_test_flat_diff)]' in source(fixed,43) and 'early_stopping_rounds=50' in source(fixed,43)
checks['stale_output_evidence']='19)' in ''.join(''.join(o.get('text',[])) for o in fixed['cells'][20].get('outputs',[]) if isinstance(o.get('text',[]),list))
initial=json.loads((L/'source_inventory.json').read_text(encoding='utf-8'))
checks['missing_names_reported']=initial['missing']==['semua_gambar_skripsi.zip','SOP Jur TI.zip'] and not (R/'semua_gambar_skripsi.zip').exists() and not (R/'SOP Jur TI.zip').exists()
checks['graph_artifacts']=all((R/'graphify-out'/n).is_file() for n in ['graph.json','graph.html','GRAPH_REPORT.md','graph_health.json'])
health=json.loads((R/'graphify-out/graph_health.json').read_text(encoding='utf-8'))
checks['graph_health']=all(health[k]==0 for k in ['missing_endpoint_edges','dangling_endpoint_edges','self_loop_edges','undirected_same_endpoint_collapsed_edges'])
gitprefix=['git','-c','safe.directory=E:/Thesis','-c','core.autocrlf=false']
def git(args):
    return subprocess.run(gitprefix+args,cwd=R,capture_output=True)
checks['git_initialized']=git(['rev-parse','--show-toplevel']).stdout.decode().strip().replace('\\','/').lower()=='e:/thesis'
checks['commit_identity_available']=bool(git(['config','user.name']).stdout.strip()) and bool(git(['config','user.email']).stdout.strip())
# Probe .gitignore without leaving ignored files; canonical/final artifacts must not be ignored.
protected=[r['path'] for r in manifest]+docs+['logs/sha256_manifest.json','results/final_metrics.csv','figures/final.png']
checks['canonical_and_final_not_ignored']=git(['check-ignore','--no-index','--',*protected]).returncode==1
files=sorted(p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file() and '.git' not in p.relative_to(R).parts and '.graphify_cache' not in p.relative_to(R).parts and '__pycache__' not in p.relative_to(R).parts)
(L/'file_list.txt').write_text('\n'.join(files)+'\n',encoding='utf-8')
result={'phase':'Phase 1','foundation_status':'PASS' if all(checks.values()) else 'FAIL','training_executed':False,'model_repairs':False,'original_files_modified':False,'research_readiness':'BLOCKED; not sidang-ready','checks':checks,'notebook_json':nbstats,'source_count':9,'manifest_count':11,'missing':initial['missing'],'created_documents':docs}
(L/'phase1_verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=True))
assert all(checks.values()),[k for k,v in checks.items() if not v]
