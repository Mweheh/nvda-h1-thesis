# Defense number sheet — Phase 7A

| Data / split | Nilai |
|---|---|
| Raw → periode → engineered → samples | 6442 → 2430 → 2380 → 2321 |
| Pre-test / test; internal train / val | 1856 / 465; 1670 / 186 |
| Split; internal; seed; window; features | 80/20%; 90/10%; 42; 60; 25 |
| Raw; penelitian | 1999-01-22–2024-08-28; 2015-01-02–2024-08-28 |
| Target pre-test; test | 2015-06-10–2022-10-20; 2022-10-21–2024-08-28 |
| X_seq all; pre-test; test | (2321,60,25); (1856,60,25); (465,60,25) |
| X_seq internal train / val; X_flat pre-test / test | (1670,60,25)/(186,60,25); (1856,1500)/(465,1500) |
| LSTM / GRU epoch final; history seleksi | 33 / 5; 48 / 20 |
| DL trial/model; max trial / durasi epoch; batch | 8; 50 / 200; 64 |
| XGB / RF kandidat; CV fold / gap | 25 / 20; 5 / 0 |

| Model | Hyperparameter terpilih persis |
|---|---|
| LSTM | units_1=96, dropout=0.30000000000000004, units_2=16, dense_units=32, learning_rate=0.0003069273045576997 |
| GRU | units_1=32, dropout=0.2, units_2=112, dense_units=32, learning_rate=0.0005509513888645584 |
| XGBoost | subsample=0.8, n_estimators=100, min_child_weight=1, max_depth=4, learning_rate=0.1, gamma=0, colsample_bytree=0.6 |
| Random Forest | max_depth=20, max_features=0.7, min_samples_leaf=1, min_samples_split=2, n_estimators=300 |

**Metrik persis: RMSE/MAE unit Close; MAPE/DA %.**

| Model / acuan | RMSE | MAE | MAPE (%) | R² | DA (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 36.751169942166783 | 25.119533428069083 | 34.493620116096047 | -0.13485835530015611 | 43.870967741935488 |
| GRU | 32.969095097845752 | 22.117786850467805 | 28.824069710587651 | 0.086700172003245202 | 44.731182795698928 |
| XGBoost | 43.169711987919094 | 29.175598331164288 | 36.76924854190554 | -0.56587692317170823 | 44.516129032258064 |
| Random Forest | 43.109409457460195 | 29.027957930513612 | 36.460080514308487 | -0.56150532161182487 | 45.376344086021504 |
| Persistence — REFERENCE BASELINE | 2.2456766405558195 | 1.3670465079686975 | 2.3847026994850262 | 0.99576265559352262 | 0.21505376344086022 |

**Pembulatan: RMSE/MAE/MAPE 2; R² 4; DA 3 desimal.**

| Model / acuan | RMSE | MAE | MAPE (%) | R² | DA (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 36.75 | 25.12 | 34.49 | -0.1349 | 43.871 |
| GRU | 32.97 | 22.12 | 28.82 | 0.0867 | 44.731 |
| XGBoost | 43.17 | 29.18 | 36.77 | -0.5659 | 44.516 |
| Random Forest | 43.11 | 29.03 | 36.46 | -0.5615 | 45.376 |
| Persistence — REFERENCE BASELINE | 2.25 | 1.37 | 2.38 | 0.9958 | 0.215 |

| Diagnostik | Nilai |
|---|---|
| Tahun test: 2022 / 2023 / 2024 | 49 / 250 / 166 |
| Aktual naik / turun / tetap; DA hits LSTM/GRU/XGB/RF/Persistence | 260 / 204 / 1; 204 / 208 / 207 / 211 / 1 |
| Close penelitian min / max | 0.4594532549381256 / 135.5800018310547 |
| Pre-test target min / max; test actual min / max | 0.4674728512763977 / 33.32164764404297; 12.45567798614502 / 135.5800018310547 |
| Target test > pre-test max; High penelitian max | 317; 140.75999450683594 |
| LSTM pred min / max | 10.384400367736816 / 42.82941436767578 |
| GRU pred min / max | 11.90708065032959 / 50.020145416259766 |
| XGB pred min / max | 12.22939395904541 / 30.595848083496094 |
| RF pred min / max | 12.297149715423584 / 29.95431334177653 |
| Split adjusted trading | 4:1 — 2021-07-20; 10:1 — 2024-06-10 |

Sumber: [lembar acuan](DEFENSE_SOURCE_OF_TRUTH.md), [manifest](results/run_manifest.json), [HP](results/hyperparameters_final.json), [metrics](results/metrics_final.csv), [baseline](results/baseline_metrics.csv), [prediksi](results/predictions_final.csv), [audit skala](results/phase4/data_split_audit.json).
