# Phase 3R-A operational runtime research

Date: 2026-10-01 (Asia/Jakarta). Scope: operational packaging only; no installation, training, final-test model prediction, source edits, or methodology changes were performed for this note. The Phase 3 failure provenance checkpoint is `614bed7e661d98be06edf7d8d1286bdd64e26a3f`.

## Bootstrap and hardware

Probe the actual Python interpreter, platform, pip version and every notebook import first. Distribution/import names differ: `scikit-learn` / `sklearn`, `keras-tuner` / `keras_tuner`. Canonical cells also import `seaborn`, so the bootstrap must include it despite its omission from the minimum list. Google Colab imports are hosted-runtime dependencies, not packages to install into Windows Python.

Install only packages with a recorded missing/import-incompatibility failure, using the runtime's `sys.executable -m pip`. Ordinary pip installation retains an already-satisfied installed version; default resolution selects stable compatible releases. Avoid global `--upgrade`, `--force-reinstall`, `--ignore-installed`, or `--ignore-requires-python`. If an installed package cannot import, an ordinary install may merely report it satisfied; record the concrete failure, attempt a targeted supported repair only, then stop if imports remain broken. Capture the install report and exact resolved environment rather than declaring a guessed lock. Recheck imports in a fresh process after installation; restart the notebook runtime when loaded modules differ from the resolved versions. These are operational safeguards, not a claim that this unexecuted package is runtime-compatible. [pip install](https://pip.pypa.io/en/stable/cli/pip_install/).

GPU availability and lifetime are not guaranteed; Colab virtual machines can disappear after inactivity or at their enforced lifetime. Record the actual accelerator instead of naming an assumed GPU. Persist checkpoints and offer a manual archive download; local `/content` storage alone does not survive VM deletion. A CPU-only import/preflight run is allowed, but expensive execution needs the explicit CPU opt-in required by the user. GPU absence is an operational gate, not a scientific invalidity. [Google Colab FAQ](https://research.google.com/colaboratory/faq.html).

Use `tf.config.list_physical_devices('GPU')` for devices and `tf.config.experimental.get_device_details(device)` for actual runtime device details where available. `tf.sysconfig.get_build_info()` describes the TensorFlow build, which is distinct from the hardware currently exposed to this runtime. Record both separately and tolerate unavailable optional detail fields. [TensorFlow device details](https://www.tensorflow.org/api_docs/python/tf/config/experimental/get_device_details).

## Canonical orchestration seams (zero-based notebook cells)

Read-only inspection of the frozen notebook identifies these exact seams:

- Cells 4, 6, 12-15 contain local CSV loading, preprocessing, feature engineering, canonical aligned samples/scalers, and evaluator/persistence setup. Cell 15 already computes the disclosed reference-baseline metrics. It does not train a primary model.
- LSTM: cell 20 imports; cell 21 builder/tuner; cell 22 search; cell 23 selects HP and epochs, then prepares final preprocessing and fits a fresh model; cell 25 predicts/evaluates.
- GRU: cell 30 imports; cell 32 builder/tuner/search; cell 33 selects HP and epochs, then prepares final preprocessing and fits a fresh model; cell 36 predicts/evaluates.
- XGBoost: cell 40 imports; cell 42 randomized search; cell 43 final fit; cell 45 predicts/evaluates.
- Random Forest: cell 48 imports; cell 50 randomized search; cell 51 final fit followed by prediction/evaluation.

The clean operational split of cells 23/33 is immediately before the assignment calling `prepare_final_dl_data()`. The clean split of cell 51 is immediately before the assignment calling `rf_model.predict(X_test_flat)`. Retain original AST statements in their original internal order; checkpoint selection from all four models, create and hash the freeze, then allow final-fit/inference stages. An execution transcript should identify canonical cell and segment provenance rather than imply the untouched canonical notebook was run in its original interleaved order. This is a local source observation and packaging recommendation, not a change to scientific logic.

Do not blindly execute the canonical installation cell or its automatic Colab download cell. Use the narrow bootstrap and explicit manual transfer contract instead. Run scientific statements directly from the verified canonical source; no duplicated sample building or rewritten model search spaces.

## Tuner/search checkpoints and fresh final fits

`RandomSearch(overwrite=True, seed=SEED, directory=..., project_name=...)` starts fresh search state; `overwrite=False` can resume existing state. Preserve canonical `overwrite=True`. Give a new unexposed experiment a clean working area and preserve its tuner directories as evidence. Reuse must not silently import prior trials from unrelated inputs/environment. This package should fail closed rather than invent a tuner-resume path that changes the frozen canonical constructor. [KerasTuner getting started](https://keras.io/guides/keras_tuner/getting_started/), [RandomSearch API](https://keras.io/keras_tuner/api/tuners/random/).

Save trial tables and selected HPs immediately after their searches, internal duration-selection histories/epochs after their fits, and CV result tables immediately after `RandomizedSearchCV.fit()`. For resumable completed stages, bind checkpoints to exact source/input/environment hashes and verify selected parameters against the freeze; partial search state alone is not a completed four-model selection. Canonical randomized searches have the normal best-estimator refit behavior; it is pre-test-only, and does not constitute final-test exposure. Avoid treating an interrupted fit as a completed artifact. These are orchestration recommendations derived from the inspected source.

## Model persistence and interruption policy

Save LSTM/GRU as `.keras` files. This format includes architecture, weights, and optimizer state; validate reload in the same resolved environment. Also save each final feature/target scaler separately, since they are not part of the neural model. [Keras whole-model saving/loading](https://keras.io/api/models/model_saving_apis/model_saving_and_loading/).

Save XGBoost with `save_model('XGBoost.json')` or `.ubj` and its selected HP/configuration JSON separately. Native model IO is intended for model storage; pickle-like memory snapshots are not a stable long-term substitute, and the native model is not a complete record of all training parameters. [XGBoost model IO](https://xgboost.readthedocs.io/en/stable/tutorials/saving_model.html).

Joblib can persist RF and scalers, but loading requires a trusted artifact and the same package versions; cross-version scikit-learn loading is unsupported. The local importer can verify artifact hashes and recompute metrics without deserializing executable model objects. [scikit-learn persistence](https://scikit-learn.org/stable/model_persistence.html).

Write operational JSON checkpoints through a temporary file and atomic replacement where practical. Before the first four-model test inference, require all four frozen configurations, a verified freeze hash, exact 465 unique aligned target dates, and verified scientific code/input hashes. Record an inference-start state before prediction so an interruption cannot erase exposure merely because the final marker was not yet written. Write predictions immediately, then the required `FINAL_TEST_EXPOSED.json` with prediction/freeze hashes. The user-required marker is post-prediction; an additional pre-inference state closes that interruption gap.

After exposure, only verified artifact completion/export may continue. Do not rerun searches, choose new epochs or parameters, or restart an unexposed experiment in the same root. If a crash occurs after inference begins but before complete predictions/checkpoints exist, preserve the evidence and report incomplete execution; missing artifacts must never become a fabricated PASS. Operational resume means completing the same frozen run, not scientific retuning. These guards follow the attached Phase 3R-A requirements and are explicitly recommendations, not claims of executed training.
