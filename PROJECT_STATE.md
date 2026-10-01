# Project state

**Phase 1 PASS and frozen** at c728f88b25cf2139b76dd5d2d503cf322286da01.
**Phase 2 PASS: surgical notebook repair and lightweight verification only.**
**Phase 3 FAIL at local environment preflight. Model selection/training NOT STARTED.**
**Phase 3R-A PASS for Colab package preparation; verification is recorded in logs/phase3ra_verification.json.**
**Canonical final metrics NOT FROZEN. Phase 4 NOT STARTED. NOT sidang-ready.**

Phase 2 changed only the authorized working notebook, nine permitted documents, and verification/research evidence under logs/. No model training/tuning, DOCX edit, source edit, title change, or new model family occurred.

The preparation run produced 2321 canonical samples with 25 features and 60 trading days per window: 1856 pre-test and 465 final-test samples. Training targets: 2015-06-10 through 2022-10-20; test targets: 2022-10-21 through 2024-08-28. See logs/phase2_validation.json for actual stages, arrays, dates, causal checks and hashes. Persistence alone was evaluated as a reference baseline; primary-model results remain empty.

## Remaining blockers

- Fresh four-model training, tuning, predictions, metrics, selected hyperparameters, timing and figures require Phase 3. Prepared final-fit code is unexecuted; TensorFlow/KerasTuner/XGBoost runtime compatibility remains to be verified in its frozen environment.
- Old metrics, hyperparameters, rankings and tree-failure explanations are stale. The DOCX remains unchanged and requires a separately authorized evidence-based revision.
- H1/statistical significance remains unsupported until a formal justified test or wording revision. No model has been forced to win.
- SEED=42 is best-effort. Phase 3 must freeze library/hardware versions, run provenance, environment and resource policy; existing unequal search budgets are preserved and must be reported.
- Historical final-test exposure cannot be undone by removing code dependencies. The clean rerun uses the repaired holdout; disclose legacy exposure and avoid calling it a previously unseen blind test.
- CSV vendor, stock-split/dividend adjustment conventions and exchange-calendar accuracy remain unverified. Fixed-session date normalization preserves recorded session dates, not calendar certification.
- References, manuscript consistency, SOP compliance and visual review remain unresolved. Exact files semua_gambar_skripsi.zip and SOP Jur TI.zip remain absent; the timestamped SOP archive is separately recorded.
- Graphify coverage remains limited to the existing HTML/reference graph; no graph rebuild or frozen source conversion was done.

The Phase 2 gate proves preparation/alignment and static selection isolation, not forecasting performance or defense readiness.

## Phase 3 attempt: environment failure

Initial repository was clean at b64add3be2551da389db623a21ed37ecd872c14b. Notebook/Fixed/CSV hashes and nbformat validation passed. Mandatory Phase 2 revalidation passed all 99 checks; every prescribed count/date/shape matched, including internal 1670/186 samples. All nine originals and the working DOCX remain unchanged.

Default Python is C:/Python314/python.exe, version 3.14.7 on Windows 10. Required TensorFlow/Keras/KerasTuner/XGBoost and other runtime libraries are missing. Bounded inspection of other registered uv/tool environments found no complete model runtime. The existing temporary Phase 2 preprocessing sidecar was reused only for revalidation; it lacks the model frameworks.

Hardware: AMD A4-9120e, two CPU cores, approximately 11.46 GiB RAM, AMD Radeon R3 graphics; no nvidia-smi. CPU-only hardware is not the failure reason. No packages were installed, upgraded, downgraded or assigned guessed versions.

Stopped at Section D as instructed. No tuner/CV search, model fit, primary prediction, canonical metric file, selection freeze, trained model, or PASS commit was produced. The mandatory validator repeated the already-exposed Phase 2 persistence reference calculation only. No post-test retuning occurred. Stale model/hyperparameter/significance placeholders remain unresolved.

See results/environment.json, results/requirements_frozen.txt and logs/phase3_failure.json. The requirements file is explicitly a partial preflight inventory, not a usable or approved full training lock. Failure evidence is preserved in commit 614bed7e661d98be06edf7d8d1286bdd64e26a3f, subject Record Phase 3 environment preflight failure. Phase 1/2 commits are unchanged. The canonical training strategy is now Google Colab; local Windows CPU/Python is not the canonical training environment.

## Phase 3R-A recovery package

Only operational execution/transfer code, input copies, verification evidence and the five authorized documents changed. The canonical Phase 2 notebook, all nine original sources, working manuscript, target, features, window, splits and search spaces remain unchanged. No local TensorFlow/training dependencies were installed. Colab was not opened or executed for training in this task.

The runner executes exact canonical notebook statements, with selection separated from fixed final fits and final inference. It probes actual Colab Python/packages/hardware, repairs only missing or demonstrably incompatible imports, and records resolved versions. GPU model is detected, not assumed; CPU training requires explicit ACCEPT CPU. Completed, context-bound checkpoints support operational resume; partial inference prevents a new inference/selection attempt. Freeze validation precedes inference, and exposure markers forbid retuning.

All 99 preparation checks and 18 synthetic package/import/guard checks passed. The latter use temporary artificial evidence, not model performance. Final package checks cover syntax, notebook schema, copies/manifests, ZIP contents, immutable hashes, scope and whitespace. Canonical Colab framework execution, full searches/refits, artifacts and four-model final evaluation remain unverified and incomplete. No primary prediction or model metric was generated. The repeated persistence calculation is disclosed as an already-exposed reference baseline.

Manual next step: follow colab/README_PHASE3_COLAB.md, open the runner in Colab, upload the input ZIP and run environment/preparation cells first. Full training is a later user execution, outside Phase 3R-A. Phase 4 NOT STARTED; NOT sidang-ready.
