# Defense source of truth — Phase 7A

Checkpoint rilis: `21dc29fa8e7128ccfeb062bc39b0ba2ce7f3f5d6`, Phase 6R PASS. Otoritas naskah: [DOCX rilis](release/SKRIPSI_SIDANG_CANDIDATE.docx) dan [PDF rilis](release/SKRIPSI_SIDANG_CANDIDATE.pdf), 62 halaman fisik. Otoritas angka: berkas hasil beku di bawah. Dokumen ini menjadi acuan tunggal untuk slide, naskah presentasi, dan jawaban; Phase 7B belum dimulai. Teknikal PASS tidak berarti administrasi sidang lengkap.

## 1. Judul persis pada sampul

PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST

## 2. Pertanyaan penelitian

Bagaimana menerapkan dan membandingkan secara deskriptif LSTM, GRU, XGBoost, dan Random Forest untuk Close_(t+1) NVDA pada target dan informasi yang sama; siapa yang unggul pada metrik level harga dan arah, serta bagaimana level harga dibandingkan dengan persistence? Naskah §1.2–1.3, §5.1.

## 3. Kontrak prakiraan

Origin: setelah perdagangan hari t ditutup. Target: **Close_(t+1)**; horizon: **H+1 / hari perdagangan berikutnya**, bukan satu hari kalender. Input: **60 baris perdagangan fitur, t-59 … t, masing-masing 25 fitur**. Target dan tanggal target berasal dari baris berikutnya, di luar window. Close_t sah tersedia pada origin. Rolling H+1 memakai observasi yang sudah tersedia pada setiap origin test; bukan prakiraan seluruh holdout dari satu origin. Indikator pada suatu baris dapat merangkum riwayat mentah sebelum t-59; 60 baris tensor tidak membatasi semua lookback indikator tepat 60 hari. Target_Diff = Target_Close − Close adalah **DIAGNOSTIC / NOT USED AS PRIMARY COMPARISON TARGET**. Bukti: naskah §3.1, §3.3–3.5; [manifest run](results/run_manifest.json); notebook kanonis sel 12–14 (indeks nol).

## 4. Jumlah data dan tanggal

| Tahap | Jumlah |
|---|---:|
| Mentah | 6442 |
| Periode penelitian | 2430 |
| Setelah rekayasa fitur | 2380 |
| Sampel kanonis | 2321 |
| Pre-test | 1856 |
| Final test | 465 |
| Internal DL training | 1670 |
| Internal DL validation | 186 |

Mentah 1999-01-22–2024-08-28; penelitian 2015-01-02–2024-08-28; target pre-test 2015-06-10–2022-10-20; target final test **2022-10-21–2024-08-28**. Sampel = 2380 − 60 + 1 = 2321; floor(0.80 × 2321) = 1856, sisanya 465; floor(0.90 × 1856) = 1670, sisanya 186. Bukti: naskah Tabel 3.1/3.4; manifest run; [audit skala/split](results/phase4/data_split_audit.json).

## 5. Representasi informasi yang sama

LSTM/GRU: `(samples, 60, 25)`; pre-test `(1856, 60, 25)`, test `(465, 60, 25)`; internal `(1670, 60, 25)` / `(186, 60, 25)`. XGBoost/RF: window mentah yang sama diratakan menjadi **1500 kolom**, pre-test `(1856, 1500)` / test `(465, 1500)`. Flattening menghilangkan dimensi sekuens recurrent yang eksplisit, **posisi lag tetap terkode** dari baris tertua ke terbaru. Ia tidak menghapus seluruh informasi kronologis. Neural memakai scaling terlatih pada bagian training yang sesuai; pohon tanpa MinMax. Bukti: naskah §3.4/Tabel 3.3; [verifikasi persiapan](logs/phase2_validation.json).

## 6. Empat model utama

**LSTM, GRU, XGBoost, Random Forest.** Persistence adalah **REFERENCE BASELINE**, prediksi Close_(t+1) = Close_t pada tanggal yang sama; bukan algoritma kelima pada judul. Naskah §3.1/3.8/4.4.

## 7. Konfigurasi final terpilih — nilai beku

- **LSTM**: `{"units_1": 96, "dropout": 0.30000000000000004, "units_2": 16, "dense_units": 32, "learning_rate": 0.0003069273045576997}`; selected_epoch=33.
- **GRU**: `{"units_1": 32, "dropout": 0.2, "units_2": 112, "dense_units": 32, "learning_rate": 0.0005509513888645584}`; selected_epoch=5.
- **XGBoost**: `{"subsample": 0.8, "n_estimators": 100, "min_child_weight": 1, "max_depth": 4, "learning_rate": 0.1, "gamma": 0, "colsample_bytree": 0.6}`.
- **Random Forest**: `{"max_depth": 20, "max_features": 0.7, "min_samples_leaf": 1, "min_samples_split": 2, "n_estimators": 300}`.

Parameter di atas disalin persis dari [hyperparameters_final.json](results/hyperparameters_final.json), cocok dengan manifest run dan naskah Tabel 4.1–4.2. Dropout LSTM `0.30000000000000004` adalah representasi angka tersimpan; untuk lisan 0.3. Dua lapisan recurrent, dropout setelah masing-masing, Dense ReLU, keluaran linear; Adam, Huber loss, batch_size=64, shuffle=False. Seed=42; reproduksibilitas best-effort, bukan bitwise lintas perangkat. XGB: objective=reg:squarederror, tree_method=hist; RF: bootstrap=True, oob_score=True pada fit akhir (OOB diagnostik). Parameter umum ini dari notebook dan naskah §3.6–3.8, bukan tambahan hyperparameter hasil tuning.

Seleksi: KerasTuner RandomSearch **8 trial per jaringan**, objective val_mae, maksimum **50 epoch/trial**. Model internal baru memilih durasi dengan minimum val_loss dari maksimum **200 epoch**; riwayat seleksi LSTM/GRU **48/20 epoch**, durasi fit final **33/5 epoch**. EarlyStopping patience=15, ReduceLROnPlateau factor=0.5/patience=7 hanya internal. Pohon: RandomizedSearchCV, TimeSeriesSplit **5 fold**, gap=0, **25 kandidat XGB / 20 RF**, neg_root_mean_squared_error. Naskah §3.6–3.7; artefak seleksi dan manifest. Ini anggaran berbeda, bukan tuning yang setara.

## 8. Metrik final

Nilai persis (string CSV beku):

| Model / acuan | RMSE | MAE | MAPE (%) | R² | DA (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 36.751169942166783 | 25.119533428069083 | 34.493620116096047 | -0.13485835530015611 | 43.870967741935488 |
| GRU | 32.969095097845752 | 22.117786850467805 | 28.824069710587651 | 0.086700172003245202 | 44.731182795698928 |
| XGBoost | 43.169711987919094 | 29.175598331164288 | 36.76924854190554 | -0.56587692317170823 | 44.516129032258064 |
| Random Forest | 43.109409457460195 | 29.027957930513612 | 36.460080514308487 | -0.56150532161182487 | 45.376344086021504 |
| Persistence — REFERENCE BASELINE | 2.2456766405558195 | 1.3670465079686975 | 2.3847026994850262 | 0.99576265559352262 | 0.21505376344086022 |

Tabel lisan/slide, pembulatan konsisten: RMSE/MAE/MAPE 2 desimal, R² 4, DA 3. Pembulatan tidak mengubah urutan.

| Model / acuan | RMSE | MAE | MAPE (%) | R² | DA (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 36.75 | 25.12 | 34.49 | -0.1349 | 43.871 |
| GRU | 32.97 | 22.12 | 28.82 | 0.0867 | 44.731 |
| XGBoost | 43.17 | 29.18 | 36.77 | -0.5659 | 44.516 |
| Random Forest | 43.11 | 29.03 | 36.46 | -0.5615 | 45.376 |
| Persistence — REFERENCE BASELINE | 2.25 | 1.37 | 2.38 | 0.9958 | 0.215 |

RMSE/MAE dalam unit Close sumber, MAPE/DA persen, R² tanpa dimensi. Bukti: [metrics_final.csv](results/metrics_final.csv), [baseline_metrics.csv](results/baseline_metrics.csv); naskah Tabel 4.3–4.4. Semua memakai aktual/tanggal test identik. Evaluator dan definisi di [EVALUATION.md](EVALUATION.md).

## 9. Interpretasi hasil yang aman

**GRU** memiliki RMSE/MAE/MAPE agregat terendah dan R² tertinggi **di antara empat model utama pada periode holdout ini**. **Random Forest** memiliki DA tertinggi di antara empat model utama. **Persistence mengungguli semua empat model pada metrik level harga**, tetapi DA hanya sekitar **0.215%**: prediksi perubahan nol cocok hanya dengan **1** target aktual tanpa perubahan dari **465**. **Tidak ada satu pemenang universal untuk semua dimensi evaluasi.** Naskah §4.3–4.4/5.1; dua CSV metrik dan [prediksi beku](results/predictions_final.csv).

## 10. R² negatif

R² = 1 − SSE/SST. Nilai negatif berarti squared error lebih besar daripada referensi konstan mean aktual **periode yang dievaluasi**, sesuai denominator matematis R². Mean test tersebut bukan forecast yang tersedia sebelumnya dan bukan mean training. Nilai negatif tidak berarti algoritma buruk secara universal. Naskah §2.1.10/4.3; EVALUATION.md.

## 11. Mengapa persistence kuat?

Pada prakiraan level H+1, Close_t dapat dekat dengan Close_(t+1); kontinuitas level membuat acuan sederhana ini sulit dikalahkan pada galat level. Hasil beku mendukungnya pada periode ini. Ini penjelasan konteks dan pengamatan, **bukan bukti efisiensi pasar**, keberhasilan investasi, atau jaminan periode lain. Naskah §4.4; RESULTS_INTERPRETATION.md.

## 12. Underprediction: pengamatan, bukan sebab tunggal

Target pre-test maksimum **33.32164764404297** (≈33.32), maksimum aktual test **135.5800018310547** (≈135.58); **317** target test melebihi maksimum pre-test. Rentang prediksi utama:

| Model | Minimum | Maksimum |
|---|---:|---:|
| LSTM | 10.384400367736816 | 42.82941436767578 |
| GRU | 11.90708065032959 | 50.020145416259766 |
| XGBoost | 12.22939395904541 | 30.595848083496094 |
| Random Forest | 12.297149715423584 | 29.95431334177653 |

Mean error prediksi − aktual semuanya negatif; naskah §4.5/4.7 dan [diagnostic_summary.csv](results/phase4/diagnostic_summary.csv). Rentang ini konsisten dengan kesulitan mengikuti level harga lebih tinggi, tetapi **tidak mengisolasi arsitektur, scaling, anggaran pencarian, atau extrapolation sebagai sebab tunggal**. Audit split/prediksi beku adalah bukti deskriptif, bukan eksperimen mekanisme.

## 13. Directional Accuracy

`DA = 100 × mean(sign(actual Close_(t+1) − Close_t) == sign(predicted Close_(t+1) − Close_t))`.

Close_t sejajar dengan setiap tanggal target; bukan selisih antarprediksi. sign bernilai −1/0/+1; tie benar hanya bila kedua tanda sama. DA menilai tanda perubahan, metrik level menilai jarak harga; keduanya dapat berbeda. Aktual: **260 naik / 204 turun / 1 tetap**. DA seluruh model utama <50% merupakan pengamatan, **bukan uji terhadap peluang acak 50%** pada masalah tiga tanda yang tidak seimbang. Naskah §3.8/4.4; prediksi beku.

## 14. Pembelaan leakage dengan batas jujur

Target di luar window; fitur hanya informasi saat origin/masa lalu. Split kronologis; final test tidak masuk KerasTuner, validation loss, EarlyStopping, ReduceLROnPlateau, pemilihan epoch/arsitektur atau CV. XGB tidak memakai final-test eval_set. Scaling seleksi fit hanya internal training; scaling refit fit seluruh pre-test setelah keputusan seleksi; validation/test hanya transform, tanpa clipping. Pohon mentah tanpa MinMax. Label training tersedia pada origin validasi/test; overlap riwayat bukan otomatis leakage. Namun output legacy dan persistence pernah terlihat; **bukan benchmark baru yang sepenuhnya blind**. Semantik vendor/point-in-time belum tersertifikasi. Bukti: naskah §3.3–3.7/5.2; freeze, jejak eksekusi dan [verifikasi final](logs/phase3_local_final_verification.json).

## 15. Batas keadilan perbandingan

Dikendalikan: target, forecast origin, **60×25 informasi**, **465 tanggal/aktual final test**, evaluator sama. Tidak dikendalikan: bias induktif, transformasi numerik sesuai keluarga, anggaran tuning tidak sama, satu seed utama, tidak ada ablation arsitektur. Karena itu ranking implementasi pada periode ini **tidak membuktikan superioritas kausal keluarga deep learning atas ensemble learning**. Naskah §3.4/3.7/4.7/5.2.

## 16. Batas klaim statistik

**DESCRIPTIVE PATH A.** Tidak ada uji konfirmatori yang dipraspesifikasi. Tidak mengklaim signifikansi statistik, menerima H1, atau menolak H0; tidak adanya uji juga tidak membuktikan H0 benar. DM tidak dijalankan: pasangan/loss, dependensi serial, banyak perbandingan dan aturan uji belum ditetapkan. Uji setelah hasil terlihat akan bersifat exploratory/supplementary, bukan pembenaran retroaktif. Naskah §1.7/4.7/5.2–5.3; [keputusan statistik](STATISTICAL_CLAIMS_DECISION.md).

## 17. Stock split dan skala harga

Close periode penelitian **0.4594532549381256–135.5800018310547** (≈0.45945–135.58), bukan narasi harga >$800. Perdagangan setelah split **4:1 mulai 2021-07-20**, **10:1 mulai 2024-06-10**. Perilaku seri konsisten dengan harga historis disesuaikan stock split; **semantik penyesuaian vendor lengkap tidak diverifikasi independen**, termasuk dividend, volume dan point-in-time. Berkas tidak diubah atau disesuaikan ulang. Naskah §4.1/5.2; audit split; sumber NVIDIA yang sudah diaudit dalam bibliography/SCIENTIFIC_AUDIT.md.

## 18. Kontribusi

**Kontribusi penelitian:** perbandingan deskriptif terkendali atas empat implementasi pada NVDA/periode yang ditetapkan, dengan target H+1 bersama, informasi kanonis bersama, evaluasi kronologis, isolasi final test dan persistence reference. Bukan algoritma baru atau klaim belum ada penelitian serupa.

**Implementasi rekayasa:** sample/target/date alignment, seleksi-refit terpisah, evaluator bersama, artefak prediksi/config/environment ber-hash, pemeriksaan provenance dan sinkronisasi naskah. Implementasi ini membuat hasil dapat diaudit; tidak dengan sendirinya membuktikan novelty metodologis. Naskah §1.1–1.4/3/5.1; manifest dan audit.

## 19. Keterbatasan

Satu equity; satu periode historis; H+1 saja; fitur teknikal/historis harga; satu seed utama; tuning tidak setara; rolling windows saling overlap; tidak ada uji konfirmatori prespecified; tidak ada backtest/transaction-cost/investment utility; semantik vendor belum tersertifikasi lengkap; paparan hasil legacy sebelumnya. Kalender uji **2022:49, 2023:250, 2024:166**; awal/akhir tahun parsial, bukan replikasi setara. Naskah §4.6/5.2; ERROR_ANALYSIS.md.

## 20. Klaim yang dilarang — jangan diucapkan sebagai kesimpulan

- “GRU is universally the best algorithm.”
- “Deep learning is proven superior to ensemble learning.”
- “The model can make profitable trades.”
- “R2 proves the model predicts the market well.”
- “Flattening destroys chronological information.”
- “The test set was completely unseen in every historical sense.”
- “The differences are statistically significant.”
- “NVDA went above $800 in this evaluated source series.”

Daftar ini berisi contoh **klaim terlarang**, bukan hasil penelitian. Gunakan jawaban berkualifikasi di atas. Administrasi: **0 lengkap terverifikasi / 11 unknown / 29 user action / 9 conditional**; konfirmasi pribadi dengan pembimbing/fakultas tetap perlu. [Checklist administrasi](ADMIN_READINESS_CHECKLIST.md).
