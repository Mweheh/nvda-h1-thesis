"""Phase 2 deterministic preparation/static checks only. Never imports/fits a model."""
import ast, contextlib, hashlib, importlib.metadata, io, json, sys, warnings
from pathlib import Path
import nbformat
import numpy as np
import pandas as pd
from sklearn.model_selection import TimeSeriesSplit

ROOT = Path(__file__).resolve().parents[1]
WORKING = ROOT / 'working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb'
CHECKPOINT = 'c728f88b25cf2139b76dd5d2d503cf322286da01'
notebook = json.loads(WORKING.read_text(encoding='utf-8'))
nbformat.validate(nbformat.from_dict(notebook))
sources = {i: ''.join(c['source']) for i,c in enumerate(notebook['cells'])}
syntax = []
for i,c in enumerate(notebook['cells']):
    if c['cell_type'] != 'code':
        continue
    text = sources[i]
    if any(line.lstrip().startswith('!') for line in text.splitlines()):
        # Notebook shell escape is valid IPython, not Python statement syntax.
        text = '\n'.join(("get_ipython().system(" + repr(line.lstrip()[1:]) + ")") if line.lstrip().startswith('!') else line for line in text.splitlines())
    compile(text, f'notebook-cell-{i}', 'exec')
    syntax.append(i)
    assert c['outputs'] == [] and c['execution_count'] is None
code = '\n'.join(sources[i] for i in syntax if i != 2)
tree = ast.parse(code)
checks = {}
def check(name, condition):
    assert bool(condition), name
    checks[name] = True

negative_shifts = []
for i in syntax:
    if i == 2:
        continue
    cell_tree = ast.parse(sources[i])
    for assignment in ast.walk(cell_tree):
        if not isinstance(assignment, ast.Assign):
            continue
        for call in ast.walk(assignment.value):
            if (isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute)
                and call.func.attr == 'shift' and call.args
                and isinstance(call.args[0], ast.UnaryOp) and isinstance(call.args[0].op, ast.USub)):
                target = assignment.targets[0]
                check('negative_shift_is_target_' + str(len(negative_shifts)),
                      isinstance(target, ast.Subscript) and isinstance(target.slice, ast.Constant)
                      and target.slice.value in ('Target_Close','Target_Date')
                      and call.args[0].operand.value == 1)
                negative_shifts.append({'cell':i,'target':target.slice.value,'shift':-1})
check('negative_shifts_only_two_explicit_future_targets', len(negative_shifts) == 2)
check('no_future_filling_or_centered_windows',
      not any(term in sources[12] for term in ('bfill','backfill','center=True','shift(-2)')))
selection_calls = []
for i in syntax:
    if i == 2:
        continue
    for call in ast.walk(ast.parse(sources[i])):
        if not isinstance(call, ast.Call) or not isinstance(call.func, ast.Attribute):
            continue
        if call.func.attr not in ('fit','search'):
            continue
        names = {n.id for n in ast.walk(call) if isinstance(n, ast.Name)}
        check('fit_search_no_final_test_cell_' + str(i) + '_' + str(call.lineno),
              not any('test' in name.lower() for name in names))
        check('fit_search_no_diff_cell_' + str(i) + '_' + str(call.lineno),
              not any('diff' in name.lower() for name in names))
        if isinstance(call.func.value, ast.Name) and call.func.value.id in ('tuner_lstm','tuner_gru','selection_lstm','selection_gru'):
            kw = {k.arg:k.value for k in call.keywords}
            check('explicit_internal_validation_' + str(i), 'validation_data' in kw and 'validation_split' not in kw)
            check('no_neural_shuffle_' + str(i), isinstance(kw['shuffle'], ast.Constant) and kw['shuffle'].value is False)
            check('internal_selection_inputs_' + str(i), [a.id for a in call.args] == ['X_fit_seq','y_fit_seq'])
            selection_calls.append({'cell':i,'receiver':call.func.value.id,'method':call.func.attr})
        if isinstance(call.func.value, ast.Name) and call.func.value.id in ('best_lstm','best_gru'):
            check('final_neural_no_validation_callbacks_' + str(i),
                  not ({'validation_data','validation_split','callbacks'} & {k.arg for k in call.keywords}))
check('all_four_neural_selection_calls', len(selection_calls) == 4)
check('xgboost_no_eval_set_or_early_stopping',
      'eval_set=' not in code and 'early_stopping_rounds' not in code)
check('target_diff_not_primary_array', 'y_train_flat_diff' not in code and 'diff_scaler' not in code)
check('phase3_disabled_by_default', 'RUN_PHASE3 = False' in sources[6])
check('training_guards', all('assert RUN_PHASE3' in sources[i] for i in (18,21,22,23,32,33,42,43,50,51)))
check('seed_centralization', code.count('SEED = 42') == 1 and 'random_state=42' not in code and 'seed=SEED' in sources[21] and 'seed=SEED' in sources[32])
check('neural_seed_helper', all('tf.keras.utils.set_random_seed(SEED)' in sources[i] for i in (20,23,30,33)))
check('no_cached_markdown_metrics', all(s not in sources[38] for s in ('26.9047','33.6128','19 features')))
check('source_read_only_loader', 'to_csv' not in sources[4] and 'yf.download' not in sources[4] and 'read_csv' in sources[4])
check('plot_dates_and_lag_labels', all('test_dates = test_target_dates' in sources[i] for i in (27,37,46,52,58)) and all('index=FLAT_FEATURE_COLS' in sources[i] for i in (46,52)))

# Execute exact notebook preparation cells; exclude EDA plotting imports/style only.
env = {'__name__':'phase2_validation'}
capture = io.StringIO()
with contextlib.redirect_stdout(capture):
    exec(compile(sources[4], 'cell4', 'exec'), env)
    preprocessing = ast.parse(sources[6])
    retained = []
    for node in preprocessing.body:
        if isinstance(node, ast.Import):
            node.names = [n for n in node.names if n.name not in ('matplotlib.pyplot','matplotlib.dates','seaborn','warnings')]
            if not node.names:
                continue
        if {n.id for n in ast.walk(node) if isinstance(n, ast.Name)} & {'plt','sns','warnings'}:
            continue
        retained.append(node)
    exec(compile(ast.fix_missing_locations(ast.Module(body=retained,type_ignores=[])), 'cell6', 'exec'), env)
    cleaned = env['df'].copy()
    for i in (12,13,14,15):
        exec(compile(sources[i], f'cell{i}', 'exec'), env)
    env['assert_cv_label_availability'](TimeSeriesSplit(n_splits=5))
    final_X, final_y, final_test_X, final_feature_scaler, final_target_scaler = env['prepare_final_dl_data']()
check('feature_count_25', len(env['FEATURE_COLS']) == 25)
check('no_target_features', not {'Target_Close','Target_Date','Target_Diff'} & set(env['FEATURE_COLS']))
check('four_primary_names', env['PRIMARY_MODEL_NAMES'] == ('LSTM','GRU','XGBoost','Random Forest'))
source_tree = ast.parse(''.join(json.loads((ROOT/'ML_Algoritma_Prediksi_NVDA_Fixed.ipynb').read_text(encoding='utf-8'))['cells'][13]['source']))
source_features = next(ast.literal_eval(n.value) for n in source_tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id == 'FEATURE_COLS' for t in n.targets))
check('feature_list_unchanged', env['FEATURE_COLS'] == source_features)
original_nb=json.loads((ROOT/'ML_Algoritma_Prediksi_NVDA_Fixed.ipynb').read_text(encoding='utf-8'))
for cell_index,param_name in ((42,'param_dist'),(50,'param_dist_rf')):
    def parameter_ast(text):
        return next(n.value for n in ast.parse(text).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==param_name for t in n.targets))
    check('search_space_preserved_'+str(cell_index),ast.dump(parameter_ast(sources[cell_index]))==ast.dump(parameter_ast(''.join(original_nb['cells'][cell_index]['source']))))
for cell_index in (42,50):
    check('five_time_series_folds_'+str(cell_index),'TimeSeriesSplit(n_splits=5)' in sources[cell_index])
primary_calls=[]
for cell_index in (25,36,45,51):
    calls=[n for n in ast.walk(ast.parse(sources[cell_index])) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='evaluate_predictions']
    assert len(calls)==1
    primary_calls.append(ast.literal_eval(calls[0].args[1]))
check('exact_primary_evaluation_names',tuple(primary_calls)==env['PRIMARY_MODEL_NAMES'])
check('tree_direct_shared_target',all('fit(X_train_flat, y_train_flat)' in sources[i] for i in (42,43,50,51)))

df = env['df']
raw_lookup = cleaned['Close']
positions = cleaned.index.get_indexer(env['forecast_origin_dates'])
check('target_true_next_trading_row', np.array_equal(cleaned.index[positions+1].to_numpy(), env['target_dates'].to_numpy()))
check('future_close_matches_source', np.array_equal(raw_lookup.iloc[positions+1].to_numpy(), env['target_close_t_plus_1']))
check('origin_close_matches_source', np.array_equal(raw_lookup.iloc[positions].to_numpy(), env['current_close_t']))
for name in ('train','test'):
    check(name+'_representations_same_window', np.array_equal(env['X_'+name+'_flat'].reshape(env['X_'+name+'_seq'].shape),env['X_'+name+'_seq']))
    check(name+'_same_targets', np.array_equal(env['y_'+name+'_flat'],env['y_'+name+'_seq']))
    check(name+'_same_target_dates', env[name+'_seq_target_dates'].equals(env[name+'_flat_target_dates']))
check('no_target_inside_window', all(target > origin for origin,target in zip(env['forecast_origin_dates'],env['target_dates'])))
k = env['internal_split_idx']
fit_flat = env['X_train_seq'][:k].reshape(-1,25)
check('selection_scaler_internal_only', np.array_equal(env['selection_feature_scaler'].data_min_,fit_flat.min(axis=0)) and np.array_equal(env['selection_feature_scaler'].data_max_,fit_flat.max(axis=0)))
check('selection_target_scaler_internal_only', env['selection_close_scaler'].data_min_[0] == env['y_train_seq'][:k].min() and env['selection_close_scaler'].data_max_[0] == env['y_train_seq'][:k].max())
check('refit_scaler_pretest_only', np.array_equal(final_feature_scaler.data_max_,env['X_train_seq'].reshape(-1,25).max(axis=0)) and final_target_scaler.data_max_[0] == env['y_train_seq'].max())
check('inverse_scaled_target_alignment', np.allclose(final_target_scaler.inverse_transform(final_y.reshape(-1,1)).ravel(),env['y_train_seq'],rtol=1e-6,atol=1e-5))
arrays = ('X_window_raw','X_train_seq','X_test_seq','X_train_flat','X_test_flat','y_train_seq','y_test_seq','X_fit_seq','X_val_seq','y_fit_seq','y_val_seq')
check('all_arrays_no_nan_inf', all(np.isfinite(env[n]).all() for n in arrays) and all(np.isfinite(n).all() for n in (final_X,final_y,final_test_X)))
check('target_overlap_empty', env['train_target_dates'].intersection(env['test_target_dates']).empty)

# Causality check: recompute unchanged indicators on a prefix, compare every
# FEATURE_COLS value to full-data history at matching earlier dates.
prefix_env = {'pd':pd,'df':cleaned.iloc[:len(cleaned)//2].copy(),'DATA_STAGE_COUNTS':{}}
with contextlib.redirect_stdout(capture):
    exec(compile(sources[12],'prefix-cell12','exec'),prefix_env)
prefix_features = prefix_env['df'][env['FEATURE_COLS']]
check('feature_prefix_causality', np.allclose(prefix_features.to_numpy(),df.loc[prefix_features.index,env['FEATURE_COLS']].to_numpy(),rtol=1e-12,atol=1e-12,equal_nan=False))

# Test state handling with synthetic use of baseline predictions, never save
# those as model evidence; primary results are restored to empty afterwards.
baseline = env['result_persistence']
with contextlib.redirect_stdout(capture):
    env['evaluate_predictions'](env['close_t_test'],'Persistence',reference=True)
    for name in ('LSTM','GRU','GRU','XGBoost','Random Forest'):
        env['evaluate_predictions'](env['close_t_test'],name)
    check('primary_registry_idempotent', len(env['ALL_RESULTS']) == 4 and len({r['Model'] for r in env['ALL_RESULTS']}) == 4)
    check('reference_registry_separate', set(env['BASELINE_RESULTS']) == {'Persistence'})
    try:
        env['evaluate_predictions'](env['close_t_test'][:-1],'LSTM')
        raise RuntimeError('Incorrect prediction shape was accepted')
    except AssertionError:
        checks['incorrect_shape_rejected'] = True
    env['ALL_RESULTS'].clear()
check('no_trained_model_results', env['ALL_RESULTS'] == [])
check('persistence_exact_origin_close', np.array_equal(baseline['y_pred'],env['close_t_test']))
expected_da = float(np.mean(np.sign(env['y_test_dollars']-env['close_t_test']) == 0)*100)
check('da_origin_relative_ties_exact', baseline['DA'] == expected_da)
folds = []
for train_idx,val_idx in TimeSeriesSplit(n_splits=5).split(env['X_train_flat']):
    folds.append({'train_count':len(train_idx),'validation_count':len(val_idx),
                  'last_train_target_date':str(env['train_target_dates'][train_idx[-1]].date()),
                  'first_validation_origin_date':str(env['train_forecast_origin_dates'][val_idx[0]].date()),
                  'first_validation_target_date':str(env['train_target_dates'][val_idx[0]].date())})
manifest = json.loads((ROOT/'logs/sha256_manifest.json').read_text(encoding='utf-8-sig'))
# Accommodate Phase 1's exact manifest schema after inspection.
entries = manifest['files'] if isinstance(manifest,dict) else manifest
integrity = []
for entry in entries:
    path = entry.get('path',entry.get('file'))
    if path == 'working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb':
        continue
    actual = hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
    check('immutable_hash_'+path, actual == entry['sha256'])
    integrity.append({'path':path,'sha256':actual})
report = {
    'phase':'2','status':'PASS','phase1_checkpoint':CHECKPOINT,
    'training_or_tuning_executed':False,'phase3_started':False,
    'preparation_code_cells_executed':[4,6,12,13,14,15],
    'compiled_code_cells':syntax,'code_cell_count':len(syntax),
    'notebook_outputs_cleared':True,'execution_counts_cleared':True,
    'dataset_rows':env['DATA_STAGE_COUNTS'],'feature_columns':env['FEATURE_COLS'],
    'feature_count':25,'sequence_length':60,'canonical_samples':len(env['X_window_raw']),
    'pretest_samples':env['split_idx'],'final_test_samples':len(env['X_test_seq']),
    'internal_train_samples':k,'internal_validation_samples':len(env['X_val_seq']),
    'shapes':{n:list(env[n].shape) for n in arrays},
    'target_dates':{name:{'first':str(env[name+'_target_dates'][0].date()),'last':str(env[name+'_target_dates'][-1].date())} for name in ('train','test')},
    'internal_validation_target_dates':{'first':str(env['train_target_dates'][k].date()),'last':str(env['train_target_dates'][-1].date())},
    'target_overlap_count':0,'cv_folds':folds,'negative_shifts':negative_shifts,
    'baseline':{k:baseline[k] for k in ('Model','Role','RMSE','MAE','MAPE','R2','DA')},
    'checks':checks,'checks_passed':len(checks),
    'selection_calls':selection_calls,'source_integrity':integrity,
    'working_sha256_before':'8767b8a90daf6d97685ca0599dea37d545b46ff6b29e382b18051049cbf60a57',
    'working_sha256_after':hashlib.sha256(WORKING.read_bytes()).hexdigest(),
    'validation_environment':{'python':sys.version,'libraries':{n:importlib.metadata.version(n) for n in ('nbformat','numpy','pandas','scikit-learn','ta','scipy')}},
    'limitations':['No model imports, training, tuning, final fits, or model metrics executed.',
                    'Phase 3 must freeze its execution environment and create fresh model evidence.',
                    'Validation libraries were installed in a temporary directory, not added to repository dependencies.']
}
(ROOT/'logs/phase2_validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:report[k] for k in ('status','dataset_rows','feature_count','canonical_samples','pretest_samples','final_test_samples','shapes','target_dates','baseline','checks_passed','working_sha256_after')},indent=2))
