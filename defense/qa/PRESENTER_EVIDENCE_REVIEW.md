# Phase 7C presenter evidence review

**PASS.** All six final presenter documents pass the independent claim, number, cross-version story, transition and planning-arithmetic review. No unresolved critical factual inconsistency, unsupported spoken scientific assertion or practical transition blocker remains. This is source-only evidence review, not new research, model execution, measured rehearsal or administrative certification.

Authority: frozen Phase 7B checkpoint `8e7d514ec8ad429dee88a85847d810d722101f2c`. Reviewed every SCRIPT paragraph and spoken transition in FULL, SHORT and EMERGENCY, plus the timing map, transition/recovery guide and cue cards. DO NOT SAY, forbidden examples and negative disclaimers were reviewed in context; they are training guidance rather than asserted research findings.

## Sources and exact claim boundaries

Primary files read: [SLIDE_CONTENT_MAP.md](../SLIDE_CONTENT_MAP.md), [slide_manifest.json](slide_manifest.json), [DEFENSE_SOURCE_OF_TRUTH.md](../../DEFENSE_SOURCE_OF_TRUTH.md), [DEFENSE_NUMBER_SHEET.md](../../DEFENSE_NUMBER_SHEET.md), [SIDANG_QA.md](../../SIDANG_QA.md), [PAPER_WALKTHROUGH.md](../../PAPER_WALKTHROUGH.md), [CODE_WALKTHROUGH.md](../../CODE_WALKTHROUGH.md). Current sections, not archived earlier-phase status, govern the review. Metric, baseline and prediction CSV hashes were rechecked against results/run_manifest.json; no forecasts were computed.

SOT below means DEFENSE_SOURCE_OF_TRUTH.md. Map locators identify the corresponding frozen final slide, including its source artifact and precision policy.

| Spoken claim / number | Presenter locator | Authoritative source and limit | Result |
|---|---|---|---|
| Exact thesis title; Fathur Achmad Hanafi | All versions slide 1 | SOT §1; map slide 1. Exact title content appears once in spoken SCRIPT; headings are not reread | PASS |
| Four primary models; two recurrent/two tree methods; three research questions | Slides 1–3 | SOT §2,6; map 1–3. No new family, novelty or first-ever assertion | PASS |
| After-close origin, H+1 next trading row, available Close_t, target outside input | All versions slide 4 | SOT §3; CODE §4–6; map 4. Next trading day is not always next calendar day | PASS |
| 60 feature rows ×25 features; three-dimensional sequence; 1500 flattened columns | Slides 4,6 | SOT §3,5; NUMBER_SHEET shapes; CODE §6,9. Lag identity survives flattening. Full/short disclose older raw rolling history | PASS |
| Raw 6442; canonical 2321 after preparation/window construction | Full slide 4; all versions canonical count | SOT §4; NUMBER_SHEET data. Intermediate 2430/2380 are not mislabelled as canonical samples | PASS |
| 80/20 chronological split; 1856 pre-test; 465 final; 2022-10-21..2024-08-28 targets | Full slide 5; compressed split/465 statements | SOT §4,14; map 5/B3. Sample-based integer split, not raw-row split | PASS |
| Selection pre-test only; chronological internal validation; internal-train scaler; fresh final pre-test fit | Slides 5,7 | SOT §7,14–15; CODE §7–12; map 5/7/B5. Legacy/baseline exposure is still acknowledged | PASS |
| Five folds; 8 trials/network; 25 XGB/20 RF candidates | Full slide 7; cue 7/number-pronunciation table | SOT §7; NUMBER_SHEET selection. Unequal budgets limit causal fairness claims | PASS |
| GRU lowest RMSE/MAE/MAPE and highest R² among four primary models on evaluated period | All versions slides 8,12 | SOT §8–9; metrics CSV; map 8/12. Aggregate descriptive result, not universal winner | PASS |
| GRU RMSE ≈32.97; RF DA ≈45.38% | All versions slide 8 | Exact 32.969095097845752 and 45.376344086021504%; SOT §8. Spoken approximations marked sekitar | PASS |
| Persistence reference; RMSE ≈2.25; R² ≈0.996 | Full/short slide 9; emergency RMSE; cue 9 | Exact 2.2456766405558195 and 0.99576265559352262; SOT §8–11. Level beats all four; no trading usefulness inference | PASS |
| Predicted change zero; one actual tie among 465; persistence DA ≈0.22% | All versions slide 9 | Exact 0.21505376344086022%; SOT §9,13; baseline/prediction CSV. 0.22% is not 22% | PASS |
| DA aligned against each sample's Close_t, not adjacent predictions | Full/short slide 7; recovery guidance | SOT §13; CODE §14; map 7/B4. Three-way signs, no automatically justified 50% chance test | PASS |
| Pre-test target max ≈33.32; test actual max ≈135.58; 317/465 above pre-test maximum | All versions slide 10 | Exact 33.32164764404297 /135.5800018310547; SOT §12; NUMBER_SHEET diagnostics; map 10 | PASS |
| Underprediction consistent with difficulty following higher levels; no isolated cause | All versions slide 10 | SOT §12,15; PAPER BAB IV; map 10. No proven architecture/scaling/extrapolation/flattening mechanism | PASS |
| One equity/horizon/main seed; unequal budgets; no confirmatory test/backtest | All versions slide 11; emergency legacy disclosure on slide 5 | SOT §14–16,19; SIDANG_QA §20–29; map 11/B8. No significance/H1 acceptance/profit/fully-blind assertion | PASS |
| Future broader coverage, comparable budgets, fresh prespecified holdout/tests and economic evaluation | Slide 13/recovery guidance | SOT §16,19; PAPER BAB V; map 13. Clearly prospective, not completed experiments | PASS |

## Same scientific story in three versions

All versions preserve: common H+1 contract/information → chronological selection/test separation with historical-exposure limit → GRU primary level leader/RF primary DA leader → persistence stronger at level but zero-change direction limitation → range/underprediction diagnostic without causal isolation → descriptive limits and prospective work. Compression changes detail, not target, ranking, baseline status or inferential scope. Emergency slides 8 and 12 explicitly retain period scope. Emergency slides 3,6,7,11 each contain one SCRIPT sentence.

No positive spoken assertion of universal superiority, statistical significance/H1 acceptance, profitable trading, historically fully-blind test, destroyed chronology, proven single cause, or evaluated nominal price above 800 was found. Source Close units are not independently certified as dollar units or relabelled as percent. Forbidden examples in guidance are not spoken findings. Negative disclaimers remain unambiguous.

## Transitions and backup/practical handling

All 12 routes from 1→2 through 12→13 exist for each version. Full/short spoken transitions match the companion table and move forward. Emergency silent-click routes say to continue; only slide 13 closes/questions. Emergency 12→13 now correctly introduces saran. Metadata, silent-click markers, cue guidance and danger examples are not read aloud.

Backup routing is correct: B1 selected configurations; B2 features; B3 counts/dates; B4 metric/DA definitions; B5 leakage/exposure; B6 split/vendor semantics; B7 exact metrics; B8 limitations. Guidance correctly says not to guess decimals, to stop/listen to interruption, clarify a question, use relevant backup evidence and return, and distinguish uncertain facts from analyses not performed. No unverified vendor statement or promised future result is introduced.

Natural Indonesian SCRIPT text connects technical terms to their purpose rather than only reading tables. Actual rehearsal should check the long exact title, acronym/algorithm pronunciation, number pronunciation, differentiation of level from direction, and returning after interruption. Remember 0.22%, not 22%; say sekitar for spoken rounding; do not read DO NOT SAY as claims. These are practical rehearsal cautions, not unresolved factual blockers. No actual rehearsal is claimed.

## Timing arithmetic — planning only

Counts include SCRIPT plus spoken transitions, excluding headings, labels, guidance, silent-click instructions and closing markers. Independently recomputed final counts:

| Version | Words | Speech at 120 kpm | Planned pauses | Allocated duration |
|---|---:|---:|---:|---:|
| FULL |1263|631.5 seconds|53.5 seconds|685 seconds /11:25|
| SHORT |712|356 seconds|84 seconds|440 seconds /7:20|
| EMERGENCY |460|230 seconds|48 seconds|278 seconds /4:38|

All per-slide planned pauses are nonnegative; all 13 slides occur in order. Timing-map cumulative checkpoints/totals agree. Conditional sensitivity: full at 115 kpm ≈11:52; short at 110 kpm ≈7:52; emergency at 110 kpm ≈4:59. The same planned pauses are assumed. These are transparent estimates, not measured speeds or guaranteed limits. Pause budgets derive from the selected allocation, not independent stopwatch evidence. Actual delivery and interruption must be rehearsed; question time is outside the estimate.

## Resolved review findings

- Intermediate emergency fields wrongly looked like closing/questions markers: corrected to continue-slide instructions.
- Emergency 12→13 incorrectly reintroduced conclusions: corrected to Terakhir, saran in script and table.
- Short/emergency next-day wording could suggest next trading day never equals next calendar day: corrected to bukan selalu.
- Emergency ranking/conclusion period scope strengthened on slides 8 and 12.
- Full sample-count statement now explicitly includes window construction; exposure/limitation source locators corrected.

**Remaining required fixes: none.** Only this report was written by the reviewer. Frozen deck/science/manuscript files and existing QA were read only. No web research, model execution, new experiment, staging, commit or push occurred. Overall freeze/Git verification, actual rehearsal and administrative readiness remain separate parent/user responsibilities.

## Reviewed-document SHA-256

These hashes bind the review to the final six documents:

- `PRESENTER_SCRIPT_FULL.md`: `abb6094940efdc4068145b1ac21a61276c5aeb6b15669047f139b922827bfc06`
- `PRESENTER_SCRIPT_SHORT.md`: `98487a4a0ab5cda4aeef535b73da132300211ea7493d79f837cf5341d3060008`
- `PRESENTER_SCRIPT_EMERGENCY.md`: `113b0418a14f6c6d489c5cac5f01112ae4bb08ba789192c7e045b55b9d0dc196`
- `PRESENTER_TIMING_MAP.md`: `1aeb3ffc894cbc23065a09a64188dda5a470abf433330952949b5f83f55bf69f`
- `PRESENTER_TRANSITIONS.md`: `3ee5b46e31ef36926e2c30aa0736a11157ed8170212132b3853b9dbb8dd1be86`
- `PRESENTER_CUE_CARDS.md`: `bc9c96c0ab59401de9d528beac11b34bae486baf5a4be9fd16d31b5e3640728a`
