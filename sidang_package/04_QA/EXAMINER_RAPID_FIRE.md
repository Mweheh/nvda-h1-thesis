# Rapid Fire — Phase 7D

60 pasangan. Sasaran tiap jawaban 5–20 detik, perkiraan pada tempo sekitar 120 kata/menit ditambah jeda; belum diuji lewat rehearsal. Jawab langsung tanpa menghafal semua angka presisi. Locator Mxx mengarah ke EXAMINER_QA_MASTER.md beserta sumber primernya.

## R01

**Q**: Apa H+1?

**A**: Prediksi penutupan satu hari perdagangan berikutnya, bukan selalu satu hari kalender.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M17.

## R02

**Q**: Apa forecast origin?

**A**: Sesudah perdagangan hari t ditutup; Close_t sudah diketahui, Close pada t+1 belum.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M18.

## R03

**Q**: Apa target utama?

**A**: Close pada t+1 untuk seluruh empat model utama; target berada di luar input.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M17.

## R04

**Q**: Apa Target_Diff?

**A**: Variabel diagnostik selisih Target_Close dan Close_t; tidak dipakai sebagai primary target.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json; M19.

## R05

**Q**: Panjang input?

**A**: Enam puluh baris fitur t−59 sampai t; panjang input berbeda dari horizon H+1.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M17.

## R06

**Q**: Mengapa 60?

**A**: Pilihan desain beku untuk informasi yang sama; tanpa ablation, tidak disebut optimal.

**EVIDENCE**: RESEARCH_CONTRACT.md; CODE_WALKTHROUGH.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §3.4; M04.

## R07

**Q**: Berapa fitur?

**A**: Dua puluh lima fitur kanonis; target dan tanggal tidak menjadi kolom input.

**EVIDENCE**: results/run_manifest.json; DATA_DICTIONARY.md; M13.

## R08

**Q**: Dimensi tree?

**A**: Seribu lima ratus kolom: flatten 60 kali 25 dari jendela kanonis yang sama.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json; M22.

## R09

**Q**: Shape sequence?

**A**: Sebanyak n sampel kali 60 hari kali 25 fitur; neural memakai scaling train-fitted.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json; M22.

## R10

**Q**: Mengapa Close_t legal?

**A**: Prediksi sesudah penutupan t, sehingga Close_t diketahui; target berada pada baris perdagangan berikutnya.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M18.

## R11

**Q**: Total sampel?

**A**: Ada 2321 sampel kanonis dari 2380 baris engineered dan window 60.

**EVIDENCE**: DEFENSE_NUMBER_SHEET.md; results/run_manifest.json; M09.

## R12

**Q**: Jumlah pre-test?

**A**: Ada 1856 sampel sebelum final test, untuk training dan model selection.

**EVIDENCE**: results/run_manifest.json; EXPERIMENT_PROTOCOL.md; M21.

## R13

**Q**: Jumlah final test?

**A**: Ada 465 sampel final, dengan actual dan target date selaras lintas model dan baseline.

**EVIDENCE**: results/predictions_final.csv; results/run_manifest.json; DEFENSE_NUMBER_SHEET.md; M45.

## R14

**Q**: Internal train/validation?

**A**: Sebanyak 1670 internal training dan 186 validation kronologis dalam pre-test neural.

**EVIDENCE**: results/run_manifest.json; CODE_WALKTHROUGH.md; M32.

## R15

**Q**: Rentang target test?

**A**: Dari 21 Oktober 2022 sampai 28 Agustus 2024, sama untuk semua model.

**EVIDENCE**: results/predictions_final.csv; results/run_manifest.json; DEFENSE_NUMBER_SHEET.md; M45.

## R16

**Q**: Mengapa chronological?

**A**: Untuk menjaga data pengembangan mendahului evaluasi masa depan; final holdout tidak di-shuffle.

**EVIDENCE**: results/run_manifest.json; EXPERIMENT_PROTOCOL.md; M21.

## R17

**Q**: Mengapa test 20%?

**A**: Pilihan desain pengembangan/evaluasi, bukan optimum matematis; pembagian dilakukan pada sampel kanonis.

**EVIDENCE**: results/run_manifest.json; EXPERIMENT_PROTOCOL.md; M21.

## R18

**Q**: Apa persistence?

**A**: Reference baseline: prediksi Close pada t+1 sama dengan Close_t yang sudah diketahui.

**EVIDENCE**: EVALUATION.md; results/predictions_final.csv; M57.

## R19

**Q**: Model level terbaik?

**A**: GRU terbaik hanya di antara empat model utama; persistence lebih baik pada metrik level.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M53.

## R20

**Q**: RMSE GRU?

**A**: Sekitar 32,97 unit seri Close; persistence sekitar 2,25 pada tanggal yang sama.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M53.

## R21

**Q**: RMSE persistence?

**A**: Sekitar 2,25 unit Close; lebih rendah daripada keempat model utama pada holdout ini.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_SOURCE_OF_TRUTH.md §8–9,18; M55.

## R22

**Q**: MAE GRU?

**A**: Sekitar 22,12 unit Close; ini error absolut, bukan profit atau persen.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M53.

## R23

**Q**: MAPE GRU?

**A**: Sekitar 28,82 persen; dihitung terhadap actual positif dengan evaluator bersama.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M53.

## R24

**Q**: R² GRU?

**A**: Sekitar 0,0867 pada holdout ini; positif tidak berarti siap deployment atau unggul baseline.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M53.

## R25

**Q**: DA terbaik primary?

**A**: Random Forest sekitar 45,376 persen; hanya tertinggi di antara empat model utama.

**EVIDENCE**: results/metrics_final.csv; EVALUATION.md; M54.

## R26

**Q**: DA persistence?

**A**: Sekitar 0,215 persen karena prediksi perubahan nol hanya cocok dengan satu actual tetap.

**EVIDENCE**: DEFENSE_NUMBER_SHEET.md; EVALUATION.md; M58.

## R27

**Q**: Actual direction counts?

**A**: Ada 260 naik, 204 turun, dan 1 tetap pada 465 sampel holdout.

**EVIDENCE**: DEFENSE_NUMBER_SHEET.md; EVALUATION.md; M58.

## R28

**Q**: Rumus DA?

**A**: Seratus kali rata-rata kecocokan sign actual-minus-Close_t dan predicted-minus-Close_t pada tanggal yang sama.

**EVIDENCE**: EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md; M52.

## R29

**Q**: Apa RMSE?

**A**: Akar rata-rata error kuadrat; error besar mendapat bobot lebih kuat dibanding MAE.

**EVIDENCE**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 30–31; M49.

## R30

**Q**: Apa MAE?

**A**: Rata-rata absolut error, dalam unit seri Close; bukan persentase keuntungan.

**EVIDENCE**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 30–31; M49.

## R31

**Q**: Apa MAPE?

**A**: Rata-rata absolut error dibagi actual, kali 100; actual positif, tanpa epsilon atau clipping.

**EVIDENCE**: EVALUATION.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb evaluator; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31; M50.

## R32

**Q**: Apa R²?

**A**: Satu dikurangi SSE dibagi SST terhadap rata-rata actual sampel evaluasi; acuan matematis, bukan forecast deployable.

**EVIDENCE**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31–32; M51.

## R33

**Q**: Apa negative R²?

**A**: SSE lebih besar daripada SST pada holdout tersebut; bukan bukti universal algoritma buruk.

**EVIDENCE**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31–32; M51.

## R34

**Q**: Mengapa DA <50 bukan uji koin?

**A**: Tanda di sini tiga arah dan null 50% tidak ditetapkan; tidak ada uji formal.

**EVIDENCE**: EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md; M52.

## R35

**Q**: Apa seed?

**A**: SEED 42 untuk reproducibility best-effort; belum ada robustness lintas seed atau jaminan bitwise.

**EVIDENCE**: results/environment.json; results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §15; M63.

## R36

**Q**: Trial neural?

**A**: Delapan trial per model; tidak setara dengan kandidat tree atau membuktikan optimum global.

**EVIDENCE**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §7,15; M41.

## R37

**Q**: Kandidat tree?

**A**: XGBoost 25 dan Random Forest 20; anggaran berbeda merupakan batas perbandingan.

**EVIDENCE**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §7,15; M41.

## R38

**Q**: CV tree?

**A**: TimeSeriesSplit lima split, gap nol; kronologis tetapi tidak membuat window overlap independen.

**EVIDENCE**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §14–15; M24.

## R39

**Q**: Epoch final neural?

**A**: LSTM 33 dan GRU 5; jangan tertukar dengan panjang history seleksi 48 dan 20.

**EVIDENCE**: results/hyperparameters_final.json; results/model_selection; logs/phase3_model_selection_freeze.json; M43.

## R40

**Q**: Objective tuner?

**A**: val_mae untuk pencarian; durasi dipilih melalui val_loss, tanpa final-test validation.

**EVIDENCE**: results/hyperparameters_final.json; results/model_selection; logs/phase3_model_selection_freeze.json; M43.

## R41

**Q**: Test ikut early stopping?

**A**: Tidak pada pipeline kanonis; test juga tidak dipakai untuk tuner search atau XGBoost eval_set.

**EVIDENCE**: CODE_WALKTHROUGH.md; LEAKAGE_CHECKLIST.md; logs/phase3_model_selection_freeze.json; M35.

## R42

**Q**: Scaler seleksi dipasang di mana?

**A**: Hanya internal training; refit final pada seluruh pre-test setelah keputusan seleksi dibekukan.

**EVIDENCE**: CODE_WALKTHROUGH.md; EXPERIMENT_PROTOCOL.md; M42.

## R43

**Q**: Mengapa test scale di luar [0,1]?

**A**: Ekstrem masa depan dapat melewati extrema training; scaler tidak di-fit pada test atau di-clip.

**EVIDENCE**: CODE_WALKTHROUGH.md; EXPERIMENT_PROTOCOL.md; M42.

## R44

**Q**: Apakah scaler online?

**A**: Tidak; model dan scaler tetap selama test, dengan origin H+1 bergulir memakai observasi tersedia.

**EVIDENCE**: EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §14–15; M46.

## R45

**Q**: Flatten menghilangkan lag?

**A**: Tidak; tensor recurrent hilang, tetapi posisi lag tetap menjadi kolom tabular yang berbeda.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json; M22.

## R46

**Q**: MA50 berarti lebih dari 60 raw hari?

**A**: Ya, indikator dapat memakai sejarah sebelum awal window; 60 mengukur baris fitur, tanpa future information.

**EVIDENCE**: CODE_WALKTHROUGH.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb feature engineering; M15.

## R47

**Q**: Overlap otomatis leakage?

**A**: Tidak otomatis; informasi tetap sampai t, tetapi observasi temporal bergantung dan bukan IID.

**EVIDENCE**: LEAKAGE_CHECKLIST.md; DEFENSE_SOURCE_OF_TRUTH.md §14–15; M23.

## R48

**Q**: Apa kelemahan fairness?

**A**: Budget, preprocessing, dan bias model berbeda; robustness lintas seed belum diuji. Ini perbandingan implementasi, bukan efek kausal keluarga.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2; M08.

## R49

**Q**: Test pernah dilihat?

**A**: Keluaran legacy/baseline pernah terekspos; pipeline kanonis diisolasi, bukan benchmark baru sepenuhnya blind.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–15; LEAKAGE_CHECKLIST.md; M61.

## R50

**Q**: H1 diterima?

**A**: Tidak ada keputusan confirmatory H0/H1; hasil memakai Path A deskriptif tanpa uji formal.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2–5.3; M66.

## R51

**Q**: Mengapa tanpa DM?

**A**: Tidak prespecified; uji setelah melihat hasil menjadi post-hoc, bukan konfirmasi terencana.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; DEFENSE_SOURCE_OF_TRUTH.md §16; M65.

## R52

**Q**: Berapa test di atas pre-max?

**A**: Sebanyak 317 dari 465 target test; pergeseran level merupakan batas generalisasi hasil.

**EVIDENCE**: results/phase4/data_split_audit.json; DEFENSE_NUMBER_SHEET.md; M12.

## R53

**Q**: Maksimum pre/test?

**A**: Sekitar 33,32 dan 135,58 pada target pre-test/test; tidak membuktikan penyebab tunggal error.

**EVIDENCE**: results/phase4/data_split_audit.json; DEFENSE_NUMBER_SHEET.md; M12.

## R54

**Q**: Split pasti penyebab shift?

**A**: Tidak ditetapkan; perilaku konsisten adjusted history, tetapi semantik vendor belum sepenuhnya disertifikasi.

**EVIDENCE**: logs/phase4_primary_sources.md; DEFENSE_SOURCE_OF_TRUTH.md §17; M11. **EVIDENCE LIMITED**.

## R55

**Q**: Contribution novelty?

**A**: Perbandingan empiris terkontrol dan pentingnya baseline; engineering alignment berbeda dari algoritma atau teori baru.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §18; results/metrics_final.csv; M05.

## R56

**Q**: DA menjadi profit?

**A**: Tidak; tanpa backtest biaya dan risiko, kecocokan tanda tidak menjadi persentase profit.

**EVIDENCE**: EVALUATION.md; DEFENSE_SOURCE_OF_TRUTH.md §11,19; M73. **EVIDENCE LIMITED**.

## R57

**Q**: GRU parameternya pasti lebih sedikit?

**A**: Belum diverifikasi untuk model terpilih; jangan menebak jumlah atau mengaitkannya secara kausal dengan ranking.

**EVIDENCE**: results/hyperparameters_final.json; DEFENSE_SOURCE_OF_TRUTH.md §15; M31. **EVIDENCE LIMITED**.

## R58

**Q**: Apa OOB?

**A**: Diagnostik pre-test Random Forest, bukan pengganti final holdout kronologis yang sama.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/hyperparameters_final.json; M39.

## R59

**Q**: Apakah recurrent state dibawa antarwindow?

**A**: Tidak; config stateful=False. State berjalan dalam window, bukan online pembaruan model antarwindow.

**EVIDENCE**: results/hyperparameters_final.json; results/models/lstm.keras config.json; M26.

## R60

**Q**: Apakah return pasti lebih baik?

**A**: Belum diuji; return adalah target berbeda untuk penelitian lain, bukan perbaikan post-hoc yang terbukti.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §19; M79. **EVIDENCE LIMITED**.
