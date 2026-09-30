# Claim evidence matrix

Phase 2 updates apply to the working notebook only. Original manuscript/source claims below remain historical evidence; no DOCX was edited.

Cell indices are zero-based. P locators refer to logs/SKRIPSI_FINAL_v5_text.txt paragraphs, not rendered pages. Legacy numbers are source claims, not validated H+1 results.

| ID | Claim | Evidence | Status |
|---|---|---|---|
| C1 | Old models share one forecasting target | Old13–14 | Contradicted: neural next-row target versus exposed flat same-row target |
| C2 | Fixed defines future Close and difference | Fixed12 | Confirmed static |
| C3 | Fixed uses19 features | Fixed13 versus20 output | Code25; stored19 is stale |
| C4 | Fixed dates are perfectly aligned | Fixed14 | Structural intent; runtime date proof absent |
| C5 | Fixed is leakage-free | Fixed43/13 | Contradicted test stopping; inner scaling unresolved |
| C6 |6442 observations cover2015–2024 experiment | v5 P92/P102/P230/P575; CSV; HTML425–429 | Raw1999–2024 count6442; filtered EDA reports2430 |
| C7 | v5 features are consistent | P588/P670 |8 versus18; old code 19; Fixed 25 |
| C8 | Trees use flattened60-day windows | P567; old14 | Contradicted single-row tabular source |
| C9 | Tuner winners match manuscript search space | P555/P558 versus P598–P602 |100/50 units outside stated candidates |
| C10 | LSTM wins independent H+1 test | P618–P637/P645 | Legacy ranking only; no approved comparative evidence |
| C11 | LSTM RMSE26.9047/R2.3998 | P618–P637 | Reported legacy values; not reproduced |
| C12 | GRU RMSE33.6128/R2.0632 | P618–P637 | Reported legacy values; not reproduced |
| C13 | XGB40.2063/-.3403, RF40.1306/-.3353 (RMSE/R2) | P618–P637 | Reported legacy values; not primary forecast evidence |
| C14 | Only LSTM has positive R2 | P672 and GRU.0632 | Internally contradicted |
| C15 | H1 is significantly accepted | P663/P672 | No inspected paired inferential-test support |
| C16 | Flattening caused poor tree performance | P657 | Causal attribution unproven |
| C17 | Literature supports universal R2.5/.3 thresholds | P646 | Primary-source support unverified |
| C18 | Exactly476 valid test dates | Fixed65 hardcoded narrative | No date-manifest proof |
| C19 | DA implies useful profitable buy/sell signals | Fixed65; HTML2380 onward | No evaluated strategy/cost/risk evidence |
| C20 | Project is ready for defense | Fixed65 | Rejected; blockers open |
| C21 | Persistence forecasting skill established | No fresh predictions | Not evaluated |

Future evidence must link claims to run IDs, hashes, dates, predictions, canonical metrics and supporting primary references. Uncertainty and negative results stay visible.

## Phase 2 required evidence flags

| Claim class | Required status | Reason / future evidence |
|---|---|---|
| Old RMSE/MAE/MAPE/R2/DA, including C10–C14 | STALE — REQUIRE PHASE 3 RE-RUN | Old tasks/representations differ; no repaired four-model run exists |
| Old hyperparameters, including C9 | STALE — REQUIRE PHASE 3 RE-RUN | Preserve spaces, rerun selection on isolated pre-test data; no old winner approved |
| H1 acceptance/statistical significance, C15 | UNSUPPORTED UNTIL FORMAL TEST OR WORDING REVISION | Ranking/metric differences alone do not establish significance |
| Flattening “destructively destroys chronological structure,” C16 | OVERSTATED / REQUIRES REWRITE | Flattening removes the explicit recurrent tensor structure, but fixed lag positions remain encoded as separate tabular columns |
| Tree-failure explanations from old negative R2, C13/C16 | STALE — REQUIRE NEW EXPERIMENT | Old task/results cannot explain repaired H+1 performance |
| Working-copy equal target dates, C4/C18 | VERIFIED PREPARATION ONLY | Actual sample/date counts and representation equality in phase2_validation.json; model predictions pending |
| Working-copy test isolation, C5 | REPAIRED STATICALLY; RUNTIME PENDING | Internal validation/scalers and raw CV; no test-driven search/stopping dependency |
| Persistence reference, C21 | PHASE 2 LIGHTWEIGHT BASELINE ONLY | Same final target dates/evaluator; separate reference, not a fifth model family |
| Defense readiness, C20 | NOT SIDANG-READY | Fresh model evidence, manuscript/reference/SOP reconciliation remain pending |

No new comparative winner, improved model score, statistical acceptance or causal explanation is claimed. The observed baseline does not replace Phase 3 four-model evidence.
