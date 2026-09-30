# Data dictionary

Canonical NVidia_stock_history.csv:6442 rows,8 columns;1999-01-22 through2024-08-28. Ascending Date strings, no duplicate Date strings or empty fields. Seven numeric columns parsed successfully; all Close values positive (range0.03129119426012039–135.5800018310547). This is not a verified exchange-calendar/vendor accuracy audit. See logs/data_inspection.json.

| Raw field | Meaning and limit |
|---|---|
| Date |Session timestamp with -05:00/-04:00 offsets; deliberate session-date normalization needed |
| Open, High, Low, Close |Recorded OHLC; notebook interprets USD, vendor/split/dividend adjustment basis unverified |
| Volume |Recorded volume; source convention unverified |
| Dividends |Corporate-action amount; not a current input feature |
| Stock Splits |Split ratio/event; not a current input feature |

Working code filters Date>=2015-01-01. Actual Phase 2 row stages: raw 6442; after cleaning 6442; after date filter 2430; before feature dropna 2430; after feature dropna 2380; canonical 60-day samples 2321. Counts are derived from the source, not cached EDA.

## Canonical 25 input features (unchanged source order)

Exact cell 13 order;25 features:
| Position | Feature | Code definition |
|---:|---|---|
| 1 | `Open` | Recorded session-t open price |
| 2 | `High` | Recorded session-t high |
| 3 | `Low` | Recorded session-t low |
| 4 | `Close` | Recorded session-t close |
| 5 | `Volume` | Recorded session-t volume |
| 6 | `MA7` | Trailing7-row Close mean including t |
| 7 | `MA20` | Trailing20-row Close mean including t |
| 8 | `MA50` | Trailing50-row Close mean including t |
| 9 | `RSI` | ta RSIIndicator(window=14); version not pinned |
| 10 | `MACD` | ta MACD default line; exact defaults/version must be pinned |
| 11 | `MACD_signal` | ta MACD default signal |
| 12 | `MACD_diff` | ta MACD line-signal difference |
| 13 | `BB_upper` | ta BollingerBands(window=20) upper band |
| 14 | `BB_lower` | ta BollingerBands(window=20) lower band |
| 15 | `BB_width` | ta library Bollinger width; verify units/version |
| 16 | `Volume_MA10` | Trailing10-row volume mean |
| 17 | `Daily_Return` | Close.pct_change(), fractional return |
| 18 | `Volatility_10d` | Trailing10-row sample std of Daily_Return |
| 19 | `HL_range` | High_t-Low_t |
| 20 | `Lag_Close_1` | Close shifted1 prior trading row |
| 21 | `Lag_Close_2` | Close shifted2 prior rows |
| 22 | `Lag_Close_3` | Close shifted3 prior rows |
| 23 | `Lag_Close_5` | Close shifted5 prior rows |
| 24 | `Lag_Return_1` | Daily_Return shifted1 prior row |
| 25 | `Lag_Return_2` | Daily_Return shifted2 prior rows |
## Targets and date keys

Target_Close at origin t = recorded Close_(t+1), obtained with shift(-1) before dropping unlabeled rows. Target_Date is the date of that next observed trading row. Neither belongs to FEATURE_COLS.

Target_Diff = Target_Close-Close_t: **DIAGNOSTIC / NOT USED AS PRIMARY COMPARISON TARGET** for any of the four models.

forecast_origin_dates identifies t after its close; current_close_t is its legal observed Close. target_dates identifies t+1; target_close_t_plus_1 is the common supervised label. Every canonical input window covers exactly t-59..t inclusive. Trees flatten this same window in oldest-to-newest row order, 25-feature order within each day (1500 fixed lag-position columns).

Date timestamps are converted with utc=True, made timezone-naive and normalized to session dates; duplicates are rejected. Phase 2 validates next-row dates against source data, not an external exchange calendar. Source adjustment conventions remain unverified. ta=0.11.0 was used for lightweight verification; exact Phase 3 runtime versions remain to be frozen.

Pre-test targets 2015-06-10–2022-10-20; final targets 2022-10-21–2024-08-28. Prediction records retain origin_date, target_date, Close_t, actual_Close_t_plus_1 and predicted_Close_t_plus_1. Persistence uses the same dates/actuals. See logs/phase2_validation.json.
