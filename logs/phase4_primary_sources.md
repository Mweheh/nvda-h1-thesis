# Phase 4 primary-source evidence and conservative interpretation

Scope: primary-source reading and unchanged local CSV/manuscript excerpt inspection only. Phase 3 PASS checkpoint supplied by parent: `1d77c6fef9452340c32034a178a58eeafa2825df`. No tests, p-values, confidence intervals, inference, training, retuning, hypothesis rewriting, or DOCX/reference edits were performed. Only this research note was written.

## Forecast comparisons and hypothesis limits

**Source-confirmed scope.** Diebold and Mariano (1995), *Comparing Predictive Accuracy*, tests equal accuracy of two competing forecasts, accommodates a range of loss functions, and allows serially and contemporaneously correlated forecast errors. Thus a numerical difference between aggregate RMSE values is not itself the formal statistical test described by this work. [Original journal article, DOI and publisher abstract](https://doi.org/10.1080/07350015.1995.10524599).

A useful conceptual formulation for a squared-error comparison is `d_t = (actual_t - forecast_A_t)^2 - (actual_t - forecast_B_t)^2`, with an equal-expected-loss null. This is a prospective design description, not a computed test. Comparing aggregate RMSE alone omits the aligned per-date loss differential and its sampling uncertainty. A test of two selected forecast sequences does not establish universal superiority of LSTM/GRU over every XGBoost/RF specification. Dependence cannot be dismissed merely because the horizon is H+1; it must be addressed by an appropriate design rather than assumed absent.

Diebold's author-authored institutional follow-up explicitly distinguishes comparing forecasts from comparing models and discusses historical comparative performance. This supports limiting the present conclusions to the frozen forecasting exercise. [Diebold (2012), Penn institutional working paper 12-035](https://economics.sas.upenn.edu/sites/default/files/filevault/12-035.pdf).

White (2000) defines data snooping as reusing data for inference or selection and warns that apparently good results may arise by chance. For this repository, choosing favourable pairs, loss functions, directions, bandwidths or event subperiods after seeing holdout outcomes must be disclosed as exploratory; it cannot retroactively establish a prespecified confirmatory design. [White (2000), original Econometrica publisher abstract](https://onlinelibrary.wiley.com/doi/abs/10.1111/1468-0262.00152).

**Access limitation.** The original DM publisher abstract and the Penn author's indexed abstract were retrieved; direct full-text PDF opens were unavailable. Exact asymptotic assumptions, long-run variance/bandwidth choices, finite-sample correction, one/two-sided alternatives and multiplicity design are **EXTERNAL VERIFICATION REQUIRED before any formal implementation**. No choice or result is inferred from an unavailable full text. The NBER t0169 landing page currently exposed an apparently unrelated abstract, so its abstract was not used as evidence.

**Repository interpretation and recommendation.** P244 states a significant RMSE-difference null between the DL and ensemble groups; P245 states significant lower RMSE for LSTM or GRU. P246 then treats a substantial difference as H1 acceptance, and P672 accepts H1 using stale metrics and architecture narrative. Those statements are not validated by descriptive ranking. The undefined group comparison also needs an explicit estimand/pairing before any formal test can answer it.

Recommend **descriptive Path A**: report the frozen numerical metrics and matched-date observed performance, discuss limitations, and state that formal statistical superiority/H1 acceptance has not been established. Preserve the original hypotheses as historical manuscript claims until wording revision is separately authorized. Any future formal analysis must first state the loss, comparison pairs/group definition, alternative, dependence treatment and multiplicity policy, and disclose that final-test predictions have already been exposed. This recommendation is an interpretation of the sources and project state, not a theorem or test result.

## NVIDIA corporate actions versus CSV adjustment inference

**Officially confirmed events:** NVIDIA's 2021 investor FAQ confirms the four-for-one split, distribution July 19, and split-adjusted trading July 20, 2021. [NVIDIA 2021 Stock Split FAQ, pp. 1-2](https://investor.nvidia.com/files/doc_downloads/doc_faq/06/21/NVIDIA-2021-Stock-Split-FAQ.pdf). The company's 2024 FAQ confirms a ten-for-one split: record date June 6, distribution/effective split after market close June 7, and split-adjusted trading June 10, 2024. June 10 is the trading-basis date, not the distribution date. [NVIDIA 2024 Stock Split FAQ, pp. 1-2](https://investor.nvidia.com/files/doc_downloads/2024/05/NVIDIA-2024-Stock-Split-FAQ.pdf).

**Observed local dataset values:** all nonzero `Stock Splits` rows in the immutable `NVidia_stock_history.csv` are:

| Trading date | Stock Splits value | External status in this note |
|---|---:|---|
| 2000-06-27 | 2.0 | CSV observation only |
| 2001-09-10 | 2.0 | CSV observation only |
| 2006-04-07 | 2.0 | CSV observation only |
| 2007-09-11 | 1.5 | CSV observation only |
| 2021-07-20 | 4.0 | Date/ratio match NVIDIA official FAQ |
| 2024-06-10 | 10.0 | Date/ratio match NVIDIA official FAQ |

The first four events were outside the requested 2021/2024 external check; do not describe them as externally verified here. The 2021 event is in the canonical pre-test region; the 2024 event is in the final holdout.

Adjacent CSV `Close` observations are 18.745868682861328 on 2021-07-19, 18.578413009643555 on 2021-07-20; 120.8780746459961 on 2024-06-07, 121.77999877929688 on 2024-06-10. The maximum observed Close within the canonical 2015-2024 filter is 135.5800018310547. These are inspected source numbers, not fresh forecast outputs.

The absence of a fourfold/tenfold discontinuity is **consistent with** a historical adjustment basis, but is not proof of the vendor's exact adjustment formula, retrieval settings, split/dividend policy, or point-in-time availability. NVIDIA confirms its corporate actions; it does not certify this CSV's historical OHLC/volume transformations. Exact dataset/vendor adjustment semantics remain **EXTERNAL VERIFICATION REQUIRED**. Retrospective adjustment versus point-in-time data availability should be disclosed as a limitation, not silently changed in the frozen experiment.

P576's claim that this dataset moves above USD 800 conflicts with the observed frozen CSV units/range. Its claim that visual growth statistically proves nonstationarity is unsupported by visual inspection alone. This note does not assert that the dataset is stationary or run a stationarity test. Corporate-event date matching also does not establish that a split caused any particular forecast error or model ranking.

## Evidence boundaries

This note confirms source-event dates/ratios and primary-paper scope, and flags local manuscript claims needing revision. It does not establish statistical significance, causation, profit, generalization to other instruments/regimes, or vendor-adjustment provenance. No original scientific/reference evidence was altered.
