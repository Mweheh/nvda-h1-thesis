# Defense evidence questions — Phase 4

Evidence answers only; NOT sidang-ready. DOCX, hypotheses and title are unchanged. Phase 5 NOT STARTED. Phase 3 parent: 1d77c6fef9452340c32034a178a58eeafa2825df. Results and diagnostic detail are in RESULTS_INTERPRETATION.md and ERROR_ANALYSIS.md; claim status is in CLAIM_EVIDENCE_MATRIX.md. The grilling decision frontier is recorded without expanding the authorized phase.

1. **Object and origin?** NVDA Close_(t+1), one trading day ahead after day t closes. The next retained trading row is outside the t-59..t input window.
2. **Fair targets and dates?** Four models share 465 final dates, 2022-10-21..2024-08-28, current Close_t and actual Close_(t+1). The 25 features over 60 days become recurrent 60x25 tensors or tree 1500-column inputs. Scaling and search budgets differ.
3. **Does flattening erase chronology?** Explicit recurrent structure differs; fixed lag-position columns remain. No causal explanation is established.
4. **Target_Diff primary?** No. It is diagnostic only; all primary targets are Close_(t+1).
5. **Final-test selection?** Current canonical calls and trace exclude it. Freeze precedes final fits and inference; no post-test retuning was found in records. Legacy exposure persists, so the holdout is not newly blind.
6. **Counts?** Raw 6442 (1999..2024); >=2015 filter 2430; engineered 2380; canonical samples 2321; pre-test 1856; final 465; internal train/validation 1670/186. These are distinct stages (results/run_manifest.json).
7. **Winner?** GRU leads primary RMSE 32.969095097845752, MAE 22.117786850467805, MAPE 28.824069710587651%, R2 0.086700172003245202. RF leads primary DA 45.376344086021504%. No universal or combined winner (results/metrics_final.csv).
8. **Beat Persistence on level accuracy?** None. Reference RMSE 2.2456766405558195, MAE 1.3670465079686975, MAPE 2.3847026994850262%, R2 0.99576265559352262. All four have higher DA, which measures different behavior (results/baseline_metrics.csv).
9. **Why low Persistence DA?** Prediction=Close_t implies zero change. Only one actual unchanged close exists among 465 (260 up, 204 down). DA compares origin-relative signs, not adjacent predictions.
10. **Negative R2?** Squared error exceeds a constant at the actual test mean. This denominator comparator is not a historical mean or deployable baseline.
11. **H1 accepted?** No formal evidence establishes it. A substantial RMSE difference is not significance. Path A is recommended; no H0 rejection, H1 acceptance or hypothesis edit occurred.
12. **DM later?** Paired per-date loss differentials require justified dependence handling, pairs/loss definitions and multiplicity design. After exposure, a new test would be exploratory/supplementary, not retrospective confirmation. Exact formal implementation needs primary-source verification.
13. **DL always beats trees?** No. Aggregate level ordering favours recurrent implementations here; trees lead the short 2022 segment. Budgets differ and family causality is not isolated.
14. **Dominant errors?** Primary biases are negative; 2024 RMSE spans 54.109457..70.501788. There are 317 test prices above the pre-test maximum 33.32164764404297. Largest LSTM/XGB/RF errors occur on 2024-07-10, GRU on 2024-06-18, Persistence on 2024-07-31. Extrapolation mismatch is plausible, not proven.
15. **Raw prices above $800?** Research Close maximum 135.5800018310547 contradicts that dataset narrative. Recent split events match NVIDIA; boundary continuity is consistent with adjustment. Vendor/dividend/point-in-time semantics remain unverified.
16. **Profit?** No strategy, transaction-cost, risk or tradable-timing evaluation exists. High R2/DA does not establish investment usefulness; no 50% chance benchmark is established here.
17. **Reproducibility?** Colab versions, seed 42, configuration, model/scaler hashes and prediction/run manifests are frozen. Best-effort reproducibility is not cross-hardware bitwise determinism. One seed and no repeated-run uncertainty limit inference.
18. **Unfinished?** Manuscript synchronization, references, SOP, rendering and defense preparation; source adjustment semantics. Phase 5 NOT STARTED. DOCX and title are unchanged.

## Decision frontier

| Question | Recommendation | Status |
|---|---|---|
| Statistical wording | Descriptive Path A; future post-exposure test exploratory | Hypotheses unchanged |
| Adjustment provenance | Obtain vendor/retrieval/point-in-time semantics | REQUIRES EXTERNAL SOURCE |
| Manuscript synchronization | Use frozen evidence in separately authorized phase | Not started |
| References and SOP | Verify exact sources and requirements | Unresolved |
