# Interpretation of frozen H+1 results

Phase 4 descriptive analysis only; Phase 3 parent `1d77c6fef9452340c32034a178a58eeafa2825df`. No training, search, fresh model inference or prediction alteration occurred. All four primary models and Persistence share 465 targets, 2022-10-21 through 2024-08-28. This historically exposed holdout is not a newly blind test.

## Exact canonical stored scores

Strings below come exactly from results/metrics_final.csv and baseline_metrics.csv. Phase 3 independent recomputation agrees within relative tolerance 1e-9, absolute tolerance 1e-10.

| Model | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| LSTM | 36.751169942166783 | 25.119533428069083 | 34.493620116096047 | -0.13485835530015611 | 43.870967741935488 |
| GRU | 32.969095097845752 | 22.117786850467805 | 28.824069710587651 | 0.086700172003245202 | 44.731182795698928 |
| XGBoost | 43.169711987919094 | 29.175598331164288 | 36.76924854190554 | -0.56587692317170823 | 44.516129032258064 |
| Random Forest | 43.109409457460195 | 29.027957930513612 | 36.460080514308487 | -0.56150532161182487 | 45.376344086021504 |

| REFERENCE BASELINE | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| Persistence | 2.2456766405558195 | 1.3670465079686975 | 2.3847026994850262 | 0.99576265559352262 | 0.21505376344086022 |

Persistence is REFERENCE BASELINE, outside the four-model thesis title.

## Baseline comparison

Signed difference = M_model - M_persistence; absolute difference = abs(signed difference); relative error difference = 100*signed difference/M_persistence. All observed error differences are positive, so signed and absolute magnitudes coincide. Positive RMSE/MAE/MAPE differences mean worse errors; positive R2/DA differences mean better values. MAPE absolute changes and DA changes are percentage points; relative MAPE changes are percent. Relative R2/DA ratios are not used.

| Model | RMSE delta | RMSE relative (%) | MAE delta | MAE relative (%) | MAPE delta (pp) | MAPE relative (%) | R2 delta | DA delta (pp) |
|---|---|---|---|---|---|---|---|---|
| LSTM | 34.505493 | 1536.529912 | 23.752487 | 1737.503939 | 32.108917 | 1346.453687 | -1.130621 | 43.655914 |
| GRU | 30.723418 | 1368.114087 | 20.750740 | 1517.924973 | 26.439367 | 1108.707053 | -0.909062 | 44.516129 |
| XGBoost | 40.924035 | 1822.347644 | 27.808552 | 2034.206712 | 34.384546 | 1441.879772 | -1.561640 | 44.301075 |
| Random Forest | 40.863733 | 1819.662372 | 27.660911 | 2023.406758 | 34.075378 | 1428.915136 | -1.557268 | 45.161290 |

Tables are presentation-rounded; full precision, signed and absolute differences are in [baseline_comparison.csv](results/phase4/baseline_comparison.csv). All four are worse than Persistence on the four primary metrics and higher on secondary DA. No arbitrary combined score is used.

## Separate ordering, best to worst among primary models

- RMSE (lower): GRU, LSTM, Random Forest, XGBoost.
- MAE (lower): GRU, LSTM, Random Forest, XGBoost.
- MAPE (lower): GRU, LSTM, Random Forest, XGBoost.
- R2 (higher): GRU, LSTM, Random Forest, XGBoost.
- Secondary DA (higher): Random Forest, GRU, XGBoost, LSTM.

Persistence precedes all primary models on level metrics and follows them on DA. GRU leads primary error/R2 scores; RF leads primary-model DA. Neither is universally superior. These are descriptive results for these configurations/dates, without significance or trading-performance conclusions.

## Level accuracy versus direction

Persistence predicts p_i=Close_t, hence zero change. Actual signs are 260 up, 204 down and one unchanged. Its three-way sign DA is therefore 100/465=0.21505376344086022%. Small level errors and R2 0.99576265559352262 coexist with poor DA. High R2 does not establish investment usefulness: costs, timing, risk and an executable strategy were not evaluated. A 50% chance benchmark is not established for this imbalanced three-class direction problem.

## Family observations and interpretation

**SUPPORTED OBSERVATION:** both recurrent models have lower aggregate RMSE/MAE/MAPE and higher R2 than both trees on these dates. Trees have lower errors in the short 2022 period, and 2023 tree MAPE is lower than LSTM MAPE. See ERROR_ANALYSIS.md. Search spaces/budgets differ, so equal information does not isolate family-level causality.

LSTM/GRU receive (n,60,25) tensors. Trees receive the SAME raw windows flattened to (n,1500). Fixed positions preserve lag/feature identity while the explicit recurrent dimension differs. Flattening does not erase all chronological information. Train-fitted recurrent scaling is a numerical transformation, not extra information.

**SUPPORTED OBSERVATION:** all primary mean errors are negative; 2024 errors are much larger. Pre-test target maximum is 33.32164764404297; 317 held-out actuals exceed it. Test actual maximum is 135.5800018310547. Primary forecast maxima range from 29.95431334177653 (RF) to 50.020145416259766 (GRU).

**PLAUSIBLE INTERPRETATION:** extrapolation/regime mismatch and inductive biases may contribute. No causal isolation establishes that flattening, a split, architecture, scaling or a hyperparameter caused these errors. No remedial optimization follows.

Use descriptive Path A in STATISTICAL_CLAIMS_DECISION.md. H1 acceptance, significance, universal thresholds and investment usefulness are unsupported. DOCX/hypothesis/title unchanged; Phase 5 not started.
