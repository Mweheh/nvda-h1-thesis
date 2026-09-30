# Evaluation contract

Use the same sorted, unique final target dates and recorded price units for every model and persistence. Let y=Close_(t+1), p=predicted Close_(t+1), c=Close_t and n=common row count.

| Metric | Definition | Units |
|---|---|---|
| RMSE | sqrt(mean((y-p)^2)) | Price units |
| MAE | mean(abs(y-p)) | Price units |
| MAPE | 100*mean(abs((y-p)/y)) | Percent; undefined for zero y |
| R2 | 1-sum((y-p)^2)/sum((y-mean(y))^2) | Can be negative; undefined for constant y |
| Directional Accuracy | 100*mean(sign(y-c)==sign(p-c)) | Secondary percent |

Persistence p=c. Ties have sign0; both zero counts as a correct direction. Persistence DA equals the proportion of unchanged actual closes, not assumed50%. A plotted50% reference does not validate chance calibration.

Fixed cell 15 defines evaluate_predictions using shared dollar targets and Close_t, adds1e-8 to MAPE denominator and rounds returned metrics (4 decimals; DA2). This is static source, not an executed verification. Reconcile exact MAPE and full-precision storage with the conceptual contract and freeze a function hash before later execution. Old cell 15 uses differences between consecutive actual/predicted series for DA; it is not interchangeable with this origin-relative H+1 definition.

Reject nonfinite predictions, duplicate/missing dates, mismatched lengths, actual targets or origin Close values. Do not truncate arrays or let models choose different dates. Check zero prices/constant targets explicitly and preserve unrounded metrics. Report RMSE/MAE/MAPE/R2 together, plus secondary DA and persistence. No generic R2 threshold, significant superiority or trading-profit claim is accepted without supporting evidence. No metrics are calculated in Phase 1.
