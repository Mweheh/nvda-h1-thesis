# Project state

State: **Phase 1 — Foundation and evidence freeze**. Date: 2026-10-01, Asia/Jakarta. **NOT sidang-ready. Phase 2 NOT STARTED.**

Completed scope: exact source inventory, original byte preservation, two authorized working copies, SHA-256 manifest, static notebook audit, v5 text evidence review, local reference audit and foundation documents. No training, hyperparameter search, model repair or original-source edit.

## Research blockers

- B1: Old flat XGBoost/RF predict same-row Close while Close is an input; legacy comparisons do not establish H+1 forecasting performance.
- B2: Fixed trees train on Target_Diff, not yet approved as the primary comparison target.
- B3: Fixed XGBoost uses final test labels for early stopping (cell 43).
- B4: Stored Fixed outputs are stale: 19-feature shape against 25-feature code; all execution counts are null, with no fresh run provenance.
- B5: Scalers fit outer training before inner CV/validation. Fold-local fitting, label availability at cutoffs and window overlap require verification.
- B6: Exact target-date alignment, test cutoff, test reuse policy, environment, seeds and comparable tuning budgets remain unresolved.
- B7: v5 has conflicting dataset/feature counts, target descriptions, tuner claims, rankings and unsupported significance; legacy scores are not approved results.
- B8: Exact names semua_gambar_skripsi.zip and SOP Jur TI.zip are absent. The timestamped SOP archive is separate, not a substituted candidate.
- B9: Dataset version/adjustment policy and reference metadata/claim support remain unverified. SOP compliance and manuscript visual review remain pending.
- B10: Graphify covers HTML and reference Markdown only; DOCX conversion unavailable. Notebook and v5 evidence were inspected separately. v4/v6 are preserved and text-extracted, not fully reconciled.

Foundation verification can PASS while research blockers remain. See logs/phase1_verification.json, FILE_PROVENANCE.md and the Git review logs. A single local freeze commit is authorized after verification. No remote publication is requested.
