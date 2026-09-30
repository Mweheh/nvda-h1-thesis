# Frozen research contract

Freeze date: 2026-10-01 (Asia/Jakarta). Status: FROZEN FOR PHASE 1 under explicit user instruction. Source code does not override this contract.

| Field | Frozen value |
|---|---|
| Object | NVIDIA/NVDA daily data |
| Primary target | Close_(t+1) |
| Horizon | H+1, next observed trading session |
| Models | LSTM, GRU, XGBoost, Random Forest |
| Reported metrics | RMSE, MAE, MAPE, R2 |
| Secondary metric | Directional Accuracy |
| Reference baseline | Close_t -> Close_(t+1); prediction = Close_t |

Rules:
- Chronological evaluation.
- No shuffle of final holdout.
- Final test cannot be used for hyperparameter selection.
- Final test cannot be used for early stopping.
- Same final target dates.
- Same evaluation functions for every model and baseline, in recorded price units.

Prediction origin is after session t closes: current OHLCV features must be available by that origin. H+1 is the next available trading row, not the next calendar day. Vendor adjustment policy remains unresolved.

## Current implementation exception

**Target_Diff: CURRENT FIXED IMPLEMENTATION / NOT YET APPROVED AS PRIMARY COMPARISON TARGET.**

Fixed cell 12 defines Target_Close = Close.shift(-1) and Target_Diff = Target_Close - Close. Neural models learn scaled Target_Close; trees learn standardized Target_Diff and reconstruct Close_t + predicted difference. A common output horizon does not approve different training formulations for the primary comparison. No target approval or repair is inferred here.

Current 2015-onward filter, 80/20 split, 60-row sequence length and 25 features are observed code facts. Exact final target dates, final cutoff policy, fold boundaries, reproducibility environment, budgets and repetitions must be settled before later execution. Phase 2 is NOT STARTED.
