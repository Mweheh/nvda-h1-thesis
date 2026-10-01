# Phase 5 methodology synchronization evidence

Scope: unchanged artifact reading and original v5 extracted-text comparison only. No model, source, DOCX, prediction, configuration, frozen result, or other documentation was edited. Only this note was created. Notebook cell locators below are **zero-based JSON cell indexes**, matching runtime evidence.

## Authoritative records

- `working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb`: canonical implementation, especially cells 4, 6, 12-15, 21-23, 32-33, 42-43, 50-51.
- `results/run_manifest.json`: `target`, `forecast_origin`, `feature_columns`, `counts`, `dates`, `search_protocol`, and `models`.
- `results/hyperparameters_final.json`: frozen selection record; distinguish each model's `parameters`, `hp_config.space`, and `selected_epoch`.
- `results/model_selection/lstm_history.csv`, `gru_history.csv`: internal duration-selection history; `lstm_final_history.csv`, `gru_final_history.csv`: separate final-refit histories.
- `logs/phase2_validation.json`: explicit shapes, counts and internal validation target dates.
- `EXPERIMENT_PROTOCOL.md`: use the canonical-flow and completed Phase 3 sections; intervening failed-preflight/recovery statements are expressly historical.
- `logs/SKRIPSI_FINAL_v5_text.txt`: original v5 paragraph locators Pnnn; these are source-document locators, not positions in a revised manuscript.

## Corrections supported by the frozen experiment

| v5 location / existing claim | Exact supported correction | Artifact locator |
|---|---|---|
| P92/P102: 6,442 rows covering 2015-2024 | 6,442 is the complete CSV, 1999-01-22 through 2024-08-28. The >=2015-01-01 filter retains 2,430 trading rows, 2015-01-02 through 2024-08-28. After rolling/lag/future-label dropna: 2,380 rows; after full 60-row sample construction: 2,321 samples. | CSV first/last rows; cells 4,6,12,14; manifest `counts` |
| P231/P503: Close as target, without horizon | Predict the next observed trading row's Close, `Close_(t+1)`, at an origin after trading day t has closed. Current Close_t is a legal input. Target_Close = Close.shift(-1); Target_Date shifts the next trading-row date. Target_Diff is diagnostic only, not any primary supervised target. | cells 12-15; manifest task fields |
| P475/P520/P589: feature normalization before split / all numeric features in [0,1] | Construct canonical samples then split chronologically; only DL uses feature and target MinMaxScaler. Model-selection scalers fit internal training only, then transform internal validation. Fresh final-refit scalers fit all pre-test inputs/targets only. Tree inputs and targets remain unscaled. Unseen transformed values are not guaranteed inside [0,1]. | cell 14; protocol canonical/selection flow; official scaler API below |
| P513: holiday missing rows | Code sorts observed trading rows and removes NaN rows; absent nontrading dates are not fabricated as NaN observations. Rolling warm-up, lag shifts and the last future-label row are removed by dropna. Describe actual operations rather than asserting holiday-row imputation/deletion. | cells 6,12 |
| P515-P518/P588: three indicators/8 predictors | Canonical ordered feature set has 25 columns, not 8, 18 or 19. Include all OHLCV, MA, MACD components, band components, volume/return/range/volatility and lag features listed below. | cells 12,13; manifest `feature_columns` |
| P92/P102/P231: standalone EMA feature | Standalone EMA is not in FEATURE_COLS. MACD uses the ta MACD calculation; do not list an independently supplied EMA input that is absent from the frozen feature list. | cells 12,13 |
| P535: 60 days proven optimal / exactly one financial quarter | Use 60 observed trading rows as the fixed study window. This experiment did not tune window length or establish that 60 is optimal; avoid equating it to an exact calendar quarter. | cell 13 SEQ_LEN=60; no window-length search space |
| P534/P567-P568: family-specific window / loss of chronological information | All four models receive the same ordered t-59..t feature windows. DL shape is (n,60,25); trees reshape to (n,1500), oldest day first and FEATURE_COLS order within each day. Flattening removes recurrent tensor structure but preserves lag-position columns. Neither negative R2 nor causal tree-failure explanation follows merely from flattening. | cells 13,14; FLAT_FEATURE_COLS |
| P539/P543-P545: split underlying engineered observations / vague mid-2022 holdout | Split canonical SAMPLES using floor(0.80*2321)=1856 pre-test,465 final test. Pre-test targets 2015-06-10..2022-10-20; final targets 2022-10-21..2024-08-28. These are target dates, not unlabelled raw-row periods. No random shuffle of membership. | cell 14; manifest dates/counts |
| P548/P549-P564: incomplete/discrete neural search space | Retain RandomSearch, but correct its exact spaces and budget below. Do not replace the frozen spaces to make the manuscript's old table true. | cells 21,32; model hp_config.space |
| P565/P592: maximum50 epochs as universal fitting / validation loss objective | 50 is the per-trial search cap. Tuner objective is val_mae; callbacks monitor val_loss. A separate fresh internal model then selects duration over at most200 epochs using minimum val_loss. Final model fits fixed selected epochs with no validation/early-stopping callbacks. | cells 21-23,32-33; manifest search_protocol |
| P609: both models reached epoch50 / stopping did not trigger | Duration-selection histories contain48 LSTM epochs and20 GRU epochs; their minimum-val_loss epochs are33 and5 respectively. Final histories contain exactly33 and5 epochs. Do not call either duration-selection history or final fit a 50-epoch run. | four history CSVs; manifest models selected_epoch |
| P593-P608/P676: units100/50,dropout.2,lr.001 | Replace with actual selected LSTM/GRU values below, including dense_units. units100/50 are not candidates in the canonical32-/16-step spaces. | frozen model parameter dictionaries |
| Ensemble methodology absent/incomplete | Both tune only raw flattened pre-test samples using TimeSeriesSplit(n_splits=5), default gap=0, negative RMSE scoring. XGB25 candidate settings; RF20. Final XGB uses selected100 estimators, no final-test eval_set or early stopping. RF uses selected parameters; final oob_score=True is a bootstrap diagnostic, not chronological validation. | cells 42,43,50,51; manifest search_protocol |
| P483/P733: proven Kaggle→yfinance→Yahoo origin | This run reads the already frozen local CSV, verifies its SHA, and performs no downloading. The manuscript reports upstream provenance, but no vendor retrieval settings/adjustment chain were independently established here. Label Kaggle/yfinance/Yahoo as reported provenance pending confirmation; do not claim the canonical experiment fetched live Yahoo data. | cell4; logs/phase4_primary_sources.md; P483/P733 |
| P531/P576: ADF proof / visual statistical nonstationarity | No ADF result in the frozen four-model experiment establishes those manuscript statements. Visual growth alone does not statistically prove nonstationarity. Retain as unresolved legacy claim or remove unsupported experiment assertion; do not invent a test. | canonical code; Phase4 primary-source note |
| P663/P672: significant superiority / acceptedH1 | Descriptive observed rankings support this dataset, holdout and frozen configurations only. No inferential test was run; substantive score difference alone does not accept a statistical alternative. See supervisor frontier below. | frozen experiment scope; Phase4 primary-source note |

## Canonical information set and preparation

Ordered25 features:
`Open, High, Low, Close, Volume, MA7, MA20, MA50, RSI, MACD, MACD_signal, MACD_diff, BB_upper, BB_lower, BB_width, Volume_MA10, Daily_Return, Volatility_10d, HL_range, Lag_Close_1, Lag_Close_2, Lag_Close_3, Lag_Close_5, Lag_Return_1, Lag_Return_2`.

Implementation details (cell12): close rolling means7/20/50; RSI window14; MACD via ta defaults and its signal/difference; Bollinger window20 and upper/lower/width; volume mean10; pct-change daily return; rolling10 sample standard deviation of returns; High-Low range; prior Close lags1/2/3/5; prior return lags1/2. No backward-looking feature uses negative shift; the negative shifts create future target/date labels only. Target variables, Dividends and Stock Splits are not FEATURE_COLS.

Canonical windows are60 feature rows t-59..t, but a feature at the first row may itself summarize earlier rows (e.g. MA50). Thus the tensor window is60 rows of derived features; do not claim that every underlying raw observation influencing a feature is confined to exactly60 trading days. All families still share the identical information set.

Pre-test sequence `(1856,60,25)`, test sequence `(465,60,25)`; flat `(1856,1500)` and `(465,1500)`. Internal DL fit/validation is1670/186 samples (floor(.90*1856)); validation targets2022-01-26..2022-10-20. Scalers fit25feature dimensions using reshaped internal windows and one separate target dimension. Validation and test transformations never fit their own minima/maxima. Fresh final scalers fit the corresponding entire pre-test windows/targets after selection. This study's overlapping historical windows are legal after-close information, not an invitation to shuffle final samples.

Prediction interpretation is rolling H+1: each test origin can use the observed Close and historical features available after that day's close. It is not a single-origin465-step forecast; future target values do not occur in their corresponding input windows. All four predictions and Persistence use the same465 targets. Persistence predicts current Close_t and is a REFERENCE BASELINE, not a fifth title algorithm. Primary metrics are RMSE/MAE/MAPE/R2; secondary DA compares sign(actual next Close-Close_t) with sign(predicted next Close-Close_t), including exact zero-direction ties (cell15).

## Search spaces versus selected values

**Neural search space** (both models, cells21/32):

| Parameter | Search space | Selected LSTM | Selected GRU |
|---|---|---:|---:|
| units_1 |32..256 inclusive, step32 |96 |32 |
| units_2 |16..128 inclusive, step16 |16 |112 |
| dense_units |16..64 inclusive, step16 |32 |32 |
| dropout |0.1..0.5 inclusive, step0.1 |0.3 |0.2 |
| learning_rate |continuous log-sampled1e-4..1e-2 |0.0003069273045576997 |0.0005509513888645584 |

Frozen LSTM dropout JSON is0.30000000000000004;0.3 is appropriate presentation rounding, not a changed parameter. Architecture: two recurrent layers, dropout after each, relu hidden Dense, linear one-unit output; Adam, Huber training loss, MAE metric. Tuner objective val_mae,8trials/model,1execution/trial, at most50epochs/trial, batch64, SEED42, shuffle=False. EarlyStopping monitors val_loss,patience15,restore_best_weights=True; ReduceLROnPlateau monitors val_loss,factor.5,patience7. Internal duration-selection uses fresh seeded models and at most200epochs; final33/5epochs use fresh models/pre-test scalers and selected initial learning rates, no final-test-dependent callbacks. Huber training loss, val_mae selection objective and final price-unit RMSE are distinct quantities.

**XGBoost search space** (cell42): n_estimators[100,200,300,500]; learning_rate[.01,.03,.05,.1]; max_depth[3,4,5,6,7]; subsample[.7,.8,.9,1]; colsample_bytree[.6,.7,.8,.9]; min_child_weight[1,3,5]; gamma[0,.1,.2].25 randomized candidates,5 chronological folds,negativeRMSE selection. Selected: n_estimators100,learning_rate.1,max_depth4,subsample.8,colsample_bytree.6,min_child_weight1,gamma0. Fixed objective reg:squarederror,tree_method hist,random_state42. Final fit preserves selected estimator count and has no eval_set.

**RF search space** (cell50): n_estimators[100,200,300]; max_depth[None,5,10,15,20]; min_samples_split randint(2,15), meaning2..14; min_samples_leaf randint(1,8), meaning1..7; max_features['sqrt','log2',.5,.7].20 randomized candidates,5 chronological folds,negativeRMSE. Selected:n_estimators300,max_depth20,min_samples_split2,min_samples_leaf1,max_features.7. Final random_state42,oob_score=True; OOB not used as chronological selection evidence.

The differing8/25/20 search budgets are documented limitations; shared samples/targets/information do not establish equal optimization effort or a universal fairness theorem. Do not retrospectively harmonize budgets.

## Primary API support and provenance boundary

MinMaxScaler uses training-set minima/maxima; defaultclip=False permits held-out transformed values beyond[0,1]. This supports correcting P520/P589 without changing code. [Official scikit-learn1.6.1 MinMaxScaler API](https://scikit-learn.org/1.6/modules/generated/sklearn.preprocessing.MinMaxScaler.html).

SciPy randint's support ends at high-1, so the RF integer spaces above use exclusive upper bounds. [Official SciPy randint API](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.randint.html). This current API page confirms the documented stable support rule; the frozen executed SciPy version is1.16.3.

Earlier verified corporate-action/paper sources are in `logs/phase4_primary_sources.md`. They confirm split-event dates and explain descriptive-versus-inferential limits; they do not establish the CSV's vendor adjustment settings. No reference list cleanup or new bibliography was performed here.

## Supervisor decision frontier

Safe already-supported descriptive position: no formal statistical superiority has been established; report observed frozen model/baseline performance without rejecting H0 or accepting H1. Historical hypotheses P243-P246 and conclusions P663/P672 must not be silently converted into a new prespecified design.

The supervisor must choose whether section1.7 becomes descriptive research questions/objectives (PathA), or retains historical statistical hypotheses explicitly reported as not formally tested. Rewriting the formal null/alternative or claiming group-level significance requires that decision. Neither option authorizes new tests, retuning or reused final-test inference. Existing Phase4 PathA recommendation and exposed-holdout disclosure remain relevant. Architecture narratives are possible interpretations, not demonstrated causes of rankings.
