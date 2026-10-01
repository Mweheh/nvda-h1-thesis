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

## Phase 2 reference calculation only (historical)

On 465 final dates (2022-10-21 through 2024-08-28), persistence yielded RMSE 2.2456766406, MAE 1.3670465080, MAPE 2.3847026995%, R2 0.9957626556, DA 0.2150537634%. These values describe the frozen recorded-price series and this split only. They are a lightweight baseline calculation, not a Phase 3 four-model experiment or an approved manuscript replacement.

At Phase 2, no new LSTM/GRU/XGBoost/RF scores or rankings were produced. Those placeholders are now superseded by the canonical Phase 3 section below; old manuscript numbers and hyperparameters remain stale. Significance, profitable trading and universal R2 thresholds are unsupported without specific evidence. Legacy test exposure and source adjustment uncertainty remain disclosed.

## Canonical Phase 3 evaluation supersedes old placeholders

Phase 2 reference calculation above is historical. Tables below use exact stored strings from results/metrics_final.csv and baseline_metrics.csv; independent Phase 3 recomputation agrees within relative tolerance 1e-9, absolute tolerance 1e-10. Frozen definitions/CSV values are unchanged.

| Model | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| LSTM | 36.751169942166783 | 25.119533428069083 | 34.493620116096047 | -0.13485835530015611 | 43.870967741935488 |
| GRU | 32.969095097845752 | 22.117786850467805 | 28.824069710587651 | 0.086700172003245202 | 44.731182795698928 |
| XGBoost | 43.169711987919094 | 29.175598331164288 | 36.76924854190554 | -0.56587692317170823 | 44.516129032258064 |
| Random Forest | 43.109409457460195 | 29.027957930513612 | 36.460080514308487 | -0.56150532161182487 | 45.376344086021504 |

Persistence is REFERENCE BASELINE:

| Model | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| Persistence | 2.2456766405558195 | 1.3670465079686975 | 2.3847026994850262 | 0.99576265559352262 | 0.21505376344086022 |

## Phase 4 diagnostics and comparisons

Diagnostic error e_i=p_i-y_i; absolute error abs(e_i); squared error e_i**2; APE_i=100*abs(e_i)/y_i. Bias, median error/AE, P90/P95 AE and maximum AE describe the sample only. Quantile interpolation uses zero-based(n-1)*p; these are not confidence intervals. Full-precision derivatives live under results/phase4/; ERROR_ANALYSIS.md documents all definitions/periods. Diagnostics do not redefine thesis metrics.

Baseline signed delta=M_model-M_persistence; absolute delta=abs(signed delta); relative error delta=100*signed delta/M_persistence. Lower RMSE/MAE/MAPE is better, higher R2/DA better. MAPE absolute deltas and DA deltas are percentage points. No combined ranking is used. Yearly R2 uses the within-period actual mean; undefined values are omitted for n<2 or zero variance. Unequal partial/full periods are labelled.

Persistence predicts zero change; actual signs are 260 up/204 down/1 unchanged, so DA=100/465. No 50% chance benchmark, trading utility or significance follows. Negative R2 means greater squared error than a constant at actual TEST mean. That mean is an evaluation denominator, not an available forecast baseline or historical training mean.

Results are descriptive for frozen configurations on a historically exposed holdout. Recommend Path A in STATISTICAL_CLAIMS_DECISION.md. No formal test/hypothesis revision occurred. DOCX unchanged; Phase 5 not started.
