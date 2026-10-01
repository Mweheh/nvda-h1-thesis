# Diagnostic and temporal error analysis

Only frozen results/predictions_final.csv is used: SHA-256 5436dd4b1d9e5bf50fdcecbcac9619c7458d14b0e5c5bbc78b7479cc8ce2120a, Phase 3 parent `1d77c6fef9452340c32034a178a58eeafa2825df`. All series share 465 dates. These DIAGNOSTIC metrics do not replace primary RMSE/MAE/MAPE/R2 or secondary DA.

## Definitions and diagnostics

Error e_i=prediction-actual; AE=abs(e_i); SE=e_i**2; APE=100*abs(e_i)/actual. Actual prices are positive. Negative bias denotes underprediction. P90/P95 use linear interpolation at zero-based (n-1)*p; they describe this sample, not confidence intervals. Error magnitudes use recorded Close units, except percentage errors.

| Model / reference | Mean error | Median error | Median AE | P90 AE | P95 AE | Maximum AE | Maximum date |
|---|---|---|---|---|---|---|---|
| LSTM | -25.114886 | -12.408947 | 12.408947 | 75.092790 | 83.820571 | 94.137184 | 2024-07-10 |
| GRU | -22.043218 | -11.324043 | 11.324043 | 68.183624 | 76.251443 | 86.193386 | 2024-06-18 |
| XGBoost | -29.053943 | -17.092896 | 17.092896 | 86.760838 | 96.627896 | 105.857800 | 2024-07-10 |
| Random Forest | -28.836539 | -16.656153 | 16.656153 | 87.215744 | 96.548111 | 106.407754 | 2024-07-10 |
| Persistence | -0.242992 | -0.155939 | 0.736782 | 3.169591 | 5.300111 | 13.289993 | 2024-07-31 |

Full precision: [diagnostic_summary.csv](results/phase4/diagnostic_summary.csv). [per_date_errors.csv](results/phase4/per_date_errors.csv) contains 2,325 rows (465 times four primary models plus reference). All primary models have substantial negative mean error; Persistence has much smaller central/tail absolute errors. This is observation, not causal diagnosis.

## Largest errors

| Model / reference | Target date | Origin date | Actual | Prediction | Signed error | Absolute error |
|---|---|---|---|---|---|---|
| LSTM | 2024-07-10 | 2024-07-09 | 134.910004 | 40.772820 | -94.137184 | 94.137184 |
| GRU | 2024-06-18 | 2024-06-17 | 135.580002 | 49.386616 | -86.193386 | 86.193386 |
| XGBoost | 2024-07-10 | 2024-07-09 | 134.910004 | 29.052204 | -105.857800 | 105.857800 |
| Random Forest | 2024-07-10 | 2024-07-09 | 134.910004 | 28.502250 | -106.407754 | 106.407754 |
| Persistence | 2024-07-31 | 2024-07-30 | 117.019997 | 103.730003 | -13.289993 | 13.289993 |

Full top five per series: [largest_errors.csv](results/phase4/largest_errors.csv). Sort descending AE, then ascending target date for ties. LSTM/XGB/RF maxima occur on 2024-07-10; GRU on 2024-06-18; Persistence on 2024-07-31. Dates alone do not establish news or split causation.

## Temporal interpretation

Counts 49+250+166=465; 2022/2024 are partial, 2023 covers the full calendar year within recorded observations. No exchange-calendar completeness certification is implied. Counts, price scale and actual variance differ. Period R2 uses each period's actual mean and is omitted for n<2 or zero variance; all three periods here have meaningful denominators.

Trees have lower level errors than recurrent models in the short 2022 segment. GRU has lowest primary RMSE in 2023 and 2024. Persistence has lower level errors in each period. In 2023 tree MAPE is lower than LSTM MAPE; aggregate family ordering is not universal across periods/metrics.

All four primary DA values in 2024 equal 43.373494%; equal correct-direction counts do not imply identical predictions. GRU's aggregate R2 is positive while its 2024 R2 is negative because denominators differ. Pooled RMSE uses pooled squared errors, not an unweighted average of yearly RMSE. MAPE/DA require count weighting.

Pre-test target range: 0.4674728512763977..33.32164764404297; test actual range: 12.45567798614502..135.5800018310547. 317 test actuals exceed the pre-test maximum. Range mismatch and larger late-period errors are supported observations; extrapolation failure is a plausible interpretation, not proven mechanism. No model change or event-based selection was made.

Full precision: results/phase4/metrics_by_year.csv; price ranges: results/phase4/data_split_audit.json.

## 2022 — partial; 2022-10-21..2022-12-30; n=49

| Model / reference | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| LSTM | 2.944544 | 2.720672 | 17.616170 | -2.999854 | 51.020408 |
| GRU | 1.289785 | 1.082679 | 7.118792 | 0.232563 | 53.061224 |
| XGBoost | 0.696121 | 0.541381 | 3.488393 | 0.776448 | 42.857143 |
| Random Forest | 0.644721 | 0.528653 | 3.429221 | 0.808243 | 36.734694 |
| Persistence | 0.585821 | 0.452456 | 2.935812 | 0.841679 | 0.000000 |

## 2023 — full calendar year within test coverage; 2023-01-03..2023-12-29; n=250

| Model / reference | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| LSTM | 9.902692 | 8.966345 | 23.264826 | 0.149058 | 42.800000 |
| GRU | 8.794346 | 7.575029 | 18.698110 | 0.328880 | 44.000000 |
| XGBoost | 12.877591 | 10.088068 | 22.917114 | -0.439005 | 45.600000 |
| Random Forest | 12.546305 | 9.860258 | 22.445055 | -0.365919 | 48.400000 |
| Persistence | 1.022515 | 0.730457 | 2.096027 | 0.990927 | 0.400000 |

## 2024 — partial; 2024-01-02..2024-08-28; n=166

| Model / reference | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| LSTM | 60.276015 | 56.058336 | 56.386352 | -5.440059 | 43.373494 |
| GRU | 54.109457 | 50.228689 | 50.480989 | -4.189758 | 43.373494 |
| XGBoost | 70.501788 | 66.374148 | 67.454764 | -7.810509 | 43.373494 |
| Random Forest | 70.488529 | 66.307421 | 67.317120 | -7.807196 | 43.373494 |
| Persistence | 3.528562 | 2.595735 | 2.656778 | 0.977930 | 0.000000 |

## New figures

- [actual_vs_predictions_all_models.png](figures/phase4/actual_vs_predictions_all_models.png)
- [absolute_error_distribution.png](figures/phase4/absolute_error_distribution.png)
- [rmse_mae_comparison.png](figures/phase4/rmse_mae_comparison.png)
- [mape_comparison.png](figures/phase4/mape_comparison.png)
- [r2_comparison.png](figures/phase4/r2_comparison.png)
- [directional_accuracy_comparison.png](figures/phase4/directional_accuracy_comparison.png)
- [error_over_time.png](figures/phase4/error_over_time.png)
- [yearly_error_summary.png](figures/phase4/yearly_error_summary.png)

New figures derive from frozen predictions/metrics, with Persistence labelled REFERENCE BASELINE. Signed-error plot uses prediction-minus-actual. No legacy figure or hard-coded score is reused.
