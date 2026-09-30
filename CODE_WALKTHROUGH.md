# Code walkthrough

Indices are zero-based. The repaired working notebook has 66 cells. Phase 2 executed only loading/preprocessing/feature/sample/scaler/evaluator code, not EDA plots or any model cells. All 41 code cells passed static compilation (the existing installation shell escape was statically wrapped as an IPython system call, not executed).

## Frozen source versus repaired working copy

The old notebook's neural windows predict a future Close while flat models regress the same row's Close already present in inputs. The original Fixed notebook defines future Close, but trees learn scaled Target_Diff from one feature row and XGBoost uses final test for early stopping. Both immutable sources remain unchanged. Historical static logs retain exact source evidence.

Correction to the Phase 1 walkthrough: Fixed cell 46 is XGBoost feature-importance and prediction plotting, not an early four-model comparison. GRU evaluation is cell 36, not 35. The actual four-model comparison occurs after RF, in cell 58.

## Repaired pipeline

- Cell 4 reads only the hash-checked frozen NVidia_stock_history.csv from project root or its working child; network/download/source-write fallbacks removed.
- Cell 6 centralizes SEED=42, seeds Python/NumPy, sets RUN_PHASE3=False, normalizes recorded UTC-converted session dates to midnight, sorts, drops missing rows, applies the existing >=2015 filter and asserts unique increasing dates.
- Cell 12 retains the original causal indicator/lag formulas. Target_Close=Close.shift(-1); Target_Date is the next observed date; Target_Diff=Target_Close-Close is DIAGNOSTIC / NOT USED AS PRIMARY COMPARISON TARGET. Warm-up/unlabeled rows are dropped.
- Cell 13 preserves ordered FEATURE_COLS exactly (25), SEQ_LEN=60, sample split .80, internal-fit fraction .90 and four primary names. FLAT_FEATURE_COLS enumerates lag -59 through 0 and each feature, 1500 labels.
- Cell 14 builds one raw 60x25 window ending at each origin t. It explicitly retains forecast_origin_dates, target_dates, current_close_t and target_close_t_plus_1. All samples are constructed before the chronological 80/20 split. Tree inputs are reshape-only raw views; target/date arrays are equal across representations.
- Selection scalers fit internal training only; X_fit_seq/X_val_seq and y_fit_seq/y_val_seq are transformed for neural selection. prepare_final_dl_data prepares fresh pre-test-fitted scalers and final transforms after selection. assert_cv_label_availability checks after-close labels at every tree split.
- Cell 15 uses the shared evaluator and computes separate Persistence REFERENCE BASELINE directly from close_t_test. Primary results begin empty and are idempotently replaced by model name.
- Cell 18 fails safely while RUN_PHASE3 is false. Cells 21–23/32–33 prepare tuner search, internal duration selection, then fresh fixed-duration pre-test refits. Explicit internal validation and shuffle=False; final fits have no test/validation/stopping callbacks.
- Cells 25/36 inverse-transform each neural model using its own pre-test target scaler and evaluate direct prices on the common final dates.
- Cells 42/50 retain existing raw-tree search spaces/budgets and TimeSeriesSplit(5); fit only X_train_flat/y_train_flat. Cell 43 retains selected n_estimators, without test eval_set or early stopping. Cells 45/51 predict Close_(t+1) directly.
- Cells 27/37/46/52/58 plot target dates; importance labels match all 1500 lag-position columns. Cell 60 permits negative R2 and uses actual persistence DA as its reference.
- Cell 54 rejects missing, extra and duplicate primary results and asserts common dates/actuals. Cell 62 exports origin dates, target dates, origin Close, actual next Close and aligned predictions; no minimum-length truncation. Baseline has a separate sheet. Cell 65 is descriptive and contains no significance/readiness assertion.

## Actual lightweight arrays

| Array | Shape |
|---|---|
| X_window_raw | [2321, 60, 25] |
| X_train_seq / X_test_seq | [1856, 60, 25] / [465, 60, 25] |
| X_train_flat / X_test_flat | [1856, 1500] / [465, 1500] |
| X_fit_seq / X_val_seq | [1670, 60, 25] / [186, 60, 25] |
| y_train_seq / y_test_seq | [1856] / [465] |

Raw sequence and flat targets are the same Close_(t+1), not independently constructed tasks. Neural target scaling is invertible numeric preprocessing. Final train target dates 2015-06-10–2022-10-20; test dates 2022-10-21–2024-08-28. No overlap, NaN or infinity was detected.

Directional Accuracy = 100*mean(sign(Close_(t+1)-Close_t)==sign(Predicted_Close_(t+1)-Close_t)). Same aligned Close_t for each target; never adjacent predictions. Ties use exact sign zero.

All outputs/counts were cleared; deterministic missing cell IDs were added for current nbformat schema validation. Legacy hardcoded scores/476 count/readiness text were replaced. Framework seed helpers and seeded search constructors implement best-effort reproducibility; Phase 3 environment/version freeze and model runtime validation remain pending.
