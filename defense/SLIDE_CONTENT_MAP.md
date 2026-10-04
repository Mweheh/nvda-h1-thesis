# Phase 7B slide content map

Parent: `e420b810911aaab44ea6f9c6eebe3048f9818392`. 13 main slides +8 backup slides; 11min25s planned main delivery.

Authoritative evidence: DEFENSE_SOURCE_OF_TRUTH.md, DEFENSE_NUMBER_SHEET.md and the 62-page release PDF. All Phase7A files remain frozen. No training, tuning or new prediction inference.

Rounding: main table follows Phase7A RMSE/MAE/MAPE2, R²4, DA3. Persistence explanatory block4. B7exact CSVstrings. Editable RMSE chart uses2decimal and prediction chart6decimal display values because Excel limits numeric precision; each original value remains mapped below. No ordering changes.

Graphify was used read-only for legacy project relationships; legacy graph claims are not slide evidence. Evidence reviewer independently checked frozen local primary artifacts.

## Slide 1 — PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST

Role: main; planned delivery: 25seconds (backup excluded).

Claims: Judul dan identitas persis pada naskah rilis.

Source / locator: release/SKRIPSI_SIDANG_CANDIDATE.pdf, hlm. 1

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Tidak mengubah judul atau menambah keluarga model.

Editable slide text:

```text
SIDANG SKRIPSI · UNIVERSITAS SRIWIJAYA
PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST
Sumber: release/SKRIPSI_SIDANG_CANDIDATE.pdf, hlm. 1
01
Fathur Achmad Hanafi
NIM 09021282025069
Program Studi Teknik Informatika
Fakultas Ilmu Komputer · Universitas Sriwijaya
2026
```

Speaker notes:

Penelitian membandingkan LSTM, GRU, XGBoost, dan Random Forest untuk Close satu hari perdagangan ke depan. Judul dan identitas mengikuti naskah rilis.

## Slide 2 — Latar belakang dan fokus perbandingan

Role: main; planned delivery: 45seconds (backup excluded).

Claims: Regresi deret waktu; empat model; fairness target, informasi dan periode.

Source / locator: DEFENSE_SOURCE_OF_TRUTH.md §1–3; naskah rilis BAB I

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Bukan klaim penelitian pertama atau keuntungan investasi.

Editable slide text:

```text
Latar belakang dan fokus perbandingan
Sumber: DEFENSE_SOURCE_OF_TRUTH.md §1–3; naskah rilis BAB I
02
01
Harga penutupan harian sebagai masalah regresi deret waktu.
02
LSTM dan GRU mempertahankan tensor sekuens; XGBoost dan Random Forest memakai representasi tabular.
03
Perbandingan memakai target H+1, jendela informasi, dan periode uji yang sama.
```

Speaker notes:

Fokusnya regresi deret waktu dengan target, periode, dan informasi asal yang sama. Ini merupakan perbandingan empiris, bukan studi keuntungan perdagangan.

## Slide 3 — Pertanyaan penelitian

Role: main; planned delivery: 40seconds (backup excluded).

Claims: Implementasi kontrak, lima metrik, pembandingan persistence.

Source / locator: DEFENSE_SOURCE_OF_TRUTH.md §1–3; naskah rilis BAB I

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Hasil deskriptif; tidak menguji signifikansi formal.

Editable slide text:

```text
Pertanyaan penelitian
Sumber: DEFENSE_SOURCE_OF_TRUTH.md §1–3; naskah rilis BAB I
03
01
Bagaimana menerapkan empat model pada kontrak prediksi Close_(t+1) yang sama?
02
Bagaimana kinerja pada RMSE, MAE, MAPE, R², dan Directional Accuracy?
03
Bagaimana hasil empat model dibandingkan dengan acuan persistence?
```

Speaker notes:

Tiga pertanyaan mencakup implementasi, kinerja lima metrik, dan posisi hasil terhadap acuan persistence. Galat level harga dan prediksi arah menjawab pertanyaan yang berbeda.

## Slide 4 — Data dan kontrak forecast H+1

Role: main; planned delivery: 60seconds (backup excluded).

Claims: NVDA harian; after-close t; 60×25; future trading row outside window; counts6442/2430/2380/2321.

Source / locator: results/run_manifest.json; figures/methodology/sliding_window_h1.png

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Indikator rolling dapat merangkum riwayat sebelum 60 baris fitur.

Editable slide text:

```text
Data dan kontrak forecast H+1
Sumber: results/run_manifest.json; figures/methodology/sliding_window_h1.png
04
NVDA · data harian
Origin: setelah hari t ditutup
Target: Close_(t+1)
Horizon: satu hari perdagangan
6.442 raw
2.430 periode penelitian
2.380 baris fitur lengkap
2.321 sampel
```

Speaker notes:

Input mencakup fitur hari t-59 sampai t; target Close pada baris perdagangan berikutnya berada di luar jendela. Close_t legal karena origin setelah penutupan. Periode penelitian 2015-01-02 sampai 2024-08-28. Indikator rolling dapat merangkum riwayat mentah sebelum 60 baris fitur ini.

Figure `figures/methodology/sliding_window_h1.png`; SHA256 `8f8f742f877ac2cd64bf017a6d0236372921656b8598e93a0ea812f21d055d2a`; native crop `null`. Original file and embedded bytes are unchanged.

## Slide 5 — Pembagian kronologis dan isolasi final test

Role: main; planned delivery: 60seconds (backup excluded).

Claims: 2321→1856/465; internal1670/186; dates2022-10-21..2024-08-28.

Source / locator: results/run_manifest.json; figures/methodology/research_workflow_h1.png

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Diagram menampilkan cuplikan pembagian dan seleksi; bukan seluruh alur.

Editable slide text:

```text
Pembagian kronologis dan isolasi final test
Sumber: results/run_manifest.json; figures/methodology/research_workflow_h1.png
05
2.321 sampel · FINAL TEST TIDAK DIGUNAKAN UNTUK SELEKSI MODEL
FINAL TEST
465 sampel

Tanggal target:
2022-10-21 — 2024-08-28

Close_(t+1) yang sama untuk
empat model dan persistence
Setelah konfigurasi dibekukan: refit pada 1.856 sampel pre-test → evaluasi final test
```

Speaker notes:

Diagram tervalidasi ditampilkan sebagai cuplikan bagian pre-test dan seleksi; ringkasan final test ditulis terpisah supaya seluruh label terbaca. Semua sampel dibangun sebelum split 80/20. Internal neural: 1670 train dan 186 validasi kronologis. Seleksi hanya memakai pre-test, kemudian konfigurasi dibekukan dan final refit memakai seluruh 1856 sampel pre-test. Final test: 465 target 2022-10-21 sampai 2024-08-28. Eksposur baseline dan hasil lama membatasi klaim blindness.

Figure `figures/methodology/research_workflow_h1.png`; SHA256 `a42f3c1a141e81041e69824e0e20a983b398a647fdf74ba6b65d23d0d4a45815`; native crop `{"left": 0, "top": 0.33, "right": 0.3, "bottom": 0.33}`. Original file and embedded bytes are unchanged.

## Slide 6 — Informasi sama, representasi berbeda

Role: main; planned delivery: 55seconds (backup excluded).

Claims: Neural60×25; trees1500; same canonical information/targets/dates.

Source / locator: results/run_manifest.json; CODE_WALKTHROUGH.md §5–9

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Flattening menghilangkan struktur tensor rekuren; lag tetap terkode.

Editable slide text:

```text
Informasi sama, representasi berbeda
Sumber: results/run_manifest.json; CODE_WALKTHROUGH.md §5–9
06
LSTM / GRU
(n, 60, 25)
Tensor sekuens kanonik
Scaling fitur/target fit pada train
Target: Close_(t+1)
XGBoost / Random Forest
(n, 1.500)
Flatten jendela 60 × 25 yang sama
Nilai fitur mentah; tanpa MinMax
Target: Close_(t+1)
Posisi lag tetap menjadi kolom terpisah; flattening tidak menghapus urutan lag.
```

Speaker notes:

Fairness berlaku untuk informasi, target, dan tanggal. Scaling neural hanya transformasi numerik. Tree memakai seluruh 60×25 jendela mentah menjadi 1500 kolom. Posisi lag tetap terkode; flattening tidak menghapus urutan lag.

## Slide 7 — Seleksi model dan protokol evaluasi

Role: main; planned delivery: 55seconds (backup excluded).

Claims: KerasTuner chronologicalinternal; TSS5 rawtrees; common465; 5metrics; persistence.

Source / locator: results/run_manifest.json; results/hyperparameters_final.json; EVALUATION.md

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Budget tuning berbeda; tidak ada final-test early stopping.

Editable slide text:

```text
Seleksi model dan protokol evaluasi
Sumber: results/run_manifest.json; results/hyperparameters_final.json; EVALUATION.md
07
01
Neural: KerasTuner dan validasi internal kronologis; preprocessing seleksi fit hanya pada train internal.
02
Tree: RandomizedSearchCV + TimeSeriesSplit(5), hanya pre-test; tanpa MinMax global atau eval_set final test.
03
Evaluasi: 465 tanggal identik; RMSE, MAE, MAPE, R² dan DA. Acuan: prediksi Close_(t+1) = Close_t.
```

Speaker notes:

LSTM dan GRU masing-masing memakai 8 trial. XGBoost memakai 25 kandidat dan RF 20 kandidat dengan 5 fold TimeSeriesSplit, gap 0. Budget tidak setara. Early stopping dan ReduceLR hanya internal. Epoch final: LSTM 33, GRU 5. DA memakai Close_t setiap sampel.

## Slide 8 — Hasil utama pada 465 target yang sama

Role: main; planned delivery: 65seconds (backup excluded).

Claims: Rounded four-primary frozen metrics; GRUlevelleader/RFDAleader.

Source / locator: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md

Precision: RMSE/MAE/MAPE2; R²4; DA3 decimals, follows authoritative Phase7A sheet.

Overclaim risks and limits: Peringkat per metrik pada periode ini; tidak ada skor komposit.

Editable slide text:

```text
Hasil utama pada 465 target yang sama
Sumber: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md
08
Model
RMSE ↓
MAE ↓
MAPE (%) ↓
R² ↑
DA (%) ↑
LSTM
36.75
25.12
34.49
-0.1349
43.871
GRU
32.97
22.12
28.82
0.0867
44.731
XGBoost
43.17
29.18
36.77
-0.5659
44.516
Random Forest
43.11
29.03
36.46
-0.5615
45.376
GRU: galat level harga terendah dan R² tertinggi di antara empat model.
Random Forest: DA tertinggi di antara empat model (45.376%).
```

Speaker notes:

RMSE dan MAE memakai unit Close CSV; MAPE dan DA persen, R² tanpa satuan. GRU memimpin metrik level harga di antara empat model; RF memimpin DA. Tidak ada skor komposit atau pemenang universal. DA primer di bawah 50% tidak otomatis berarti lebih buruk dari chance karena kelas arah tiga nilai tidak seimbang.

## Slide 9 — Persistence sebagai reference baseline

Role: main; planned delivery: 65seconds (backup excluded).

Claims: Exact baseline fourdecimals; smaller levelerrors; predicts nochange.

Source / locator: results/metrics_final.csv; results/baseline_metrics.csv

Precision: Chartlabels2; baselineblock4 decimals as explicitly requested.

Overclaim risks and limits: Galat level rendah tidak membuktikan prediksi arah atau utilitas trading.

Editable slide text:

```text
Persistence sebagai reference baseline
Sumber: results/metrics_final.csv; results/baseline_metrics.csv
09
RMSE · unit Close (lebih kecil lebih baik)
REFERENCE BASELINE
Prediksi = Close_t
RMSE  2.2457
MAE    1.3670
MAPE  2.3847%
R²        0.9958
DA       0.2151%
Perubahan prediksi = 0;
DA cocok pada 1 tanggal tetap.
Akurasi level yang baik ≠ prediksi arah yang berguna
```

Speaker notes:

Persistence merupakan reference baseline. Prediksi persis Close_t menghasilkan perubahan 0; DA cocok hanya pada 1 hari tetap dari 465. Seluruh metrik level persistence lebih baik daripada empat model primer. Ini tidak membuktikan keuntungan investasi. Grafik native memakai RMSE CSV beku dengan pembulatan tampilan dua desimal.

Presentation-specific native editable chart:

```json
{
  "kind": "native editable RMSE horizontal bar",
  "reason": "Frozen two-panel RMSE/MAE figure becomes unreadable beside the required persistence explanation; single-metric chart uses exact frozen CSV values.",
  "data": [
    {
      "model": "LSTM",
      "sourceRMSE": "36.751169942166783",
      "plottedRMSE": 36.75
    },
    {
      "model": "GRU",
      "sourceRMSE": "32.969095097845752",
      "plottedRMSE": 32.97
    },
    {
      "model": "XGBoost",
      "sourceRMSE": "43.169711987919094",
      "plottedRMSE": 43.17
    },
    {
      "model": "Random Forest",
      "sourceRMSE": "43.109409457460195",
      "plottedRMSE": 43.11
    },
    {
      "model": "Persistence",
      "sourceRMSE": "2.2456766405558195",
      "plottedRMSE": 2.25
    }
  ],
  "rounding": "RMSE rounded to2 decimal display units for editable Excel snapshot; full frozen string retained here and on B7.",
  "sources": [
    "results/metrics_final.csv",
    "results/baseline_metrics.csv"
  ],
  "sourceHashes": {
    "results/metrics_final.csv": "55efb0883a0165f1ad592f4dcbeef21a353cb0ce670d3ffdff0b596ce745c69c",
    "results/baseline_metrics.csv": "258c900a833bd23d8abe5c2236f90f47e6b2bbe986a5186e15f048fe93336abc"
  }
}
```

## Slide 10 — Diagnostik: harga uji melampaui rentang pre-test

Role: main; planned delivery: 65seconds (backup excluded).

Claims: Premax33.32,testmax135.58,317/465above; frozen predictions undertrack.

Source / locator: results/phase4/data_split_audit.json; results/predictions_final.csv

Precision: Pre-test/test maxima2 decimals; count317/465exact.

Overclaim risks and limits: Konsisten dengan kesulitan mengikuti level tinggi; bukan bukti sebab arsitektur.

Editable slide text:

```text
Diagnostik: harga uji melampaui rentang pre-test
Sumber: results/phase4/data_split_audit.json; results/predictions_final.csv
10
Maks. pre-test: 33.32     Maks. aktual test: 135.58     317 / 465 di atas maks. pre-test
Underprediction terlihat pada level tinggi; penyebab tunggal belum diuji.
```

Speaker notes:

Grafik menampilkan nilai prediksi beku yang sama dengan naskah; label diperbesar untuk presentasi. Maksimum target pre-test 33.32164764404297, maksimum aktual test 135.5800018310547; 317 target melampaui maksimum pre-test. Underprediction konsisten dengan kesulitan mengikuti level harga tinggi; pengaruh arsitektur, scaling, budget, dan data belum dipisahkan.

Presentation-specific native editable chart:

```json
{
  "kind": "Native editable actual versus frozen forecasts",
  "reason": "Original frozen figure legend and axes are too small at widescreen presentation size; replot only stored CSV values, no new inference.",
  "sources": [
    "results/predictions_final.csv"
  ],
  "rows": 465,
  "firstTargetDate": "2022-10-21",
  "lastTargetDate": "2024-08-28",
  "seriesMapping": [
    {
      "label": "Aktual",
      "csvColumnIndex": 3,
      "color": "#111111"
    },
    {
      "label": "LSTM",
      "csvColumnIndex": 4,
      "color": "#2570FF"
    },
    {
      "label": "GRU",
      "csvColumnIndex": 5,
      "color": "#E5398A"
    },
    {
      "label": "XGBoost",
      "csvColumnIndex": 6,
      "color": "#F68C28"
    },
    {
      "label": "Random Forest",
      "csvColumnIndex": 7,
      "color": "#8040FF"
    },
    {
      "label": "Persistence (acuan)",
      "csvColumnIndex": 8,
      "color": "#246D63"
    }
  ],
  "rounding": "Series values rounded6 decimals for Excel numeric snapshot; no metric or directional calculation uses rounded values.",
  "originalFigure": "figures/phase4/actual_vs_predictions_all_models.png",
  "originalFigureSha256": "77a93bad04689bb0a68f3e0d2a6bf81d1f032de0d692e4600c66bc6288a9e97d",
  "sourceHashes": {
    "results/predictions_final.csv": "5436dd4b1d9e5bf50fdcecbcac9619c7458d14b0e5c5bbc78b7479cc8ce2120a"
  }
}
```

## Slide 11 — Kekuatan bukti dan batas interpretasi

Role: main; planned delivery: 55seconds (backup excluded).

Claims: Supporteddescriptive result vs unsupportedcausal/significant/profit; limitations.

Source / locator: DEFENSE_SOURCE_OF_TRUTH.md §9–16,19; results/phase4/metrics_by_year.csv; BAB IV–V

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Tidak menerima H1 atau menyatakan causal/universal superiority.

Editable slide text:

```text
Kekuatan bukti dan batas interpretasi
Sumber: DEFENSE_SOURCE_OF_TRUTH.md §9–16,19; results/phase4/metrics_by_year.csv; BAB IV–V
11
DIDUKUNG
BELUM DITETAPKAN
GRU terbaik pada metrik level primer

RF tertinggi pada DA primer

Persistence unggul pada metrik level

Kinerja berubah antar-subperiode
Signifikansi statistik formal

Penyebab arsitektur tertentu

Keunggulan universal atau
keuntungan investasi
Batas: satu saham · H+1 · satu seed · budget berbeda · eksposur hasil lama
```

Speaker notes:

Kesimpulan mengikuti PathA deskriptif. Tidak ada uji statistik formal, penetapan penyebab tunggal arsitektur, atau backtest. Studi terbatas satu NVDA, satu periode, H+1, satu seed, budget berbeda, dan jendela tumpang tindih. Eksposur hasil lama tetap diakui.

## Slide 12 — Kesimpulan

Role: main; planned delivery: 55seconds (backup excluded).

Claims: Three descriptive conclusionssamecontract; GRUlevel/RFDA; persistence.

Source / locator: DEFENSE_SOURCE_OF_TRUTH.md; release PDF BAB V

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Terbatas pada periode dan protokol eksperimen ini.

Editable slide text:

```text
Kesimpulan
Sumber: DEFENSE_SOURCE_OF_TRUTH.md; release PDF BAB V
12
01
Empat model dievaluasi dengan target Close_(t+1), jendela 60 × 25, dan 465 tanggal uji yang sama.
02
GRU memimpin metrik level harga di antara empat model; Random Forest memimpin Directional Accuracy.
03
Persistence lebih akurat pada level harga. Kesimpulan bergantung pada metrik dan periode; tidak menetapkan pemenang universal.
```

Speaker notes:

Kontrak sama menjaga keterbandingan. GRU memimpin metrik level harga primer; Random Forest memimpin DA primer. Persistence lebih akurat pada level harga. Kesimpulan dibatasi metrik, periode, dan protokol studi ini.

## Slide 13 — Penelitian lanjutan dan diskusi

Role: main; planned delivery: 40seconds (backup excluded).

Claims: Futureproposal multiassets,horizons,seeds,budgetfreshholdoutprespecifiedtesteconomicifutility.

Source / locator: DEFENSE_SOURCE_OF_TRUTH.md §16,19; release PDF BAB V

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Usulan penelitian baru; bukan bukti atau eksperimen yang sudah dilakukan.

Editable slide text:

```text
Penelitian lanjutan dan diskusi
Sumber: DEFENSE_SOURCE_OF_TRUTH.md §16,19; release PDF BAB V
13
01
Uji lebih banyak saham, horizon, dan seed dengan anggaran seleksi yang sebanding.
02
Gunakan holdout baru yang dipraregistrasi serta uji statistik yang ditetapkan sebelum melihat hasil.
03
Jika utilitas ekonomi diteliti: backtest dengan biaya, aturan eksekusi, dan evaluasi risiko.
Terima kasih · Diskusi dan pertanyaan
```

Speaker notes:

Usulan penelitian lanjutan belum dijalankan. Gunakan lebih banyak saham, horizon, seed, anggaran sebanding, holdout baru dan uji yang dipraregistrasi. Evaluasi ekonomi membutuhkan biaya dan aturan eksekusi. Terima kasih; diskusi dan pertanyaan.

## Slide 14 — B1 · Hyperparameter terpilih

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: Exact selectedHP and frozenfinalepochs.

Source / locator: results/hyperparameters_final.json; DEFENSE_NUMBER_SHEET.md

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Nilai terpilih, bukan bukti optimum universal.

Editable slide text:

```text
B1 · Hyperparameter terpilih
Sumber: results/hyperparameters_final.json; DEFENSE_NUMBER_SHEET.md
B1
Model
Konfigurasi terpilih
LSTM
units_1=96; dropout=0.30000000000000004; units_2=16
dense_units=32; learning_rate=0.0003069273045576997; epochs=33
GRU
units_1=32; dropout=0.2; units_2=112
dense_units=32; learning_rate=0.0005509513888645584; epochs=5
XGBoost
subsample=0.8; n_estimators=100; min_child_weight=1; max_depth=4
learning_rate=0.1; gamma=0; colsample_bytree=0.6
Random Forest
max_depth=20; max_features=0.7; min_samples_leaf=1
min_samples_split=2; n_estimators=300
Seed 42 · Neural: Adam / Huber · XGBoost: reg:squarederror / hist
```

Speaker notes:

Hyperparameter persis disalin dari hasil beku. Epoch 33 dan 5 adalah durasi final LSTM dan GRU, bukan panjang history seleksi 48 dan 20. OOB RF hanya diagnostik, bukan skor final. Seed 42 tidak menjamin determinisme bitwise lintas hardware.

## Slide 15 — B2 · 25 fitur kanonik dalam urutan asli

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: Exactordered25names.

Source / locator: results/run_manifest.json → feature_columns

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Tidak menambah fitur; Target_Diff diagnostic-only.

Editable slide text:

```text
B2 · 25 fitur kanonik dalam urutan asli
Sumber: results/run_manifest.json → feature_columns
B2
01  Open
02  High
03  Low
04  Close
05  Volume
06  MA7
07  MA20
08  MA50
09  RSI
10  MACD
11  MACD_signal
12  MACD_diff
13  BB_upper
14  BB_lower
15  BB_width
16  Volume_MA10
17  Daily_Return
18  Volatility_10d
19  HL_range
20  Lag_Close_1
21  Lag_Close_2
22  Lag_Close_3
23  Lag_Close_5
24  Lag_Return_1
25  Lag_Return_2
Target_Close = Close.shift(-1) · Target_Diff: diagnostik, bukan target primer
```

Speaker notes:

Urutan 25 fitur sesuai FEATURE_COLS kanonik. Setiap sampel memuat 60 baris. Target_Close menggunakan shift(-1) hanya untuk target; Target_Diff tetap diagnostik dan tidak menjadi target supervised empat model primer.

## Slide 16 — B3 · Jumlah sampel dan rentang tanggal

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: Exactcounts/shapes/targetdates.

Source / locator: results/run_manifest.json; DEFENSE_NUMBER_SHEET.md

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Tanggal target berbeda dari forecast origin; tradingrow bukan calendarday.

Editable slide text:

```text
B3 · Jumlah sampel dan rentang tanggal
Sumber: results/run_manifest.json; DEFENSE_NUMBER_SHEET.md
B3
Tahap
Jumlah / bentuk
CSV raw / periode / engineered
6.442 / 2.430 / 2.380 baris
Kanonik / pre-test / final test
2.321 / 1.856 / 465 sampel
Internal train / validation
1.670 / 186 sampel
X_seq pre-test / test
(1856, 60, 25) / (465, 60, 25)
X_flat pre-test / test
(1856, 1500) / (465, 1500)
Target pre-test
2015-06-10 — 2022-10-20
Target final test
2022-10-21 — 2024-08-28
```

Speaker notes:

Jumlah dan bentuk array berasal dari manifest aktual. Target train dan test tidak tumpang tindih. Target test 2022/2023/2024 berjumlah 49/250/166; tahun pertama dan terakhir hanya parsial. Rolling H+1 menggunakan informasi yang sudah tersedia setiap origin.

## Slide 17 — B4 · Rumus evaluasi dan alignment arah

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: Exactmetric definitions including DA origin, ties,commonactual.

Source / locator: EVALUATION.md; results/predictions_final.csv

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: MAPE membutuhkan aktual nonzero; 50% chance baseline tidak diasumsikan.

Editable slide text:

```text
B4 · Rumus evaluasi dan alignment arah
Sumber: EVALUATION.md; results/predictions_final.csv
B4
eᵢ = ŷᵢ − yᵢ;  yᵢ = Close_(t+1);  cᵢ = Close_t
RMSE = √[(1/n) Σ eᵢ²]                 MAE = (1/n) Σ |eᵢ|

MAPE = (100/n) Σ |eᵢ / yᵢ|

R² = 1 − Σ eᵢ² / Σ (yᵢ − ȳ)²

DA = (100/n) Σ 1[sign(yᵢ − cᵢ) = sign(ŷᵢ − cᵢ)]
sign(0) = 0 · DA memakai Close_t setiap sampel, bukan prediksi yang berdekatan.
```

Speaker notes:

Arah aktual adalah sign(Close_(t+1)-Close_t); arah prediksi sign(Predicted_Close_(t+1)-Close_t). sign(0)=0; tie cocok jika keduanya 0. Aktual 260 naik, 204 turun, 1 tetap. R² negatif berarti SSE>SST terhadap mean aktual test; mean ini pembanding matematis, bukan baseline forecast yang tersedia sebelumnya.

## Slide 18 — B5 · Kontrol leakage dan eksposur historis

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: Futuretargetexcluded; trainonlyscaling; selectionpretest; legacyack.

Source / locator: LEAKAGE_CHECKLIST.md; CODE_WALKTHROUGH.md; DEFENSE_SOURCE_OF_TRUTH.md

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Kontrol selection leakage tidak membuktikan fresh blind holdout.

Editable slide text:

```text
B5 · Kontrol leakage dan eksposur historis
Sumber: LEAKAGE_CHECKLIST.md; CODE_WALKTHROUGH.md; DEFENSE_SOURCE_OF_TRUTH.md
B5
01
Fitur memakai informasi ≤ t; target baris t+1 berada di luar jendela.
02
Scaler seleksi neural fit hanya train internal; refit final memakai seluruh pre-test.
03
Tuning, early stopping, dan pemilihan durasi tidak memakai final test.
04
Baseline dan hasil lama pernah terlihat: ini bukan holdout baru yang sepenuhnya blind.
```

Speaker notes:

Fitur tidak menggunakan masa depan dan target berada di luar jendela. Scaler seleksi hanya internal train; refit final memakai pre-test. Final test tidak masuk tuning, early stopping atau pemilihan durasi. Kontrol ini tidak menghapus eksposur hasil lama atau ketergantungan jendela.

## Slide 19 — B6 · Split saham dan skala harga

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: Split dates2021-07-20/2024-06-10 and observed price ranges.

Source / locator: results/phase4/data_split_audit.json; DEFENSE_SOURCE_OF_TRUTH.md §17

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Sesuai histori tersesuaikan; semantics vendor/dividend/volume/PIT belum tersertifikasi.

Editable slide text:

```text
B6 · Split saham dan skala harga
Sumber: results/phase4/data_split_audit.json; DEFENSE_SOURCE_OF_TRUTH.md §17
B6
Bukti / konteks
Nilai
Split-adjusted trading 4:1 / 10:1
2021-07-20 / 2024-06-10
Close periode penelitian, min / max
0.4594532549381256 / 135.5800018310547
Maks. target pre-test / aktual test
33.32164764404297 / 135.5800018310547
Target test di atas maks. pre-test
317 / 465
Rentang ini konsisten dengan histori harga tersesuaikan split.
Semantik vendor, dividen, volume, dan point-in-time belum lengkap.
```

Speaker notes:

Angka evaluasi menggunakan skala Close CSV beku. Tanggal adjusted trading split 4:1 adalah 2021-07-20; 10:1 adalah 2024-06-10. Rentang konsisten dengan histori tersesuaikan, tetapi semantik vendor, dividen, volume, serta point-in-time belum tersertifikasi lengkap.

## Slide 20 — B7 · Metrik persis dari CSV beku

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: All25fullprecisionmetricstrings.

Source / locator: results/metrics_final.csv; results/baseline_metrics.csv

Precision: No rounding: exact decimal strings copied byte-for-byte from frozen CSV cells.

Overclaim risks and limits: Angka persis untuk audit; pembulatan utama tidak mengubah peringkat.

Editable slide text:

```text
B7 · Metrik persis dari CSV beku
Sumber: results/metrics_final.csv; results/baseline_metrics.csv
B7
Model / acuan
RMSE
MAE
MAPE (%)
R²
DA (%)
LSTM
36.751169942166783
25.119533428069083
34.493620116096047
-0.13485835530015611
43.870967741935488
GRU
32.969095097845752
22.117786850467805
28.824069710587651
0.086700172003245202
44.731182795698928
XGBoost
43.169711987919094
29.175598331164288
36.76924854190554
-0.56587692317170823
44.516129032258064
Random Forest
43.109409457460195
29.027957930513612
36.460080514308487
-0.56150532161182487
45.376344086021504
Persistence
2.2456766405558195
1.3670465079686975
2.3847026994850262
0.99576265559352262
0.21505376344086022
Persistence = REFERENCE BASELINE; empat model primer tetap LSTM, GRU, XGBoost, Random Forest.
```

Speaker notes:

Seluruh 25 nilai metrik disalin sebagai string desimal persis dari CSV beku. Tabel presisi tinggi disediakan untuk audit, sedangkan slide utama memakai pembulatan yang konsisten. Persistence merupakan reference baseline.

## Slide 21 — B8 · Batas studi dan jawaban defensif

Role: backup; planned delivery: 0seconds (backup excluded).

Claims: Scope/budget/seed/holdout/formaltest/utility limitations.

Source / locator: DEFENSE_SOURCE_OF_TRUTH.md §14–19; SIDANG_QA.md

Precision: Tidak ada pembulatan metrik pada slide ini.

Overclaim risks and limits: Tidak menjadikan keterbatasan sebagai sebab tunggal yang sudah terbukti.

Editable slide text:

```text
B8 · Batas studi dan jawaban defensif
Sumber: DEFENSE_SOURCE_OF_TRUTH.md §14–19; SIDANG_QA.md
B8
01
Generalisasi: satu NVDA, satu periode, H+1, dan satu seed 42.
02
Fairness informasi sudah dijaga; budget dan preprocessing numerik tetap berbeda.
03
Jendela tumpang tindih dan eksposur hasil lama membatasi inferensi serta blindness.
04
Tidak ada uji statistik konfirmatori atau evaluasi keuntungan investasi.
```

Speaker notes:

Jawaban defensif mengacu pada fakta: underprediction, rentang harga uji dan keunggulan baseline level. Keterbatasan bukan bukti penyebab tunggal. Signifikansi statistik atau utilitas investasi membutuhkan rancangan studi baru.

## Frozen source hash inventory

- `working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb`: `931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f`
- `results/predictions_final.csv`: `5436dd4b1d9e5bf50fdcecbcac9619c7458d14b0e5c5bbc78b7479cc8ce2120a`
- `results/metrics_final.csv`: `55efb0883a0165f1ad592f4dcbeef21a353cb0ce670d3ffdff0b596ce745c69c`
- `results/baseline_metrics.csv`: `258c900a833bd23d8abe5c2236f90f47e6b2bbe986a5186e15f048fe93336abc`
- `results/run_manifest.json`: `210bcd5faaef129e6a6f7afab9e1fe9549fe908d8db3d2612d8aa2a8dd24d7a5`
- `results/hyperparameters_final.json`: `bc48b0cbe0ddb452bc339bb23ac318839b6004ef92f465ad2e2c4c148e62b32f`
- `release/SKRIPSI_SIDANG_CANDIDATE.docx`: `a76f593666d33972f70588a769a467c046e362641ac7e8ccb45c257ffea9dcf4`
- `release/SKRIPSI_SIDANG_CANDIDATE.pdf`: `f7a0f4af315e885882dd279a8fa6db1473946ed229d7c7c509bf3349f95e7205`
- `DEFENSE_SOURCE_OF_TRUTH.md`: `464a2783e0b859cf5da792cb5666d322e929d4dfc6601832fc2aa243597c38a4`
- `DEFENSE_NUMBER_SHEET.md`: `eb8c1dff45a32b26d04f4cc409601aa69f3dfb4b7147bba4db1c188841af4795`
