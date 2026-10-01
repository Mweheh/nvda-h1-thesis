# Manuscript synchronization report — Phase 5

Gate: **PHASE 5 PASS**. See logs/phase5_verification.json for the independent final checks.

Phase 4 parent: `b5f17c74f2acccc590756f52632fae4840dbb95a`. Working DOCX: `working/SKRIPSI_MASTER_WORKING.docx`, derived from immutable v5. Pre-edit SHA-256: `163e7da203c54848c45ebded507c2239fddb85eea04f68ebd053a45d0fc6f708`. Final hash and rendering gate are recorded after verification in FILE_PROVENANCE.md and logs/phase5_verification.json.

| Location | Old claim / defect | New claim / action | Evidence |
|---|---|---|---|
| Abstract / ABSTRAK | Old winner, scores, counts and vague closing-price target | H+1 after-close target; exact four-model CSV scores; GRU level/R2 and RF DA; persistence context | metrics_final.csv; baseline_metrics.csv; run_manifest.json |
| Bab I 1.1–1.3, 1.5, 1.7 | Investment utility, ambiguous scope, statistical question and H1 acceptance rule | Precisely scoped descriptive questions; counts separated; working supposition rather than inferential acceptance | run_manifest.json; STATISTICAL_CLAIMS_DECISION.md; REFERENCES_AUDIT.md |
| Bab II 2.1.10–2.3 | Unqualified R2 comparison, literature superiority/85% claim, obsolete global-normalization flowchart | R2 mathematical comparator; cautious inherited references; canonical text workflow; valid theory retained | REFERENCES_AUDIT.md; EVALUATION.md; executed canonical notebook |
| Bab III 3.1–3.8 | Target/feature/window/split/scaling/CV and hyperparameter descriptions contradicted repair | Shared Close_(t+1), 60×25 windows; raw 1500 tree inputs; isolated internal selection and fresh pre-test refits | run_manifest.json; hyperparameters_final.json; results/executed/* |
| Bab IV 4.1–4.7 | Legacy scores, LSTM winner, tree failure causality and above-$800 narrative | Exact frozen scores and HPs, baseline, eight figures, bias/year diagnostics, qualified split consistency | results/metrics_final.csv; baseline_metrics.csv; hyperparameters_final.json; results/phase4/*; figures/phase4/* |
| Bab V 5.1–5.3 | Universal winner and H1 acceptance | Descriptive metric-specific conclusions; limits and evidence-based follow-up suggestions | RESULTS_INTERPRETATION.md; ERROR_ANALYSIS.md; STATISTICAL_CLAIMS_DECISION.md |
| Contents / lists / captions / appendix | Cached Linear Regression entry, stale caption numbers and obsolete model code | Field-derived contents, chapter caption numbering; canonical excerpt and evidence archive pointers | Current working DOCX; canonical notebook; final HP JSON |

## Canonical definition

After day t closes, predict NVDA Close_(t+1), next trading row, H+1. Inputs: ordered 25 FEATURE_COLS over t-59 through t; target outside the 60×25 window. Flattening yields 1500 columns with fixed lag positions. Target_Diff is diagnostic only. Raw6442 (1999-01-22..2024-08-28), research2430 (2015-01-02..2024-08-28), engineered2380, canonical2321, pretest1856, final465, internalDL1670/186. Final dates2022-10-21..2024-08-28.

## Exact selected configurations

| Model | Exact selected parameters | Epoch |
|---|---|---|
| LSTM | units_1=96, dropout=0.30000000000000004, units_2=16, dense_units=32, learning_rate=0.0003069273045576997 | 33 |
| GRU | units_1=32, dropout=0.2, units_2=112, dense_units=32, learning_rate=0.0005509513888645584 | 5 |
| XGBoost | subsample=0.8, n_estimators=100, min_child_weight=1, max_depth=4, learning_rate=0.1, gamma=0, colsample_bytree=0.6 | N/A |
| Random Forest | max_depth=20, max_features=0.7, min_samples_leaf=1, min_samples_split=2, n_estimators=300 | N/A |

## Exact frozen metrics

| Model | RMSE | MAE | MAPE (%) | R2 | DA (%) |
|---|---|---|---|---|---|
| LSTM | 36.751169942166783 | 25.119533428069083 | 34.493620116096047 | -0.13485835530015611 | 43.870967741935488 |
| GRU | 32.969095097845752 | 22.117786850467805 | 28.824069710587651 | 0.086700172003245202 | 44.731182795698928 |
| XGBoost | 43.169711987919094 | 29.175598331164288 | 36.76924854190554 | -0.56587692317170823 | 44.516129032258064 |
| Random Forest | 43.109409457460195 | 29.027957930513612 | 36.460080514308487 | -0.56150532161182487 | 45.376344086021504 |
| Persistence | 2.2456766405558195 | 1.3670465079686975 | 2.3847026994850262 | 0.99576265559352262 | 0.21505376344086022 |

Persistence is REFERENCE BASELINE, not a fifth thesis algorithm. DA is 100/n times equality of sign(actual−Close_t) and sign(prediction−Close_t); unchanged dates count. Persistence matches only one of465 unchanged actual dates.

## Statistical / causal / price decisions

Path A descriptive is implemented. No acceptance of H1/rejection of H0 or significance claim remains as a conclusion. Flattening causality and extrapolation causality are not asserted. Research Close range0.4594532549381256..135.5800018310547, High max140.75999450683594. CSV split events4.0 (2021-07-20) and10.0 (2024-06-10) match official NVIDIA FAQs; continuity is consistent with historical adjustment without certifying vendor semantics. Unequal year groups49/250/166 are explicit.

## Figures

- absolute_error_distribution.png
- actual_vs_predictions_all_models.png
- directional_accuracy_comparison.png
- error_over_time.png
- mape_comparison.png
- r2_comparison.png
- rmse_mae_comparison.png
- yearly_error_summary.png

All eight byte-identical images are embedded and captioned; persistence is identified as reference baseline. Valid LSTM and RF theory illustrations are retained. Obsolete preprocessing flowchart and old result images are removed.

## Validation and renderer

Bundled documents renderer could not locate LibreOffice on this host. Native Microsoft Word is used to regenerate fields, save only the working manuscript and export a temporary PDF. Every rendered page must be inspected; extracted text is searched for stale dot/comma numbers, result claims and broken references. Original title/cover and bibliography content are preserved. Detailed gate and page count are recorded in logs/phase5_verification.json.

## Remaining issues

- Supervisor review: whether the faculty requires an H0/H1 heading rather than descriptive working suppositions. No inferential acceptance is claimed under either format.
- Full bibliography verification, inherited citation identities/duplicates, formatting/SOP, administrative completion and submission/defense preparation remain later work.
- Vendor/dividend/volume/point-in-time adjustment semantics and exchange-calendar completeness remain unverified; split consistency is qualified.
- One equity/period/H+1/seed, unequal search budgets, overlapping windows and legacy exposure limit generalization. No formal confirmatory significance test or trading-profit evaluation.
- Page-number/TOC aesthetics remain dependent on the Word environment and faculty formatting requirements. Scientific synchronization does not establish sidang readiness.
- Phase 6 NOT STARTED.

## Final validation

Working post-edit SHA-256: `5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e`. Native Word opens the DOCX; 56 pages,15 tables,10 inline figures,one TOC,two figure/table lists. Two theory figures and all eight byte-identical Phase4 result PNGs remain. All expected exact metrics/HPs, canonical counts/features and captions are checked independently. Table indentation, metric wrapping, abstract overflow and supervisor-name TOC entries found during rendering were repaired. All rendered pages are inspected at full raster scale; PDF/DOCX/raster hashes bind the review to this version.

Required stale values (dot and comma decimal variants), old neurons/samples, statistical overclaims, old regression anomaly entry and the legacy price quotation are removed. The inherited literature 85% claim is mentioned only as unverified historical context and supplies no new result; this disposition is recorded explicitly. The original bibliography and title/frontmatter text remain unchanged.

Renderer recovery: native Word export succeeded; a prior COM Close cleanup stalled. Its dedicated hidden process was stopped. The final export uses synchronous saves, a fresh temporary directory, and cleanup restricted to the new renderer process. Bundled Poppler uses Library/bin. No final QA PDF/PNGs or arbitrary Word version is added to the repo.

## Files created or updated

- working/SKRIPSI_MASTER_WORKING.docx
- PROJECT_STATE.md
- DECISIONS.md
- FILE_PROVENANCE.md
- CLAIM_EVIDENCE_MATRIX.md
- PAPER_WALKTHROUGH.md
- SIDANG_QA.md
- MANUSCRIPT_SYNC_REPORT.md
- MANUSCRIPT_CLAIM_DIFF.md
- logs/phase5_finalize.py
- logs/phase5_headings.json
- logs/phase5_layout_patch.py
- logs/phase5_manuscript_text.txt
- logs/phase5_methodology_evidence.md
- logs/phase5_page_diff.json
- logs/phase5_pre_edit.json
- logs/phase5_raster_record.json
- logs/phase5_render_pages.py
- logs/phase5_render_word.ps1
- logs/phase5_rendered_text.txt
- logs/phase5_renderer_preflight.txt
- logs/phase5_stage_verify.py
- logs/phase5_staged_verification.json
- logs/phase5_sync_docs.py
- logs/phase5_sync_manuscript.py
- logs/phase5_verification.json
- logs/phase5_verify.py
- logs/phase5_visual_review.json
- logs/phase5_visual_review_previous.json
- logs/phase5_word_render.json
