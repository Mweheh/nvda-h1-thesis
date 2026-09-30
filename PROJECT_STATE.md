# Project state

**Phase 1 PASS and frozen** at c728f88b25cf2139b76dd5d2d503cf322286da01.
**Phase 2 PASS: surgical notebook repair and lightweight verification only.**
**Phase 3 NOT STARTED. NOT sidang-ready.**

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
