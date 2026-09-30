# Phase 2 API evidence

Checked 2026-10-01. Scope: official documentation only; no model imports, tuning, training, or final fits. API evidence does not establish installed-version compatibility. Phase 3 must freeze the environment.

## Seeds

`tf.keras.utils.set_random_seed(SEED)` sets Python, NumPy, and TensorFlow seeds. Nondeterministic operations and distributed execution limit repeatability; seed use is best-effort and does not establish cross-hardware bitwise identity. [TensorFlow seed API](https://www.tensorflow.org/api_docs/python/tf/keras/utils/set_random_seed)

`keras_tuner.RandomSearch` accepts an integer `seed`; use centralized `SEED = 42`. [RandomSearch API](https://keras.io/keras_tuner/api/tuners/random/)

Implementation inference: use a new tuner project identifier and avoid loading old trials for the previous target/representation. A seed does not invalidate stored trial state.

## Internal validation and duration

`Model.fit` accepts explicit `validation_data=(X_val, y_val)` and excludes validation samples from training. With NumPy inputs, `shuffle=False` prevents epoch-level training shuffle; chronological indexes define validation membership before fitting. [Keras fit API](https://keras.io/api/models/model_training_apis/)

`EarlyStopping(monitor='val_loss', restore_best_weights=True)` monitors the provided validation metric and can restore its best weights. [EarlyStopping API](https://keras.io/api/callbacks/early_stopping/)

Protocol inference: choose hyperparameters using internal training/validation, train a fresh selected architecture on that internal split, and record the one-based minimum-validation-loss epoch. Phase 3 can instantiate a fresh model, refit preprocessing on pre-test samples only, and train for that fixed duration without test validation, early stopping, or test-driven learning-rate monitoring. Prepare code only in Phase 2. Document optimizer/schedule behavior; do not select it from final-test performance.

## Train-only scaling

`MinMaxScaler.fit` learns feature minima/maxima; `transform` applies the learned transformation. Unseen values can fall outside the training feature range. [MinMaxScaler API](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.MinMaxScaler.html)

Learn preprocessing on training data and apply it to held-out data. Fitting preprocessing on held-out data leaks information. [Scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html)

Application inference: during neural selection fit feature scaling on internal-training windows reshaped to rows by 25 features, and target scaling on internal-training Close_(t+1) only. Shared historical rows do not introduce future observations. Transform internal validation with those fitted scalers. Tree CV uses raw canonical windows. Never pass final test to scaler fit or fit_transform; do not refit or clip merely because held-out values exceed [0,1].

## TimeSeriesSplit and label availability

`TimeSeriesSplit(n_splits=5)` uses expanding training followed by held-out folds. `gap` excludes samples at the training end and defaults to zero. Equal sample spacing is needed for equal-duration fold comparisons. [TimeSeriesSplit API](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)

Boundary inference from the frozen after-close H+1 contract: the last training target date can equal the first validation origin date. That Close is known after the origin closes, before issuing its forecast. Thus gap=0 does not inherently leak future labels here. Assert last_train_target_date <= first_validation_origin_date for tree folds and neural internal validation; equality is permitted. Also require strictly ordered disjoint train/validation target dates. Shared 60-day historical windows alone do not require a 60-sample purge. This establishes information availability, not independent errors or significance.

Trading days have regular row spacing but varying calendar spacing. Interpret horizons/fold lengths in trading observations; do not claim equal calendar durations without checking.

## Acceptance implications

- Final-test arrays may enter transform with pre-test-fitted scalers, prediction, aligned evaluation, and export/plots; never tuning or fit arguments.
- Assert training-label availability at the next held-out origin rather than imposing an unexplained gap.
- These API checks establish no accuracy, statistical significance, installed-version compatibility, or sidang readiness.
