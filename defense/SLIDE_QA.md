# Phase 7B slide QA

**PHASE 7B PASS — final presentation acceptance.**

13 main slides + 8 backup slides; 16:9; planned main delivery 11 minutes 25 seconds. Parent: `e420b810911aaab44ea6f9c6eebe3048f9818392`.

Final PPTX SHA-256: `5804c7fd4525d4b8974dc78c302a6be0dd355276b81622015870f7ca8b99fde7`.
Final native PowerPoint PDF SHA-256: `3fe253596f5b7664701dd7e23378a16d3c898875e3fb0bed9efbf44422218e2f`.

## Verification

- All 42 deterministic checks PASS: qa/phase7b_validation.json. Exact title/identity, 25 feature names, all 25 full-precision metrics, display rounding, common dates and 2,790 plotted values match frozen evidence.
- Manuscript cross-check: release PDF page 47 / IV-3 / Table 4.3 and page 50 / IV-6 / Table 4.4. It uses full precision, so the verifier compares exact strings rather than assuming the manuscript uses the main-slide rounding.
- Scientific coverage independently reviewed against frozen local primary artifacts: PASS; no remaining factual blocker. Unequal search budgets, prior legacy-result exposure, one seed and descriptive-only conclusions retained.
- Literal prohibited-assertion scan: zero across all seven requested categories. Context review also finds zero asserted universal superiority, statistical significance, investment profit, destructive chronology loss, fully blind testing or evaluated >$800 price claims. Negative qualifiers are not positive assertions.
- Native PowerPoint opened the final 21-slide package and exported the final PDF. Zero measured text overflow and zero off-slide objects. Five native editable tables and two editable charts, each with an embedded workbook.
- Editability verified on a separate disposable copy: table-cell edit, native chart resize, chart-series name edit, save and reopen succeeded; the final delivered PPTX hash did not change.
- Strict finalizer passed package relationships, declared 16:9 dimensions, heading/bullet geometry, font policy, native chart/workbook cache checks and first-party reimport. Receipt: qa/pptx_validation.json. Its structural checks are complemented by native Office and direct visual inspection.
- Final PDF: 21 pages. Every slide directly reviewed individually at 120 dpi for alignment, readable text/source notes, image quality, chart legends, table widths, hierarchy, clipping and overlap. Visual hash bindings: qa/visual_review.json.
- Arial design fonts; no editable text under 10 pt. Dense bold spacing warning on B6 was directly inspected and is legible, with no clipping/overlap. Renderer font fallback warnings did not produce missing formula glyphs in the reviewed final images.
- All 833 Phase7A tracked files preserved byte-for-byte except the explicitly permitted PROJECT_STATE.md update. Notebook, DOCX/PDF releases, source files, bibliography, frozen metrics/predictions/models/figures unchanged.

## Per-slide visual acceptance

| Slide | Role | Result | Direct inspection |
|---:|---|---|---|
| 1 | Main | PASS | Exact thesis title and author identity fit; cover hierarchy and institutional line readable. |
| 2 | Main | PASS | Background is legible with three distinct research motivations. |
| 3 | Main | PASS | Three research questions are legible and bounded to the declared comparison. |
| 4 | Main | PASS | Validated 60-day sliding-window image and canonical counts are legible; contract boxes fit. |
| 5 | Main | PASS | Native faithful pre-test workflow excerpt retains complete labels; explicit final-test isolation and target dates are readable. Crop-edge connector is part of the declared excerpt, not missing text. |
| 6 | Main | PASS | Four models share information; sequence and flattened representations are clearly separated. |
| 7 | Main | PASS | Internal chronological neural validation and pre-test-only tree CV are readable; selection budgets remain explicit. |
| 8 | Main | PASS | Four-model native editable table fits; GRU level-metric and RF direction highlights match frozen values. |
| 9 | Main | PASS | Editable five-row RMSE chart, separate baseline block and level-versus-direction qualifier are readable; one actual tie is explained. |
| 10 | Main | PASS | Six frozen prediction series, dates, legend and diagnostic values fit. Native axis precision is verbose but readable; chart values are display-only. |
| 11 | Main | PASS | Descriptive findings, variation between subperiods and unsupported claims are clearly separated. |
| 12 | Main | PASS | Conclusions preserve model-specific and metric-specific scope. |
| 13 | Main | PASS | Future studies are presented as proposals; closing slide fits. |
| 14 | Backup B1 | PASS | B1 exact selected hyperparameters and training durations fit in the editable table. |
| 15 | Backup B2 | PASS | B2 all 25 ordered feature names are readable; Target_Diff remains diagnostic only. |
| 16 | Backup B3 | PASS | B3 counts, sequence/flat shapes and common target-date ranges fit in the editable table. |
| 17 | Backup B4 | PASS | B4 formulas and mathematical glyphs render; DA uses aligned Close_t and persistence is explicit. |
| 18 | Backup B5 | PASS | B5 leakage controls and legacy-result exposure remain visible without claiming a fully blind test. |
| 19 | Backup B6 | PASS | B6 corporate splits and full-precision price ranges fit; vendor-semantic limits are explicit. |
| 20 | Backup B7 | PASS | B7 all 25 exact metric strings fit in the editable table; persistence is labelled reference baseline. |
| 21 | Backup B8 | PASS | B8 limitations are readable without confirmatory statistics or investment-profit claims. |

## Presentation transformations and limits

Native charts are presentation artifacts derived solely from frozen CSVs. RMSE chart displays two decimals; the prediction chart displays six decimals because Excel limits numeric precision. No rounded chart value was used for a new scientific metric, direction calculation or inference. Full original strings remain in B7 and SLIDE_CONTENT_MAP.md. Original images retain embedded bytes; workflow cropping is declared in the content map.

Authored with ArtifactTool. Finalization used a stable already-materialized package to avoid a temporary staging metadata collision, then strict first-party import and native-chart gates passed. PowerPoint native SaveAs PDF supplied the final PDF. Draft failures are superseded by hash-bound final PASS receipts; no draft is delivered.

This PASS verifies the defense presentation, not institutional readiness. Administrative statuses remain 0 verified / 11 unknown / 29 user action / 9 conditional. No training, tuning, inference, new model metric or released-thesis edit. Phase 7C not started. GitHub sync is backup, not scientific validation.


---

## Phase 7C presenter QA — PASS (2026-10-04)

Parent checkpoint: `8e7d514ec8ad429dee88a85847d810d722101f2c`. The deck and PDF above retain exactly the same SHA-256 and content. Only speaking/presenter documentation and permitted project-state documentation changed.

- Six presenter deliverables: FULL, SHORT, EMERGENCY scripts; TIMING_MAP; TRANSITIONS; CUE_CARDS. All three cover the same 13 main slides in order with the same scientific story. No backup is counted as main delivery.
- Full: 1263 spoken/transition words, 631.5 seconds at 120 kpm +53.5 seconds planned pauses =685 seconds /11:25. Short: 712 words, 356+84=440 seconds /7:20. Emergency: 460 words, 230+48=278 seconds /4:38.
- Timing is a transparent estimate, not a measured rehearsal. Full at 115 kpm approximately11:52; short at110 approximately7:52; emergency at110 approximately4:59, holding planned pauses constant. Every slide fits its allocation at the120kpm planning pace. Slow delivery/interruption still requires rehearsal and compression; no extreme speaking speed assumed.
- Numerical statements checked against DEFENSE_SOURCE_OF_TRUTH.md and DEFENSE_NUMBER_SHEET.md. Spoken rounding is labelled sekitar; exact CSV values remain in authoritative source/backup tables. Principal slide titles/numbers also checked directly in the actual PPTX.
- Forbidden asserted claims: **0 violations**. DO NOT SAY/danger examples and negative disclaimers reviewed as cautions, not positive scientific claims. Context review covers all three scripts and both guidance files.
- Independent primary-evidence review: **PASS**, no remaining required fixes; bound to all six final file hashes in qa/PRESENTER_EVIDENCE_REVIEW.md. Deterministic evidence: qa/presenter_validation.json.
- Corrected during presenter QA: non-final emergency transition markers now continue;12→13 introduces saran; H+1 is not always the next calendar day; emergency results/conclusions retain period scope; data count explicitly includes window construction; source section locators refined. No correction required in the frozen deck.
- Twelve main-slide transition routes, 13 compact cue cards, all per-slide full fields, per-slide short KEEP/COMPRESS/SKIP EXPLANATION, emergency one-sentence slides3/6/7/11, pronunciation guide and six practical recovery situations verified.
- Frozen Phase7B files checked by SHA-256. PPTX/PDF, notebook, released thesis, all frozen results/models/figures, references and other source files unchanged. Existing Phase7B QA content retained byte-for-byte before this append.
- Graphify used read-only as a legacy relationship map (17 reachable nodes); its legacy rankings are not presenter evidence. Scope is settled under DECISIONS.md D6; grill-me stress testing is applied to speaking risks/claim limits. Research skill supplied independent source-based review, without new scientific research.
- Actual timed rehearsal and administrative approvals remain unverified. No training/tuning/inference, new metric, significance/profit claim or Phase7D. GitHub backup is not scientific validation.
