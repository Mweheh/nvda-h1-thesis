<!-- PHASE6R CURRENT -->
# Phase 6R current manuscript checkpoint — technical PASS

Use working/SKRIPSI_MASTER_NUMBERED_WORKING.docx or its exact release/SKRIPSI_SIDANG_CANDIDATE.docx/PDF copies. Word/PDF and complete visual QA are 62/62. All six local defects are resolved; all four methodology diagrams have verified content and credits, and all eight frozen result figures are preserved. The final bibliography has 28 entries (26 retained audit identities plus the two methodology implementation sources). Earlier rendering failures, missing illustrations and 26-entry counts below are historical. No reference research or scientific experiment was rerun for final closure.

The manuscript still reports descriptive frozen results and documented evidence limits. Technical release does not establish administrative sidang readiness or supervisor approval of five chapters, inherited headings/spacing or software-product applicability. See FINAL_MANUSCRIPT_QA_RECOVERY.md and ADMIN_READINESS_CHECKLIST.md. Phase 7 has not started.
<!-- END PHASE6R CURRENT -->

# Claim evidence matrix — Phase 4 findings and Phase 5 manuscript resolution

Every classification is exactly one of six requested labels. P locators identify paragraphs in logs/SKRIPSI_FINAL_v5_text.txt, not pages. Original v5 claims remain immutable; the working manuscript is synchronized in Phase 5. Result evidence is frozen at 1d77c6fef9452340c32034a178a58eeafa2825df; Phase 4 derivatives trace to it. Historical classifications below describe the original claims. The resolution map identifies current working-manuscript locations.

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
| C20 | Sidang readiness | UNSUPPORTED | Working manuscript scientifically synchronized in Phase5; bibliography/SOP/administrative and defense preparation remain | PROJECT_STATE.md; logs/phase5_verification.json |
| C21 | Persistence reference context | SUPPORTED WITH QUALIFICATION | Not fifth title model; strong level metrics but DA from one unchanged close | results/baseline_metrics.csv; results/predictions_final.csv |
| C22 | Recorded research price exceeds $800 | REQUIRES REWRITE | v5 P576:Close max 135.5800018310547;High max 140.75999450683594 | NVidia_stock_history.csv; results/phase4/data_split_audit.json |
| C23 | DL universally/significantly beats ensembles | REQUIRES REWRITE | v5 P92/P672:aggregate recurrent level ordering observed;2022 reversal/significance limitations | results/metrics_final.csv; results/predictions_final.csv; results/phase4/metrics_by_year.csv |
| C24 | Negative tree R2 caused by flattening/split | UNSUPPORTED | No causal isolation; range/bias observations are not mechanism tests | results/metrics_final.csv; results/predictions_final.csv; results/phase4/diagnostic_summary.csv |
| C25 | Visual growth proves nonstationarity / ADF claim complete | UNSUPPORTED | v5 P531/P576:no inspected complete inference; no stationarity test here | logs/SKRIPSI_FINAL_v5_text.txt; NVidia_stock_history.csv |
| C26 | Vendor/dividend/point-in-time adjustment certified | REQUIRES EXTERNAL SOURCE | Split continuity consistent with adjustment only; FAQs confirm events, not transforms | NVidia_stock_history.csv; results/phase4/data_split_audit.json; logs/phase4_primary_sources.md |
| C27 | Observed GRU primary level and RF primary DA ranking | SUPPORTED | 465 matched targets; descriptive, no combined ranking | results/metrics_final.csv; results/predictions_final.csv |
| C28 | Phase 4 bias/percentile/yearly/top-error diagnostics | SUPPORTED WITH QUALIFICATION | Frozen-prediction derivatives; unequal periods/post-exposure explicit | results/predictions_final.csv; results/phase4/diagnostic_summary.csv; results/phase4/metrics_by_year.csv; results/phase4/largest_errors.csv |

No result claim relies on old cached scores. C23 restricted aggregate recurrent level ordering is supported; its existing universal/significant claim requires rewrite. The authorized Phase 5 working-DOCX edits implement descriptive Path A. Original DOCX files remain unchanged. NOT sidang-ready; Phase 6 NOT STARTED.

## Phase 5 manuscript locations and resolution

Locations are heading/table/caption numbers in the working DOCX, not obsolete v5 paragraph indices. All quantitative current claims have evidence in the rows above; this map resolves the original defects without relabeling historical claims as if they were correct.

| ID | Current manuscript location / resolution |
|---|---|
| C1 | 3.1, 3.4; historical defect not projected onto sources |
| C2 | Abstracts;1.2,1.5;3.1,3.4;5.1 |
| C3 | 3.3 / Table3.2;3.4 |
| C4 | 3.5 / Table3.4;4.1 |
| C5 | 3.5–3.7;5.2 legacy exposure |
| C6 | Abstracts;1.5;3.2 / Table3.1 |
| C7 | 3.4 / Table3.3;3.6–3.7;5.2 unequal budgets |
| C8 | 3.4 current flattening; original code remains historical |
| C9 | 4.2 / Tables4.1–4.2; canonical appendix |
| C10 | Abstracts;4.3–4.4;5.1 |
| C11 | Abstracts;4.3 / Table4.3 |
| C12 | Abstracts;4.3 / Table4.3 |
| C13 | 4.3 / Table4.3;4.7 |
| C14 | 4.3,5.1: GRU only positive among primary four |
| C15 | 1.7,4.7,5.1–5.2: no inferential acceptance |
| C16 | 3.4,4.7: fixed lag columns retained |
| C17 | 2.1.10,4.3: arbitrary success threshold removed |
| C18 | Abstracts;3.2,3.5;4.1;5.1 |
| C19 | 1.1,4.3,5.1–5.2: profit not evaluated |
| C20 | Synchronization verified separately; sidang readiness still unsupported |
| C21 | Abstracts;3.8;4.4 / Table4.4;5.1 |
| C22 | 4.1: actual source-scale range, no >800 claim |
| C23 | 4.3,4.6–4.7;5.1–5.2: descriptive and period-specific |
| C24 | 4.7: causal explanation not established |
| C25 | 4.1,4.7: no ADF/nonstationarity conclusion |
| C26 | 4.1,5.2: adjustment qualified |
| C27 | Abstracts;4.3;5.1 |
| C28 | 4.5–4.6 / Tables4.5–4.6 and Figures4.6–4.8 |

All sample counts/shape values: Tables3.1–3.4 ← run_manifest.json; search spaces/procedures:3.6–3.7 ← executed notebook and HP config; exact selected HPs:Tables4.1–4.2 ← hyperparameters_final.json; exact metrics:Table4.3/abstracts/5.1 ← metrics_final.csv; baseline:Table4.4/4.4 ← baseline_metrics.csv and predictions_final.csv; extrema/range/bias/calendar:4.1,4.5–4.7 ← results/phase4/*. Figures4.1–4.8 ← figures/phase4/*. No new Word-only result is introduced.

## Current Phase 5 synchronization claim

| Claim | Classification | Manuscript / evidence |
|---|---|---|
| Working master matches frozen H+1 methods, selected HPs and metrics | SUPPORTED WITH QUALIFICATION | Abstracts,3.1–3.8,4.1–4.7,5.1–5.3; logs/phase5_verification.json and FILE_PROVENANCE.md. Bibliography/SOP remain later work. |
| Original sources and frozen Phase3/4 evidence unchanged | SUPPORTED | Independent SHA gate in logs/phase5_verification.json; only working DOCX and authorized docs/logs changed. |

## Phase 6 reference/claim resolution

| Claim | Current evidence/status | Action |
|---|---|---|
| Old source identities and duplicatebibliography |44records independentlyaudited;metadata corrections recorded |26finalusedentries;originalauditretained |
| NVDAprofitable/nonlinear claim attributed toGers;Malkielmischaracterization |UNSUPPORTED / QUALIFIED |CorrectedtoLSTMmechanism and qualifiedmarketframework;FischercontextnotNVDAproof |
| Allensemblesreducebias/variance;GRUguaranteedequivalence;XGBuniversaloverfitadvantage |UNSUPPORTEDuniversalwording |Conditionalmechanisms;canonicalprimarysources |
| MAEoutlierimmunity;MAPEuniversalbusinesscomparison/Myer |UNSUPPORTED |Linearvsquaredpenalties;MAPEzero/small-actualscope;unidentifiedsource removed |
| MuncharazARIMA/VAR;Oktaviani/He/Liuwrongscope |METADATA_CORRECTED / QUALIFIED |ETS/ARIMA;NVDAtopic-only;institutionalRF;POYtopic-only |
| NVIDIA4:1/10:1dates |SUPPORTEDbyofficialFAQs |Necessarycorporate-authorreferences added;vendorsemanticsstillUNKNOWN |
| FormalH0/H1headingobligation |Noexplicitmandatefound inlocalguide/SOP |Descriptivequestions/dugaanretained;genericmethodology andfive-chapterapprovalreviewpending |
| Format/all-page visualrelease |UNVERIFIED / BLOCKED |PHASE 6FAIL,nocandidate/manifest/commit;NOTsidang-ready |

Frozen Phase 3/4metrics,HPs,25features,60daywindows,1500flatdimensions andmatched465testdates unchanged. No newsignificancetest or experimentaloptimization.
