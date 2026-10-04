# Code defense map — baca, jangan jalankan

Source canonical: working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb, salinan lokal ../07_DEMO_FALLBACK/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb. Indeks di bawah zero-based; posisi tampilan = indeks+1, bukan execution_count. Gunakan Find pada NOTEBOOK_CODE_READONLY.txt bila Jupyter tidak tersedia. Sel metadata lama tidak dipakai sebagai bukti benchmark.

## D01

**CONCEPT**: Imports and seed

**NOTEBOOK LOCATION**: sel 6 (posisi7), 20 (posisi21); cari `SEED = 42`.

**WHAT TO SAY**: Seed 42 dipakai Python/NumPy dan framework yang mendukungnya; library versi tercatat dalam environment. Sel 2 berisi instalasi, bukan kebutuhan demo.

**WHAT NOT TO CLAIM**: Jangan menjanjikan cross-hardware bitwise determinism atau ranking multi-seed.

## D02

**CONCEPT**: Data loading

**NOTEBOOK LOCATION**: sel4 (posisi5); cari `pd.read_csv`.

**WHAT TO SAY**: CSV lokal dibaca dengan pemeriksaan hash, bukan diunduh atau diganti saat demo.

**WHAT NOT TO CLAIM**: Jangan menyatakan seluruh vendor semantics telah tersertifikasi.

## D03

**CONCEPT**: Date filtering

**NOTEBOOK LOCATION**: sel 6 (posisi7); cari `2015`.

**WHAT TO SAY**: Tanggal disortir dan difilter periode penelitian; raw 6442 menjadi 2430 baris periode 2015–2024.

**WHAT NOT TO CLAIM**: Jangan mengisi hari libur atau menyamakan raw rows dengan samples.

## D04

**CONCEPT**: Feature engineering

**NOTEBOOK LOCATION**: sel 12 (posisi13); cari `rolling`.

**WHAT TO SAY**: Indikator memakai informasi historis tersedia; raw dependency bisa lebih tua dari window.

**WHAT NOT TO CLAIM**: Jangan menyebut seluruh sejarah mentah dibatasi tepat 60 hari.

## D05

**CONCEPT**: FEATURE_COLS

**NOTEBOOK LOCATION**: sel13 (posisi14); cari `FEATURE_COLS =`.

**WHAT TO SAY**: Daftar berurutan 25 input sama untuk semua model; lihat variable ini untuk nama persis.

**WHAT NOT TO CLAIM**: Jangan memasukkan target/date atau menyebut semua fitur terbukti perlu.

## D06

**CONCEPT**: Target_Close

**NOTEBOOK LOCATION**: sel 12 (posisi13); cari `shift(-1)`.

**WHAT TO SAY**: Close dan Date baris trading berikutnya membentuk label H+1 di luar input.

**WHAT NOT TO CLAIM**: Jangan menganggap negative shift sah bila dimasukkan ke fitur.

## D07

**CONCEPT**: Target_Diff

**NOTEBOOK LOCATION**: sel 12 (posisi13); cari `Target_Diff`.

**WHAT TO SAY**: Selisih dihitung untuk diagnostik, bukan supervised target empat model.

**WHAT NOT TO CLAIM**: Jangan menyatakan XGB/RF memprediksi selisih pada perbandingan utama.

## D08

**CONCEPT**: Canonical window

**NOTEBOOK LOCATION**: sel14 (posisi15); cari `origin_positions`.

**WHAT TO SAY**: Satu window raw t−59..t dengan aligned origin/target/current Close/actual.

**WHAT NOT TO CLAIM**: Jangan membuat target independen dengan makna temporal berbeda.

## D09

**CONCEPT**: Chronological split

**NOTEBOOK LOCATION**: sel14 (posisi15); cari `split_idx`.

**WHAT TO SAY**: 2321 sample dibagi 1856 pre-test/465 test; internal neural 1670/186 kronologis.

**WHAT NOT TO CLAIM**: Jangan menyebut 20% optimal atau sampel temporal IID.

## D10

**CONCEPT**: DL scaler fitting

**NOTEBOOK LOCATION**: sel14 (posisi15), 23 (posisi24), 33 (posisi34); cari `selection_feature_scaler.fit`.

**WHAT TO SAY**: Scaler seleksi hanya internal train; final refit scaler melihat seluruh pre-test setelah seleksi.

**WHAT NOT TO CLAIM**: Jangan memakai test untuk fitting/clipping atau menganggap scale >1 pasti bug.

## D11

**CONCEPT**: Tree flattening

**NOTEBOOK LOCATION**: sel14 (posisi15); cari `X_train_flat`.

**WHAT TO SAY**: Raw 60×25 direshape ke 1500, dengan posisi lag tetap; no global scaling untuk tree CV.

**WHAT NOT TO CLAIM**: Jangan mengatakan seluruh chronology hilang atau tree hanya current row 25.

## D12

**CONCEPT**: LSTM definition

**NOTEBOOK LOCATION**: sel21 (posisi22); cari `lstm_model_builder`.

**WHAT TO SAY**: Builder dua recurrent layer, external Dropout, Dense, dan output regresi; pilihan final ada di hyperparameters JSON.

**WHAT NOT TO CLAIM**: Jangan mengklaim parameter count belum diverifikasi atau external dropout sebagai recurrent_dropout.

## D13

**CONCEPT**: GRU definition

**NOTEBOOK LOCATION**: sel32 (posisi33); cari `gru_model_builder`.

**WHAT TO SAY**: Builder GRU dan pencarian; config terpilih reset_after=True dan stateful=False dibuktikan oleh artefak beku.

**WHAT NOT TO CLAIM**: Jangan menyamakan persis semua konvensi persamaan teori dengan varian Keras, atau mengklaim benchmark kecepatan.

## D14

**CONCEPT**: KerasTuner search

**NOTEBOOK LOCATION**: sel22 (posisi23), 32 (posisi33); cari `.search(`.

**WHAT TO SAY**: Search memakai internal validation kronologis di pre-test, objective val_mae; test tidak ikut.

**WHAT NOT TO CLAIM**: Jangan menjalankan search saat sidang atau menyebut 8 trial setara budget tree.

## D15

**CONCEPT**: XGBoost search

**NOTEBOOK LOCATION**: sel42 (posisi43); cari `rs_xgb.fit`.

**WHAT TO SAY**: RandomizedSearchCV memakai TimeSeriesSplit 5 di pre-test raw-flat; final estimator count dipilih di sini.

**WHAT NOT TO CLAIM**: Jangan memakai final test sebagai eval_set/early stopping.

## D16

**CONCEPT**: Random Forest search

**NOTEBOOK LOCATION**: sel50 (posisi51); cari `rs_rf.fit`.

**WHAT TO SAY**: RandomizedSearchCV 20 kandidat pada TSS 5 pre-test; same target/window raw-flat.

**WHAT NOT TO CLAIM**: Jangan mengganti OOB menjadi final temporal holdout.

## D17

**CONCEPT**: Final training

**NOTEBOOK LOCATION**: sel23 (posisi24), 33 (posisi34), 43 (posisi44), 51 (posisi52); cari `.fit(`.

**WHAT TO SAY**: Fresh fit di seluruh pre-test setelah pilihan model/durasi; epochs LSTM 33/GRU 5, XGB 100/RF 300 estimator.

**WHAT NOT TO CLAIM**: Jangan mengklaim training langsung sudah diulang atau final test menentukan durasi.

## D18

**CONCEPT**: Final inference

**NOTEBOOK LOCATION**: sel25 (posisi26), 36 (posisi37), 45 (posisi46), 51 (posisi52); cari `.predict(`.

**WHAT TO SAY**: Prediksi seluruh 465 target date yang sama; inverse neural target scale kembali ke unit Close.

**WHAT NOT TO CLAIM**: Jangan mengatakan model/scaler diperbarui harian atau melakukan inferensi baru saat Phase 7E.

## D19

**CONCEPT**: Metrics

**NOTEBOOK LOCATION**: sel15 (posisi16), 56 (posisi57), 62 (posisi63); cari `evaluate_predictions`.

**WHAT TO SAY**: Evaluator bersama RMSE/MAE/MAPE/R²/DA, primary results idempotent; CSV final adalah angka authoritative.

**WHAT NOT TO CLAIM**: Jangan mengubah DA menjadi profit, memakai adjacent predictions, atau mengeklaim signifikansi.

## D20

**CONCEPT**: Persistence

**NOTEBOOK LOCATION**: sel15 (posisi16); cari `y_pred_persistence`.

**WHAT TO SAY**: Prediksi aligned Close_t sebagai reference baseline, actual Close_(t+1) dan date sama.

**WHAT NOT TO CLAIM**: Jangan menyebut algoritma kelima utama atau memakai future actual sebagai prediksi.
