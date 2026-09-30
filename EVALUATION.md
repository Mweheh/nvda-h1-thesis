# Evaluation

One evaluator in working notebook cell 15 uses the same unique sorted final target dates and recorded price units for all four primary models and the reference baseline. Let y_i=Close_(t_i+1), p_i=predicted Close_(t_i+1), c_i=Close_(t_i), and n be the common sample count.

| Metric | Exact definition | Interpretation |
|---|---|---|
| RMSE | sqrt((1/n)*sum((y_i-p_i)^2)) | Price units |
| MAE | (1/n)*sum(abs(y_i-p_i)) | Price units |
| MAPE | (100/n)*sum(abs((y_i-p_i)/y_i)) | Percent; require positive actual prices |
| R2 | 1-sum((y_i-p_i)^2)/sum((y_i-mean(y))^2) | May be negative; require nonconstant actuals |
| Directional Accuracy | (100/n)*sum(1[sign(y_i-c_i)=sign(p_i-c_i)]) | Secondary percentage, aligned to each origin |

DA compares actual and predicted changes against the SAME origin Close_t, never adjacent prediction values. sign(0)=0; a tie is correct only when both signs match. Persistence predicts p_i=c_i, so its predicted direction is zero and its DA equals the fraction of unchanged actual closes, not an assumed 50%.

The evaluator rejects mismatched lengths, nonfinite arrays, unsupported model names, nonpositive actuals and constant actuals. It stores full-precision metrics and explicit origin/target dates/current prices/actuals/predictions. Primary names are exactly LSTM, GRU, XGBoost, Random Forest; repeated evaluation replaces that model's entry. Persistence is separately stored as REFERENCE BASELINE. Before summary/export, exactly one entry for each primary name and common dates/actual values are asserted. Presentation rounding does not modify stored metrics. Negative R2 remains visible in plots.

## Phase 2 reference calculation only

On 465 final dates (2022-10-21 through 2024-08-28), persistence yielded RMSE 2.2456766406, MAE 1.3670465080, MAPE 2.3847026995%, R2 0.9957626556, DA 0.2150537634%. These values describe the frozen recorded-price series and this split only. They are a lightweight baseline calculation, not a Phase 3 four-model experiment or an approved manuscript replacement.

No new LSTM/GRU/XGBoost/RF scores or rankings were produced. Old numbers and old hyperparameters are STALE — REQUIRE PHASE 3 RE-RUN. Significance, profitable trading and universal R2 thresholds are unsupported without specific evidence. Legacy test exposure and source adjustment uncertainty remain disclosed.
