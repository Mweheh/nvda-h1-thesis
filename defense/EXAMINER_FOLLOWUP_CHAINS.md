# Follow-up Chains — Phase 7D

15 rantai, masing-masing enam giliran. Latih respons singkat setelah dipotong; jangan mengganti kelemahan dengan klaim baru. EVIDENCE LIMITED menandai bahwa setidaknya satu jawaban menolak perluasan klaim karena bukti belum tersedia.

## C01

**Examiner question**: Persistence menang jauh; apa empat model gagal?

**Student answer**: Ya, pada metrik level holdout ini semuanya kalah dari persistence; saya tidak mengklaim superior untuk deployment.

**Examiner challenge**: Mengapa slide tetap menyebut GRU terbaik?

**Student response**: Terbaik dibatasi pada empat model utama, bukan seluruh pembanding; GRU RMSE sekitar 32,97 versus persistence sekitar 2,25.

**Examiner deeper challenge**: Berarti kesimpulan kontradiktif?

**Student final response**: Tidak jika kelompok pembanding jelas. Hasil penelitian menyatakan ranking internal sekaligus kekalahan terhadap baseline, bukan keberhasilan trading.

**EVIDENCE**: M55 — results/metrics_final.csv; DEFENSE_SOURCE_OF_TRUTH.md §8–9,18; M53 — results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M08 — DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2.

## C02

**Examiner question**: Ini cuma empat library; kontribusi apa?

**Student answer**: Tidak ada algoritma baru. Kontribusi penelitian adalah perbandingan empiris dengan kontrak H+1 dan baseline, didukung engineering alignment.

**Examiner challenge**: Engineering bukan kontribusi ilmiah, setuju?

**Student response**: Ya, keduanya dibedakan: penyelarasan pipeline adalah engineering; temuan hasil dan batas model kompleks merupakan hasil empiris penelitian.

**Examiner deeper challenge**: Lalu mengapa tidak mengklaim pertama di dunia agar terlihat baru?

**Student final response**: Saya tidak punya bukti untuk klaim pertama. Kontribusi cukup dibatasi pada eksperimen terdokumentasi tanpa novelty yang dibuat-buat. **EVIDENCE LIMITED**.

**EVIDENCE**: M05 — DEFENSE_SOURCE_OF_TRUTH.md §18; results/metrics_final.csv; M07 — CODE_WALKTHROUGH.md; FILE_PROVENANCE.md; DEFENSE_SOURCE_OF_TRUTH.md §18; M06 — REFERENCES_AUDIT.md; DEFENSE_SOURCE_OF_TRUTH.md §18. **EVIDENCE LIMITED**.

## C03

**Examiner question**: Input memakai Close; itu target bocor, kan?

**Student answer**: Close_t diketahui sesudah hari t ditutup. Target Close pada t+1 berada di luar jendela input.

**Examiner challenge**: Tetapi MA50 merangkum sejarah lebih dari 60 hari?

**Student response**: Benar, 60 adalah baris fitur; dependensi indikator dapat lebih tua dari awal window, tetapi tetap berasal dari masa lalu.

**Examiner deeper challenge**: Kalau forecast sebelum penutupan t?

**Student final response**: Itu kontrak lain dan Close_t belum legal. Penelitian ini tidak mengevaluasi forecast sebelum close.

**EVIDENCE**: M18 — RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M15 — CODE_WALKTHROUGH.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb feature engineering; M17 — RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3.

## C04

**Examiner question**: Gap harga 33 ke 135 membuktikan desain rusak?

**Student answer**: Pergeseran level besar dan 317 dari 465 target test melebihi maksimum pre-test; saya akui kesulitannya.

**Examiner challenge**: Mengapa tidak resplit agar rentangnya mirip?

**Student response**: Resplit sesudah melihat future mengubah evaluasi. Chronological holdout mempertahankan kondisi historis tersebut.

**Examiner deeper challenge**: Jadi apakah semua error pasti karena shift?

**Student final response**: Tidak ada isolasi penyebab tunggal. Diagnostik mendukung shift dan underprediction, sedangkan attribution kausal tetap EVIDENCE LIMITED. **EVIDENCE LIMITED**.

**EVIDENCE**: M12 — results/phase4/data_split_audit.json; DEFENSE_NUMBER_SHEET.md; M56 — results/phase4/data_split_audit.json; results/phase4/diagnostic_summary.csv; M72 — results/phase4/diagnostic_summary.csv; DEFENSE_SOURCE_OF_TRUTH.md §12,15. **EVIDENCE LIMITED**.

## C05

**Examiner question**: Stock split jelas penyebab lonjakan, setuju?

**Student answer**: Seri konsisten dengan adjusted history dan split NVIDIA terdokumentasi; semantik vendor belum sepenuhnya disertifikasi. **EVIDENCE LIMITED**.

**Examiner challenge**: Bukankah tanggal split cukup membuktikannya?

**Student response**: Tidak; tanggal peristiwa tidak menentukan seluruh mekanisme adjustment sumber harga dan volume. **EVIDENCE LIMITED**.

**Examiner deeper challenge**: Kalau saya minta vendor menjamin adjustment?

**Student final response**: Bukti itu belum tersedia dalam audit ini. Saya tidak mengarang sertifikasi atau menetapkan split sebagai sebab tunggal. **EVIDENCE LIMITED**.

**EVIDENCE**: M11 — logs/phase4_primary_sources.md; DEFENSE_SOURCE_OF_TRUTH.md §17; M10 — DEFENSE_SOURCE_OF_TRUTH.md §17; DATA_DICTIONARY.md; M75 — DEFENSE_NUMBER_SHEET.md; DEFENSE_SOURCE_OF_TRUTH.md §17; results/phase4/data_split_audit.json. **EVIDENCE LIMITED**.

## C06

**Examiner question**: DA semua di bawah 50, berarti kalah signifikan dari koin?

**Student answer**: Angka DA memang di bawah 50, tetapi tanda di sini tiga arah dan tidak ada null formal 50% atau uji confirmatory.

**Examiner challenge**: Tapi 465 data bukankah cukup besar?

**Student response**: Jumlah besar tidak membuat observasi temporal menjadi IID; window bertumpang tindih. **EVIDENCE LIMITED**.

**Examiner deeper challenge**: Apa p-value yang benar?

**Student final response**: Tidak ada p-value confirmatory dalam paket hasil. Saya menyampaikan metrik dan batasnya, bukan menebak signifikansi. **EVIDENCE LIMITED**.

**EVIDENCE**: M52 — EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md; M67 — DEFENSE_SOURCE_OF_TRUTH.md §15–16; STATISTICAL_CLAIMS_DECISION.md; M68 — STATISTICAL_CLAIMS_DECISION.md; results/metrics_final.csv. **EVIDENCE LIMITED**.

## C07

**Examiner question**: DA persistence 0,215% bukankah rumus salah?

**Student answer**: Predicted change persistence nol di seluruh tanggal; actual hanya satu kali tetap dari 465.

**Examiner challenge**: Kalau RMSE sangat baik, mengapa arah buruk?

**Student response**: Level dapat dekat dengan harga sebelumnya sekaligus tidak memprediksi tanda naik/turun; metrik menilai aspek berbeda.

**Examiner deeper challenge**: Mana bukti pembagi dan arah actual?

**Student final response**: Artefak final memuat 465 tanggal; number sheet mencatat 260 naik, 204 turun, 1 tetap. Rumusnya 1/465 kali 100.

**EVIDENCE**: M58 — DEFENSE_NUMBER_SHEET.md; EVALUATION.md; M59 — EVALUATION.md; results/metrics_final.csv; M57 — EVALUATION.md; results/predictions_final.csv.

## C08

**Examiner question**: Flatten menghancurkan urutan sehingga tree tidak fair?

**Student answer**: Tensor recurrent berubah menjadi 1500 kolom, tetapi posisi lag tetap ada di kolom berbeda.

**Examiner challenge**: Jadi fairness sempurna?

**Student response**: Tidak; target, window, dan tanggal sama, sedangkan preprocessing, bias model, budget, serta satu seed membatasi kontrol.

**Examiner deeper challenge**: Judul keluarga model terlalu luas?

**Student final response**: Model terpilih mewakili keluarga, tetapi kesimpulan dibatasi pada empat implementasi; tidak ada efek kausal keluarga yang diisolasi.

**EVIDENCE**: M22 — CODE_WALKTHROUGH.md; results/run_manifest.json; M08 — DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2; M41 — results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §7,15.

## C09

**Examiner question**: Test benar-benar belum pernah dilihat?

**Student answer**: Keluaran legacy dan baseline pernah terekspos. Pipeline kanonis sekarang mengisolasi final test dari seleksi.

**Examiner challenge**: Kalau begitu perbaikan kode menyembuhkan paparan itu?

**Student response**: Tidak, pengetahuan lama tidak hilang. Klaim yang dapat dipertahankan adalah mekanisme seleksi kanonis bersih dari test, dengan batas exposure historis.

**Examiner deeper challenge**: Mengapa masih memakai hasil ini?

**Student final response**: Tidak ada retuning setelah evaluasi beku. Hasil tetap deskriptif untuk pipeline tetap, tetapi bukan benchmark pristine blind.

**EVIDENCE**: M61 — DEFENSE_SOURCE_OF_TRUTH.md §14–15; LEAKAGE_CHECKLIST.md; M62 — DEFENSE_SOURCE_OF_TRUTH.md §14–16; logs/phase3_model_selection_freeze.json; M80 — DEFENSE_SOURCE_OF_TRUTH.md §14–16,19; LEAKAGE_CHECKLIST.md.

## C10

**Examiner question**: Mengapa XGBoost tidak diberi eval_set final test?

**Student answer**: Final test tidak boleh memengaruhi stopping atau seleksi. Fit final memakai jumlah estimator terpilih tanpa final-test eval_set.

**Examiner challenge**: Early stopping kan bukan tuning parameter?

**Student response**: Pemilihan jumlah tahap berdasarkan outcome test tetap memengaruhi model, sehingga test menjadi bagian seleksi.

**Examiner deeper challenge**: Apa alternatif yang benar-benar digunakan?

**Student final response**: TimeSeriesSplit di pre-test memilih parameter termasuk n_estimators; final fit menggunakan pilihan itu. Tidak ada nested framework baru yang saya klaim.

**EVIDENCE**: M35 — CODE_WALKTHROUGH.md; LEAKAGE_CHECKLIST.md; logs/phase3_model_selection_freeze.json; M34 — results/hyperparameters_final.json; results/model_selection/xgboost_cv_results.csv; M24 — results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §14–15.

## C11

**Examiner question**: Mengapa scaler test tidak di-update?

**Student answer**: Protokol mengevaluasi satu model dan scaler final tetap pada holdout dengan origin bergulir.

**Examiner challenge**: Nilai scale di atas satu terlihat rusak; fit pada test saja?

**Student response**: Nilai future dapat melewati extrema pre-test tanpa clipping. Memakai test untuk fit akan membawa informasi future.

**Examiner deeper challenge**: Apakah retrain harian pasti lebih baik?

**Student final response**: Belum diuji; walk-forward retraining merupakan protokol lain. Klaim perbaikan itu EVIDENCE LIMITED. **EVIDENCE LIMITED**.

**EVIDENCE**: M46 — EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §14–15; M42 — CODE_WALKTHROUGH.md; EXPERIMENT_PROTOCOL.md; M78 — EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §19. **EVIDENCE LIMITED**.

## C12

**Examiner question**: Kenapa budget berbeda dan satu seed?

**Student answer**: Budget 8 trial per neural, 25 kandidat XGB, dan 20 RF memang tidak setara; seed utama 42.

**Examiner challenge**: Jadi GRU cuma beruntung?

**Student response**: Robustness lintas seed belum dievaluasi, tetapi saya juga tidak dapat menetapkan keberuntungan sebagai penyebab hasil. **EVIDENCE LIMITED**.

**Examiner deeper challenge**: Apa klaim ranking yang tersisa?

**Student final response**: Ranking deskriptif pada budget dan konfigurasi beku ini. Stabilitas lintas seed atau budget baru masih EVIDENCE LIMITED. **EVIDENCE LIMITED**.

**EVIDENCE**: M41 — results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §7,15; M63 — results/environment.json; results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §15; M71 — DEFENSE_SOURCE_OF_TRUTH.md §15; results/run_manifest.json. **EVIDENCE LIMITED**.

## C13

**Examiner question**: Mengapa tidak DM agar H1 diterima?

**Student answer**: Uji confirmatory tidak prespecified; menambahnya sesudah hasil merupakan analisis post-hoc, bukan konfirmasi terencana.

**Examiner challenge**: Jadi H0 otomatis diterima?

**Student response**: Tidak; ketiadaan uji bukan keputusan menerima H0 maupun menerima H1.

**Examiner deeper challenge**: Apa yang akan dilakukan jika penelitian baru?

**Student final response**: Tentukan target, loss, dependensi, dan metode inferensi sebelum evaluasi baru. Itu rekomendasi, bukan uji yang sudah dilakukan.

**EVIDENCE**: M65 — STATISTICAL_CLAIMS_DECISION.md; DEFENSE_SOURCE_OF_TRUTH.md §16; M66 — STATISTICAL_CLAIMS_DECISION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2–5.3; M80 — DEFENSE_SOURCE_OF_TRUTH.md §14–16,19; LEAKAGE_CHECKLIST.md.

## C14

**Examiner question**: RF DA 45% berarti profit 45%?

**Student answer**: Tidak; DA adalah kecocokan tanda, bukan return. Tidak ada backtest biaya transaksi dan risiko. **EVIDENCE LIMITED**.

**Examiner challenge**: Tetapi bisa langsung trading karena GRU terbaik?

**Student response**: Belum ada validasi deployment; GRU tetap kalah persistence pada level holdout ini. **EVIDENCE LIMITED**.

**Examiner deeper challenge**: Lalu hasil praktis apa yang aman?

**Student final response**: Baseline mengingatkan bahwa ranking empat model belum cukup untuk keputusan investasi. Profit dan kelayakan operasi adalah EVIDENCE LIMITED. **EVIDENCE LIMITED**.

**EVIDENCE**: M73 — EVALUATION.md; DEFENSE_SOURCE_OF_TRUTH.md §11,19; M74 — DEFENSE_SOURCE_OF_TRUTH.md §8–9,19; results/metrics_final.csv; M55 — results/metrics_final.csv; DEFENSE_SOURCE_OF_TRUTH.md §8–9,18. **EVIDENCE LIMITED**.

## C15

**Examiner question**: Berapa parameter count; GRU pasti lebih kecil?

**Student answer**: Angka parameter model terpilih belum diverifikasi di paket ini. Saya tidak menyalin ringkasan model legacy. **EVIDENCE LIMITED**.

**Examiner challenge**: Rumus teori GRU persis sama dengan kode, kan?

**Student response**: Saya menjelaskan gate tingkat tinggi; config memakai reset_after=True, dan exact mapping ke konvensi persamaan cetak tidak disertifikasi. **EVIDENCE LIMITED**.

**Examiner deeper challenge**: Kalau tidak hafal berarti tidak menguasai?

**Student final response**: Saya dapat menunjukkan config dan bobot terpilih serta batas bukti. Menebak angka atau korespondensi formula akan lebih tidak dapat dipertanggungjawabkan. **EVIDENCE LIMITED**.

**EVIDENCE**: M28 — results/models/lstm.keras config.json; results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb; M29 — release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 26–27; results/models/gru.keras config.json; M31 — results/hyperparameters_final.json; DEFENSE_SOURCE_OF_TRUTH.md §15. **EVIDENCE LIMITED**.
