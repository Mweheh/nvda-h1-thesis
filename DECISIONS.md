# Decision record

D1–D6 preserve the Phase 1 historical decisions. Effective Phase 2 decisions below supersede their pending implementation status without altering the frozen contract/source files.

## D1 Primary comparison contract

### Evidence

Explicit instruction freezes NVDA daily data, H+1 Close_(t+1), four models, shared test dates/functions, metrics and persistence baseline. Old cell 14 exposes same-row Close to flat models.
### Alternatives

Retain same-row regression; approve a common difference formulation; compare direct next-session Close.
### Decision

Freeze RESEARCH_CONTRACT.md exactly as instructed.
### Consequences

Legacy rankings do not establish primary forecasting performance. New results require new aligned evidence.
### Status

ACCEPTED — explicit user instruction; no implementation run.

## D2 Target_Diff

### Evidence

Fixed cells 12/42/45/50/51 define, learn and reconstruct a difference; neural models learn Target_Close.
### Alternatives

Direct Close for all four; separately approve a common difference target; investigate differences as secondary ablation.
### Decision

CURRENT FIXED IMPLEMENTATION / NOT YET APPROVED AS PRIMARY COMPARISON TARGET.
### Consequences

A later implementation decision is necessary before primary comparisons. No model code changes now.
### Status

PENDING primary comparison implementation approval.

## D3 Artifact ownership

### Evidence

Nine sources found; two exact candidates missing. User explicitly selects Fixed and v5 as copy parents.
### Alternatives

Move originals; choose v6 instead; copy only the named parents.
### Decision

Keep originals in root; create only working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb and working/SKRIPSI_MASTER_WORKING.docx from Fixed/v5.
### Consequences

Reserved source directories are empty except markers. Timestamped SOP ZIP is separately recorded. v6 is not silently promoted.
### Status

ACCEPTED; byte equality mandatory in Phase 1.

## D4 Stored outputs and manuscript claims

### Evidence

Fixed cell 20 stores 19-feature shape versus cell 13's25. Nonempty text-output lists match old notebook outputs; execution counts are null. v5 has conflicting counts and unverified significance.
### Alternatives

Accept legacy scores; delete outputs; preserve and label them stale.
### Decision

Preserve bytes and quarantine claims through CLAIM_EVIDENCE_MATRIX.md.
### Consequences

No winner, significance or readiness claim. Output inheritance is supported; exact copying history is unknown.
### Status

ACCEPTED evidence policy; new results PENDING.

## D5 Final holdout and internal validation

### Evidence

Fixed cell 43 uses final test in early-stopping eval_set. Cell13 fits scalers before inner validation/CV. Trees use TimeSeriesSplit with 5 folds; neural models validation_split=.1.
### Alternatives

Retain test-driven stopping; use chronological training-only validation with fold-local fitting; separately justify a prospective unseen holdout.
### Decision

Freeze bans on final-test selection/stopping and record current violations. Defer exact boundaries and implementation.
### Consequences

Current test is not independent of stopping. Previously viewed test data cannot become blind by relabeling.
### Status

RULE ACCEPTED; repair/design PENDING.

## D6 Tooling and scope

### Evidence

Requested outputs are fifteen Markdown documents plus a byte-identical v5 copy. Experiment Analysis retained DOCX was read for structure. General grill-me interview workflow conflicts with an already explicit execution scope.
### Alternatives

Author extra DOCX/edit models; stop for a full interview; record unresolved questions and finish the requested freeze.
### Decision

Adapt template purpose/hypothesis/design/evidence/limitations/decision sections into Markdown; record the decision frontier in SIDANG_QA.md. Use Graphify as limited navigation evidence.
### Consequences

No extra DOCX, new model run, implied Phase 2 or mandatory interview approval. Initial inspection found no existing Git history.
### Status

ACCEPTED — explicit phase scope overrides general skill workflow.

## D7 Common primary target

### Evidence

User Phase 2 contract requires direct Close_(t+1); Fixed trees used Target_Diff.

### Alternatives

Keep mixed targets; approve difference for all; direct future Close for all.

### Decision

All four primary models learn the same canonical Target_Close. Target_Diff is diagnostic-only.

### Consequences

Prior rankings/hyperparameters cannot be reused; no DOCX edits.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D8 Common information and flattened tree representation

### Evidence

Fixed trees used only one row; user requires the same canonical 60x25 input information.

### Alternatives

Single row; add tree-only features; flatten the same full window.

### Decision

Build one sample window t-59..t, then flatten raw windows to 1500 fixed lag-position columns for XGBoost/RF.

### Consequences

Raw information is identical; explicit recurrent structure differs. Existing search spaces preserved; larger runtime belongs to Phase 3.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D9 Chronological sample and internal splits

### Evidence

Row-first splitting/warm-up can give incompatible sample cohorts; validation scalers previously saw validation statistics.

### Alternatives

Keep row-first splitting; purge every overlap; sample-first 80/20 and explicit chronological internal 90/10.

### Decision

Construct complete canonical samples before 80/20. Internal validation is last 10% of pre-test; fit selection scalers on internal train only.

### Consequences

Actual dates/counts asserted. Historical overlap is legal; last training target must be <= first evaluation origin after close. TimeSeriesSplit5 gap0 retained, fold boundaries checked.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D10 Remove final test from selection/stopping

### Evidence

Fixed XGB uses final test eval_set and forced 500 trees; DL preprocessing precedes validation.

### Alternatives

Test-driven stopping; complex nested CV; simple isolated selection plus fixed final refit.

### Decision

XGB retains CV-selected n_estimators without eval_set/early stopping. Neural HP/duration use internal validation; fresh pre-test refit uses fixed duration, no test-driven callbacks.

### Consequences

Final refit is prepared but unexecuted. Original spaces/budgets retained; historical test exposure remains disclosed.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D11 Persistence and directional accuracy

### Evidence

User requires reference p=Close_t and origin-relative sign comparison on identical final dates.

### Alternatives

No reference; fifth title model; separate REFERENCE BASELINE using common evaluator.

### Decision

Store persistence separately; DA compares sign(actual-Close_t) to sign(predicted-Close_t).

### Consequences

Baseline computed without training; ties count only when signs match. No assumption that persistence DA is 50%.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D12 Results, stale cache and seeds

### Evidence

Append-only state can duplicate GRU; source stores old feature shapes/scores and ungrounded readiness text.

### Alternatives

Keep cache; refactor whole notebook; idempotent model replacement and clear execution state.

### Decision

Exactly four permitted primary names, separate baseline, alignment assertions; clear all outputs/counts and hardcoded old score claims; central SEED42 and supported helpers.

### Consequences

No model evidence displayed until Phase 3; full-precision metrics retained, deterministic missing cell IDs satisfy nbformat. Best-effort reproducibility only.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D13 Validation and immutable input loading

### Evidence

Original fallback could download/write source CSV; source integrity and causal-feature gate required.

### Alternatives

Retain mutable download fallback; silently substitute data; hash-checked local-only CSV read.

### Decision

Frozen source read with SHA check; execute exact preprocessing/sample/scaler/evaluator cells only and static-compile the rest; prefix-causality and immutable hashes checked.

### Consequences

No source/DOCX changes. Temporary lightweight validation dependencies are provisional; Phase 3 must freeze framework environment.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D14 Stop Phase 3 at missing dependency gate

### Evidence

Clean Phase 2 checkpoint, expected hashes and 99-check revalidation passed. Default Python 3.14.7 lacks TensorFlow, Keras, KerasTuner, XGBoost and other notebook dependencies. No complete training environment was found among registered interpreter/tool locations inspected. Exact import failures and available versions are in results/environment.json.

### Alternatives

Install guessed replacement versions; reinterpret the training environment; perform partial model runs; stop and preserve exact preflight evidence.

### Decision

Follow the explicit Section D stop rule: PHASE 3 FAIL. Do not install/upgrade/downgrade, select guessed versions, change research code, train partial models or create a claimed PASS commit.

### Consequences

All canonical model selection, model fits, final predictions, model metrics and freeze artifacts remain absent. Existing source/canonical notebook/Phase 2 evidence are preserved. Environment and failure evidence remain uncommitted. A functioning compatible runtime is required to resume the same frozen protocol.

### Status

FAIL — dependency readiness. Phase 4 NOT STARTED. No scientific performance conclusion.
