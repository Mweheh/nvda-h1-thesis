# Canonical Phase 3 execution in Colab

Package preparation is not a Phase 3 result. No local Windows training is authorized. The canonical notebook, CSV, target, 25 features, 60-day window, splits and search spaces remain unchanged.

## Exact user steps

1. Open https://colab.research.google.com/.
2. File > Upload notebook: upload E:/Thesis/colab/PHASE3_COLAB_RUNNER.ipynb.
3. Runtime > Change runtime type: select GPU if available, then save. No GPU model is assumed.
4. Run transfer. In its chooser upload E:/Thesis/colab/phase3_input_bundle.zip. Do not upload DOCX, references, SOP or unrelated files.
5. Run bootstrap. Review actual Python, platform, pip and imports. Only missing packages or imports still failing after prerequisites resolve are repaired. Working packages are not explicitly upgraded. No arbitrary versions are pinned. If packages were installed, Runtime > Restart session, then rerun transfer/bootstrap.
6. Run preflight. Confirm actual hardware/imports, 25 features, shapes/dates, 2,321 samples and internal 1,670/186 split. CPU-only preflight is allowed; expensive CPU execution requires typing ACCEPT CPU when asked. Otherwise stop and obtain a GPU runtime.
7. When ready to train, run LSTM, GRU, XGBoost and Random Forest selection cells in order. Then freeze selections, run fresh final refits, canonical inference ONCE, and verification/export. Do not run all blindly before preflight.
8. Do not modify scientific code or HPs after freeze. Do not retune from final-test results. Poor metrics or losing to persistence are valid outcomes.
9. Download /content/phase3_output_bundle.zip manually from the Colab Files pane (right-click > Download). Its path, SHA-256 and verified PASS/FAIL state are printed. Nothing is uploaded automatically to another service.
10. Copy the downloaded archive to E:/Thesis/phase3_output_bundle.zip.
11. From PowerShell in E:/Thesis, run:

    python ./scripts/import_phase3_colab_results.py ./phase3_output_bundle.zip --repo E:/Thesis

The importer needs Python standard libraries only. It verifies ZIP integrity, manifest hashes, canonical inputs, freeze/exposure chronology, 465 dates/actuals/current prices, four primary names, reference persistence and recomputed metrics BEFORE transfer. It never unpickles model objects or creates a commit. Old failed environment inventories are preserved under archive/phase3_local_preflight/ before valid Colab inventories replace them. Full Phase 3 verification/PASS commit remains a later task.

## Inputs and canonical execution

colab/input/ contains byte-identical notebook, CSV and Phase 2 validation copies, two required operational helpers and the manifest. Helpers are needed for orchestration/export/verification; they are not a second research implementation. All inputs are hashed in colab/input_manifest.json, whose hash and the input archive hash are embedded in the runner. No DOCX/reference/SOP is bundled.

Original canonical statements are executed. AST boundaries split cell 23/33 before prepare_final_dl_data and cell 51 before RF predict. All scientific statements, architectures, fit/search arguments, budgets (8 neural trials; 25/20 tree candidates), TimeSeriesSplit(5), shuffle=False and evaluator remain unchanged. Installation, EDA/plotting and legacy export/download cells are skipped operationally. Canonical prediction/evaluator cells are the scientific source.

## Interruption and operational resume

Completed searches immediately save tuner/CV artifacts, selected HPs, histories/epochs and context-bound hashes. Frozen final models and DL scalers are saved after each fit. Completed selection/freeze/refit stages produce an INCOMPLETE checkpoint archive. Download checkpoints manually; local Colab storage cannot guarantee survival of VM reclamation.

For completed-stage resume: start a fresh session, upload the runner and select the runtime; upload BOTH the unchanged input bundle and saved phase3_output_bundle.zip in transfer. Bootstrap restores only exact versions recorded by that checkpoint when necessary, then requires core library/Python/GPU/CPU identity. These recorded versions are not guessed pins. Re-run preflight and selection cells; completed hash/context-valid stages are reused without new searches. Interrupted/stale tuner state without a completed checkpoint stops instead of silently resuming old trials. Preserve that failure; a later identical-protocol attempt before exposure must use a fresh output area.

HPs/epochs are locked after freeze. Final checkpoints require the same freeze hash. INFERENCE_STARTED is written BEFORE primary predictions; FINAL_TEST_EXPOSED records the completed prediction hash and frozen model hashes. Partial inference cannot automatically rerun or retune. A restored COMPLETE exposed run is verification/export-only: skip all selection/refit/inference cells and run the last cell. No model runtime reload is needed for this read-only export. Preserve incomplete exposed runs as FAIL for review.

Operational resume reuses unchanged completed work or performs frozen refits before exposure. Scientific retuning changes the research or chooses configuration from test results; it is prohibited. Previously disclosed persistence baseline exposure is separate; no FOUR-MODEL final-test metric can influence selection.

## Output and status

All durable evidence is under /content/phase3_output/: environment/resolved pip inventory; tuner/CV/history evidence; HP/epoch freeze/hash; .keras/native XGBoost/joblib models and scalers; executed canonical notebook with fragment trace; prediction/metric CSVs; exposure markers; run manifest and artifact_manifest.json. The artifact manifest excludes itself from its recursive hashes. PASS archives require deterministic verification. Incomplete/failure packages are rejected by the local importer.

Phase 3R-A executes static generation and synthetic tests only. Actual Colab compatibility/training/performance is not claimed. Phase 3 remains incomplete; Phase 4 has not started; NOT sidang-ready.
