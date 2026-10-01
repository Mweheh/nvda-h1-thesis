# Scientific audit of frozen H+1 evidence

Phase 3 PASS parent `1d77c6fef9452340c32034a178a58eeafa2825df`. Phase 4 is analysis and claim-evidence freeze only. No training, search, fresh inference, optimization or formal statistical test occurred. Canonical/source notebooks, DOCX, CSV, reference/SOP sources, models, configurations, executed notebook and final predictions remain byte-identical. Phase 4 gate: logs/phase4_verification.json. Manuscript is NOT sidang-ready; Phase 5 not started.

## Contract and equal information

NVDA daily, forecast after day t closes, primary target Close_(t+1), H+1 one future trading row. One sample aligns origin date t, target date t+1, Close_t, actual Close_(t+1), and 25 FEATURE_COLS from t-59..t. Target is outside the 60x25 window; Target_Diff is diagnostic only. All four share samples/targets/dates. Recurrent pre-test/test shapes are (1856,60,25)/(465,60,25); raw flattened trees (1856,1500)/(465,1500). Persistence is REFERENCE BASELINE, not a fifth title algorithm.

Counts: raw 6442 (1999-01-22..2024-08-28); >=2015 filter 2430 (2015-01-02..2024-08-28); engineered 2380; samples 2321; pre-test 1856; final 465; internal 1670/186. Pre-test targets 2015-06-10..2022-10-20; final 2022-10-21..2024-08-28. Evidence: results/run_manifest.json, logs/phase3_model_selection_freeze.json and logs/phase3_local_final_verification.json.

Current final test is absent from selection/stopping. Recorded freeze precedes final fits and inference/exposure; no scientific post-test retuning was found in hashed records. Legacy holdout/baseline exposure prevents a newly blind-test claim. Equal information does not isolate family causality: architectures, scaling and search budgets differ and execution uses one seed.

## Quantitative conclusions

RESULTS_INTERPRETATION.md reports exact frozen metrics and all baseline differences. GRU leads primary aggregate error/R2 scores; RF leads their DA. Persistence has stronger level metrics but zero-change forecasts give only one correct directional tie out of 465. No combined ranking, significance or investment usefulness follows.

ERROR_ANALYSIS.md reports bias/medians/percentiles, 2,325 per-date diagnostics, 25 top-error observations and 15 yearly rows. Periods are unequal:49 dates in 2022 partial,250 dates in 2023 full calendar year within coverage,166 dates in 2024 partial. Trees lead the short 2022 level-error segment; aggregate family ordering is not universal. Extrapolation/regime mismatch is plausible, not proven cause.

## Stock splits and recorded units

| CSV trading date | Stock Splits | Within research period |
|---|---|---|
| 2000-06-27 | 2.0 | False |
| 2001-09-10 | 2.0 | False |
| 2006-04-07 | 2.0 | False |
| 2007-09-11 | 1.5 | False |
| 2021-07-20 | 4.0 | True |
| 2024-06-10 | 10.0 | True |

First four events are source observations only, not independently externally verified here. Research-period Close range is 0.4594532549381256 on 2015-01-07 through 135.5800018310547 on 2024-06-18. High maximum is 140.75999450683594. Full OHLC ranges and adjacent split prices are in results/phase4/data_split_audit.json.

2021-07-20 Close/previous-Close ratio is 0.9910670625058378, versus an unadjusted mechanical 1/4 ratio. 2024-06-10 ratio is1.007461436955727, versus 1/10. This is **consistent with** historical split-adjusted representation; it does not certify vendor split/dividend transformations, currency/volume conventions or point-in-time availability. Exact vendor semantics remain **EXTERNAL VERIFICATION REQUIRED**; frozen data is not changed.

[NVIDIA 2021 FAQ](https://investor.nvidia.com/files/doc_downloads/doc_faq/06/21/NVIDIA-2021-Stock-Split-FAQ.pdf) confirms 4:1 and adjusted trading 2021-07-20. [NVIDIA 2024 FAQ](https://investor.nvidia.com/files/doc_downloads/2024/05/NVIDIA-2024-Stock-Split-FAQ.pdf) confirms 10:1, distribution after close June 7 and adjusted trading June 10. Corporate events do not certify vendor transformations or establish error causation. Source access evidence: logs/phase4_primary_sources.md.

v5 P576 above $800 dataset description REQUIRES REWRITE. Visual growth alone does not statistically prove nonstationarity. This audit runs no stationarity test and claims neither stationarity nor nonstationarity.

## Claims and inference

CLAIM_EVIDENCE_MATRIX.md uses exactly the six requested classifications. Every result claim cites frozen Phase 3 evidence. Legacy scores/HPs are stale; original text remains unchanged. STATISTICAL_CLAIMS_DECISION.md recommends descriptive Path A and documents a prospective paired-loss Path B without running it. No H1 acceptance/H0 rejection is established. New post-exposure tests would be exploratory/supplementary.

## Evidence and reproduction

Prediction SHA-256: 5436dd4b1d9e5bf50fdcecbcac9619c7458d14b0e5c5bbc78b7479cc8ce2120a. Primary-metric SHA-256: 55efb0883a0165f1ad592f4dcbeef21a353cb0ce670d3ffdff0b596ce745c69c. All 91 Phase 3 artifact hashes and 11 source/working input hashes are rechecked before commit, together with archive/manifest/local verification and Phase 2 evidence.

logs/phase4_analyze_frozen.py performs deterministic descriptive calculation and plotting only. Existing local runtimes lacked matplotlib/Pillow; plotting packages were installed in a temporary isolated folder, with separate analysis versions in results/phase4/analysis_summary.json. Frozen Colab environment/requirements were not changed. A later rerun would overwrite only derived Phase 4 artifacts; preserve this checkpoint before refresh.

Full-precision derived CSV/JSON is in results/phase4/. Report/figure labels use presentation rounding. All eight new PNGs in figures/phase4/ are from frozen predictions/metrics, label Persistence REFERENCE BASELINE, and embed input hashes. ERROR_ANALYSIS.md links every figure; verification records image integrity, hashes and visual review. No old figure or hard-coded score is reused.

## Remaining blockers

Manuscript synchronization has not started: old scores/HPs/counts, winner/significance/flattening/price-history assertions need revision later. Vendor/dividend/volume/point-in-time semantics and exchange-calendar completeness remain unverified. Formal inference is absent; exact test implementation details need external verification if pursued. References, applicable SOP, manuscript rendering and defense preparation remain unresolved. Exact legacy figures ZIP and exact SOP filename were absent at Phase 1. DOCX/title unchanged; NOT sidang-ready; Phase 5 NOT STARTED.
