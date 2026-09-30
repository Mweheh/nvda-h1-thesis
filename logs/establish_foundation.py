from pathlib import Path
import ast,hashlib,json
R=Path.cwd(); L=R/'logs'
inv=json.loads((L/'source_inventory.json').read_text(encoding='utf-8'))
fixed=json.loads((L/'ML_Algoritma_Prediksi_NVDA_Fixed_static.json').read_text(encoding='utf-8'))
old=json.loads((L/'Salinan_dari_ML_Algoritma_Prediksi_NVDA(1)_static.json').read_text(encoding='utf-8'))
fc=fixed['cells']; oc=old['cells']
def val(c,name):
    for n in ast.walk(ast.parse(c['source'])):
        if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets):return ast.literal_eval(n.value)
features=val(fc[13],'FEATURE_COLS')
assert len(features)==25 and len(set(features))==25
assert val(fc[13],'SPLIT_RATIO')==.8 and val(fc[14],'SEQ_LEN')==60
assert "df['Target_Close'] = df['Close'].shift(-1)" in fc[12]['source']
assert "df['Target_Close'] - df['Close']" in fc[12]['source']
assert 'eval_set=[(X_test_flat, y_test_flat_diff)]' in fc[43]['source']
assert 'early_stopping_rounds=50' in fc[43]['source']
assert 'y_train_flat = train_scaled[:, CLOSE_IDX]' in oc[14]['source']
assert 'data[i-seq_len:i]' in oc[14]['source'].replace(' ','')
manifest=list(inv['sources'])
pairs=[('ML_Algoritma_Prediksi_NVDA_Fixed.ipynb','working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb'),('SKRIPSI_FINAL_v5.docx','working/SKRIPSI_MASTER_WORKING.docx')]
for src,dst in pairs:
    p=R/dst
    assert p.is_file() and p.read_bytes()==(R/src).read_bytes(),dst
    manifest.append({'path':dst,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'copied_from':src})
(L/'sha256_manifest.json').write_text(json.dumps({'freeze_date':'2026-10-01','algorithm':'SHA-256','files':manifest},indent=2),encoding='utf-8')
audit={'method':'JSON and AST literals; no notebook execution','cell_indexing':'zero-based','old_cells':len(oc),'fixed_cells':len(fc),'old_feature_count':len(val(oc[13],'FEATURE_COLS')),'fixed_feature_count':len(features),'fixed_features':features,'split_ratio':.8,'seq_len':60,'old_sequence_target_cell':14,'old_flat_target_cell':14,'fixed_target_cell':12,'fixed_final_test_stopping_cell':43,'stored_outputs':'STALE: cell20 feature dimension19 vs cell13 code25','fixed_code_cells':sum(c['type']=='code' for c in fc),'old_code_cells':sum(c['type']=='code' for c in oc),'fixed_cells_with_outputs':sum(bool(c['output_types']) for c in fc),'fixed_nonnull_execution_counts':sum(c['execution_count'] is not None for c in fc)}
assert audit['fixed_cells_with_outputs']==15 and audit['fixed_nonnull_execution_counts']==0
(L/'notebook_audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
table='\n'.join('| `'+r['path']+'` | '+str(r['bytes'])+' | `'+r['sha256']+'` | '+('Working copy of `'+r['copied_from']+'`' if 'copied_from' in r else 'Original retained in root')+' |' for r in manifest)
provenance='''# File provenance
Freeze date: 2026-10-01, Asia/Jakarta. Root E:/Thesis. Raw-byte SHA-256; no original moved or edited. Both working copies are byte-identical, not re-saved.

| Exact relative path | Bytes | SHA-256 | Role |
|---|---:|---|---|
'''+table+'''
## Missing exact candidates
- semua_gambar_skripsi.zip
- SOP Jur TI.zip

SOP Jur TI-20260916T171732Z-1-001.zip is separately discovered and hashed, not silently substituted. All nine originals and two working copies are in logs/sha256_manifest.json. logs/source_inventory.json captures initial filenames.

## Derivative evidence
Notebook JSON/text extracts record source and stored text output; original images are preserved in notebook bytes. DOCX text logs index document.xml paragraphs, not rendered pages. Timestamped SOP member manifest lists38 members without altering/extracting originals. CSV inspection is parsing/statistics only. Graphify covers supported HTML/reference MD; three DOCX conversions failed, and notebooks/CSV/ZIP are outside that graph's coverage.

Source directories are reserved, not copies. External skill/template assets were read only. logs contains inspection helpers and evidence, not new model results. Git source attributes disable text normalization for originals/working copies; verification compares Git blob bytes after staging.
'''
(R/'FILE_PROVENANCE.md').write_text(provenance,encoding='utf-8')
desc={
'Open':'Recorded session-t open price','High':'Recorded session-t high','Low':'Recorded session-t low','Close':'Recorded session-t close','Volume':'Recorded session-t volume',
'MA7':'Trailing7-row Close mean including t','MA20':'Trailing20-row Close mean including t','MA50':'Trailing50-row Close mean including t',
'RSI':'ta RSIIndicator(window=14); version not pinned',
'MACD':'ta MACD default line; exact defaults/version must be pinned','MACD_signal':'ta MACD default signal','MACD_diff':'ta MACD line-signal difference',
'BB_upper':'ta BollingerBands(window=20) upper band','BB_lower':'ta BollingerBands(window=20) lower band','BB_width':'ta library Bollinger width; verify units/version',
'Volume_MA10':'Trailing10-row volume mean','Daily_Return':'Close.pct_change(), fractional return','Volatility_10d':'Trailing10-row sample std of Daily_Return','HL_range':'High_t-Low_t',
'Lag_Close_1':'Close shifted1 prior trading row','Lag_Close_2':'Close shifted2 prior rows','Lag_Close_3':'Close shifted3 prior rows','Lag_Close_5':'Close shifted5 prior rows',
'Lag_Return_1':'Daily_Return shifted1 prior row','Lag_Return_2':'Daily_Return shifted2 prior rows'}
dictionary='''# Data dictionary
Canonical NVidia_stock_history.csv:6442 rows,8 columns;1999-01-22 through2024-08-28. Ascending Date strings, no duplicate Date strings or empty fields. Seven numeric columns parsed successfully; all Close values positive (range0.03129119426012039–135.5800018310547). This is not a verified exchange-calendar/vendor accuracy audit. See logs/data_inspection.json.

| Raw field | Meaning and limit |
|---|---|
| Date |Session timestamp with -05:00/-04:00 offsets; deliberate session-date normalization needed |
| Open, High, Low, Close |Recorded OHLC; notebook interprets USD, vendor/split/dividend adjustment basis unverified |
| Volume |Recorded volume; source convention unverified |
| Dividends |Corporate-action amount; not a current input feature |
| Stock Splits |Split ratio/event; not a current input feature |

Code filters Date>=2015-01-01. Stored EDA reports2430 rows starting2015-01-02; it is historical output. Current Fixed engineered counts/test dates have not been run. Do not call6442 the filtered2015–2024 sample.

## Current Fixed input features
Exact cell13 order;25 features:
| Position | Feature | Code definition |
|---:|---|---|
'''+ '\n'.join(f'| {i} | `{f}` | {desc[f]} |' for i,f in enumerate(features,1))+'''
## Targets and date keys
Target_Close_t=Close_(t+1) by shift(-1); Target_Diff_t=Target_Close_t-Close_t. Difference is current tree implementation, not approved primary comparison target. Last unlabeled row and indicator warm-up NaNs are dropped; exact counts need later evidence.

Future evaluation records: run_id, model, origin_date, target_date, Close_t, actual_Close_t_plus_1 and predicted_Close_t_plus_1. Fixed test_df.index represents origin dates; target dates are next observed rows. Require unique sorted target dates identical for four models and baseline. Feature availability is after close at t. No data acquisition or alteration occurs here.
'''
(R/'DATA_DICTIONARY.md').write_text(dictionary,encoding='utf-8')
docs=['README.md','PROJECT_STATE.md','PHASES.md','RESEARCH_CONTRACT.md','DECISIONS.md','FILE_PROVENANCE.md','DATA_DICTIONARY.md','EXPERIMENT_PROTOCOL.md','EVALUATION.md','LEAKAGE_CHECKLIST.md','CLAIM_EVIDENCE_MATRIX.md','REFERENCES_AUDIT.md','CODE_WALKTHROUGH.md','PAPER_WALKTHROUGH.md','SIDANG_QA.md']
readme='''# NVIDIA forecasting research foundation
Phase1 evidence freeze for LSTM, GRU, XGBoost and Random Forest. No model training, repair or original-source editing. No winner or defense readiness is established.

Read PROJECT_STATE.md, RESEARCH_CONTRACT.md, CODE_WALKTHROUGH.md and FILE_PROVENANCE.md first. PHASES.md sets the stop boundary; DECISIONS.md distinguishes accepted rules from pending implementation.

## Discovered original files
'''+ '\n'.join('- `'+r['path']+'`' for r in inv['sources'])+'''
Missing exact names: semua_gambar_skripsi.zip; SOP Jur TI.zip. Timestamped SOP ZIP is separately recorded.

## Layout
Originals remain at root. Six source/ directories reserve categories and contain only markers. working/ contains exactly two authorized byte-identical copies. results/, figures/ and archive/ contain markers only: no fabricated output. logs/ holds read-only inspection derivatives, helper scripts, hashes and verification. graphify-out/ holds a limited source-navigation graph, not accuracy evidence.

## Created foundation documents
'''+ '\n'.join('- ['+n+']('+n+')' for n in docs)+'''
## Verification
logs/source_inventory.json is initial inventory; logs/sha256_manifest.json freezes nine originals plus two working copies. logs/notebook_audit.json records static findings. logs/verify_phase1.py verifies preservation, JSON and foundation artifacts without executing notebook code. Git review logs record status/diff. Notebook cells use zero-based indices; manuscript P locators are OOXML paragraph indices, not visual page numbers.

Phase1 PASS means foundation verification, with research blockers open. Phase2 is NOT STARTED.
'''
(R/'README.md').write_text(readme,encoding='utf-8')
(R/'.gitignore').write_text('# Generated/transient only; sources, docs, working copies, manifests and final results stay tracked.\n__pycache__/\n*.py[cod]\n.ipynb_checkpoints/\n.venv/\n*.tmp\n*.temp\n*~\n~$*.docx\nkt_lstm/\nkt_gru/\n.graphify_cache/\n',encoding='utf-8')
(R/'.gitattributes').write_text('*.ipynb -text\n*.docx -text\n*.csv -text\n*.zip -text\nPanduan_Lengkap_ML_NVDA.html -text\nDAFTAR_REFERENSI_LENGKAP.md -text\nworking/** -text\n',encoding='utf-8')
for d in ['source/notebooks','source/manuscripts','source/data','source/references','source/sop','source/figures_legacy','results','figures','archive']:
    (R/d/'.gitkeep').touch()
print(json.dumps({'manifest_files':len(manifest),'audit':audit,'created_docs':len(docs)},ensure_ascii=True))
