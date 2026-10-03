<!-- PHASE6R CURRENT -->
# Phase 6R decisions at stop boundary

## Preserve exact approved layout and validated bibliography
Evidence: Phase5 approved hash; failed Phase6 archived document/diff; independent primary-source review and current static checks.
Alternatives: replay damaged layout; discard audits; restore exact baseline with anchored content changes.
Decision: exact baseline restore, validated26-entry bibliography/qualified claims, local abstract exceptions and required appendix list only.
Consequences: all125 original/scientific artifacts, media, global styles and scientific values remain protected; prior failed work preserved.
Status: APPLIED; release not certified.

## Separate graphic presence, provenance and mathematical correctness
Evidence: user identifies Antigravity creation; bagging exact byte match; independent pixel inspection and frozen-version Keras/scikit-learn primary sources identify LSTM topology defects and workflow scaling conflicts.
Alternatives: accept attractive diagrams; infer accuracy from file identity; validate every arrow and the executed data flow.
Decision: preserved originals; classify LSTM incorrect, bagging correct for narrow caption, supplied workflows incompatible with frozen study, sliding-window concept valid with qualification. No image replacement or unrequested regeneration.
Consequences: LSTM correctness is a release blocker even though image preservation passes. Provenance does not certify scientific content. Full chat unnecessary for these findings.
Status: VALIDATED FAIL for LSTM; correction not performed in this validation request.

## Keep Word/page review gate explicit
Evidence: fields refreshed and document saved; native export did not return, no PDF appeared, verified process inventory showed no WINWORD process. Task-owned helper only was stopped.
Alternatives: reuse a stale PDF; infer pages from DOCX metadata; report the gate incomplete.
Decision: PHASE6R FAIL, no release copies or final PASS commit. User native export is required before all-page review can proceed; correct LSTM content separately before final release.
Consequences: no fabricated page count/visual review; five-chapter supervisor approval and other administrative requirements remain unresolved. Phase7 prohibited.
Status: BLOCKED at native export/visual gate.

## Preserve semantic formulas and repair one serialization space
Evidence: Word removed only lastRenderedPageBreak from one OMML element; all91 formula texts/structure excluding the cached page marker agree. Word also joined Conference/on at a text-node boundary.
Alternatives: treat cached pagination as scientific change; accept malformed reference title; restore only one lost boundary space.
Decision: comparison ignores the native cached page-break marker; restore audited Conference on with xml:space=preserve in the affected text node.
Consequences: no formula, font, paragraph/run property or scientific table changed; local repair requires new native export before final QA.
Status: APPLIED AND STATICALLY VERIFIED; visual gate remains incomplete.
<!-- END PHASE6R CURRENT -->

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

## Phase 6R continuation: canonical methodology diagrams and appendix membership

Evidence
- Original Antigravity LSTM/workflow arrows contradicted standard Keras or the canonical split/scaler flow. Bagging alone omitted RF random features at each split. The appendix list contained an empty cached result despite three valid TC entries.

Alternatives
- Retain incorrect pictures; remove theory figures; redraw controlled diagrams. For the appendix list, recreate TC markers through Word or collect exactly three existing headings via an isolated style.

Decision
- Insert the four independently verified deterministic SVG/300dpi PNG diagrams; replace LSTM/RF figures2.1/2.2 and add workflow/sliding figures3.1/3.2. Preserve all originals and eight frozen result plots. Credit author illustrations using audited historical papers and two version-specific primary software sources (undated with access date). Clone Heading3 effective formatting to a new style applied only to three appendix headings and point only the appendix TOC to its display name. Preserve original26 references; add only two sources required by the new credits.

Consequences
- Four standalone diagrams PASS; native field population and every-page PDF QA still determine release. No global style changes, model execution, result changes, or fabricated list-page numbers. Old field syntax is not declared malformed.

Status
- Implemented and static preservation PASS. Release gate pending native Word/PDF and independent post-insertion review.

## Phase6R observed PDF defects: focused local repair

Evidence: Every page of user-native59page PDF inspected; absent PAGE fields, blank58, short tables3.3/4.5/4.6 split, shared appendix starts and two word boundaries. Local SOP chapter/appendix clauses independently reviewed.

Alternatives: Retain observed defects; repeat failed global formatting; repair only specific pagination/numbering/table and word-boundary causes.

Decision: Prepared seven local sections/native PAGE fields, bounded short-table keep chains, two spaces and specific bibliography/appendix starts. Keep all pre-existing styles/font/1.5-line baseline and scientific evidence unchanged. Test numbering recognition only on disposable copies until it passes and is within scope.

Consequences: Current native62pages; first59page PDF no longer validates repaired DOCX. Five native chapter-prefix checks fail; no release/commit. New PDF and every-page review required after resolution.

Status: CONDITIONAL / NOT RELEASE PASS.

## Phase6R native Heading1 numbering association — PROPOSED ONLY

Evidence: One-sided numbering association and custom outline0 style both fail native chapter PAGE/PAGEREF recognition. Native two-way built-inHeading1 link yields correct I-1..V-1 TOC/LOF/LOT references; candidate217/217 content/scope checks PASS. Existing Heading1 differs only by numPr31. Three front-matter headings explicitly cancel numbering; no current paragraph uses inherited TOCHeading.

Alternatives: Keep unresolved chapter prefixes; override global font/spacing; use the smallest native built-in-heading numbering association. Custom isolated style was tested and rejected because its link survives but page prefixes remain absent.

Decision: Prepare candidate only; request explicit exception to user's no-global-style-change rule before applying Heading1 numbering metadata to working DOCX. Keep all original font/spacing/alignment and scientific evidence. Do not fabricate field caches or approve printed PAGE labels without render evidence.

Consequences: Candidate is reviewable,62 native pages; working remainsSHA23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b. Printed numbering and full newPDF visual review pending. Unused TOCHeading inherits numbering under proposed change; unused-style effective numbering is not claimed unchanged.

Status: PROPOSED / USER CLARIFICATION ANSWERED / EXPLICIT APPROVAL PENDING / NOT APPLIED.

## Phase6R two manuscript versions — authorization supersedes prior pending exception

Evidence: User explicitly requested two versions, one numbered and one keeping the current manuscript. Native candidate has correct chapter references and217/217 scope checks.

Alternatives: Overwrite current manuscript; leave candidate only under logs; preserve current path and create a clearly named separate numbered working copy.

Decision: Preserve working/SKRIPSI_MASTER_WORKING.docx byte-for-byte. Add working/SKRIPSI_MASTER_NUMBERED_WORKING.docx from the validated native candidate. Scope Heading1 numbering exception only to the new copy.

Consequences: Both versions retained; source/scientific hashes unchanged. No overwrite, release or commit. Use numbered copy for next manual Word PDF export and every-page review. Existing59pagePDF is historical QA; native62page count provisional pending export. No unused-style numbering or final printed PAGE claim beyond evidence.

Status: APPLIED TO SEPARATE WORKING VARIANT / ORIGINAL CURRENT WORKING COPY PRESERVED / FINAL_PDF_PENDING.


## Phase6R v2 all-page gate and numbering decision —2026-10-03

Evidence
- Word62/PDF62match; EVERY62pages reviewed. Formal local P150–154 requires chapter prefixes and actual v2 labels comply.21preservation/pagination checks pass;125protected +7added source inputs unchanged.
- Remaining defects: missing Table3.5/3.6 continuation captions, two missing word boundaries on30, new two-line44 and minor TOC title/locator contact. Appendix logical6/7/8 and inherited spacing/headings require institutional interpretation. No supervisor five-chapter approval established.

Alternatives
- Alternative A: preserve non-numbered/plain working version as final. Fails explicit chapter-prefix rule.
- Alternative B: select chapter-prefixed working version immediately because numbering/counts work. Would bypass remaining visual/institutional gates.
- Prefer B for numbering, retain both working variants and withhold final promotion/release until defects and interpretations resolve.

Decision
- Prefer B for numbering only; PHASE6RFAIL. Do not overwrite/move manuscripts, create release/manifest, stage/final-commit/push, or beginPhase7.

Reason
- Local rule establishes numbering choice; all-page QA establishes remaining blockers. Count agreement and preserved styles do not prove institutional compliance.

Consequences
- No competing final canonical version created. Historical original59-page snapshot distinguished from current preserved62-page intermediate. Explained +3growth does not excuse the local two-line tail. Administrative/supervisor approvals remain unresolved.

Status
- VALIDATION COMPLETE62/62 / RELEASE BLOCKED / PHASE6RFAIL / PHASE7NOTSTARTED.


## Phase6R six local repairs and no-page appendix locators —2026-10-03

Evidence
- Explicit user limits authorize only six local defects; specificlocalP500andexample omit printed appendix page numbers. Word verifies whole3.5/3.6tables42/43,13lines on44,62total, allnativefields refreshed/saved.18/18scope/native checks pass; no global style/scientific change. PDFexportblocked.

Alternatives
- Invent appendix digits/change page design; manually rebuild lists; native scoped fields omit only appendix page values. Split tables with continuing captions; keep each caption/table whole. Force global page compression; allow coupled local table reflow to remove two-line tail.

Decision
- Use no printed appendix page-value columns with exactnative-linked titles; mainTOCscoped into contiguous main/appendixfields to preserve allotherlocators. Directtabproperties only onTOC2.1.2; localrowkeepchains3.5/3.6; three confirmedspacingfixes. Apply verified candidate only to NUMBEREDworkingpath. No extra boundary/global formatting edit. Follow user-required one-manual-export fallback because nativefields worked but PDFexporthung.

Consequences
- Both working paths preserved; numberedactiveedited pre/posthashesrecorded. Admin/style/structure approvals remain separate, not guessed. No finalcanonical/release/manifest/commit/push untilnewPDFallpageQApasses. No Phase7.

Status
- IMPLEMENTED / NATIVE_SCOPEPASS18/18 / PHASE6RFAIL_PENDINGPDFV3VISUALQA.

## Phase6R final canonical manuscript / release decision (2026-10-04)

Evidence: PDFv3 and Word62pages;62/62visualcoverage; six localizeddefects resolved; native field semantics/132protectedhashes/styles/formulas/images unchanged.
Alternatives: retain numbered as pending; select preserved non-numbered alternative; promote the verified numbered version.
Decision: promote working/SKRIPSI_MASTER_NUMBERED_WORKING.docx as canonical; retain working/SKRIPSI_MASTER_WORKING.docx unchanged and clearly labelled as the preserved alternative. Make byte-exact releaseDOCX/PDF copies and a hash-boundmanifest.
Consequences: one canonical release avoids ambiguity while preserving rollback/review evidence. Administrative approvals remain unresolved; technicalPASS does not certifysidang eligibility. Only generatedDriveuploadcache is ignored; no Drive file removed. Complete-history/added-file audit gates standardprivateGitHubpush; nohistoryrewrite.
Status: ACCEPTED / PHASE6R TECHNICAL PASS; finalGitcheckpoint followspackaging. Phase7notstarted.
