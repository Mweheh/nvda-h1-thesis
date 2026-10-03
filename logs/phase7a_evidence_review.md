# Phase 7A independent frozen-evidence review

Documentation-only review of existing frozen evidence. No training, inference, new experiment, significance test, external-source research, manuscript repair, model loading, commit or push was performed. Release authority is Phase 6R checkpoint `21dc29fa8e7128ccfeb062bc39b0ba2ce7f3f5d6`. Existing older audit notes describe their historical phases; their old manuscript/phase status must not override the Phase 6R release.

## Review result

No critical factual inconsistency was found in the inspected released title, research questions, methods, conclusions, or frozen quantitative claims. This is a focused evidence/claim cross-check, not a new scientific validation or administrative certification. The release PDF contains 62 pages and agrees with the DOCX cover title. Technical release PASS does not establish administrative sidang readiness.

Authority: [released DOCX](../release/SKRIPSI_SIDANG_CANDIDATE.docx), [released PDF](../release/SKRIPSI_SIDANG_CANDIDATE.pdf), [release manifest](../release/RELEASE_MANIFEST.json), [release QA](../FINAL_MANUSCRIPT_QA_RECOVERY.md).

DOCX locators below are zero-based direct `word/document.xml` body-paragraph indexes, excluding table paragraphs; they are diagnostic locators, not stable institutional page numbering.

## Title, question and contribution boundaries

Exact cover title: **PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST**.

Released P188-P190 ask how to implement the four methods for H+1 Close, compare five metrics on the same 465 dates, distinguish lowest level error from highest DA, and compare with persistence. P185 and P193-P194 support a transparent target/information-aligned case-study comparison. They do not establish first-ever novelty or a complete systematic literature gap. P208-P212 retain five chapters I-V. Supervisor/institutional approval of that structure remains a separate unresolved issue.

## Exact diagnostics independently read from frozen CSV

[Predictions](../results/predictions_final.csv) contains 465 rows, target dates `2022-10-21` through `2024-08-28`; year counts are 49/250/166 for 2022/2023/2024. Actual changes against each aligned Close_t comprise 260 up, 204 down and one unchanged. Persistence predicts exactly Close_t, so its three-way sign DA matches only that one tie: `100/465 = 0.21505376344086022%`.

[Data split audit](../results/phase4/data_split_audit.json) records pre-test target extrema `0.4674728512763977..33.32164764404297` and test actual extrema `12.45567798614502..135.5800018310547`. Counting frozen test actuals greater than the recorded pre-test maximum independently gives **317**. No pre-test reprocessing or new predictions were required.

| Series | Frozen forecast minimum | Frozen forecast maximum |
|---|---:|---:|
| LSTM | 10.384400367736816 | 42.82941436767578 |
| GRU | 11.90708065032959 | 50.020145416259766 |
| XGBoost | 12.22939395904541 | 30.595848083496094 |
| Random Forest | 12.297149715423584 | 29.95431334177653 |
| Persistence reference | 12.183902740478516 | 135.5800018310547 |

These independently read ranges agree with the split audit and released P500. Released P505-P510 conclusions agree with [metrics](../results/metrics_final.csv), [baseline metrics](../results/baseline_metrics.csv), [interpretation](../RESULTS_INTERPRETATION.md) and [error analysis](../ERROR_ANALYSIS.md): GRU leads four-primary-model aggregate level metrics; RF leads primary DA; persistence leads all level metrics. No universal winner follows. All primary forecasts substantially underpredict on average; late-period range mismatch is an observed pattern, not proven architecture/stock-split causality.

## Selected configuration cross-check

Authority: [frozen hyperparameters](../results/hyperparameters_final.json), [run manifest](../results/run_manifest.json), released methodology P435-P442.

- LSTM selected parameters: units_1=96, units_2=16, dropout=0.30000000000000004, dense_units=32, learning_rate=0.0003069273045576997; selected final duration33 epochs.
- GRU: units_1=32, units_2=112, dropout=0.2, dense_units=32, learning_rate=0.0005509513888645584; selected final duration5 epochs.
- XGBoost: subsample=0.8, n_estimators=100, min_child_weight=1, max_depth=4, learning_rate=0.1, gamma=0, colsample_bytree=0.6.
- RF: max_depth=20, max_features=0.7, min_samples_leaf=1, min_samples_split=2, n_estimators=300.
- Neural search:8 trials per model, objective val_mae, maximum50 epochs per trial. Subsequent duration selection takes minimum val_loss in maximum200-epoch selection fit. Recorded selection histories48 LSTM/20 GRU are not final-fit durations33/5.
- Tree searches:25 XGB candidates and20 RF candidates, TimeSeriesSplit(5,gap=0), neg_root_mean_squared_error. Unequal search budgets and distinct selection metrics do not isolate architecture-family effects.
- Shared neural defaults: two recurrent layers/dropout, Dense ReLU, linear output, Adam, Huber, batch_size64, shuffle=False. RF bootstrap/OOB diagnostics are not chronology-based selection criteria. XGB final fit has no test eval_set.

## Pitfalls for defense answers

1. **60 days/25 features:** these are the frozen design choices, not empirically established optimal window/feature set. No ablation or window-optimization proof is present. P419 explicitly notes that a rolling feature at t-59 can summarize raw history older than t-59. Thus 60 feature rows is not a claim that all raw lookback is exactly60 days.
2. **Equal information:** all families receive the same windows/dates/targets; trees flatten60x25 to1500 lag-feature columns. Flattening removes explicit recurrent tensor structure while retaining positional lag identity. Numerical scaling differs appropriately; architecture, search budget and seeds do not support causal family superiority.
3. **Rolling H+1:** P433 permits each test origin to use actually observed history through that day; this is not465-step recursive forecasting from one fixed origin. Overlapping windows and gap0 mean chronological isolation does not certify independent samples.
4. **Isolation vs blindness:** P432 and P510 disclose earlier result/baseline exposure. Current final test is excluded from tuning, validation callbacks and epoch selection; calling it newly blind is unsupported.
5. **DA vs chance:** direction is a three-way sign comparison, and actual directions are imbalanced. No formal 50% chance benchmark or significance test is established. Do not call45% DA proof of a statistically worse-than-random classifier. Persistence's zero-change prediction explains low DA without contradicting strong level accuracy.
6. **Negative R2:** it means squared error exceeds the evaluated-period constant-actual-mean mathematical reference, not that prediction errors are negative. Test mean is a scoring reference, not a prospectively tradable forecast.
7. **Periods:**49 and166 rows are partial2022/2024;250 rows cover2023 within recorded coverage, without exchange-calendar completeness certification. Pooled RMSE is not an unweighted average of annual RMSE; changing R2 denominators explain aggregate positive GRU R2 and negative2024 R2.
8. **Splits/vendor:** research-period corporate split events are sourced in the frozen audit. Near-unity adjacent Close ratios support consistency with split adjustment; they do not certify vendor/dividend/volume/currency/point-in-time conventions or prove splits caused error.
9. **Statistical/trading claims:** [statistical decision](../STATISTICAL_CLAIMS_DECISION.md) supports descriptive PathA. No formal significance, H1 acceptance, H0 rejection, profitable strategy, transaction-cost benefit or investment utility was established. Future tests on exposed forecasts would need explicit exploratory/supplementary labelling.
10. **Contribution despite poor baseline comparison:** transparent controlled target/information alignment, measured limitations and honest baseline performance are legitimate empirical evidence. Do not obscure persistence or manufacture a success claim.
11. **Reproduction:** seed42 and frozen environment are best-effort; no cross-hardware bitwise guarantee or multi-seed robustness. [environment](../results/environment.json) and run manifest record executed versions/hardware, not a new run.
12. **Historical text:** SCIENTIFIC_AUDIT/RESULTS_INTERPRETATION/STATISTICAL_CLAIMS_DECISION have old Phase4 statements that DOCX synchronization had not happened. Current defense wording must follow the released manuscript and Phase6R status; old Phase4 record preservation is not an active contradiction.

## Read-only execution evidence

OOXML paragraph/title/table inspection and PDF text/page-count inspection were performed. Frozen CSV rows were read with standard-library csv; date/year/sign/range/317-above-max counts were recomputed descriptively from stored rows only. Exact metric strings were read unchanged. No framework/model deserialization was performed. One initial console read hit a Windows Unicode output encoding error; rerun with PYTHONUTF8=1 completed the remaining inspection. This was an output issue, not an artifact defect.

## Phase 7A authored-pack follow-up review

Inspected the current sections of DEFENSE_SOURCE_OF_TRUTH.md, DEFENSE_NUMBER_SHEET.md, SIDANG_QA.md, CODE_WALKTHROUGH.md, PAPER_WALKTHROUGH.md and the Phase7A admin addendum. Historical material below archive markers was excluded from current-answer acceptance checks. Programmatic coverage check: numbered questions1..35 exactly,35 Jawaban/35 Bukti/35 Batas blocks. Sixteen current code-stage explanations and five chapter explanations are present. Exact metrics, rounded values, hyperparameters, shapes/counts/date ranges, prediction extrema and direction counts agree with inspected frozen artifacts/release. Zero-based notebook pointers inspected against frozen code agree. Window raw-history nuance and observation-versus-unproven-cause boundaries are stated correctly.

**One wording clarification requested:** CODE_WALKTHROUGH.md current section10 WHY states selection happened before the final holdout was seen on the canonical run. Because mandatory preparation repeated the already exposed persistence baseline, this can imply unwarranted fresh blindness. Recommended wording: selection precedes final four-model result exposure; final test is excluded from selection, while earlier baseline/legacy exposure remains acknowledged. This is a defense-document wording issue, not a critical factual inconsistency in the protected released manuscript. Parent was notified for the surgical edit. All other inspected current claims pass the evidence cross-check; no new scientific blocker found.

## Final added-material review closure

**PHASE7A ADDED-MATERIAL REVIEW: PASS.** The requested CODE_WALKTHROUGH section10 clarification was verified exactly: selection precedes final four-model result exposure, final test is excluded from selection, and baseline/legacy exposure remains acknowledged. The earlier clarification-request record above is chronological history and is now resolved. No critical factual inconsistency or remaining actionable issue was identified in the inspected Phase7A additions. This review certifies neither administrative readiness nor a new experiment/significance result. Only this review Markdown was edited by the independent reviewer.
