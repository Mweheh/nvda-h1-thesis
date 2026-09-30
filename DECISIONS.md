# Decision record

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
