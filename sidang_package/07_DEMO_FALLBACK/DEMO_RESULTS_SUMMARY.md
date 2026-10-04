# Frozen demo results — buka tanpa Colab

Semua nilai berikut disalin dari artefak final, bukan prediksi atau metrik yang diregenerasi pada Phase 7E. Ini perbandingan deskriptif, tanpa keputusan H0/H1 atau klaim profit. RMSE/MAE dalam unit seri Close; MAPE/DA dalam persen.

## Kontrak dan sampel

NVDA harian; origin setelah close t; target Close_(t+1), horizon H+1.60baris fitur×25; neural sequence, tree flatten 1500 raw kolom. Target_Diff diagnostik saja.

Counts: raw=6442, filtered=2430, engineered=2380, canonical=2321, pretest=1856, test=465, internal_train=1670, internal_validation=186.

Target dates pre-test: 2015-06-10 sampai 2022-10-20; final test: 2022-10-21 sampai 2024-08-28. Semua empat model dan baseline 465tanggal yang sama.

## Metrik presisi CSV

| Model | RMSE | MAE | MAPE (%) | R² | DA (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 36.751169942166783 | 25.119533428069083 | 34.493620116096047 | -0.13485835530015611 | 43.870967741935488 |
| GRU | 32.969095097845752 | 22.117786850467805 | 28.824069710587651 | 0.086700172003245202 | 44.731182795698928 |
| XGBoost | 43.169711987919094 | 29.175598331164288 | 36.76924854190554 | -0.56587692317170823 | 44.516129032258064 |
| Random Forest | 43.109409457460195 | 29.027957930513612 | 36.460080514308487 | -0.56150532161182487 | 45.376344086021504 |
| Persistence — REFERENCE BASELINE | 2.2456766405558195 | 1.3670465079686975 | 2.3847026994850262 | 0.99576265559352262 | 0.21505376344086022 |

GRU terbaik level hanya di antara empat utama; RF DA tertinggi di antara empat; persistence lebih baik pada semua metrik level. DA persistence rendah karena change0 dan actual hanya 1 tetap dari 465 (260naik/204turun). Pergeseran target maksimum pre-test≈33,32 ke test≈135,58, dengan 317/465di atas pre-max; tidak mengisolasi sebab tunggal error.

## Konfigurasi terpilih

- LSTM: `{"dense_units": 32, "dropout": 0.30000000000000004, "learning_rate": 0.0003069273045576997, "units_1": 96, "units_2": 16}`; final_epochs=33.
- GRU: `{"dense_units": 32, "dropout": 0.2, "learning_rate": 0.0005509513888645584, "units_1": 32, "units_2": 112}`; final_epochs=5.
- XGBoost: `{"colsample_bytree": 0.6, "gamma": 0, "learning_rate": 0.1, "max_depth": 4, "min_child_weight": 1, "n_estimators": 100, "subsample": 0.8}`.
- Random Forest: `{"max_depth": 20, "max_features": 0.7, "min_samples_leaf": 1, "min_samples_split": 2, "n_estimators": 300}`.

Seed 42; neural8trial/model, max50epoch/trial val_mae, seleksi durasi max200val_loss; history LSTM48/GRU20, refit33/5. XGB25kandidat/RF20; TimeSeriesSplit 5 gap 0. Internal scaler train-only, final scaler pre-test-only; fixed model/scaler selama test. Legacy/baseline exposed dahulu; bukan blind benchmark baru. Config dalam hyperparameters_final.json lebih lengkap daripada ringkasan ini.

## SHA-256 artefak frozen

Sumber: run_manifest.json; path di tabel adalah path repository, bukan semuanya tersedia dalam paket ini. Model weights dan tuner checkpoints tetap di full backup, tidak diperlukan untuk alur demo offline.

| Source canonical | SHA-256 |
|---|---|
| results/predictions_final.csv | 5436dd4b1d9e5bf50fdcecbcac9619c7458d14b0e5c5bbc78b7479cc8ce2120a |
| results/metrics_final.csv | 55efb0883a0165f1ad592f4dcbeef21a353cb0ce670d3ffdff0b596ce745c69c |
| results/baseline_metrics.csv | 258c900a833bd23d8abe5c2236f90f47e6b2bbe986a5186e15f048fe93336abc |
| results/hyperparameters_final.json | bc48b0cbe0ddb452bc339bb23ac318839b6004ef92f465ad2e2c4c148e62b32f |
| results/environment.json | 82474969338a2d7981e8197438dcbf3284a87a92258c0db281978e04f2845538 |
| results/requirements_frozen.txt | 1df8359ea49f7f55c8ee58a01f8deff2db930730d83a15c54d5f03eb24a66fe8 |
| results/models/lstm.keras | fe951d043c1edb1fe4b228fd7fac05e0f7e6b58c2b978f5cea14d4d5ea197ed5 |
| results/models/gru.keras | 6154d6080a4438a3c6d659dece396ed34133fa366ac0bbd72648a285a4c3ac72 |
| results/models/xgboost.json | 6adc9f1f66677bf8d31274fb7f175b0f95b185f429e6a3e400a12f8792600e46 |
| results/models/random_forest.joblib | af57b6232864b874718696d056c7c74bbd8205837f736e1e27ccf7cdb95fdb38 |

Gunakan CSV lokal di folder ini untuk angka; ../06_EVIDENCE/DEFENSE_SOURCE_OF_TRUTH.md untuk batas interpretasi. Paket tidak melakukan training, inference, backtest, atau uji signifikansi.
