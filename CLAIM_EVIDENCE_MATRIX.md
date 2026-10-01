# Claim evidence matrix

Canonical quantitative evidence is the completed Phase 3 experiment. Original manuscript/source claims remain unchanged historical text. P locators refer to logs/SKRIPSI_FINAL_v5_text.txt, not rendered pages. The old numerical placeholders below are superseded by actual artifact references; this is not a DOCX revision.

| ID | Major claim / current finding | Frozen evidence and manuscript locator | Status |
|---|---|---|---|
| C1 | Old notebook families shared one target | Original notebooks, Phase 1 logs; repaired source now distinct from originals | STALE / contradicted historical implementation |
| C2 | Current forecast is after-close H+1 Close_(t+1) | phase3_model_selection_freeze.json; run_manifest.json; executed cell12 | SUPPORTED |
| C3 | Current ordered feature count is 25 | freeze feature_columns; executed cells13/14; v5 P588/P670 old8/18 | SUPPORTED; old counts REQUIRES REWRITE |
| C4 | Four models share 465 target dates, 2022-10-21..2024-08-28 | predictions_final.csv; phase3_local_final_verification.json | SUPPORTED |
| C5 | Final test absent from model selection/stopping | Exact canonical fit/search calls, executed events/checkpoints, freeze before inference; legacy exposure disclosed | SUPPORTED WITH QUALIFICATION |
| C6 | 6442 rows all belong to 2015..2024 research period | v5 P92/P102/P230/P575; run counts: raw6442(1999..2024), filtered2430, engineered2380, samples2321 | REQUIRES REWRITE |
| C7 | Model families share the same information | Executed cells13/14; 60x25 canonical windows, raw flattened1500 trees; XGB model num_feature | SUPPORTED WITH QUALIFICATION: representation/scaling and search budgets differ |
| C8 | Old tree code used full flattened windows | v5 P567 versus old source; current source does, old source did not | STALE; describe current experiment |
| C9 | Old HPs are the canonical selected values | v5 P555/P558/P598..602 versus hyperparameters_final.json/checkpoints/trials/CV | STALE; actual frozen HP evidence replaces placeholders |
| C10 | LSTM is best under this contract | v5 P618..637/P645/P672 versus metrics_final.csv: GRU best primary error/R2, RF best primary DA | REQUIRES REWRITE |
| C11 | LSTM RMSE26.9047, R2.3998 | Old v5 values versus actual Phase3 RMSE36.751169942166783, R2-0.13485835530015611 | STALE; metrics_final.csv canonical |
| C12 | GRU RMSE33.6128, R2.0632 | Old v5 versus actual RMSE32.969095097845752, R2.086700172003245202 | STALE; metrics_final.csv canonical |
| C13 | Old tree negative-R2 values/explanation | Old v5 P618..637/P656 versus actual XGB RMSE43.169711987919094/R2-0.56587692317170823; RF43.109409457460195/-0.56150532161182487 | STALE numerical evidence; old cause UNSUPPORTED |
| C14 | Only LSTM has positive R2 | v5 P672 versus actual GRU positive, LSTM/XGB/RF negative | REQUIRES REWRITE |
| C15 | H1/statistical superiority accepted | v5 P244..246/P672; no prespecified formal test in frozen protocol | UNSUPPORTED; differences alone are not significance |
| C16 | Flattening destructively destroys chronology and causes failure | v5 P657; fixed lag identity persists in1500 columns, recurrent dimension differs | REQUIRES REWRITE; causation UNSUPPORTED |
| C17 | Universal R2 thresholds justify success | v5 P646; no inspected primary support | REQUIRES EXTERNAL SOURCE; avoid arbitrary thresholds |
| C18 | Exactly476 final samples | Historical narrative versus actual465 aligned rows | STALE; REQUIRES REWRITE |
| C19 | DA/highR2 proves profitable investment signals | v5/guide claims; no strategy/cost/risk evidence in frozen artifacts | UNSUPPORTED |
| C20 | Defense ready/manuscript synchronized | DOCX unchanged; audit/manuscript/reference/SOP work remains | UNSUPPORTED; NOT sidang-ready |
| C21 | Persistence reference context | baseline_metrics.csv/predictions_final.csv: RMSE2.2456766405558195, R2.99576265559352262, DA.21505376344086022 | SUPPORTED WITH QUALIFICATION; reference-only, not fifth title model |
| C22 | Current price history exceeds800 per share | v5 P576; CSV representation audit required | REQUIRES REWRITE / DATA AUDIT PENDING |
| C23 | Deep Learning universally/significantly beats ensembles | v5 P92/P672; lower primary error in this cohort is observable, universal/significant conclusion unsupported | SUPPORTED WITH QUALIFICATION only for descriptive heldout error ordering |

Full primary metric and selected-HP tables are in PROJECT_STATE.md/EVALUATION.md and frozen CSV/JSON files. Every quantitative claim uses Phase 3 artifacts, not legacy cached scores. Phase 4 will complete the scientific interpretation and classification, without changing predictions, hypothesis wording or DOCX.
