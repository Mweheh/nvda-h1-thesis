# Phase 2 repair review

Scope: authorized working notebook, nine allowed methodology documents, six verification/research files under logs/. No original source, DOCX, title, model family or frozen Phase 1 manifest changed.

## Notebook semantic changes

Changed source cells (zero-based): [0, 3, 4, 6, 11, 12, 13, 14, 15, 16, 18, 20, 21, 22, 23, 25, 27, 30, 32, 33, 36, 37, 38, 39, 42, 43, 45, 46, 48, 50, 51, 52, 54, 56, 58, 60, 62, 65]. Cell order/count and thesis comparison title preserved. Unchanged model search spaces were checked by AST comparison. JSON reserialization, deterministic IDs for missing cells, and removal of all cached outputs account for structural diff volume.

| Cells | Concrete defect and repair |
|---|---|
| 0/3/4/6 | Remove mutable download/source-write fallback; verify CSV hash, normalize daily dates, track stages and centralize seed/Phase 3 guard |
| 11–16 | Mixed primary targets and information windows: one future-price sample, aligned origin/target keys, sample-first chronological split, raw flat 1500-column windows, internal-only selection scalers |
| 18/20–23/30/32–33 | Isolate neural tuning/stopping to explicit internal validation; seeded tuners, no shuffle, prepared fresh fixed-duration pre-test refit |
| 25/36/42–45/48/50–51 | Model-specific inverse scalers; trees directly learn shared future Close; retain CV spaces, remove test eval_set/early stopping and forced n_estimators |
| 27/37/46/52/56/58/60 | Target-date plots, matching lag labels, dynamic holdout descriptions, visible negative R2, actual persistence DA reference |
| 15/38/54/62/65 | Separate persistence; idempotent four-name registry; stale numbers removed; strict dated export without truncation; no readiness/significance claim |

Every code-cell execution count is null and every output list is empty. No expensive model import, fit, tuner search or RandomizedSearchCV was executed. Only exact notebook preparation cells 4/6/12/13/14/15 were executed, with EDA plotting imports/style omitted from cell 6. A prefix causality check reran cell 12 on truncated history.

## Observed preparation evidence

Raw/filtered/engineered rows: 6442 / 2430 / 2380. Canonical samples: 2321; pre-test 1856; test 465. Sequence shapes (1856,60,25)/(465,60,25); raw flat shapes (1856,1500)/(465,1500). Internal selection samples: 1670/186.

Training targets 2015-06-10–2022-10-20; final targets 2022-10-21–2024-08-28. Target/date/window equality, zero overlap, next-trading-row labels, finite arrays, internal-only scaler fitting, all five fold label-availability boundaries and feature-prefix causality passed. Static search/fit checks exclude final test and Target_Diff. Result-state tests used baseline-valued synthetic entries only inside the verifier, then cleared them; no synthetic model metrics were saved.

Persistence is the only observed forecast metric calculation, marked REFERENCE BASELINE in phase2_validation.json. No model ranking or significance was inferred. Phase 3 remains not started; model runtime compatibility, exact execution environment, fresh four-model evidence, adjustment policy and manuscript/reference/SOP reconciliation remain open.

Immutable integrity: all nine original SHA-256 values plus the working DOCX match Phase 1. Current notebook SHA-256: 931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f. Parent commit: c728f88b25cf2139b76dd5d2d503cf322286da01.

Review: notebook parses/compiles (shell escape statically wrapped, not executed), 99 deterministic preparation/static assertions pass, git diff whitespace check passes, and changed-file scope is allowed. Final staging and commit integrity checks are recorded in the completion report.
