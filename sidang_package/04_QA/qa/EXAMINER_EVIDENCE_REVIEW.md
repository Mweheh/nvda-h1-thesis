# Examiner Evidence Review — Phase 7D

**Verdict: PASS — defense preparation only.** Forbidden asserted claims: 0. No unresolved required content fix. This is not a certification of institutional readiness, forecasting profitability, or measured rehearsal performance.

## Review provenance and limits

The research-skill background reviewer independently inspected all seven drafts against the frozen sources and communicated its findings. It reported no scientific blocker after all seven answer files, then directly checked the final H14/R48 wording. Its attempt to write this report ended at the account usage limit. The primary agent consolidated those completed review findings here, performed the deterministic checks, and bound this report to the final document hashes below. This is not a claim that the background agent wrote or signed this file; final acceptance and hash binding are the primary agent's responsibility.

Authoritative parent: 8ad98b26247590cac5436c281e696f01cd20d339, Prepare thesis defense presenter scripts. Initial working tree clean. All prior tracked files unchanged at the content-verification snapshot. PROJECT_STATE.md may receive the permitted Phase 7D status update; no source, scientific, release, slide, presenter, or existing Q&A file is edited.

## Reviewed content and claim ledger

| Claim group | Frozen evidence and locator | Review finding |
|---|---|---|
| Contract and information | DEFENSE_SOURCE_OF_TRUTH.md §3–5; RESEARCH_CONTRACT.md; CODE_WALKTHROUGH.md; release PDF Bab III | Close_(t+1), after-close origin, feature rows t−59 through t; label outside window. Target_Diff diagnostic only. MA50 can depend on older raw history; no assertion that raw dependencies stop at 60 days. |
| Representation and alignment | results/run_manifest.json; results/predictions_final.csv; release §3.4–3.8 | 25 features, 60-row window, tree dimension 1500, common actual/current close/target dates. Flatten retains lag-position columns. Scaling is numerical preprocessing, not additional information. |
| Counts and dates | DEFENSE_NUMBER_SHEET.md; run_manifest.json; phase4/data_split_audit.json | 6442 raw, 2430 period, 2380 engineered, 2321 samples; 1856 pre-test/465 test; 1670/186 internal. Pre-test target dates 2015-06-10 through 2022-10-20; test 2022-10-21 through 2024-08-28. |
| Hyperparameters and duration | results/hyperparameters_final.json; model_selection histories; selected .keras config.json | LSTM 96/16, Dense 32, external dropout≈0.3, lr≈0.0003069273, final 33 epochs. GRU 32/112, Dense 32, external dropout 0.2, lr≈0.0005509514, final 5. Selection history 48/20 is not final duration. Tree parameters match the frozen JSON. |
| Selection isolation | hyperparameters_final.json static_isolation; CODE_WALKTHROUGH.md; logs/phase3_model_selection_freeze.json; release §3.5–3.7 | Neural uses internal chronological validation; scalers only internal train for selection, pre-test for final refit. Tree TSS 5 gap0. No final-test tuner/validation/early-stopping/eval_set. Exposure of legacy/baseline is explicitly acknowledged; no claim of a newly pristine blind test. |
| Tuning/reproducibility boundaries | run_manifest and environment; SOT §7,14–15 | 8 trials per neural, 25 XGB candidates, 20 RF candidates; non-equivalent procedures and budgets. Same SEED42 throughout supported components, not different seeds by model. No multi-seed robustness or cross-hardware bitwise guarantee. Fixed model/scaler during rolling-origin test; no online retraining. |
| LSTM mechanism | release PDF physical24–26, equations2.8–2.13; lstm.keras config.json | Cell and hidden-state equations supported; stateful=False, two recurrent layers with external Dropout. No claim that recurrent_dropout=external dropout or that state carries across independent windows. |
| GRU mechanism | release PDF physical26–27; gru.keras config.json | High-level reset/update/hidden description supported. reset_after=True confirmed. Exact candidate/reset/update convention equivalence to printed theory is explicitly EVIDENCE LIMITED; no false exact mapping claim. |
| RF mechanism | release PDF physical28–29, equation2.18; logs/phase6r_diagram_validation.md; final parameters | Bootstrap with replacement; random candidate feature selection per split, not once per tree. Regression mean supported. OOB is pre-test diagnostic, not a chronological final-test substitute. |
| XGB mechanism | release PDF physical29, equations2.19–2.20; canonical code | Stagewise correction of objective loss with tree ensemble; squared-error/hist configuration. Boosting does not imply Target_Diff supervised labels. No final-test eval_set. |
| Metrics | EVALUATION.md; evaluator in canonical notebook; release PDF physical30–32 | RMSE/MAE Close units, MAPE percent actual-positive with no epsilon/clipping, R² mean-actual evaluation-sample reference, DA aligned to current Close_t with three-way sign. Not adjacent prediction differences or profit. |
| Result ranking | metrics_final.csv, baseline_metrics.csv, number sheet; release Bab IV | GRU best level only among four primary implementations; RF highest primary DA. Persistence wins all level metrics. Negative R² does not establish universal algorithm failure; DA<50 is descriptive, not a formal coin-test result. |
| Persistence sign identity | number sheet and frozen predictions | 260 up/204 down/1 unchanged; predicted change0 always; 1/465×100≈0.215%. Low DA and strong level metrics are not contradictory. Baseline is labelled REFERENCE BASELINE, not a fifth primary algorithm. |
| Distribution shift and yearly diagnostics | phase4/data_split_audit.json; diagnostic_summary.csv; metrics_by_year.csv | Target maxima≈33.32/135.58, 317/465 test targets above pre-test maximum; underprediction observed, no sole-cause attribution. 49/250/166 annual sample counts describe partial/unequal periods, not independent replications. |
| Corporate actions/data provenance | logs/phase4_primary_sources.md; SOT §17; NVIDIA FAQ audit; phase4/data_split_audit.json | Split-adjusted trading dates 2021-07-20 and 2024-06-10 supported; series consistent with adjusted history. Vendor/dividend/volume/point-in-time semantics not fully certified; split alone not asserted causal. |
| Inference and contribution | STATISTICAL_CLAIMS_DECISION.md; SOT §16,18–19; release §5.1–5.3 | Path A descriptive, no confirmatory H0/H1 decision, p-value, CI or DM. Engineering alignment/provenance distinguished from empirical research contribution. No new algorithm/theory/first-ever claim, no universal family effect, no profit or deployment recommendation. |

## Coverage, support, and speaking estimates

80 meaningful master questions in 20 categories; 32 hard questions including all 30 mandated challenges plus library/contribution and family-title attacks; 60 rapid-fire pairs; 15 six-turn follow-up chains; 20 traps; 12 whiteboard topics; 25 mock-session questions across five rounds. All master/hard short answers meet 2–4 spoken-sentence formatting. Each master has the six required fields and source locators. Mock questions precede a separate answer key, with a 36-minute plan and no claim the rehearsal occurred.

Evidence-limited responses: **49 entries**, counting repeated formats separately:18 master, 1 hard, 4 rapid, 16 individual student chain turns, 5 trap safe answers, 1 whiteboard script, 4 mock answers. These correspond to 18 unique master topics; examples in the uncertainty policy and contribution-script variants are not extra questions. See examiner_validation.json for every flagged ID. Limits include absent parameter counts, exact GRU convention mapping, unresolved vendor semantics, no causal attribution, no formal inference, no multi-seed/generalization/profit/latency/alternative-target experiments. An honest supported statement that an experiment was not performed need not itself become an unsupported scientific finding.

Timing is estimated, not measured: whiteboard 42–53 words, 21–26.5seconds at120words/minute, leaving 3.5–9seconds for drawing/pauses to target 30seconds. Contribution levels 23/76/218 words use 11.5/38/109seconds plus 3.5/7/11seconds of pauses to target 15/45/120seconds. Rapid-fire 10–21 words uses 5–10.5seconds before pauses. Actual rehearsal remains the student's task.

## Forbidden-claim review

Questions, TRAP statements, examiner challenges, DO NOT SAY/HINDARI examples are adversarial prompts, not accepted assertions. Answer prose, deep responses, whiteboard explanations, contribution scripts, mock keys, and uncertainty policies were reviewed in context. Forbidden asserted claims: 0. No fabricated significance/H1 decision, trading profit, universal superiority, optimal60/25 ablation result, first-ever novelty, pristine unseen test, or sole-cause tree-failure explanation remains.

Concrete correction: H14/R48 originally allowed an ambiguous reading that seeds differed by model. Final wording separates different budget/preprocessing/inductive bias from untested cross-seed robustness. All models' common SEED 42 remains clear. No scientific artefact was changed to make this correction.

## Final document SHA-256 binding

These hashes were computed by the primary agent after all corrections. Any later content edit invalidates this binding and requires revalidation.

| Document | SHA-256 |
|---|---|
| defense/EXAMINER_QA_MASTER.md | 3a32fb71b8cbd48a613a1aa12444f0e35cad0d23d0d4e4edcbd59f8b2161e3a4 |
| defense/EXAMINER_QA_HARD.md | 17b26533018683f4130c63fb0ab4c48781d88e5607af0724a966c02a64c3b865 |
| defense/EXAMINER_RAPID_FIRE.md | 7f97861f16f608c1b97dabaa5ee997c162d20d161c0722e5d338673ffa405f2d |
| defense/EXAMINER_FOLLOWUP_CHAINS.md | 4da5791c7ce985dc688d3c7a7f598c6c3549a0db07e3da8331237246d7578fd9 |
| defense/EXAMINER_TRAPS.md | 8942466f19bc148cf4109f70de42446f586b51db19b9740e5f09c7180f857dec |
| defense/EXAMINER_WHITEBOARD.md | 5313fb7113585cf7c0a528efdb0650c91006a2f530921ac6cf8769a210a362c9 |
| defense/DEFENSE_MOCK_SESSION.md | b3c674735683641c289d47d22285b574effca59d764d12512594dcb735ff0911 |

## Acceptance boundary

Phase7D PASS means evidence-grounded examiner preparation is complete. Institutional/supervisor approvals remain unresolved (0 verified / 11 unknown / 29 user-action / 9 conditional in the existing administrative record); the thesis is NOT administratively sidang-ready. Window/feature/target ablations, seed robustness, new blind holdout, vendor certification, inferential and investment-utility evaluation remain outside this work. Actual mock/rehearsal has not been performed. Phase7E not started.
