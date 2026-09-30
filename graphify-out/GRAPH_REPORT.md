# Graph Report - Thesis  (2026-10-01)

## Corpus Check
- Corpus is ~20,743 words - fits in a single context window. You may not need a graph.

## Summary
- 19 nodes · 20 edges · 4 communities
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Reference catalogue
- Temporal sequence targets
- Dataset and legacy claims
- Legacy flat targets

## God Nodes (most connected - your core abstractions)
1. `Local thesis bibliography catalogue` - 6 edges
2. `Legacy NVDA notebook guide` - 4 edges
3. `Legacy flat target: same-row Close exposed in features` - 3 edges
4. `Guide claim: 6,442 raw NVDA rows, 1999–2024` - 2 edges
5. `Guide claim: 2,430 filtered NVDA rows, 2015–2024` - 2 edges
6. `LSTM` - 2 edges
7. `GRU` - 2 edges
8. `XGBoost` - 2 edges
9. `Random Forest` - 2 edges
10. `Legacy sequence target: next Close after 60 input rows` - 2 edges

## Surprising Connections (you probably didn't know these)
- `Catalogue entry: Fischer Krauss financial-market LSTM 2018` --conceptually_related_to--> `LSTM`  [INFERRED]
  DAFTAR_REFERENSI_LENGKAP.md → Panduan_Lengkap_ML_NVDA.html
- `Catalogue entry: Cho et al RNN encoder decoder 2014` --conceptually_related_to--> `GRU`  [INFERRED]
  DAFTAR_REFERENSI_LENGKAP.md → Panduan_Lengkap_ML_NVDA.html
- `Catalogue entry: Chen and Guestrin XGBoost 2016` --conceptually_related_to--> `XGBoost`  [INFERRED]
  DAFTAR_REFERENSI_LENGKAP.md → Panduan_Lengkap_ML_NVDA.html
- `Catalogue entry: Breiman Random Forests 2001` --conceptually_related_to--> `Random Forest`  [INFERRED]
  DAFTAR_REFERENSI_LENGKAP.md → Panduan_Lengkap_ML_NVDA.html

## Hyperedges (group relationships)
- **Guide historical comparison; common target validity unverified** — panduan_lengkap_ml_nvda_lstm, panduan_lengkap_ml_nvda_gru, panduan_lengkap_ml_nvda_xgboost, panduan_lengkap_ml_nvda_random_forest, panduan_lengkap_ml_nvda_historical_results [EXTRACTED 1.00]

## Communities (4 total, 0 thin omitted)

### Community 0 - "Reference catalogue"
Cohesion: 0.40
Nodes (5): Local thesis bibliography catalogue, Catalogue entry: Chen and Guestrin XGBoost 2016, Catalogue entry: Gu Kelly Xiu Empirical Asset Pricing 2020, Unverified catalogue entry: Muncharaz time-series LSTM 2020, XGBoost

### Community 1 - "Temporal sequence targets"
Cohesion: 0.40
Nodes (5): Catalogue entry: Cho et al RNN encoder decoder 2014, Catalogue entry: Fischer Krauss financial-market LSTM 2018, GRU, LSTM, Legacy sequence target: next Close after 60 input rows

### Community 2 - "Dataset and legacy claims"
Cohesion: 0.50
Nodes (5): Guide description: chronological 80/20 split, Guide claim: 2,430 filtered NVDA rows, 2015–2024, Legacy NVDA notebook guide, Unvalidated legacy model rankings and metric claims, Guide claim: 6,442 raw NVDA rows, 1999–2024

### Community 3 - "Legacy flat targets"
Cohesion: 0.50
Nodes (3): Catalogue entry: Breiman Random Forests 2001, Legacy flat target: same-row Close exposed in features, Random Forest

## Knowledge Gaps
- **4 isolated node(s):** `Guide description: chronological 80/20 split`, `Unvalidated legacy model rankings and metric claims`, `Unverified catalogue entry: Muncharaz time-series LSTM 2020`, `Catalogue entry: Gu Kelly Xiu Empirical Asset Pricing 2020`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 5 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Local thesis bibliography catalogue` connect `Reference catalogue` to `Temporal sequence targets`, `Legacy flat targets`?**
  _High betweenness centrality (0.373) - this node is a cross-community bridge._
- **Why does `Catalogue entry: Breiman Random Forests 2001` connect `Legacy flat targets` to `Reference catalogue`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **What connects `Guide description: chronological 80/20 split`, `Unvalidated legacy model rankings and metric claims`, `Unverified catalogue entry: Muncharaz time-series LSTM 2020` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
## Phase 1 coverage and cost limits
Only HTML and reference Markdown were supported. Three DOCX conversions failed; ipynb/CSV/ZIP content is not represented. Separate notebook/v5 static audits provide the missing source evidence. No external bibliographic verification. Semantic extraction used one session sub-agent. Token counts displayed as zero by the library are placeholders; actual token usage and monetary cost were not exposed and are UNKNOWN, not zero-cost. This graph represents claims and relationships, not validated forecasting performance.
