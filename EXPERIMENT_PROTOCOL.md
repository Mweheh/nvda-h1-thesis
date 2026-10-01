# Experiment protocol

Phase 1 contract is unchanged. Phase 2 implements the H+1 pipeline; completed Phase 3 execution and acceptance are documented below. Earlier preflight/package sections are historical.

## Canonical forecasting task

After trading day t closes, predict recorded Close_(t+1), where t+1 is the next observed trading row. Inputs are the original ordered 25 FEATURE_COLS for t-59 through t inclusive. Target_Close and Target_Date are shifted future labels and never features. Close_t is legal after-close information. Target_Diff remains DIAGNOSTIC / NOT USED AS PRIMARY COMPARISON TARGET.

Build the entire finite canonical sample set first. Split samples chronologically using floor(0.80*n): first 1856 pre-test, last 465 final test. No shuffle of membership. Shared test target dates are 2022-10-21 through 2024-08-28. Evaluation is rolling H+1: each origin may use its already observed current and historical prices; this is not a single-origin multistep forecast.

LSTM/GRU use the same 60x25 window as a recurrent tensor; XGBoost/RF reshape that exact raw window into 1500 lag-position columns. Scaling changes numeric representation, not information availability.

## Selection and final fitting prepared for Phase 3

1. Inside pre-test, chronological floor(0.90*n_pretest) gives 1670 internal-fit samples and 186 validation samples. Neural selection feature/target MinMax scalers fit only internal-fit inputs/targets. Explicit validation_data, shuffle=False; no random validation membership.
2. Retain each neural RandomSearch budget: 8 trials, val_mae, one execution/trial, 50 trial epochs, batch 64, original architecture spaces. EarlyStopping(val_loss, patience 15) and ReduceLROnPlateau(factor .5, patience 7) see only internal validation.
3. With best hyperparameters, a fresh internal model selects duration from the minimum finite internal val_loss across at most 200 epochs. Keep this history separate from final history.
4. Once hyperparameters/duration are fixed, fresh feature/target scalers fit all pre-test samples, a fresh seeded model fits for that fixed duration on pre-test only. Final fit has no validation, stopping or learning-rate callback driven by final test. The original selected initial learning rate is used for the fresh fixed-duration refit. Final-test features are transformed using pre-test statistics and predicted only after training.
5. Trees use unscaled flattened pre-test windows, TimeSeriesSplit(n_splits=5), original XGBoost 25/RF 20 randomized candidates and negative RMSE scoring. Existing spaces remain unchanged. Final XGBoost retains CV-selected n_estimators; no forced 500, eval_set or early_stopping_rounds. RF final fit uses the selected parameters; OOB is a bootstrap diagnostic, not chronological selection evidence.
6. At each split/fold, last training target must precede first validation/test target, and be no later than first validation/test origin. Equality with the origin is legal after that day has closed. Preserve default gap=0; shared historical windows alone do not require a 60-sample purge. Fold label-availability assertions are executed during lightweight verification.
7. Predict the same final target dates for all four models and persistence. Apply the same unrounded price-unit evaluator; save origin/target dates, Close_t, actual and predicted next Close. Never truncate mismatched arrays.

RUN_PHASE3=False and assertions prevent training by default. Exact Phase 3 versions will be frozen before a clean execution. SEED=42 is applied to Python, NumPy, TensorFlow/Keras, tuners, estimators and searches where supported; no cross-hardware bitwise determinism claim.

## Evidence and limits

logs/phase2_validation.json records actual preprocessing/scalers/sample/split assertions and persistence only. No trained primary predictions, selected parameters, rankings or inferential results exist. Historical test exposure remains disclosed. Existing differing search budgets are retained rather than redesigned into nested CV.

Primary API reasoning is recorded in logs/phase2_api_research.md. Phase 3 must record environment/data/code hashes, run IDs, date manifests, selection histories, locked parameters/durations, final predictions and artifact hashes. Formal inferential claims need a justified method accounting for paired, serially dependent errors, or wording revision.

## Phase 3 preflight attempt

Preconditions and independent count/date/shape revalidation passed. Execution stopped at the required-library gate: no complete functioning model environment was found. Selection/training and canonical final-test evaluation did not begin. No architecture, feature, target, hyperparameter, epoch, search-space or evaluator change occurred.

The unchanged Phase 2 validator was executed in memory with its report destination redirected to temporary storage, preserving logs/phase2_validation.json byte-for-byte. Its already-exposed persistence calculation was repeated solely because revalidation was explicitly required. logs/phase3_preparation_validation.json labels this separately from canonical experiment evidence.

results/requirements_frozen.txt is a failed-preflight inventory of actual existing versions, not a selected replacement environment or full training lock. No model-selection freeze or canonical results were fabricated. Failure evidence is in logs/phase3_failure.json; Phase 4 is not started.

## Phase 3R-A execution and evidence transfer

Failure evidence is preserved separately in commit 614bed7e661d98be06edf7d8d1286bdd64e26a3f. The recovery commit prepares execution, not a completed experiment. Canonical training runtime is Colab; local Windows is not canonical. No scientific protocol change, model training or final-test model inference occurred here. Phase 3 remains incomplete; Phase 4 not started.

Use colab/PHASE3_COLAB_RUNNER.ipynb and the SHA-bound colab/phase3_input_bundle.zip. It contains only canonical notebook, frozen CSV, Phase 2 evidence, two execution/verification helpers and its manifest. The runtime probes imports before installation, upgrades only still-incompatible packages after missing dependencies are repaired, records resolved versions/actual hardware and stops on unsupported imports. Restart after any installation before proceeding. GPU is preferred but not required for validity; CPU training requires intentional user acceptance.

First verify inputs and canonical preparation/counts. Then run original LSTM, GRU, XGBoost and RF model selection in the pre-test region. Export trials/CV histories immediately; each completed checkpoint binds source/input hashes, Python/library versions, hardware and seed. Save all selected parameters/durations and environment/boundaries to logs/phase3_model_selection_freeze.json with the declaration NO FINAL-TEST METRICS HAVE BEEN USED FOR MODEL SELECTION, and save its SHA-256 before final evaluation. This declaration concerns primary four-model metrics; disclose historical test exposure and the already-evaluated persistence baseline.

Refit the four frozen configurations using canonical pre-test code, persist native models/scalers and verify artifact loading. Before a single canonical final inference, validate freeze/inventory and 465 aligned target dates and create INFERENCE_STARTED. Immediately export predictions, then FINAL_TEST_EXPOSED with timestamp and freeze/model/prediction hashes. Both markers prevent selection/configuration changes. A completed exposed run may only verify/export; an interrupted inference cannot automatically restart. Completed operational resume is not scientific retuning.

Write persistent evidence under /content/phase3_output/. A complete bundle requires exactly four primary metric rows and a separate Persistence REFERENCE BASELINE, 465 predictions, selection evidence, model/scaler artifacts, environment/version inventory, executed canonical notebook and hash manifest. The exporter independently verifies evidence before printing PASS and the ZIP hash. INCOMPLETE/FAIL checkpoint packages cannot be imported as final evidence.

Manually download /content/phase3_output_bundle.zip to E:/Thesis/phase3_output_bundle.zip, then run the stdlib-only importer described in the Colab README. It validates the ZIP, frozen inputs, manifest, chronological freeze/exposure, exact dates/actual prices, required evidence and independently recomputed primary/persistence metrics before importing into results/logs. It does not load pickle/model artifacts or create a Phase 3 PASS commit. Valid imported evidence still requires the separately authorized full experiment gate.

## Completed Phase 3 execution and local acceptance

The manual Colab execution completed the existing scientific protocol. Frozen selected configuration:

- LSTM: {"dense_units": 32, "dropout": 0.30000000000000004, "learning_rate": 0.0003069273045576997, "units_1": 96, "units_2": 16}; selected epoch 33
- GRU: {"dense_units": 32, "dropout": 0.2, "learning_rate": 0.0005509513888645584, "units_1": 32, "units_2": 112}; selected epoch 5
- XGBoost: {"colsample_bytree": 0.6, "gamma": 0, "learning_rate": 0.1, "max_depth": 4, "min_child_weight": 1, "n_estimators": 100, "subsample": 0.8}
- Random Forest: {"max_depth": 20, "max_features": 0.7, "min_samples_leaf": 1, "min_samples_split": 2, "n_estimators": 300}

The actual selection freeze at 2026-10-01T15:02:35.652333+00:00 precedes inference at 2026-10-01T15:09:51.645688+00:00 and exposure at 2026-10-01T15:09:52.645701+00:00. Selection checkpoint payloads equal frozen parameters; final histories contain exactly 33 LSTM and 5 GRU epochs. Final-model checkpoint hashes bind the same freeze, and all scientific execution events finish before exposure. No scientific retuning was found after exposure; only verification/package work follows.

All four models use the same 465 actuals/dates; persistence remains reference-only. Independently recomputed primary/baseline metrics agree with stored full-precision CSV values. Results are accepted without optimizing poor scores. Local finalization performs no model inference or training and leaves the frozen protocol unchanged. Phase 4 begins after the official PASS commit as analysis only; DOCX revision and Phase 5 are outside this task.
