# Independent diagram-content audit - Phase 6R

Reviewed 2026-10-03 (Asia/Jakarta), read-only. Scope: all six files in `E:/Thesis/diagram`, plus the exact restored temporary `theory_lstm.png` and `theory_bagging.jpeg`. Pixels were inspected individually; notebook JSON and frozen manifests were read statically. No notebook/model execution, image generation, diagram/DOCX/source changes, or PDF/layout approval occurred. Only this note was written.

## Findings

| Inspected image | Scientific classification | Actual visible finding |
|---|---|---|
| `diagram_1062599628056995263.png` | Correct as a bagging illustration; incomplete as full RF | Bootstrap S1/S2/SN feed individual regression trees, whose predictions are aggregated by mean. This agrees with regression bagging. Per-node random feature selection is absent; the caption "Proses Bagging pada Random Forest" does not claim to show the complete RF algorithm. |
| Exact restored `theory_bagging.jpeg` | Same classification | Exact byte match to the bagging file above and Phase5 rId10, `word/media/image3.jpeg`, caption Gambar 2.2. No literal tree count, depth, feature fraction, or metric contradicts frozen settings. |
| `diagram_lstm.png` | Incorrect computation topology | The three LSTM defects detailed below are visible. |
| `diagram_lstm1.png` | Incorrect computation topology | Horizontal rearrangement retains the same defects. |
| Exact restored `theory_lstm.png` | Incorrect computation topology; release blocker | Phase5 rId9, `word/media/image2.png`, caption Gambar 2.1. The same defects are visible in the exact restored image, despite its different layout from the supplied variants. |
| `diagram_1101167260800339445.png` | Incorrect as a diagram of the frozen study; also incomplete | "Normalisasi Min-Max Scaler" precedes "Data Splitting", before a shared DL/ensemble branch. That order and shared scaled inputs differ from the canonical implementation. "SMA, EMA, RSI, MACD" implies standalone EMA among inputs, whereas the 25 input columns contain MA7/MA20/MA50 and MACD components, no standalone EMA column. The final "Algoritma Paling Superior" overstates an unspecified overall ranking. |
| `diagram_8918313694076199459.png` | Incorrect as a diagram of the frozen study; also incomplete | MinMaxScaler precedes windowing and the train/test split, with both model families downstream. The canonical scaler-fitting order and unscaled tree representation differ. Checking missing values only before feature engineering omits later rolling/lag/target invalid-row handling. The displayed 60-window and 80/20 sample split are consistent shorthand. |
| `diagram_iterasi_fixed2.png` | Correct generic sliding-window concept, with qualification | Rows 1-60 predict row 61; rows 2-61 predict row 62; rows 3-62 predict row 63. Define "Hari" as successive observed trading rows. Subsequent windows use newly observed data, not recursively fed predictions. The drawing itself does not show recursive feedback or retraining. |

## LSTM: actual errors versus missing detail

For standard Keras LSTM without peepholes, gates i, f, o are sigmoid functions of x_t and h_(t-1), and candidate g is a tanh function of those inputs. The state/output identities are `c_t = f_t * c_(t-1) + i_t * g_t` and `h_t = o_t * tanh(c_t)`, with elementwise products. This is directly implemented in [Keras 3.13.2 LSTMCell](https://github.com/keras-team/keras/blob/v3.13.2/keras/src/layers/rnn/lstm.py#L195-L288), matching the frozen runtime version.

All three inspected LSTM drawings instead:

1. Direct forget/candidate arrows into the node labelled previous state `C_(t-1)`; that previous state must be an incoming operand, and the sum must produce current `C_t`.
2. Direct the input-gate "Multiply" edge into Candidate Cell, conflating candidate computation with the subsequent product `i_t * g_t`.
3. Direct `C_t` through "Tanh & Multiply" into Output Gate and then into `h_t`; the gate output must instead combine with `tanh(C_t)` to produce `h_t`.

These are substantive arrow/operation errors. Missing sigmoid/tanh labels and omission of experiment layer widths are separate completeness issues. A generic cell illustration need not show the stacked 96/16-unit model, Dense32 or dropout. Provenance cannot establish mathematical correctness.

## RF and workflow comparison

Regression forests average numerical tree predictions ([Breiman 2001, sections 11-12](https://www.stat.berkeley.edu/~breiman/randomforest2001.pdf)). The frozen RF uses 300 trees and max_features 0.7; its static constructor leaves bootstrap at the library default True. Per-split feature subsampling and bootstrap behavior are specified by [scikit-learn 1.6.1 RF documentation](https://scikit-learn.org/1.6/modules/generated/sklearn.ensemble.RandomForestRegressor.html). The bagging drawing is therefore acceptable under its existing narrow caption. If promoted to a full RF explanation, add random feature selection, sampling with replacement, and clarify the historical dataset node means the training partition. Indices 1/2/N do not assert that the experiment used only three trees.

Local primary evidence: `working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb`, zero-based cells 13/14/23/42/50/51; `results/run_manifest.json`; `results/hyperparameters_final.json`. Cells 13-14 build the same raw 60x25 windows for all four models, aligned to next-trading-row Close after the origin closes; then split 2321 canonical samples into 1856 pre-test and 465 final test. Neural selection scalers fit only the first 1670 pre-test samples and transform the following 186 validation samples. After selection, fresh neural scalers fit all pre-test samples and only transform final test. Trees receive raw flattened 1500-column windows. Five chronological CV splits tune the trees within pre-test data. Thus both workflow figures require substantive order/branch corrections if used to document this experiment.

Scaler parameters must be learned from training data, never the test set ([official leakage guidance, section 10.2](https://scikit-learn.org/1.6/common_pitfalls.html#data-leakage)). The pictures' ordering is misleading; it is not evidence that the frozen notebook actually leaked test data. Both workflows also omit explicit H+1 target alignment, internal selection/final refit, persistence baseline and directional accuracy. These omissions are incompleteness, not proof of a different executed method. The first workflow's EMA wording could denote an internal ingredient of MACD only if clearly qualified; it cannot denote a separate frozen input feature.

Primary URLs above were accessed 2026-10-03. No full Antigravity chat is needed to establish these visible content defects. This audit does not establish who authored the exact unmatched LSTM raster; the previously recorded human-confirmed Antigravity origin remains separate from independent image identity evidence. No performance plots from the legacy ZIP were restored.

## Exact inspected identity

Hashes below are SHA-256 of bytes read during this audit. Several supplied `.png` files are actually JPEG-encoded; that encoding/name discrepancy is unrelated to scientific correctness.

- `E:/Thesis/diagram/diagram_1062599628056995263.png`: JPEG, 688x775; `76762fc9e8e173044145f3e6bd6d9fb2c651040597fa2e25d1b322663e6f46ba`.
- `E:/Thesis/diagram/diagram_1101167260800339445.png`: JPEG, 922x1567; `624080822d37998cd2877f15f829302fc98c08fa2032b9310bc68a78abd2b888`.
- `E:/Thesis/diagram/diagram_8918313694076199459.png`: JPEG, 581x1782; `ed2662392505dac6eeab47e2b7b7365602507e4f9de0ba1d86601f20c524bc0c`.
- `E:/Thesis/diagram/diagram_iterasi_fixed2.png`: JPEG, 440x526; `aa669da64ec404a7191a9c9ea8b96bce573a049715f72f37f7a6c36a67caa9bb`.
- `E:/Thesis/diagram/diagram_lstm.png`: JPEG, 682x1015; `7fdfaf918b0e9de486c37cc2624f4bb5e2608380a6f9f17296e1117759321e70`.
- `E:/Thesis/diagram/diagram_lstm1.png`: PNG, 1877x418; `90075c9faeef7d67959931358606ea60f4840345df7eb98ddaa8a71f53378536`.
- `C:/Users/fathu/AppData/Local/Temp/nvda-phase6r-recovery-qa/theory_lstm.png`: PNG, 710x1015; `7e008f3729523bbfa7c89af49746edf5723ed8f37a13da186f01228602a694e3`.
- `C:/Users/fathu/AppData/Local/Temp/nvda-phase6r-recovery-qa/theory_bagging.jpeg`: JPEG, 688x775; `76762fc9e8e173044145f3e6bd6d9fb2c651040597fa2e25d1b322663e6f46ba`.

Read-only evidence hashes:

- `working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb`: `931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f`.
- `results/run_manifest.json`: `210bcd5faaef129e6a6f7afab9e1fe9549fe908d8db3d2612d8aa2a8dd24d7a5`.
- `results/hyperparameters_final.json`: `bc48b0cbe0ddb452bc339bb23ac318839b6004ef92f465ad2e2c4c148e62b32f`.
