# Experiment protocol foundation

This Phase 1 record adapts the Experiment Analysis template's purpose, hypothesis, design, success criteria, data quality, interpretation and decision log to chronological stock forecasting. It is not an executed experiment or authorization to train.

## Purpose and hypothesis

Compare LSTM, GRU, XGBoost and Random Forest against persistence for H+1 Close. Relative performance is unknown. No superiority, novelty or significance is established.

## Current methodology observed

Both notebooks filter 2015 onward, split chronologically80/20 and set SEQ_LEN60. Fixed has25 features, outer-train-fitted scalers, direct Close targets for neural models and difference targets for trees.

LSTM/GRU: Keras RandomSearch with 8 trials each, objective val_mae, one execution/trial; 50 search epochs/up to200 final epochs, batch64, validation_split=.1. EarlyStopping monitors val_loss/patience15/restores best weights; ReduceLROnPlateau factor.5/patience7. Calls do not explicitly pass shuffle=False. This does not change the chronological outer holdout.

XGBoost25/RF20 randomized candidates, TimeSeriesSplit(n_splits=5), neg_root_mean_squared_error, random_state42 and n_jobs=-1. XGBoost later overrides n_estimators500, with final test stopping/patience50. RF OOB R2 is on difference, not the chronological final price target. Search spaces remain in source, not run or changed.

## Pre-execution gates for a later phase

1. Approve the primary training formulation; keep Target_Diff exception visible until resolved.
2. Freeze exact origin/target dates and cutoffs. Check next-row label availability at each boundary and any necessary gap/embargo.
3. Fit preprocessing inside internal training folds, excluding validation/test from fitted statistics.
4. Use training-only chronological validation for tuning/stopping. Address legacy test reuse honestly.
5. Approve environment versions, seeds, repetitions and tuning resources before results; current budgets differ.
6. Validate source adjustment and after-close features. Assert identical prediction target dates without truncation.
7. Evaluate persistence with the same frozen functions and retain full-precision metrics.
8. Register any inferential method and thresholds before results; paired errors and serial dependence require justification.

## Future evidence

Each run requires source/data hashes, environment, target policy, features, date manifests/sample counts, preprocessing boundaries, hyperparameters, seeds, tuning/stopping provenance and output hashes. Save per-target-date predictions for all four models and baseline. Metrics and figures must link to them.

## Results and interpretation

No experiment was executed here. No baseline score, model ranking, new accuracy table or inferential result is produced. Phase 1 success is preservation and traceability with explicit blockers. Phase 2 NOT STARTED.
