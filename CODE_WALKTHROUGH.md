# Static code walkthrough

No notebook cell was executed. JSON parsing and AST literals only. Indices are zero-based. logs holds source/text-output derivatives; original notebooks retain all image outputs.

## Old notebook

Salinan_dari_ML_Algoritma_Prediksi_NVDA(1).ipynb:68 cells. Cell13 selects19 features including Close, split80/20 and outer-train-fitted scalers. Cell14 sets SEQ_LEN60. Neural windows X=data[i-60:i], y=data[i,Close] end at t=i-1 and predict next-row Close_(t+1); target row is outside the window. Test sequences prepend60 training rows.

Flat X_train=train_scaled and y_train=train_scaled[:,CLOSE_IDX], likewise test: the model sees Close_i in X_i and predicts the same Close_i. Trees use one feature row, not a flattened60-day window. Thus old LSTM/GRU and XGBoost/RF are not equivalent target tasks. Legacy LR/Ridge cells53 onward are outside the frozen four-model comparison and not an approved persistence baseline.

Old trees use TimeSeriesSplit with 5 folds; XGB30/RF25 random candidates. XGB cell42 uses final test early stopping/patience50. Old cell 15 DA compares successive actual/predicted differences rather than both against origin Close_t.

## Fixed notebook

ML_Algoritma_Prediksi_NVDA_Fixed.ipynb:66 cells. Cell12 defines Target_Close=Close.shift(-1), Target_Diff=Target_Close-Close, trailing indicators and six lags, then dropna. Cell13 selects25 features, SPLIT_RATIO=.80, MinMaxScaler for features/Close and StandardScaler for difference. They fit outer train only but before internal CV/validation.

Cell14 sets SEQ_LEN60: X=train_scaled[i-59:i+1], y=train_target_scaled[i]. Window ends at origin t=i; target is t+1. Test prepends59 training rows. Flat training starts at index59; all models intend the same test row set. y_test_dollars=test_df.Target_Close and close_t_test=test_df.Close. test_df.index is origin dates, not shifted target dates. Runtime date equality has not been demonstrated.

LSTM cells 21–23 and GRU32–33: RandomSearch with 8 trials, val_mae, one execution/trial, 50 search epochs/up to200 final, batch64, validation_split=.1. EarlyStopping(val_loss,patience15,restore_best_weights=True), ReduceLROnPlateau(factor.5,patience7). Calls omit explicit shuffle=False. Builders tune layer1 units32–256 step32, layer2 units16–128 step16, dropout.1–.5 step.1, dense16–64 step16, learning_rate1e-4–1e-2 log; loss=huber. Dependency installs are unpinned/Colab-specific; none run here.

XGB cell42 uses25 candidates; RF cell50 uses20. Both TimeSeriesSplit with 5 folds and negative RMSE on standardized Target_Diff, random_state42. Cell43 overrides n_estimators500 and uses eval_set=[(X_test_flat,y_test_flat_diff)] with early_stopping_rounds50: confirmed final-test contamination. Cell45 reconstructs Close_t+inverse-scaled predicted difference; RF cell 51 does likewise. RF OOB R2 is on difference, not final chronological prices. Target_Diff remains unapproved for primary comparison.

Cell15 defines common price-unit evaluation and origin-relative DA; predictions call it in cells25/35/45/51. Cell46 draws comparison before RF cell 51, so sequential execution can yield an incomplete chart. Cell62 minimum-length truncation and omitted dates cannot prove alignment. Cell65 hardcodes476 test days and leakage/readiness assertions; these are unsupported narrative, not measured proof.

## Stored output freshness

Fixed cell 20 stores X_train shape(1844,60,19), incompatible with cell 13's25 features. Cells12–15 have no stored outputs. Fifteen cells contain outputs; all execution_count values are null. Every nonempty text-output list matches one in the old notebook (logs/notebook_facts.json), including neural summaries and exports. This supports stale/inherited status without proving exact copying history. No stored output, including retained images, is approved as a new Fixed H+1 run.

Exact engineered sample counts, runtime compatibility, date equality, performance, reproducibility and persistence remain unexecuted. Both working copies and source model logic stay unchanged.
