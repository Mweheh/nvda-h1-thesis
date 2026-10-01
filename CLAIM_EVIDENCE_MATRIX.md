# Claim evidence matrix — Phase 4 freeze

Every classification is exactly one of six requested labels. P locators identify paragraphs in logs/SKRIPSI_FINAL_v5_text.txt, not pages. Original manuscript claims are unchanged. Result evidence is frozen at 1d77c6fef9452340c32034a178a58eeafa2825df; Phase 4 derivatives trace to it. Actions are for a later authorized manuscript phase.

| ID | Major claim | Classification | Qualification / action | Evidence |
|---|---|---|---|---|
| C1 | Legacy families shared one target | REQUIRES REWRITE | Old trees same-row Close versus recurrent future-row target; do not project repair onto history | Original notebooks; CODE_WALKTHROUGH.md |
| C2 | Current after-close H+1 Close_(t+1) | SUPPORTED | One future trading row; Target_Diff diagnostic only | logs/phase3_model_selection_freeze.json; results/run_manifest.json; results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb |
| C3 | Current 25 features versus old 8/18/19 | REQUIRES REWRITE | Frozen 25 supported; v5 P588/P670 counts stale | logs/phase3_model_selection_freeze.json; results/run_manifest.json |
| C4 | 465 common final dates 2022-10-21..2024-08-28 | SUPPORTED | Identical current/actual/date values | results/predictions_final.csv; logs/phase3_local_final_verification.json |
| C5 | Final test excluded from current selection/stopping | SUPPORTED WITH QUALIFICATION | Freeze precedes fits/inference; legacy exposure persists | logs/phase3_model_selection_freeze.json; logs/INFERENCE_STARTED.json; logs/FINAL_TEST_EXPOSED.json; logs/phase3_local_final_verification.json |
| C6 | 6442 rows all from 2015..2024 | REQUIRES REWRITE | v5 P92/P102/P230/P575:6442 raw, 1999..2024;2430 filtered;2380 engineered;2321 samples;1856 pretest;465 test | results/run_manifest.json; logs/phase3_model_selection_freeze.json |
| C7 | Four-model equal information | SUPPORTED WITH QUALIFICATION | Same 60x25 windows/targets/dates; scaled recurrent versus raw 1500 tree inputs; budgets differ | results/run_manifest.json; results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb |
| C8 | Old tree code already used full windows | STALE | v5 P567 versus original implementation; current experiment does flatten full windows | CODE_WALKTHROUGH.md; results/run_manifest.json |
| C9 | Old hyperparameters canonical | STALE | v5 P555/P558/P598..602:replace with actual HP/epochs 33 LSTM/5 GRU | results/hyperparameters_final.json; logs/phase3_model_selection_freeze.json |
| C10 | LSTM universally best | REQUIRES REWRITE | v5 P618..637/P645/P672:GRU primary errors/R2;RF primary DA;Persistence level metrics | results/metrics_final.csv; results/baseline_metrics.csv; results/predictions_final.csv |
| C11 | Old LSTM RMSE 26.9047/R2.3998 and scores | STALE | Current RMSE 36.751169942166783/R2-0.13485835530015611 | results/metrics_final.csv; results/predictions_final.csv |
| C12 | Old GRU RMSE 33.6128/R2.0632 and scores | STALE | Current RMSE 32.969095097845752/R2.086700172003245202 | results/metrics_final.csv; results/predictions_final.csv |
| C13 | Old tree negative R2 values | STALE | v5 P656:new XGB-0.56587692317170823/RF-0.56150532161182487; causal claim separate C24 | results/metrics_final.csv; results/predictions_final.csv |
| C14 | Only LSTM positive R2 | REQUIRES REWRITE | v5 P672:only GRU positive among current primary four | results/metrics_final.csv |
| C15 | Statistical H1 acceptance / H0 rejection | UNSUPPORTED | v5 P244..246/P672:no prespecified formal paired test; substantial difference insufficient | EXPERIMENT_PROTOCOL.md; results/metrics_final.csv; logs/phase3_model_selection_freeze.json; STATISTICAL_CLAIMS_DECISION.md |
| C16 | Flattening destroys chronological information | REQUIRES REWRITE | v5 P657:fixed lag positions remain; recurrent dimension differs | results/run_manifest.json; results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb |
| C17 | Universal R2 threshold proves success | REQUIRES EXTERNAL SOURCE | v5 P646:no inspected primary justification; omit arbitrary threshold | results/metrics_final.csv; REFERENCES_AUDIT.md |
| C18 | 476 final samples | STALE | Current 465 | results/predictions_final.csv; results/run_manifest.json |
| C19 | DA/high R2 proves profitable signals | UNSUPPORTED | No strategy/cost/timing/risk evaluation | results/metrics_final.csv; results/baseline_metrics.csv; results/predictions_final.csv |
| C20 | Defense-ready / manuscript synchronized | UNSUPPORTED | DOCX untouched; references/SOP/rendering unresolved | PROJECT_STATE.md; logs/phase3_local_final_verification.json; logs/phase4_verification.json |
| C21 | Persistence reference context | SUPPORTED WITH QUALIFICATION | Not fifth title model; strong level metrics but DA from one unchanged close | results/baseline_metrics.csv; results/predictions_final.csv |
| C22 | Recorded research price exceeds $800 | REQUIRES REWRITE | v5 P576:Close max 135.5800018310547;High max 140.75999450683594 | NVidia_stock_history.csv; results/phase4/data_split_audit.json |
| C23 | DL universally/significantly beats ensembles | REQUIRES REWRITE | v5 P92/P672:aggregate recurrent level ordering observed;2022 reversal/significance limitations | results/metrics_final.csv; results/predictions_final.csv; results/phase4/metrics_by_year.csv |
| C24 | Negative tree R2 caused by flattening/split | UNSUPPORTED | No causal isolation; range/bias observations are not mechanism tests | results/metrics_final.csv; results/predictions_final.csv; results/phase4/diagnostic_summary.csv |
| C25 | Visual growth proves nonstationarity / ADF claim complete | UNSUPPORTED | v5 P531/P576:no inspected complete inference; no stationarity test here | logs/SKRIPSI_FINAL_v5_text.txt; NVidia_stock_history.csv |
| C26 | Vendor/dividend/point-in-time adjustment certified | REQUIRES EXTERNAL SOURCE | Split continuity consistent with adjustment only; FAQs confirm events, not transforms | NVidia_stock_history.csv; results/phase4/data_split_audit.json; logs/phase4_primary_sources.md |
| C27 | Observed GRU primary level and RF primary DA ranking | SUPPORTED | 465 matched targets; descriptive, no combined ranking | results/metrics_final.csv; results/predictions_final.csv |
| C28 | Phase 4 bias/percentile/yearly/top-error diagnostics | SUPPORTED WITH QUALIFICATION | Frozen-prediction derivatives; unequal periods/post-exposure explicit | results/predictions_final.csv; results/phase4/diagnostic_summary.csv; results/phase4/metrics_by_year.csv; results/phase4/largest_errors.csv |

No result claim relies on old cached scores. C23 restricted aggregate recurrent level ordering is supported; its existing universal/significant claim requires rewrite. No DOCX or hypothesis edit. Phase 5 NOT STARTED; manuscript NOT sidang-ready.
