# Whiteboard Method Drill — Phase 7D

12 topik. Tulisan papan dipisahkan dari skrip lisan, dengan sasaran sekitar 30 detik per skrip termasuk jeda menggambar, bukan waktu rehearsal terukur. Notasi recurrent t pada W02–W03 adalah langkah di dalam window; bukan pembaruan model sepanjang holdout. y_i = actual, p_i = predicted, c_i = current Close yang selaras.

## W01 — H+1 window

**TULIS / GAMBAR**: [t−59 ... t] → target Close_(t+1); origin sesudah close t; target date = trading row berikutnya.

**SKRIP ±30 DETIK**: Ini adalah 60 baris fitur sampai hari t, dipakai untuk memprediksi penutupan pada hari perdagangan berikutnya. Close_t diketahui saat origin, sedangkan target berada di luar jendela. Semua model memakai informasi yang sama; tree hanya mengubah bentuk menjadi 1500 kolom. Indikator pada baris awal dapat merangkum sejarah mentah lebih tua, tetap tanpa masa depan.

**EVIDENCE**: M17 — RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M18 — RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M15 — CODE_WALKTHROUGH.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb feature engineering.

## W02 — LSTM cell dan hidden state

**TULIS / GAMBAR**: C_t = f_t ⊙ C_(t−1) + i_t ⊙ C̃_t; h_t = o_t ⊙ tanh(C_t).

**SKRIP ±30 DETIK**: Forget gate mengatur bagian cell state lama yang dipertahankan, sedangkan input gate mengatur kandidat baru. Penjumlahan keduanya membentuk cell state baru. Output gate mengatur hidden state melalui tanh cell state. Simbol perkalian adalah elemen per elemen; ini menjelaskan mekanisme, bukan jaminan bahwa LSTM akan menang pada data ini.

**EVIDENCE**: M25 — release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 24–26, persamaan 2.8–2.13; M26 — results/hyperparameters_final.json; results/models/lstm.keras config.json.

## W03 — GRU gates tingkat tinggi

**TULIS / GAMBAR**: state lama → reset gate → kandidat; state lama + kandidat → update gate → hidden state baru. Jangan menulis persamaan kandidat seolah exact mapping Keras tersertifikasi.

**SKRIP ±30 DETIK**: GRU memakai reset gate untuk mengendalikan kontribusi state lama pada kandidat dan update gate untuk menggabungkan kandidat dengan state sebelumnya. Model terpilih memakai reset_after=True. Penjelasan ini tingkat tinggi; saya tidak menyatakan seluruh konvensi persamaan GRU cetak identik dengan varian Keras. Kesetaraan formula persis merupakan batas bukti, bukan sesuatu yang boleh ditebak.

**EVIDENCE**: M29 — release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 26–27; results/models/gru.keras config.json; M30 — results/hyperparameters_final.json; results/models/gru.keras config.json. **EVIDENCE LIMITED** untuk kesetaraan persis rumus GRU dengan varian Keras.

## W04 — RF bagging dan fitur acak

**TULIS / GAMBAR**: bootstrap dengan pengembalian → banyak pohon; kandidat fitur acak PER SPLIT; ŷ(x) = (1/B) Σ_b f_b(x).

**SKRIP ±30 DETIK**: Setiap pohon menerima sampel bootstrap dengan pengembalian. Pada setiap split, kandidat fitur dibatasi secara acak sehingga randomisasi fitur bukan sekali untuk seluruh pohon. Untuk regresi, prediksi pohon dirata-rata. Konfigurasi terpilih memakai 300 pohon; OOB hanya diagnostik pre-test dan tidak menggantikan evaluasi holdout kronologis.

**EVIDENCE**: M37 — release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 28–29, persamaan 2.18; logs/phase6r_diagram_validation.md; M38 — results/hyperparameters_final.json; results/run_manifest.json; M39 — CODE_WALKTHROUGH.md; results/hyperparameters_final.json.

## W05 — XGBoost boosting

**TULIS / GAMBAR**: prediksi tahap sebelumnya → koreksi loss dengan pohon berikutnya → gabungan prediksi; label tetap Close_(t+1).

**SKRIP ±30 DETIK**: Boosting menambah pohon secara bertahap untuk memperbaiki fungsi loss dari prediksi sebelumnya. Naskah memberi objektif loss dan regularisasi; implementasi beku memakai squared-error dan metode hist. Target tetap Close pada t+1, bukan Target_Diff. Jumlah estimator terpilih dipakai pada fit final tanpa memakai final test untuk early stopping.

**EVIDENCE**: M33 — release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 29, persamaan 2.19–2.20; CODE_WALKTHROUGH.md; M34 — results/hyperparameters_final.json; results/model_selection/xgboost_cv_results.csv; M35 — CODE_WALKTHROUGH.md; LEAKAGE_CHECKLIST.md; logs/phase3_model_selection_freeze.json.

## W06 — RMSE

**TULIS / GAMBAR**: RMSE = √[(1/n) Σ_i (y_i − p_i)²].

**SKRIP ±30 DETIK**: y adalah actual Close pada t+1 dan p adalah prediksi pada target date yang sama. Error dikuadratkan, dirata-rata, lalu diakar. RMSE kembali ke unit seri Close, dengan error besar berbobot lebih kuat. Angka ini mengukur kesalahan level, bukan profit; GRU terbaik hanya di antara empat model utama.

**EVIDENCE**: M49 — EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 30–31; M53 — results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md.

## W07 — MAE

**TULIS / GAMBAR**: MAE = (1/n) Σ_i abs(y_i − p_i).

**SKRIP ±30 DETIK**: MAE merata-ratakan besar error absolut pada tanggal evaluasi yang sama. Berbeda dari RMSE, ia tidak mengkuadratkan error sebelum dirata-rata. Unitnya tetap unit Close, sehingga tidak disebut persentase profit. Semua model serta reference baseline memakai fungsi evaluasi yang sama agar perbandingan tidak berganti definisi.

**EVIDENCE**: M49 — EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 30–31; M45 — results/predictions_final.csv; results/run_manifest.json; DEFENSE_NUMBER_SHEET.md.

## W08 — MAPE

**TULIS / GAMBAR**: MAPE = (100/n) Σ_i abs((y_i − p_i)/y_i), dengan assertion y_i > 0; tanpa epsilon dan clipping.

**SKRIP ±30 DETIK**: MAPE membagi besar error dengan actual untuk menghasilkan persentase, lalu dirata-rata. Evaluator kanonis mensyaratkan actual positif; formula ini tidak menambahkan epsilon atau clipping. Jadi jangan menyamakan konvensinya dengan library lain. MAPE menilai relative price-level error, bukan peluang untung atau return strategi investasi.

**EVIDENCE**: M50 — EVALUATION.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb evaluator; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31.

## W09 — R²

**TULIS / GAMBAR**: R² = 1 − SSE/SST; SSE = Σ_i(y_i − p_i)²; SST = Σ_i(y_i − ȳ)²; ȳ = mean actual sampel evaluasi.

**SKRIP ±30 DETIK**: R² membandingkan error kuadrat prediksi dengan variasi actual terhadap rata-rata actual pada sampel evaluasi. Nilai negatif berarti SSE lebih besar daripada SST di holdout itu. Rata-rata tersebut acuan matematis definisi, bukan forecast deployable yang diketahui pada origin. R² negatif tidak membuktikan algoritma buruk secara universal.

**EVIDENCE**: M51 — EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31–32.

## W10 — Directional Accuracy

**TULIS / GAMBAR**: DA = (100/n) Σ_i 1[sign(y_i − c_i) = sign(p_i − c_i)], c_i = Close_t yang selaras; sign ∈ {−1,0,+1}.

**SKRIP ±30 DETIK**: Arah actual dan prediksi sama-sama dihitung terhadap Close_t yang terkait dengan target date itu. Kecocokan tanda tiga arah dirata-rata menjadi persentase. Jangan memakai beda antar adjacent prediction. DA bukan profit, dan angka di bawah 50 persen tidak otomatis uji kalah dari koin karena null inferensial tidak ditetapkan.

**EVIDENCE**: M52 — EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md; M54 — results/metrics_final.csv; EVALUATION.md.

## W11 — Chronological split

**TULIS / GAMBAR**: 2321 sampel → [1856 pre-test / 465 test]; di dalam pre-test neural: [1670 train / 186 validation]; tree TSS 5, gap 0.

**SKRIP ±30 DETIK**: Sampel dibentuk dahulu lalu dipisah kronologis tanpa shuffle holdout. Neural memilih model pada internal train dan validation; tree memilih pada TimeSeriesSplit di pre-test. Scaler seleksi hanya melihat internal training, lalu refit final melihat seluruh pre-test. Final test tidak mengatur tuning atau stopping; overlap tetap berarti dependensi temporal, bukan IID.

**EVIDENCE**: M21 — results/run_manifest.json; EXPERIMENT_PROTOCOL.md; M32 — results/run_manifest.json; CODE_WALKTHROUGH.md; M24 — results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §14–15; M42 — CODE_WALKTHROUGH.md; EXPERIMENT_PROTOCOL.md.

## W12 — Persistence

**TULIS / GAMBAR**: p_i = c_i = Close_t; sign(p_i−c_i)=0; DA = 1/465 × 100 ≈ 0,215%.

**SKRIP ±30 DETIK**: Reference baseline menggunakan penutupan hari t sebagai prediksi penutupan hari berikutnya. Itu informasi yang sah setelah hari t ditutup. Baseline sangat baik pada error level di holdout ini, tetapi memprediksi perubahan nol setiap tanggal. Actual hanya satu kali tetap dari 465, sehingga Directional Accuracy-nya sekitar 0,215 persen.

**EVIDENCE**: M57 — EVALUATION.md; results/predictions_final.csv; M58 — DEFENSE_NUMBER_SHEET.md; EVALUATION.md; M55 — results/metrics_final.csv; DEFENSE_SOURCE_OF_TRUTH.md §8–9,18.
