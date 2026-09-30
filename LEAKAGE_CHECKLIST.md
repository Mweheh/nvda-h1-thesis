# Leakage checklist

Phase 1 source findings are retained in the immutable checkpoint and logs. This table describes the repaired working notebook and Phase 2 evidence, not a completed trained-model experiment.

| Vector | Phase 2 resolution / evidence | Status |
|---|---|---|
| Different temporal targets | Shared canonical Close_(t+1); tree fit targets are y_train_flat equal to raw y_train_seq | PASS |
| Target inside input | Window t-59..t; Target_Close/Target_Date/Target_Diff excluded from 25 inputs; targets verified against next source row | PASS |
| Future feature rows | Only negative shifts construct Target_Close/Target_Date; trailing indicators/positive lags retained; prefix feature-causality check passed | PASS |
| Unequal model information | Raw sequence windows reshape exactly to tree 1500-column windows with fixed lag-position names | PASS |
| Split before sample construction | Full canonical samples built first, then chronological 80/20 sample split | PASS |
| Target date overlap | Explicit origin/target arrays; unique monotonic dates, train target < test target and no overlap | PASS |
| Labels unavailable at boundary | Last training label <= first validation/test origin under after-close contract; all five CV folds checked | PASS |
| Neural preprocessing validation leakage | Selection feature/Close scalers fit only internal training; numeric extrema checked | PASS |
| Tree preprocessing CV leakage | Trees use raw windows; no global MinMax transform before CV | PASS |
| Final-test tuner/validation/stopping use | Static AST checks of every search/fit exclude test names; explicit internal validation; final neural fits fixed duration | PASS STATIC; Phase 3 runtime pending |
| XGBoost final-test eval_set | Removed eval_set/early_stopping_rounds and forced n_estimators override; CV choice retained | PASS STATIC |
| Common evaluation dates/actuals | Shared arrays for all four models; evaluator/summary/export assert alignment and do not truncate | PASS PREPARATION; model predictions pending |
| Duplicate or extra results | Four permitted primary names; idempotent replacement tested, baseline separate; no LR/Ridge primary entries | PASS |
| Cached misleading results | All outputs empty, counts null; legacy Markdown score table/readiness claims removed | PASS |
| Direction misalignment | sign(actual-Close_t) versus sign(predicted-Close_t); persistence tie behavior checked | PASS |
| Final holdout never previously viewed | Prior sources/results already exposed historical holdout; repair cannot undo this | NOT ESTABLISHED; disclose |
| Vendor adjustment/calendar accuracy | Source unchanged; session dates normalized and uniqueness asserted, not vendor certified | OPEN |
| Clean model execution | No model fits/tuning or framework imports executed by validator | PENDING PHASE 3 |

See logs/phase2_validation.json for reproducible actual checks, dates, folds, shapes and immutable hashes. Phase 3 is not started. A structural pass does not establish forecasting performance, blind-test provenance or sidang readiness.
