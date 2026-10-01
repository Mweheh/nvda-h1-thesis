# Project state

**Phase 1 PASS** — c728f88b25cf2139b76dd5d2d503cf322286da01.
**Phase 2 PASS** — b64add3be2551da389db623a21ed37ecd872c14b.
**Phase 3 PASS** — independent local verification passed 347 checks; official freeze commit is created only after staged-integrity verification.
**Phase 4 begins immediately after the Phase 3 PASS commit.** At this checkpoint its analysis has not started.
**Manuscript has not yet been synchronized. NOT sidang-ready.**

## Canonical quantitative evidence

The imported Colab experiment is now the quantitative evidence: results/predictions_final.csv, metrics_final.csv, baseline_metrics.csv, hyperparameters_final.json, environment.json, run_manifest.json, models/ and executed/. Four primary models share 465 targets from 2022-10-21 through 2024-08-28. Target Close_(t+1), H+1 after-close origin, ordered 25 features, SEQ_LEN60, 60x25 windows and raw flattened 1500-column tree representations remain frozen. No original, canonical notebook, DOCX, source CSV, prediction or selected configuration was edited during local finalization.

| Model | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 36.751169942166783 | 25.119533428069083 | 34.493620116096039 | -0.13485835530015611 | 43.87096774193548 |
| GRU | 32.969095097845752 | 22.117786850467805 | 28.824069710587658 | 0.086700172003245202 | 44.731182795698928 |
| XGBoost | 43.169711987919094 | 29.175598331164288 | 36.76924854190554 | -0.56587692317170823 | 44.516129032258064 |
| Random Forest | 43.109409457460195 | 29.027957930513608 | 36.460080514308494 | -0.56150532161182487 | 45.376344086021504 |

Persistence is REFERENCE BASELINE, outside the four-model thesis title:

| Model | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---:|---:|---:|---:|---:|
| Persistence | 2.2456766405558195 | 1.3670465079686975 | 2.3847026994850258 | 0.99576265559352262 | 0.21505376344086022 |

These are full-precision independently recomputed values; stored CSVs agree within floating-point tolerance. GRU has the lowest primary-model RMSE/MAE/MAPE and highest primary-model R2; RF has the highest primary-model DA. Persistence has lower level-price errors and higher R2 than all four. Metric ranking is descriptive, not significance or investment usefulness.

## Execution and provenance

Actual Colab runtime: 3.13.15 (main, Aug  6 2026, 11:06:22) [GCC 13.3.0]; Linux-6.6.122+-x86_64-with-glibc2.39; Tesla T4, Intel Xeon two CPU cores, 13605830656 bytes RAM. Exact versions are in results/environment.json and requirements_frozen.txt. SEED42 is best-effort, not cross-hardware bitwise determinism.

The earlier local environment failure is preserved at 614bed7e661d98be06edf7d8d1286bdd64e26a3f; Colab package preparation at 766a71c4cee9f196f72e42dc22d242835e03884d. Imported bootstrap_failure.json is a historical restart request after missing-package installation. Resolution at 12:55:21 UTC precedes successful imports at 13:16:59, selection freeze at 15:02:35, inference at 15:09:51 and exposure at 15:09:52 on 2026-10-01. It is not a terminal experiment failure. Historical failure evidence remains intact.

Archive SHA 60631f76fdccac6322d2d327c1bcdd4364ba4925dd730ed6a6e47ba56b07b8e4; freeze SHA bc48b0cbe0ddb452bc339bb23ac318839b6004ef92f465ad2e2c4c148e62b32f. All 91 imported artifacts match the archive/manifest. The Colab verifier counted 90 before adding its own report; final inventory is 91. Final-test model selection is absent from canonical calls/trace. No post-test retuning was found in hashed records. Legacy holdout and previously evaluated persistence exposure remain disclosed; this is not a newly blind holdout.

Local verification did not retrain, search, predict, install model frameworks or edit evidence. Native Keras ZIP/config and XGBoost JSON were inspected; RF/scalers were hash-verified. Recorded Colab model-load checks are distinct from independent local framework loading, which was unavailable. See logs/phase3_local_final_verification.json and phase3_final_api_research.md.

## Remaining blockers

- Phase 4 scientific audit, descriptive error/temporal analysis, figures and significance-wording decision follow the PASS commit. No new optimization is authorized.
- Old manuscript results, HPs, LSTM-winner/only-positive-R2 assertions, significance and flattening causality must be reconciled from frozen evidence in a later authorized manuscript phase. DOCX and title remain unchanged.
- Dataset vendor/adjustment and stock-split narrative require audit; historical calendar/source limitations remain disclosed.
- References, SOP compliance and manuscript rendering remain unresolved. Exact legacy figures ZIP and SOP Jur TI.zip were missing; timestamped SOP archive is separately preserved.
- Phase 5 is not started. No defense-readiness claim.
