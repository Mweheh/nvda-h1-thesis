# Data dictionary

Canonical NVidia_stock_history.csv:6442 rows,8 columns;1999-01-22 through2024-08-28. Ascending Date strings, no duplicate Date strings or empty fields. Seven numeric columns parsed successfully; all Close values positive (range0.03129119426012039–135.5800018310547). This is not a verified exchange-calendar/vendor accuracy audit. See logs/data_inspection.json.

| Raw field | Meaning and limit |
|---|---|
| Date |Session timestamp with -05:00/-04:00 offsets; deliberate session-date normalization needed |
| Open, High, Low, Close |Recorded OHLC; notebook interprets USD, vendor/split/dividend adjustment basis unverified |
| Volume |Recorded volume; source convention unverified |
| Dividends |Corporate-action amount; not a current input feature |
| Stock Splits |Split ratio/event; not a current input feature |

Code filters Date>=2015-01-01. Stored EDA reports2430 rows starting2015-01-02; it is historical output. Current Fixed engineered counts/test dates have not been run. Do not call6442 the filtered2015–2024 sample.

## Current Fixed input features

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

Target_Close_t=Close_(t+1) by shift(-1); Target_Diff_t=Target_Close_t-Close_t. Difference is current tree implementation, not approved primary comparison target. Last unlabeled row and indicator warm-up NaNs are dropped; exact counts need later evidence.

Future evaluation records: run_id, model, origin_date, target_date, Close_t, actual_Close_t_plus_1 and predicted_Close_t_plus_1. Fixed test_df.index represents origin dates; target dates are next observed rows. Require unique sorted target dates identical for four models and baseline. Feature availability is after close at t. No data acquisition or alteration occurs here.
