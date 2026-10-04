# Phase 7A — alur kode untuk sidang

Baca [DEFENSE_SOURCE_OF_TRUTH.md](DEFENSE_SOURCE_OF_TRUTH.md) untuk angka/interpretasi dan [DEFENSE_NUMBER_SHEET.md](DEFENSE_NUMBER_SHEET.md) untuk konfigurasi. Indeks sel **zero-based** pada working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb; kode hanya dibaca, tidak diubah/dijalankan pada Phase 7A. Otoritas eksekusi: results/executed/ dan frozen trace, bukan output legacy. Otoritas naskah: release/SKRIPSI_SIDANG_CANDIDATE.docx/PDF. Kontrak → preparation → selection → freeze → fresh pre-test fit → common test prediction → evaluation → descriptive explanation.

## 1. Data loading — sel 4

**WHAT THE CODE DOES:** Membaca CSV lokal setelah pemeriksaan hash; tidak mendownload atau mengganti sumber.

**WHY IT EXISTS:** Mengikat hasil ke sumber yang dibekukan.

**COMMON EXAMINER QUESTION:** Dari mana datanya?

**SHORT ANSWER:** Sumber operasional NVidia_stock_history.csv; keterangan Kaggle pada naskah tidak menyertifikasi semantik vendor.

Bukti: naskah §3.2; manifest input hashes.

## 2. Date sorting/filtering — sel 6

**WHAT THE CODE DOES:** Tanggal dikonversi UTC lalu dinormalisasi, diurutkan, missing rows dibuang, periode >=2015 disaring; tanggal unik meningkat ditegaskan.

**WHY IT EXISTS:** Mempertahankan urutan observasi perdagangan.

**COMMON EXAMINER QUESTION:** Mengapa 6442 bukan jumlah periode penelitian?

**SHORT ANSWER:** 6442 raw 1999–2024; filter memberi 2430 baris 2015-01-02–2024-08-28. Tidak mengisi hari libur.

Bukti: naskah §3.2/Tabel 3.1; run_manifest.

## 3. Feature engineering — sel 12–13

**WHAT THE CODE DOES:** Menghitung MA7/20/50, RSI, MACD, Bollinger, volume/return/volatilitas/range dan lag; memakai FEATURE_COLS berurutan 25.

**WHY IT EXISTS:** Memberi informasi harga/teknikal bersama tanpa fitur masa depan.

**COMMON EXAMINER QUESTION:** Apakah semua informasi hanya 60 hari mentah?

**SHORT ANSWER:** Tidak: 60 baris fitur; rolling indikator di baris awal dapat memakai raw history lebih tua. Target/dates bukan fitur.

Bukti: naskah §3.3/Tabel 3.2; fitur di source sheet.

## 4. Target_Close shift(-1) — sel 12

**WHAT THE CODE DOES:** Pada origin t mengambil Close dan Date baris berikutnya sebagai Target_Close/Target_Date.

**WHY IT EXISTS:** Mendefinisikan label H+1 yang sejajar di luar input window.

**COMMON EXAMINER QUESTION:** Apakah negative shift selalu leakage?

**SHORT ANSWER:** Negative shift sah untuk label masa depan yang dipisah dari fitur; tidak sah jika fitur memakai masa depan.

Bukti: naskah §3.1/3.3; negative-shift audit.

## 5. Target_Diff diagnostic — sel 12

**WHAT THE CODE DOES:** Menghitung Target_Close − Close tetapi tidak memasukkannya ke FEATURE_COLS atau primary supervised target.

**WHY IT EXISTS:** Menyimpan diagnostik tanpa mengubah kontrak target langsung.

**COMMON EXAMINER QUESTION:** Model memprediksi selisih harga?

**SHORT ANSWER:** Tidak, keempat primary model memprediksi Close_(t+1).

Bukti: naskah §3.1; static isolation freeze.

## 6. Canonical 60×25 windows — sel 14

**WHAT THE CODE DOES:** Membangun satu X_window_raw dengan baris t-59..t dan array origin/target dates, current_close_t, target_close_t_plus_1 sejajar.

**WHY IT EXISTS:** Menjamin sampel sama bagi semua model.

**COMMON EXAMINER QUESTION:** Bagaimana memastikan label tidak masuk input?

**SHORT ANSWER:** Window berakhir t; target date > origin, nilai target dari row berikutnya; assertions memeriksa alignment/finite/shape.

Bukti: naskah §3.4/Tabel 3.3; preparation validation.

## 7. Chronological split — sel 13–14

**WHAT THE CODE DOES:** Membentuk semua 2321 samples lebih dulu; pertama 1856 pre-test dan terakhir 465 test; internal 1670/186.

**WHY IT EXISTS:** Mengisolasi selection dari periode lebih akhir.

**COMMON EXAMINER QUESTION:** Window overlap berarti leakage?

**SHORT ANSWER:** Riwayat yang tersedia boleh overlap; label train harus tersedia pada origin evaluasi. Dependensi tetap ada; gap0 tidak membuktikan independensi.

Bukti: naskah §3.5/Tabel 3.4; CV label-availability checks.

## 8. DL scaling — sel 14;23;33

**WHAT THE CODE DOES:** Fit MinMax fitur pada baris window internal train dan target pada internal y; refit scaler baru semua pre-test setelah seleksi.

**WHY IT EXISTS:** Menghindari validation/test ikut menentukan parameter preprocessing.

**COMMON EXAMINER QUESTION:** Mengapa test bisa di luar [0,1]?

**SHORT ANSWER:** Scaler train-only tidak di-clip; level di luar training range sah menghasilkan nilai transformasi di luar rentang. Inverse target memakai scaler model yang benar.

Bukti: naskah §3.6; prepare_final_dl_data.

## 9. Tree flattening — sel 13–14

**WHAT THE CODE DOES:** Reshape window mentah ke (n,1500), urutan lag tertua sampai t lalu urutan 25 fitur tetap.

**WHY IT EXISTS:** Memenuhi antarmuka 2D pohon dengan informasi yang sama.

**COMMON EXAMINER QUESTION:** Apakah chronology hancur?

**SHORT ANSWER:** Dimensi recurrent hilang, posisi lag tetap menjadi kolom; tanpa MinMax untuk trees.

Bukti: naskah §3.4/3.6; FLAT_FEATURE_COLS.

## 10. KerasTuner / epoch selection — sel 21–23;32–33

**WHAT THE CODE DOES:** RandomSearch 8 trial/model memilih val_mae; model internal baru menentukan minimum val_loss, dengan callback internal saja.

**WHY IT EXISTS:** Memilih hyperparameter/durasi sebelum hasil final empat model diekspos; final test tidak ikut seleksi, sedangkan paparan baseline/legacy tetap diakui.

**COMMON EXAMINER QUESTION:** Mengapa 33/5 bukan 48/20 epoch?

**SHORT ANSWER:** 48/20 panjang selection history;33/5 epoch terpilih untuk fresh final refit. HP objective val_mae berbeda dari duration val_loss.

Bukti: naskah §3.6; hyperparameters_final.json; selection histories.

## 11. TimeSeriesSplit — sel 42;50

**WHAT THE CODE DOES:** 5 expanding chronological folds, gap0, raw pre-test only;25 XGB/20 RF candidates, neg_root_mean_squared_error.

**WHY IT EXISTS:** Menjaga validasi pohon kronologis tanpa global scaler.

**COMMON EXAMINER QUESTION:** Apakah OOB sama dengan CV kronologis?

**SHORT ANSWER:** Tidak; OOB bootstrap diagnostic saja. CV memilih parameter di pre-test; budget beda membatasi family claims.

Bukti: naskah §3.7; CV CSVs; frozen search protocol.

## 12. Final fitting — sel 23;33;43;51

**WHAT THE CODE DOES:** Fresh DL fit semua pre-test 33/5 epoch;trees fit parameter terpilih termasuk XGB 100 estimators, RF 300.

**WHY IT EXISTS:** Memanfaatkan pre-test setelah keputusan selection terkunci.

**COMMON EXAMINER QUESTION:** Final test dipakai stopping/eval_set?

**SHORT ANSWER:** Tidak; DL final tanpa validation/stopping callbacks;XGB tanpa eval_set/early stopping. Seed42 best-effort.

Bukti: naskah §3.6–3.8; freeze before final-fit trace.

## 13. Prediction — sel 25;36;45;51

**WHAT THE CODE DOES:** Prediksi keempat model pada 465 window test; neural inverse target scaling;tree langsung unitClose; simpan perdate.

**WHY IT EXISTS:** Menghasilkan seri aligned yang menjadi evidence final.

**COMMON EXAMINER QUESTION:** Apakah ini forecast465langkah sekaligus?

**SHORT ANSWER:** Tidak: rolling H+1 pada origin setelah setiap hari ditutup. Phase7A hanya membaca CSV beku, tidak memanggil predict lagi.

Bukti: naskah §3.5/3.8; predictions_final.csv.

## 14. Metrics / result collection — sel 15;54;62

**WHAT THE CODE DOES:** Evaluator bersama menghitungRMSE/MAE/MAPE/R²/DA; tepat satu primary row/model dan dates/actual identik; baseline terpisah.

**WHY IT EXISTS:** Menghindari duplicate GRU/mismatched targets serta mempertahankan full precision.

**COMMON EXAMINER QUESTION:** Arah dihitung dari prediksi sebelumnya?

**SHORT ANSWER:** Tidak. DA=100×mean(sign(actual−Close_t)==sign(predicted−Close_t)),Close_t yang sejajar;tie sign(0) eksplisit. R² negatif tetap dilaporkan.

Bukti: naskah §3.8/4.3; EVALUATION.md; frozen metrics.

## 15. Persistence baseline — sel 15

**WHAT THE CODE DOES:** Menggunakan p_i=Close_t pada final dates yang sama dan evaluator sama tanpa training.

**WHY IT EXISTS:** Menguji nilai tambah model kompleks terhadap reference sederhana.

**COMMON EXAMINER QUESTION:** Mengapa level akurat tetapi DAhampirnol?

**SHORT ANSWER:** Perubahan prediksi selalu0; hanya 1 aktual tetap / 465. Itu REFERENCE BASELINE, bukan model kelima pada judul.

Bukti: naskah §3.8/4.4; baseline_metrics.csv.

## 16. Reproduction / evidence export — sel 6;18;54;62;Colab wrapper

**WHAT THE CODE DOES:** Seed 42/hashes/environment/config/history/freeze/exposure direkam; wrapper mengeksekusi scientific statements kanonis dan mengekspor bukti.

**WHY IT EXISTS:** Membuat hasil dapat dilacak tanpa memalsukan eksekusi lokal.

**COMMON EXAMINER QUESTION:** Apakah dapat dijamin bitwise pada komputer lain?

**SHORT ANSWER:** Tidak, best-effort. Colab recorded execution Tesla T4;localverification hashes/trace/metrics berbeda dari ulang native model loading.

Bukti: naskah §3.8/5.2; environment/run manifests; local final verification.

Formula bersama: RMSE=√mean((p−y)²); MAE=mean(|p−y|); MAPE=100×mean(|p−y|/y); R²=1−Σ(p−y)²/Σ(y−mean(y))²; DA=100×mean(sign(y−c)==sign(p−c)); y=Close_(t+1),c=Close_t,sign0=0. Final actuals positif; target/date/currentClose aligned. Final test tidak ikut seleksi; paparan legacy dan vendor semantics tetap dibatasi. Tidak ada model execution di fase ini.

---

# Arsip walkthrough teknis checkpoint terdahulu

Seluruh materi lama berikut dipertahankan. Status belum dieksekusi/belum dimulai adalah historis sesuai fasenya, bukan status run atau Phase 7A saat ini.

# Code walkthrough

Indices are zero-based. The repaired working notebook has 66 cells. Phase 2 executed only loading/preprocessing/feature/sample/scaler/evaluator code, not EDA plots or any model cells. All 41 code cells passed static compilation (the existing installation shell escape was statically wrapped as an IPython system call, not executed).

## Frozen source versus repaired working copy

The old notebook's neural windows predict a future Close while flat models regress the same row's Close already present in inputs. The original Fixed notebook defines future Close, but trees learn scaled Target_Diff from one feature row and XGBoost uses final test for early stopping. Both immutable sources remain unchanged. Historical static logs retain exact source evidence.

Correction to the Phase 1 walkthrough: Fixed cell 46 is XGBoost feature-importance and prediction plotting, not an early four-model comparison. GRU evaluation is cell 36, not 35. The actual four-model comparison occurs after RF, in cell 58.

## Repaired pipeline

- Cell 4 reads only the hash-checked frozen NVidia_stock_history.csv from project root or its working child; network/download/source-write fallbacks removed.
- Cell 6 centralizes SEED=42, seeds Python/NumPy, sets RUN_PHASE3=False, normalizes recorded UTC-converted session dates to midnight, sorts, drops missing rows, applies the existing >=2015 filter and asserts unique increasing dates.
- Cell 12 retains the original causal indicator/lag formulas. Target_Close=Close.shift(-1); Target_Date is the next observed date; Target_Diff=Target_Close-Close is DIAGNOSTIC / NOT USED AS PRIMARY COMPARISON TARGET. Warm-up/unlabeled rows are dropped.
- Cell 13 preserves ordered FEATURE_COLS exactly (25), SEQ_LEN=60, sample split .80, internal-fit fraction .90 and four primary names. FLAT_FEATURE_COLS enumerates lag -59 through 0 and each feature, 1500 labels.
- Cell 14 builds one raw 60x25 window ending at each origin t. It explicitly retains forecast_origin_dates, target_dates, current_close_t and target_close_t_plus_1. All samples are constructed before the chronological 80/20 split. Tree inputs are reshape-only raw views; target/date arrays are equal across representations.
- Selection scalers fit internal training only; X_fit_seq/X_val_seq and y_fit_seq/y_val_seq are transformed for neural selection. prepare_final_dl_data prepares fresh pre-test-fitted scalers and final transforms after selection. assert_cv_label_availability checks after-close labels at every tree split.
- Cell 15 uses the shared evaluator and computes separate Persistence REFERENCE BASELINE directly from close_t_test. Primary results begin empty and are idempotently replaced by model name.
- Cell 18 fails safely while RUN_PHASE3 is false. Cells 21â€“23/32â€“33 prepare tuner search, internal duration selection, then fresh fixed-duration pre-test refits. Explicit internal validation and shuffle=False; final fits have no test/validation/stopping callbacks.
- Cells 25/36 inverse-transform each neural model using its own pre-test target scaler and evaluate direct prices on the common final dates.
- Cells 42/50 retain existing raw-tree search spaces/budgets and TimeSeriesSplit(5); fit only X_train_flat/y_train_flat. Cell 43 retains selected n_estimators, without test eval_set or early stopping. Cells 45/51 predict Close_(t+1) directly.
- Cells 27/37/46/52/58 plot target dates; importance labels match all 1500 lag-position columns. Cell 60 permits negative R2 and uses actual persistence DA as its reference.
- Cell 54 rejects missing, extra and duplicate primary results and asserts common dates/actuals. Cell 62 exports origin dates, target dates, origin Close, actual next Close and aligned predictions; no minimum-length truncation. Baseline has a separate sheet. Cell 65 is descriptive and contains no significance/readiness assertion.

## Actual lightweight arrays

| Array | Shape |
|---|---|
| X_window_raw | [2321, 60, 25] |
| X_train_seq / X_test_seq | [1856, 60, 25] / [465, 60, 25] |
| X_train_flat / X_test_flat | [1856, 1500] / [465, 1500] |
| X_fit_seq / X_val_seq | [1670, 60, 25] / [186, 60, 25] |
| y_train_seq / y_test_seq | [1856] / [465] |

Raw sequence and flat targets are the same Close_(t+1), not independently constructed tasks. Neural target scaling is invertible numeric preprocessing. Final train target dates 2015-06-10â€“2022-10-20; test dates 2022-10-21â€“2024-08-28. No overlap, NaN or infinity was detected.

Directional Accuracy = 100*mean(sign(Close_(t+1)-Close_t)==sign(Predicted_Close_(t+1)-Close_t)). Same aligned Close_t for each target; never adjacent predictions. Ties use exact sign zero.

All outputs/counts were cleared; deterministic missing cell IDs were added for current nbformat schema validation. Legacy hardcoded scores/476 count/readiness text were replaced. Framework seed helpers and seeded search constructors implement best-effort reproducibility; Phase 3 environment/version freeze and model runtime validation remain pending.

## Phase 3R-A Colab orchestration

The canonical notebook retains SHA-256 931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f. colab/PHASE3_COLAB_RUNNER.ipynb imports the hash-verified execution helper and invokes exact original canonical statements; it does not implement another feature/sample/model pipeline. The upload allowlist and both bound manifest/ZIP hashes are verified before helper import. No model cell was executed while preparing the package.

colab/phase3_runtime.py runs preparation cells 4/6/12/13/14/15 and verifies the Phase 2 counts/date boundaries. Model definitions/imports are used only in later authorized Colab execution. DL cell 23/33 AST statements are partitioned at prepare_final_dl_data: selection/history first, final refit only after the common freeze. RF cell 51 is partitioned at its prediction assignment. Tests reconstruct the original statement lists exactly. Remaining canonical scientific statements are executed unchanged; source-fragment hashes and captured outputs are added to a separate executed notebook.

The helper exports completed tuner trials, tree CV scores, selected HPs and duration histories under one output root. Context-bound checkpoints permit only already-completed stage reuse. Before final fits, the selected four configurations, epoch counts, input/environment hashes, target/window/features and date boundaries are frozen with a hash sidecar. Final fits use original fixed-duration DL refits and selected tree settings. Native .keras/XGBoost JSON and RF/scalers joblib saves are load-checked in Colab; the local importer never unpickles them.

A validated freeze and all four final-model artifacts are required before inference. INFERENCE_STARTED is written before prediction to guard interruption; predictions are written immediately and FINAL_TEST_EXPOSED follows with timestamp/hashes. After either marker, selection/refits are blocked. Completed exposed runs are verify/export-only; partial inference stops. The final primary table has exactly LSTM, GRU, XGBoost, Random Forest; persistence remains separately labelled REFERENCE BASELINE. Metrics come from canonical evaluate_predictions on the same 465 targets, with independent recomputation by the importer.

Bootstrap uses the actual Colab environment, probes each import, installs missing packages and rechecks dependent incompatibilities before any upgrade. Exact resolved versions and hardware are recorded; no familiar arbitrary pins or assumed GPU. CPU execution needs explicit ACCEPT CPU. Resume installs only previously recorded versions if necessary and verifies the same environment/hardware context. Framework compatibility and real model save/load remain unexecuted until the user runs Colab.

scripts/import_phase3_colab_results.py validates ZIP members, CRCs, manifest hashes, source/input hashes, freeze chronology, unique exact target dates/prices, trial/CV/epoch evidence and required model/scaler/executed-notebook artifacts. It recomputes RMSE, MAE, MAPE, R2 and origin-relative DA in stdlib Python before writing local results/logs. Failed checks write no imported evidence; differing completed evidence is not silently overwritten. An import does not commit or itself establish a Phase 3 PASS. Phase 3 remains incomplete; Phase 4 not started.

## Phase 3 recorded execution and independent local verification

The separate executed notebook has identical scientific source and 32 completed canonical fragment events. Zero-based cells 22/32/42/50 and internal-duration fragments of 23/33 complete before selection freeze. Fresh fixed-duration fragments of 23/33 and tree fits 43/51 complete before inference. Prediction/evaluation cells 25/36/45 and RF prediction fragment51 run after INFERENCE_STARTED; summary54 checks the four results. No scientific event follows FINAL_TEST_EXPOSED.

Local logs/verify_phase3_final.py never executes notebook model statements. It hashes archive/local artifacts, checks source/AST fragment identity and chronology, independently recomputes all metrics from CSVs, compares selected parameters to trials/CV/checkpoints and checks final epoch histories. It parses .keras ZIP/config and native XGBoost JSON read-only. Local native TF/XGB/sklearn loading is unavailable; RF/scalers are hash-verified and recorded Colab model loading is not described as an independent local reload. The runner's fresh-fit path does not certify scaler round-trip loading; its scaler reload is in completed-checkpoint resume.

Actual selected HPs, environment and hashes come exclusively from frozen result artifacts, not old notebook/DOCX outputs. The 90/91 Colab verifier inventory difference is its own newly added verification report. Historical bootstrap restart logs are retained alongside successful environment and execution evidence.
