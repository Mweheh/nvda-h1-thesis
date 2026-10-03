# Decision record

D1–D6 preserve the Phase 1 historical decisions. Effective Phase 2 decisions below supersede their pending implementation status without altering the frozen contract/source files.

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

## D7 Common primary target

### Evidence

User Phase 2 contract requires direct Close_(t+1); Fixed trees used Target_Diff.

### Alternatives

Keep mixed targets; approve difference for all; direct future Close for all.

### Decision

All four primary models learn the same canonical Target_Close. Target_Diff is diagnostic-only.

### Consequences

Prior rankings/hyperparameters cannot be reused; no DOCX edits.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D8 Common information and flattened tree representation

### Evidence

Fixed trees used only one row; user requires the same canonical 60x25 input information.

### Alternatives

Single row; add tree-only features; flatten the same full window.

### Decision

Build one sample window t-59..t, then flatten raw windows to 1500 fixed lag-position columns for XGBoost/RF.

### Consequences

Raw information is identical; explicit recurrent structure differs. Existing search spaces preserved; larger runtime belongs to Phase 3.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D9 Chronological sample and internal splits

### Evidence

Row-first splitting/warm-up can give incompatible sample cohorts; validation scalers previously saw validation statistics.

### Alternatives

Keep row-first splitting; purge every overlap; sample-first 80/20 and explicit chronological internal 90/10.

### Decision

Construct complete canonical samples before 80/20. Internal validation is last 10% of pre-test; fit selection scalers on internal train only.

### Consequences

Actual dates/counts asserted. Historical overlap is legal; last training target must be <= first evaluation origin after close. TimeSeriesSplit5 gap0 retained, fold boundaries checked.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D10 Remove final test from selection/stopping

### Evidence

Fixed XGB uses final test eval_set and forced 500 trees; DL preprocessing precedes validation.

### Alternatives

Test-driven stopping; complex nested CV; simple isolated selection plus fixed final refit.

### Decision

XGB retains CV-selected n_estimators without eval_set/early stopping. Neural HP/duration use internal validation; fresh pre-test refit uses fixed duration, no test-driven callbacks.

### Consequences

Final refit is prepared but unexecuted. Original spaces/budgets retained; historical test exposure remains disclosed.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D11 Persistence and directional accuracy

### Evidence

User requires reference p=Close_t and origin-relative sign comparison on identical final dates.

### Alternatives

No reference; fifth title model; separate REFERENCE BASELINE using common evaluator.

### Decision

Store persistence separately; DA compares sign(actual-Close_t) to sign(predicted-Close_t).

### Consequences

Baseline computed without training; ties count only when signs match. No assumption that persistence DA is 50%.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D12 Results, stale cache and seeds

### Evidence

Append-only state can duplicate GRU; source stores old feature shapes/scores and ungrounded readiness text.

### Alternatives

Keep cache; refactor whole notebook; idempotent model replacement and clear execution state.

### Decision

Exactly four permitted primary names, separate baseline, alignment assertions; clear all outputs/counts and hardcoded old score claims; central SEED42 and supported helpers.

### Consequences

No model evidence displayed until Phase 3; full-precision metrics retained, deterministic missing cell IDs satisfy nbformat. Best-effort reproducibility only.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D13 Validation and immutable input loading

### Evidence

Original fallback could download/write source CSV; source integrity and causal-feature gate required.

### Alternatives

Retain mutable download fallback; silently substitute data; hash-checked local-only CSV read.

### Decision

Frozen source read with SHA check; execute exact preprocessing/sample/scaler/evaluator cells only and static-compile the rest; prefix-causality and immutable hashes checked.

### Consequences

No source/DOCX changes. Temporary lightweight validation dependencies are provisional; Phase 3 must freeze framework environment.

### Status

IMPLEMENTED AND VERIFIED FOR PHASE 2; expensive model execution PENDING PHASE 3.

## D14 Stop Phase 3 at missing dependency gate

### Evidence

Clean Phase 2 checkpoint, expected hashes and 99-check revalidation passed. Default Python 3.14.7 lacks TensorFlow, Keras, KerasTuner, XGBoost and other notebook dependencies. No complete training environment was found among registered interpreter/tool locations inspected. Exact import failures and available versions are in results/environment.json.

### Alternatives

Install guessed replacement versions; reinterpret the training environment; perform partial model runs; stop and preserve exact preflight evidence.

### Decision

Follow the explicit Section D stop rule: PHASE 3 FAIL. Do not install/upgrade/downgrade, select guessed versions, change research code, train partial models or create a claimed PASS commit.

### Consequences

All canonical model selection, model fits, final predictions, model metrics and freeze artifacts remain absent. Existing source/canonical notebook/Phase 2 evidence are preserved. Environment and failure evidence were subsequently preserved in recovery commit 614bed7e661d98be06edf7d8d1286bdd64e26a3f. A functioning compatible runtime is required to resume the same frozen protocol.

### Status

FAIL — dependency readiness. Phase 4 NOT STARTED. No scientific performance conclusion.

## Phase 3R-A decisions

### D15 Canonical runtime recovery

#### Evidence

The local Phase 3 dependency gate failed before training; methodology and 99 preparation checks passed. User explicitly chooses Colab. CPU-only hardware itself is not a scientific invalidity.

#### Alternatives

Build Windows CUDA/install system packages; run partial algorithms locally; prepare a Colab execution package.

#### Decision

Use Colab for canonical training, detect actual accelerator/environment, require intentional CPU acceptance for expensive execution. Bootstrap tests actual imports, installs missing prerequisites, rechecks dependents, and repairs only imports still incompatible. Do not guess version pins; record exact resolved versions. Resume requests only previously recorded versions if needed.

#### Consequences

Local Windows is not canonical. Actual Colab compatibility, availability and performance are not established by this task. Installation may require a session restart before preparation/training.

#### Status

IMPLEMENTED; bootstrap behavior checked with mocks. No actual Colab installation or training.

### D16 Preserve scientific source through thin orchestration

#### Evidence

Frozen canonical code already contains separate selection and final-refit statements. Its mixed cells require selection to finish before the four-model freeze.

#### Alternatives

Rewrite scientific functions; edit canonical notebook; execute exact canonical AST statement partitions with an operational wrapper.

#### Decision

Keep the canonical notebook byte-identical. Execute original statements; partition only the existing DL selection/refit seam and RF fit/predict seam. Save an executed canonical copy plus fragment-source hashes. Keep target, 25 features, 60-day windows, dates, search spaces/budgets, epochs policy and evaluators unchanged.

#### Consequences

The helper is execution/artifact orchestration, not a replacement forecasting implementation. Exact statement partition coverage is tested. Plotting/legacy Excel cells are not needed for this evidence package; required evidence is exported from canonical arrays/results.

#### Status

IMPLEMENTED AND STATICALLY VERIFIED; canonical model cells not executed in Phase 3R-A.

### D17 Freeze, exposure and operational checkpoints

#### Evidence

User requires the four-model selection freeze before final metrics and safe recovery from interrupted Colab sessions. Final-test exposure cannot be undone; legacy persistence/test exposure remains disclosed.

#### Alternatives

Restart searches freely; resume partial tuner/inference state; accept only completed checkpoints bound to immutable inputs, environment and configuration.

#### Decision

Save completed searches, histories, selected parameters and final models immediately. Hash the full selection freeze before fitting/evaluation; verify it before inference. Write INFERENCE_STARTED before prediction and FINAL_TEST_EXPOSED after prediction export. Block selection/refitting after either marker. Completed exposed runs support verification/export only; interrupted inference stops for review. No automatic retuning.

#### Consequences

Checkpoint resume preserves scientific configuration and requires the same recorded context. A partial search without a completed checkpoint is not silently reused. Archive checks, exact inventory hashing and independent metric recomputation gate local import. Existing local failure-only environment files are archived before valid replacement; immutable sources cannot be import destinations.

#### Status

IMPLEMENTED; deterministic synthetic rejection/round-trip checks passed. No real trained checkpoint or test prediction exists.

## D18 Accept and freeze the completed canonical Colab evidence

### Evidence

Independent local verification passes 347 checks: all input/original hashes, returned archive 60631f76fdccac6322d2d327c1bcdd4364ba4925dd730ed6a6e47ba56b07b8e4, 91 artifact hashes, 465 aligned targets, independently recomputed metrics, selected HP/epochs against trials/CV/history, exact canonical source/fragment trace and strict freeze/inference/exposure chronology. Bootstrap restart provenance resolves before successful model execution. Colab recorded native model loading; local framework versions are unavailable.

### Alternatives

Reject solely because historical bootstrap logs contain FAIL; retune poor results; accept metadata without independent checks; freeze the verified evidence with explicit limits.

### Decision

Freeze the actual results, including poor primary-model performance and strong persistence level accuracy. Create one official Phase 3 PASS commit, then begin the explicitly authorized Phase 4 analysis. No training, search, prediction alteration, dependency installation or DOCX edit.

### Consequences

Old results and HPs lose canonical status. Native local loading is not claimed; independent verification covers hashes/container/config/evidence consistency. No post-test retuning is found in records; legacy holdout exposure remains disclosed. Phase 4 may interpret fixed results but cannot change the experiment. Statistical H1 acceptance remains unsupported.

### Status

PHASE 3 VERIFIED PASS; commit gated by staged-byte/whitespace/source verification. Phase 4 follows that commit without another approval.

The Phase 3 commit gate found that legacy kt_lstm/ and kt_gru/ ignore patterns also hid completed tuner evidence under results/. Their scope is narrowed to /kt_lstm/ and /kt_gru/ at repository root only, preserving transient exclusion while tracking every frozen trial artifact. This is a two-line control fix, not a scientific change.

## D19 Preserve metric-specific descriptive outcomes

### Evidence

Frozen 465 dates: GRU leads primary errors/R2,RF leads primary DA,Persistence leads level metrics. Trees lead short 2022 segment; all primary biases negative. Evidence:results/metrics_final.csv,baseline_metrics.csv,predictions_final.csv; derivatives results/phase4/.

### Alternatives

Hide baseline/poor results; create arbitrary combined score; infer universal family superiority; report separate rankings and unequal-period diagnostics.

### Decision

Use separate metric rankings, signed/absolute/relative baseline differences and explicit diagnostics. Label mechanisms PLAUSIBLE INTERPRETATION. Keep scientific inputs/configurations/artifacts unchanged.

### Consequences

Old LSTM-winner, only-positive-R2 and causal flattening narratives cannot stand. No optimization/fresh model inference follows. Derived tables/figures are not replacement predictions.

### Status

PHASE 4ANALYSISCOMPLETE; final independent/staged gate required for commit. DOCX unchanged; Phase 5 NOT STARTED.

## D20 Recommend descriptive Path A

### Evidence

v5 P244..246/P672 asserts significance/H1 acceptance without prespecified formal paired design. Final test exposed. Primary sources/access limits:logs/phase4_primary_sources.md.

### Alternatives

Accept H1 from substantial difference; choose favourable post-hoc tests as confirmation; use Path A and document prospective Path B without execution.

### Decision

Recommend Path A. No H0 rejection/H1 acceptance. Describe paired loss/expected-loss null/dependence/multiplicity requirements. Future tests on exposed results must be exploratory/supplementary; exact implementation needs external verification.

### Consequences

Significance is UNSUPPORTED; later wording revision required. No DOCX/hypothesis edit, formal test, p-value or confidence interval.

### Status

DOCUMENTED in STATISTICAL_CLAIMS_DECISION.md; original hypotheses preserved.

## D21 Audit recorded units and generate new figures

### Evidence

Research Close max 135.5800018310547 conflicts with v5 P576 above $800. Split ratios/dates 2021/2024 match NVIDIA FAQs; exact vendor semantics unknown. Local runtimes lacked matplotlib/Pillow.

### Alternatives

Repeat raw-price/legacy figure claims; alter data; certify adjustment from FAQ alone; document limits and generate frozen-result figures.

### Decision

Record all split rows/OHLC ranges/boundary ratios; describe adjustment consistency as inference. Generate eight figures from frozen predictions/metrics using packages in an isolated temporary folder, recording analysis versions separately. Frozen Colab requirements remain unchanged.

### Consequences

Price-history and visual-nonstationarity-proof claims need revision. Vendor adjustment remains unresolved; events do not explain error causally. No legacy figures reused; new PNGs embed source hashes.

### Status

PHASE 4AUDITCOMPLETE; integrity/rendering/staged gate required for PASS commit. No DOCX edit; NOT sidang-ready.

## Phase 5 — manuscript scientific synchronization (2026-10-02)

### One v5-derived working master

Evidence: User Phase5 scope; original v5 hash and clean Phase4 parent.

Alternatives: preserve the obsolete master; create a new v7/v8; update only the existing v5-derived working master.

Decision: Edit only working/SKRIPSI_MASTER_WORKING.docx, preserve title, valid theory, bibliography and originals.

Consequences: No arbitrary version fork; historical source remains auditable.

Status: Implemented; Phase5 PASS, independently verified before the single local commit.

### Exact frozen numbers and target

Evidence: run_manifest.json, hyperparameters_final.json, metrics_final.csv, baseline_metrics.csv.

Alternatives: reuse legacy numbers; round frozen values into a separate claim; copy exact frozen metrics/configurations with evidence links.

Decision: Replace methods/results/abstracts/conclusions with canonical H+1, matched60×25 and exact stored values.

Consequences: No new model execution, retuning, combined score or Word-only result.

Status: Implemented; Phase5 PASS, independently verified before the single local commit.

### Descriptive statistical Path A

Evidence: STATISTICAL_CLAIMS_DECISION.md; no prespecified formal test.

Alternatives: retrospectively accept H1; add an unplanned significance test; report descriptive differences under Path A.

Decision: Use descriptive working supposition and conclusions; no H1 acceptance/H0 rejection.

Consequences: Faculty H0/H1 heading requirements need supervisor review, not retrospective inference.

Status: Implemented; Phase5 PASS, independently verified before the single local commit.

### Architecture and price caution

Evidence: Phase4 range/split/diagnostics; fixed lag-position mapping.

Alternatives: retain causal architecture claims; infer vendor semantics from continuity; describe observed ranges and lag representations with explicit qualifications.

Decision: Remove flattening/extrapolation causal proof and above800 narrative; qualify historical adjustment.

Consequences: Observations remain descriptive; vendor semantics and causal isolation unresolved.

Status: Implemented; Phase5 PASS, independently verified before the single local commit.

### Native Word verification fallback

Evidence: Bundled render_docx.py cannot locate LibreOffice; installed Word COM opens the master.

Alternatives: install a new renderer; leave fields/layout unchecked; use installed Word and temporary raster review.

Decision: Use installed Word to regenerate fields, save working master only and export temporary QA PDF.

Consequences: No installation or source edit; output hash recorded after Word save and every page reviewed.

Status: Implemented; Phase5 PASS, independently verified before the single local commit.

## Phase 6 decisions — reference and release QA

### Retain only supported literature claims

Evidence: Primary-source audit identifieswrongvenues/authors andunsupportedguarantees.

Alternatives: Keep oldclaims;guesssources;verifyidentityandqualifywording.

Decision: Correctidentifiablemetadata,removeunsupportedwording andunusedunidentifiedentries afteraudit.

Consequences: No guessedDOI,substitutedpaperortransferofexternalmetrics;44original recordsretained.

Status: IMPLEMENTED;referencegatequalifiedPASS.

### Use local bibliography author order

Evidence: GuideP424/P433/P438requiresusedsources,allnames,first surname/initials then coauthor initials/surname.

Alternatives: GenericAPA;allnamesinverted;localauthororder.

Decision: Preserve localauthor–yearstyle,correctallcoauthororder,remove3duplicates and17unusedentries.

Consequences: 26finalentries;twoNVIDIAFAQsaddnecessarysupport;KerasTunersoftwarecitationnotretainedwithunspecifiedauthors.

Status: IMPLEMENTED;wrappingpendingrender.

### Descriptive hypotheses and unapproved chapter structure

Evidence: NoformalH0/H1headingmandatefound;P406–417internallyinconsistent;userexplicitlykeepsapprovalunresolved.

Alternatives: Inventapproval/6chapterrewrite;inferH1;retain5chapterdescriptive Path Aandreviewflags.

Decision: Noformalacceptance/rejectionornewtest;retaincurrentstructure andUNKNOWNsupervisorapproval.

Consequences: Genericmethodology/software productacceptance remainsreviewitem.

Status: NARROWHYPOTHESISFORMATRESOLVED;STRUCTUREAPPROVALUNKNOWN.

### Preserve frozen science while formatting

Evidence: Metrics/configuration/source hashes frozen;guideP121/P131/P134/P151–154/P193–206/P707–723.

Alternatives: Rerun/round/alterplots;leaveknownformaterrors;locale/font/spacing/sectionrepair.

Decision: Exactprecision retainedwithcomma display;25features/60windows/splits/configurations/resultsunchanged;8PNGbytespreserved.

Consequences: Immutableplotsretainoriginaldotlabels,exactindentinterpretationandpageflowneedreview.

Status: XML/NUMERICALPASS;VISUALGATEBLOCKED.

### Remove unattributed illustrative figures

Evidence: Two legacytheoryimages lackestablishedorigin;guideP205requiressecondaryimagesource.

Alternatives: Inventorigin;leaveunattributedpictures;removetwounverifiedillustrationsonly.

Decision: Remove workingillustrations/captions;retainvalidtheory/equations and all originals.

Consequences: No new illustrationorfigureclaim;8canonicalresultfiguresretainedbyte-for-byte.

Status: IMPLEMENTED;original sourcesunchanged.

### Do not release without full-page proof

Evidence: Wordautomationfailedbookmarkrecordthenstartup/ROT/moniker access;currentPDF/pagecount unavailable.

Alternatives: ReusePhase 5PDF;claimvisualpassfromJSON;blockreleaseuntilreliablecurrentrender.

Decision: PHASE 6FAIL,no candidate/manifest/PASS commit;requestnormalWord-openstatus andcompleteindependentaudits.

Consequences: 0 current pagesvisuallyinspected;current layoutnotcertified;noadministrative readinessclaim.

Status: BLOCKEDATRENDERGATE;PHASE7NOTSTARTED.
