# Decision on statistical claims

Recommend **PATH A — DESCRIPTIVE/EMPIRICAL COMPARISON**. No formal test, p-value, confidence interval or hypothesis rejection was computed. DOCX and hypotheses remain unchanged; Phase 5 not started. Phase 3 parent `1d77c6fef9452340c32034a178a58eeafa2825df`.

## Evidence

v5 paragraph locators in logs/SKRIPSI_FINAL_v5_text.txt: P244 significant-difference H0, P245 significantly lower RMSE H1, P246 substantial difference treated as acceptance, P672 old H1 acceptance. RMSE difference alone is not significance. Frozen protocol did not prespecify a formal paired test, loss differential, group estimand, dependence estimator, multiplicity policy or threshold. Final predictions have already been exposed; legacy holdout reuse is disclosed.

## Path A

State lower error on the held-out period: GRU has lower RMSE/MAE/MAPE and higher R2 than the other three primary models on 465 dates. Also report stronger Persistence level accuracy and higher RF primary DA. Disclose unequal search budgets, one stock/split/seed, historical exposure and source-adjustment limits. Do not accept H1 or reject H0; absence of formal evidence does not prove H0 true. Evidence: results/metrics_final.csv, baseline_metrics.csv and predictions_final.csv.

## Path B — design only, no execution

For fixed paired forecasts A/B, define d_i=L(y_i,p_Ai)-L(y_i,p_Bi). Squared-loss differential is (y_i-p_Ai)**2-(y_i-p_Bi)**2; negative expected differential favours A. Equal-expected-loss null: H0:E[d_i]=0. Other losses answer different questions and must be specified. Aggregate RMSE scalars alone omit paired uncertainty.

A dependence-aware test such as Diebold–Mariano compares mean differential with its sampling variability, accounting for serial dependence through justified long-run variance treatment. H+1 does not establish independence. Verify assumptions, HAC/bandwidth, finite-sample handling, one/two-sided alternative, pairs/group estimand and multiplicity policy before implementation. No bandwidth/test variant is chosen here. Comparing two selected forecast sequences is narrower than universal family superiority.

Any new test on already exposed results is **EXPLORATORY / SUPPLEMENTARY**, not retrospective confirmatory proof of original H1. Favourable post-hoc loss/pair/direction/subperiod selection requires disclosure. A confirmatory study needs prospectively fixed design and suitable new evidence, outside this audit.

## Primary-source basis and access limits

[Diebold and Mariano (1995), original article](https://doi.org/10.1080/07350015.1995.10524599) covers forecast accuracy and serially correlated errors. [Diebold's Penn follow-up](https://economics.sas.upenn.edu/sites/default/files/filevault/12-035.pdf) distinguishes forecasts from models. [White (2000), original publisher abstract](https://onlinelibrary.wiley.com/doi/abs/10.1111/1468-0262.00152) supports data-snooping caution.

Abstracts were available; full DM PDFs could not be retrieved. Exact implementation assumptions, variance/bandwidth and corrections are **EXTERNAL VERIFICATION REQUIRED** before future testing. Formula above describes the research question, not an implemented DM procedure. See logs/phase4_primary_sources.md for access evidence/limits.

## Consequence

H1 acceptance/significance is UNSUPPORTED; P246/P672 need later authorized wording revision. No original evidence or hypotheses were edited. Path A makes descriptive claims only.
