# Examiner Q&A Master — Phase 7D

Bahasa latihan: Indonesia. Acuan commit Phase 7C: `8ad98b26247590cac5436c281e696f01cd20d339`. Ini materi persiapan, bukan transkrip sidang atau eksperimen baru. Jawab inti dahulu, sebut bukti, lalu batasnya. Angka yang diberi sekitar adalah pembulatan; nilai presisi mengikuti DEFENSE_NUMBER_SHEET.md dan artefak final.

CONFIDENCE HIGH berarti dukungan langsung untuk jawaban terbatas tersebut; bukan jaminan kinerja universal. MEDIUM berarti ada batas korespondensi teori/implementasi. LIMITED dan EVIDENCE LIMITED berarti bukti tidak menjawab perluasan klaim yang diminta. Pernyataan negatif tentang eksperimen yang belum dilakukan adalah batas bukti, bukan hasil eksperimen.

## 1. Research motivation

### M01

**QUESTION**: Mengapa memilih NVIDIA?

**SHORT ANSWER**: NVIDIA menjadi kasus empiris pada data harian yang dibekukan dalam penelitian ini. Pemilihan satu saham membatasi generalisasi, sehingga hasilnya bukan kesimpulan untuk seluruh pasar.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §2–4; release/SKRIPSI_SIDANG_CANDIDATE.pdf Bab I

**IF EXAMINER PUSHES FURTHER**: Perubahan level pada holdout perlu dibaca sebagai kondisi kasus NVDA, bukan bukti universal.

**DO NOT SAY**: “NVDA mewakili semua saham.”

**CONFIDENCE**: HIGH

### M02

**QUESTION**: Mengapa horizon H+1?

**SHORT ANSWER**: Kontrak penelitian menetapkan prediksi penutupan satu hari perdagangan berikutnya. Horizon ini membuat target dan waktu informasi tersedia jelas, tetapi belum dibandingkan dengan horizon lain.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §3; RESEARCH_CONTRACT.md

**IF EXAMINER PUSHES FURTHER**: H+1 mengacu pada baris perdagangan berikutnya, bukan selalu besok kalender.

**DO NOT SAY**: “H+1 sudah terbukti horizon terbaik.”

**CONFIDENCE**: HIGH

### M03

**QUESTION**: Mengapa empat algoritma ini?

**SHORT ANSWER**: LSTM dan GRU menyediakan implementasi recurrent, sedangkan XGBoost dan Random Forest menyediakan implementasi ensemble pohon. Saya membandingkan empat implementasi dengan target dan informasi yang sama, tanpa mengisolasi efek kausal keluarga algoritma.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §3,7,15; release/SKRIPSI_SIDANG_CANDIDATE.pdf §1.4

**IF EXAMINER PUSHES FURTHER**: Perbedaan preprocessing dan prosedur tuning tetap menjadi batas perbandingan.

**DO NOT SAY**: “Dua keluarga ini mewakili semua metode forecasting.”

**CONFIDENCE**: HIGH

### M04

**QUESTION**: Mengapa memakai 60 hari?

**SHORT ANSWER**: Enam puluh hari adalah pilihan rancangan jendela fitur dalam naskah dan kontrak yang dibekukan. Tidak ada ablation panjang jendela, sehingga saya tidak menyebutnya optimal.

**EVIDENCE**: RESEARCH_CONTRACT.md; CODE_WALKTHROUGH.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §3.4

**IF EXAMINER PUSHES FURTHER**: Penjelasan sekitar tiga bulan perdagangan adalah konteks desain, bukan hasil optimasi; seluruh model menerima jendela yang sama.

**DO NOT SAY**: “Enam puluh hari dipilih karena menghasilkan akurasi tertinggi.”

**CONFIDENCE**: HIGH

## 2. Research contribution

### M05

**QUESTION**: Ini hanya memakai library; apa kontribusi penelitian?

**SHORT ANSWER**: Kontribusinya berupa perbandingan empiris dengan target H+1, informasi, dan tanggal evaluasi yang selaras. Pembanding persistence menunjukkan bahwa terbaik di antara empat model belum berarti lebih baik daripada aturan sederhana.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §18; results/metrics_final.csv

**IF EXAMINER PUSHES FURTHER**: Perbaikan leakage dan provenance adalah kontribusi engineering; temuan empiris dan batas interpretasinya adalah kontribusi penelitian.

**DO NOT SAY**: “Saya menemukan algoritma baru.”

**CONFIDENCE**: HIGH

### M06

**QUESTION**: Apakah penelitian ini pertama di dunia?

**SHORT ANSWER**: Saya tidak memiliki bukti tinjauan sistematis yang menetapkan klaim pertama di dunia. Karena itu saya membatasi kontribusi pada rancangan dan hasil eksperimen yang terdokumentasi.

**EVIDENCE**: REFERENCES_AUDIT.md; DEFENSE_SOURCE_OF_TRUTH.md §18

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: daftar referensi tidak membuktikan ketiadaan seluruh penelitian serupa.

**DO NOT SAY**: “Belum pernah dilakukan siapa pun.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M07

**QUESTION**: Apa beda kontribusi engineering dan ilmiah?

**SHORT ANSWER**: Engineering mencakup penyelarasan sampel, isolasi seleksi model, evaluator bersama, serta pembekuan artefak. Kontribusi ilmiahnya adalah hasil perbandingan empiris beserta batasnya, bukan teori baru.

**EVIDENCE**: CODE_WALKTHROUGH.md; FILE_PROVENANCE.md; DEFENSE_SOURCE_OF_TRUTH.md §18

**IF EXAMINER PUSHES FURTHER**: Hash membantu membuktikan identitas berkas, tetapi tidak membuktikan bahwa semua asumsi ilmiah benar.

**DO NOT SAY**: “Hash membuktikan seluruh penelitian valid.”

**CONFIDENCE**: HIGH

### M08

**QUESTION**: Judul menyebut keluarga; apakah kesimpulan berlaku untuk seluruh keluarga?

**SHORT ANSWER**: Empat model terpilih mewakili dua keluarga dalam studi ini. Eksperimen tidak mengisolasi efek kausal keluarga, sehingga kesimpulan saya berlaku pada implementasi dan konfigurasi yang diuji.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2

**IF EXAMINER PUSHES FURTHER**: Anggaran tuning berbeda dan satu seed utama membatasi generalisasi perbandingan keluarga.

**DO NOT SAY**: “Deep learning pasti lebih unggul daripada ensemble learning.”

**CONFIDENCE**: HIGH

## 3. Dataset

### M09

**QUESTION**: Bagaimana jumlah baris berubah sampai menjadi sampel?

**SHORT ANSWER**: Sumber memuat 6442 baris, lalu 2430 baris dalam periode penelitian dan 2380 baris setelah feature engineering. Jendela 60 baris menghasilkan 2321 sampel kanonis, yaitu 2380 dikurangi 60 ditambah satu.

**EVIDENCE**: DEFENSE_NUMBER_SHEET.md; results/run_manifest.json

**IF EXAMINER PUSHES FURTHER**: Pre-test berisi 1856 sampel dan final test 465; hitungan sampel berbeda dari hitungan baris mentah.

**DO NOT SAY**: “Semua 6442 baris menjadi training sample.”

**CONFIDENCE**: HIGH

### M10

**QUESTION**: Apakah vendor dan semua adjustment data sudah tersertifikasi?

**SHORT ANSWER**: Tidak seluruh semantik vendor dan adjustment historis telah disertifikasi secara independen. Saya memakai seri sumber yang dibekukan dan menyebut batas provenance tersebut secara terbuka.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §17; DATA_DICTIONARY.md

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: jangan mengisi nama vendor atau kebijakan dividen/volume berdasarkan dugaan.

**DO NOT SAY**: “Semua data pasti point-in-time tersertifikasi.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M11

**QUESTION**: Apakah stock split menyebabkan lonjakan dari 33 ke 135?

**SHORT ANSWER**: Perilaku seri konsisten dengan riwayat yang disesuaikan terhadap split, dan peristiwa split NVIDIA terdokumentasi. Namun semantik adjustment vendor belum sepenuhnya disertifikasi, sehingga split saja tidak saya tetapkan sebagai penyebab perubahan level tersebut.

**EVIDENCE**: logs/phase4_primary_sources.md; DEFENSE_SOURCE_OF_TRUTH.md §17

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: perdagangan adjusted tercatat 20 Juli 2021 dan 10 Juni 2024; tanggal itu tidak membuktikan mekanisme seluruh seri vendor.

**DO NOT SAY**: “Split pasti satu-satunya penyebab seluruh error.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M12

**QUESTION**: Apakah range pre-test 33 dan test 135 merusak evaluasi?

**SHORT ANSWER**: Pergeseran level memang besar: maksimum target pre-test sekitar 33,32, sedangkan test sekitar 135,58, dan 317 dari 465 target test melebihi maksimum pre-test. Evaluasi kronologis mempertahankan kejadian historis itu, sehingga hasil dibaca sebagai satu rezim, bukan digeneralisasikan.

**EVIDENCE**: results/phase4/data_split_audit.json; DEFENSE_NUMBER_SHEET.md

**IF EXAMINER PUSHES FURTHER**: Mengubah split setelah melihat masa depan akan mengubah pertanyaan evaluasi dan membuka kontaminasi; pergeseran ini bukan hal yang boleh diabaikan.

**DO NOT SAY**: “Pergeseran distribusi tidak berpengaruh.”

**CONFIDENCE**: HIGH

## 4. Feature engineering

### M13

**QUESTION**: Apa sebenarnya 25 fitur itu?

**SHORT ANSWER**: Fitur mencakup OHLCV, moving average, RSI, MACD, Bollinger, volume, return, volatilitas, rentang harga, dan lag. Daftar tepat dan urutannya mengikuti FEATURE_COLS kanonis; tanggal dan target bukan fitur.

**EVIDENCE**: results/run_manifest.json; DATA_DICTIONARY.md

**IF EXAMINER PUSHES FURTHER**: Daftar lengkap ada pada lampiran bank ini dan manifest, bukan perkiraan dari keluaran notebook lama.

**DO NOT SAY**: “Target_Close termasuk salah satu input.”

**CONFIDENCE**: HIGH

### M14

**QUESTION**: Mengapa 25 fitur; apakah semuanya penting?

**SHORT ANSWER**: Jumlah 25 mengikuti feature set kanonis yang dibekukan dalam penelitian. Tidak ada feature ablation yang membuktikan setiap fitur diperlukan atau menyumbang secara kausal terhadap hasil.

**EVIDENCE**: DATA_DICTIONARY.md; DEFENSE_SOURCE_OF_TRUTH.md §5,15

**IF EXAMINER PUSHES FURTHER**: Kesamaan feature set mengontrol informasi lintas model, tetapi tidak membuktikan set itu optimal.

**DO NOT SAY**: “Semua fitur telah terbukti meningkatkan akurasi.”

**CONFIDENCE**: HIGH

### M15

**QUESTION**: MA50 berarti sebenarnya memakai lebih dari 60 hari?

**SHORT ANSWER**: Ya, pada tingkat dependensi data mentah, indikator dalam suatu baris dapat merangkum sejarah sebelum awal jendela. Enam puluh kali 25 adalah jendela baris fitur, bukan batas seluruh dependensi historis indikator.

**EVIDENCE**: CODE_WALKTHROUGH.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb feature engineering

**IF EXAMINER PUSHES FURTHER**: Indikator tetap hanya memakai sejarah yang tersedia sampai origin; sejarah lebih lama berbeda dari informasi masa depan.

**DO NOT SAY**: “Seluruh informasi mentah dibatasi tepat 60 hari.”

**CONFIDENCE**: HIGH

### M16

**QUESTION**: Apakah shift negatif berarti semua fitur bocor?

**SHORT ANSWER**: Shift negatif untuk Target_Close membentuk label masa depan, yang memang diperlukan untuk supervised forecasting. Label dan Target_Diff tidak dimasukkan sebagai input; fitur kanonis tidak memakai future shift.

**EVIDENCE**: LEAKAGE_CHECKLIST.md; CODE_WALKTHROUGH.md

**IF EXAMINER PUSHES FURTHER**: Audit harus membedakan pembentukan label dari pembentukan fitur, lalu memeriksa tanggalnya.

**DO NOT SAY**: “Semua shift negatif aman tanpa memeriksa penggunaannya.”

**CONFIDENCE**: HIGH

## 5. Forecast formulation

### M17

**QUESTION**: Apa target utama dan apa panjang inputnya?

**SHORT ANSWER**: Target utama adalah Close pada hari perdagangan t+1. Input berisi 60 baris fitur dari t−59 hingga t, sehingga target berada di luar jendela.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3

**IF EXAMINER PUSHES FURTHER**: Panjang input 60 bukan horizon prediksi 60 hari; target date adalah baris perdagangan berikutnya.

**DO NOT SAY**: “Model memprediksi harga 60 hari ke depan.”

**CONFIDENCE**: HIGH

### M18

**QUESTION**: Mengapa Close_t boleh menjadi input?

**SHORT ANSWER**: Forecast origin ditetapkan setelah hari t selesai diperdagangkan, sehingga Close_t sudah diketahui. Target adalah Close pada t+1 yang berada di luar jendela input.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3

**IF EXAMINER PUSHES FURTHER**: Jika prediksi diterbitkan sebelum penutupan t, kontraknya berubah dan legalitas fitur harus diaudit ulang.

**DO NOT SAY**: “Close_t selalu boleh dipakai pada jam berapa pun.”

**CONFIDENCE**: HIGH

### M19

**QUESTION**: Apakah Target_Diff dilatih oleh salah satu model utama?

**SHORT ANSWER**: Tidak, keempat model utama memakai Close pada t+1 sebagai supervised target. Target_Diff tetap merupakan variabel diagnostik, bukan target perbandingan utama.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json

**IF EXAMINER PUSHES FURTHER**: Target, tanggal, dan evaluator yang sama mencegah perbandingan diam-diam antara level dan perubahan.

**DO NOT SAY**: “Tree memprediksi selisih sedangkan neural memprediksi level.”

**CONFIDENCE**: HIGH

### M20

**QUESTION**: Mengapa tidak memprediksi return?

**SHORT ANSWER**: Kontrak skripsi memilih level harga penutupan H+1. Return merupakan pertanyaan lain dengan perilaku skala dan evaluasi berbeda, sehingga tidak diganti setelah hasil terlihat.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §19

**IF EXAMINER PUSHES FURTHER**: Return valid untuk penelitian lanjutan, tetapi belum diuji dalam eksperimen beku ini.

**DO NOT SAY**: “Return pasti menyelesaikan error penelitian ini.”

**CONFIDENCE**: HIGH

## 6. Time-series methodology

### M21

**QUESTION**: Mengapa split 80/20 dan tidak shuffle?

**SHORT ANSWER**: Sampel dibagi secara kronologis, dengan 1856 sampel pre-test dan 465 final test. Rasio 80/20 adalah pilihan desain untuk pengembangan dan evaluasi, bukan rasio yang terbukti optimal.

**EVIDENCE**: results/run_manifest.json; EXPERIMENT_PROTOCOL.md

**IF EXAMINER PUSHES FURTHER**: Batas dihitung dari floor 0,8 kali 2321 sampel; shuffle final holdout akan merusak urutan simulasi informasi masa depan.

**DO NOT SAY**: “Dua puluh persen adalah batas optimal secara matematis.”

**CONFIDENCE**: HIGH

### M22

**QUESTION**: Apakah flatten menghancurkan kronologi?

**SHORT ANSWER**: Flatten mengubah 60 kali 25 menjadi 1500 kolom tabular. Struktur tensor recurrent hilang, tetapi posisi lag tetap terwakili oleh kolom tetap, sehingga tidak tepat mengatakan seluruh informasi kronologi musnah.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json

**IF EXAMINER PUSHES FURTHER**: Urutan reshape konsisten pada seluruh sampel; pohon tidak menerima hanya 25 fitur hari terakhir.

**DO NOT SAY**: “Tree kehilangan seluruh urutan waktu.”

**CONFIDENCE**: HIGH

### M23

**QUESTION**: Apakah jendela saling tumpang tindih berarti leakage?

**SHORT ANSWER**: Overlap sendiri bukan otomatis leakage karena pada setiap origin hanya sejarah sampai t yang tersedia. Namun sampel time-series yang tumpang tindih saling bergantung, sehingga tidak boleh dianggap IID.

**EVIDENCE**: LEAKAGE_CHECKLIST.md; DEFENSE_SOURCE_OF_TRUTH.md §14–15

**IF EXAMINER PUSHES FURTHER**: Titik pemeriksaan adalah waktu ketersediaan informasi dan pemisahan seleksi, bukan sekadar kesamaan baris historis.

**DO NOT SAY**: “Overlap membuktikan semua 465 observasi independen.”

**CONFIDENCE**: HIGH

### M24

**QUESTION**: Apakah TimeSeriesSplit gap=0 sepenuhnya aman?

**SHORT ANSWER**: TimeSeriesSplit lima split dengan gap nol menjaga urutan training mendahului validation. Ia tidak menghilangkan dependensi antarsampel akibat jendela yang tumpang tindih.

**EVIDENCE**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §14–15

**IF EXAMINER PUSHES FURTHER**: Desain purged atau gapped dapat dipertimbangkan pada eksperimen lain; tidak dijalankan dan bukan jaminan independensi di sini.

**DO NOT SAY**: “Gap nol membuktikan tidak ada dependensi temporal.”

**CONFIDENCE**: HIGH

## 7. LSTM

### M25

**QUESTION**: Bagaimana inti LSTM bekerja?

**SHORT ANSWER**: Cell state menggabungkan bagian state lama yang dipilih forget gate dengan kandidat baru yang dipilih input gate. Hidden state berasal dari tanh cell state yang dikendalikan output gate.

**EVIDENCE**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 24–26, persamaan 2.8–2.13

**IF EXAMINER PUSHES FURTHER**: Di papan tulis gunakan C_t = f_t ⊙ C_(t−1) + i_t ⊙ C̃_t dan h_t = o_t ⊙ tanh(C_t); operasi perkalian bersifat elemen per elemen.

**DO NOT SAY**: “LSTM pasti menangkap semua pola panjang.”

**CONFIDENCE**: HIGH

### M26

**QUESTION**: Apa konfigurasi LSTM terpilih?

**SHORT ANSWER**: Dua recurrent layer memakai 96 dan 16 unit, dengan Dense 32 dan dropout sekitar 0,3. Learning rate terpilih sekitar 0,0003069273 dan final refit memakai 33 epoch, bukan konfigurasi optimum universal.

**EVIDENCE**: results/hyperparameters_final.json; results/models/lstm.keras config.json

**IF EXAMINER PUSHES FURTHER**: Dropout adalah layer terpisah setelah recurrent layer, bukan recurrent_dropout; kedua recurrent layer stateful=False.

**DO NOT SAY**: “Model memakai recurrent_dropout 0,3 atau state carry antarsampel.”

**CONFIDENCE**: HIGH

### M27

**QUESTION**: Mengapa output linear dan loss Huber?

**SHORT ANSWER**: Konfigurasi beku menggunakan output linear untuk regresi level, Adam, dan loss Huber. Ini menjelaskan implementasi yang diuji, tetapi tidak ada ablation yang membuktikan pilihan itu paling baik.

**EVIDENCE**: results/models/lstm.keras config.json; results/hyperparameters_final.json; CODE_WALKTHROUGH.md

**IF EXAMINER PUSHES FURTHER**: Tuner memakai val_mae, sedangkan pemilihan durasi memakai val_loss; keduanya perlu dibedakan.

**DO NOT SAY**: “Huber terbukti menyebabkan kemenangan suatu model.”

**CONFIDENCE**: HIGH

### M28

**QUESTION**: Berapa tepatnya parameter count LSTM?

**SHORT ANSWER**: Saya tidak memiliki ringkasan parameter model terpilih yang telah diverifikasi dalam paket bukti ini dan tidak akan menebak angkanya. Yang terkonfirmasi adalah konfigurasi unit 96 dan 16 serta Dense 32.

**EVIDENCE**: results/models/lstm.keras config.json; results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: audit angka harus memakai config dan bobot pada results/models/lstm.keras; ringkasan notebook lama bukan bukti model terpilih.

**DO NOT SAY**: “Menyalin parameter count dari output model lama.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

## 8. GRU

### M29

**QUESTION**: Bagaimana GRU bekerja dan apakah persamaan teori identik dengan Keras?

**SHORT ANSWER**: Secara tingkat tinggi, reset gate mengendalikan kontribusi state lama dalam kandidat dan update gate mengendalikan kombinasi state lama dengan kandidat. Model beku memakai reset_after=True, sehingga saya tidak menyamakan seluruh konvensi persamaan teori dengan varian Keras yang dijalankan.

**EVIDENCE**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 26–27; results/models/gru.keras config.json

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED untuk kesetaraan persamaan persis: posisi reset dan konvensi update pada naskah perlu dibaca hati-hati; penjelasan gate umum tetap didukung.

**DO NOT SAY**: “Persamaan cetak identik persis dengan setiap varian GRU.”

**CONFIDENCE**: MEDIUM — EVIDENCE LIMITED

### M30

**QUESTION**: Apa konfigurasi GRU terpilih?

**SHORT ANSWER**: GRU memakai 32 dan 112 unit recurrent, Dense 32, dropout 0,2, dan learning rate sekitar 0,0005509514. Final refit memakai 5 epoch; angka 20 epoch adalah panjang riwayat seleksi durasi, bukan durasi refit.

**EVIDENCE**: results/hyperparameters_final.json; results/models/gru.keras config.json

**IF EXAMINER PUSHES FURTHER**: Dua recurrent layer stateful=False dan external Dropout tidak sama dengan recurrent_dropout.

**DO NOT SAY**: “GRU final dilatih 20 epoch.”

**CONFIDENCE**: HIGH

### M31

**QUESTION**: GRU menang karena parameternya lebih sedikit?

**SHORT ANSWER**: Hubungan sebab-akibat itu belum diuji, dan jumlah parameter model terpilih belum diverifikasi sebagai pembanding. Hasil yang tersedia hanya menunjukkan GRU terbaik pada metrik level di antara empat implementasi utama.

**EVIDENCE**: results/hyperparameters_final.json; DEFENSE_SOURCE_OF_TRUTH.md §15

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: dua susunan unit berbeda, anggaran dan seed terbatas; jangan menerapkan generalisasi GRU sederhana ke parameter aktual tanpa menghitungnya.

**DO NOT SAY**: “Lebih sedikit parameter pasti menyebabkan RMSE terbaik.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M32

**QUESTION**: Bagaimana validation GRU dipisahkan?

**SHORT ANSWER**: Di dalam 1856 sampel pre-test, 1670 menjadi internal training dan 186 internal validation kronologis. Scaler seleksi dipasang hanya pada internal training, kemudian refit pada seluruh pre-test setelah keputusan seleksi ditetapkan.

**EVIDENCE**: results/run_manifest.json; CODE_WALKTHROUGH.md

**IF EXAMINER PUSHES FURTHER**: Fit neural memakai shuffle=False; final test berisi 465 sampel dan tidak menjadi validation_data seleksi.

**DO NOT SAY**: “Validation dibagi acak atau scaler melihat final test.”

**CONFIDENCE**: HIGH

## 9. XGBoost

### M33

**QUESTION**: Bagaimana XGBoost belajar?

**SHORT ANSWER**: XGBoost menambah pohon secara bertahap untuk memperbaiki fungsi loss dari prediksi sebelumnya. Implementasi regresi memakai reg:squarederror dan tree_method hist, dengan target tetap Close pada t+1.

**EVIDENCE**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 29, persamaan 2.19–2.20; CODE_WALKTHROUGH.md

**IF EXAMINER PUSHES FURTHER**: Ide koreksi residual/gradien tidak berarti Target_Diff menjadi supervised label; objektif dan regularisasi ada di bagian teori.

**DO NOT SAY**: “XGBoost dilatih memakai Target_Diff karena boosting.”

**CONFIDENCE**: HIGH

### M34

**QUESTION**: Apa hyperparameter XGBoost terpilih?

**SHORT ANSWER**: Konfigurasi terpilih memakai 100 estimator, depth 4, learning rate 0,1, subsample 0,8, dan colsample_bytree 0,6. Min_child_weight adalah 1 dan gamma 0, dengan seleksi pada pre-test melalui TimeSeriesSplit.

**EVIDENCE**: results/hyperparameters_final.json; results/model_selection/xgboost_cv_results.csv

**IF EXAMINER PUSHES FURTHER**: Angka berasal dari artefak final, bukan hasil tuning lama atau dugaan optimum global.

**DO NOT SAY**: “Angka ini optimum untuk semua periode pasar.”

**CONFIDENCE**: HIGH

### M35

**QUESTION**: Mengapa final test tidak menjadi eval_set XGBoost?

**SHORT ANSWER**: Memakai final test untuk early stopping akan membiarkan outcome evaluasi memengaruhi pelatihan atau seleksi. Fit final memakai n_estimators terpilih dan tidak memakai final-test eval_set.

**EVIDENCE**: CODE_WALKTHROUGH.md; LEAKAGE_CHECKLIST.md; logs/phase3_model_selection_freeze.json

**IF EXAMINER PUSHES FURTHER**: Penghapusan dependensi ini memperbaiki mekanisme kanonis; ia tidak menghapus fakta paparan hasil lama.

**DO NOT SAY**: “Test boleh mengatur early stopping karena bukan training loss.”

**CONFIDENCE**: HIGH

### M36

**QUESTION**: Apakah ketidakmampuan tree extrapolate adalah sebab tunggal error?

**SHORT ANSWER**: Hasil diagnostik menunjukkan pergeseran level dan underprediction, tetapi tidak mengisolasi penyebab tunggal. Karakteristik pohon dapat menjadi penjelasan konseptual, bukan bukti kausal untuk seluruh error eksperimen ini.

**EVIDENCE**: results/phase4/diagnostic_summary.csv; DEFENSE_SOURCE_OF_TRUTH.md §12,15

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: diperlukan desain pengujian tersendiri untuk memisahkan pengaruh representasi, tuning, target, dan perubahan distribusi.

**DO NOT SAY**: “Seluruh kegagalan tree telah terbukti disebabkan extrapolation.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

## 10. Random Forest

### M37

**QUESTION**: Bagaimana Random Forest bekerja?

**SHORT ANSWER**: Random Forest membangun pohon dari bootstrap dengan pengembalian dan memakai subset kandidat fitur acak pada setiap split. Prediksi regresinya merupakan rata-rata prediksi pohon.

**EVIDENCE**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 28–29, persamaan 2.18; logs/phase6r_diagram_validation.md

**IF EXAMINER PUSHES FURTHER**: Randomisasi fitur bukan satu subset tetap yang dipilih sekali untuk seluruh pohon.

**DO NOT SAY**: “Fitur dipilih acak hanya sekali per pohon.”

**CONFIDENCE**: HIGH

### M38

**QUESTION**: Apa konfigurasi Random Forest terpilih?

**SHORT ANSWER**: Random Forest memakai 300 pohon, max_depth 20, max_features 0,7, min_samples_leaf 1, dan min_samples_split 2. Bootstrap aktif dan inputnya 1500 kolom dari jendela kanonis yang sama.

**EVIDENCE**: results/hyperparameters_final.json; results/run_manifest.json

**IF EXAMINER PUSHES FURTHER**: Max_features adalah parameter kandidat fitur per split; bukan jumlah 25 fitur asli dan bukan pengurangan informasi yang diterima dataset.

**DO NOT SAY**: “Random Forest hanya menerima 25 fitur current row.”

**CONFIDENCE**: HIGH

### M39

**QUESTION**: Apakah OOB menggantikan final holdout kronologis?

**SHORT ANSWER**: Tidak, OOB dipakai sebagai diagnostik di wilayah pre-test. Final evaluasi tetap pada 465 tanggal target holdout yang sama dengan model lain.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/hyperparameters_final.json

**IF EXAMINER PUSHES FURTHER**: OOB tidak dengan sendirinya mensimulasikan pemisahan masa depan secara kronologis pada time-series.

**DO NOT SAY**: “OOB adalah bukti independen final test.”

**CONFIDENCE**: HIGH

### M40

**QUESTION**: Mengapa neural discale tetapi tree tidak?

**SHORT ANSWER**: Neural memakai scaling fitur dan target sebagai transformasi numerik untuk optimasi, sedangkan tree menerima jendela mentah yang di-flatten. Keduanya tetap menerima informasi kanonis yang sama.

**EVIDENCE**: CODE_WALKTHROUGH.md; DEFENSE_SOURCE_OF_TRUTH.md §5,15

**IF EXAMINER PUSHES FURTHER**: Tidak ada ablation yang mengisolasi pengaruh scaling terhadap ranking; perbedaan preprocessing tidak boleh diubah menjadi klaim sebab tunggal.

**DO NOT SAY**: “Scaling memberi neural informasi tambahan.”

**CONFIDENCE**: HIGH

## 11. Hyperparameter tuning

### M41

**QUESTION**: Mengapa anggaran tuning tidak sama?

**SHORT ANSWER**: Anggaran aktual adalah 8 trial per model neural, 25 kandidat XGBoost, dan 20 kandidat Random Forest. Anggaran tersebut tidak setara, sehingga hasilnya adalah perbandingan implementasi dengan desain praktis ini, bukan efek kausal keluarga model.

**EVIDENCE**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §7,15

**IF EXAMINER PUSHES FURTHER**: Saya tidak mengarang alasan hardware sebagai bukti penyebab perbedaan budget; evaluasi anggaran setara belum dilakukan.

**DO NOT SAY**: “Delapan trial identik dengan 25 kandidat.”

**CONFIDENCE**: HIGH

### M42

**QUESTION**: Mengapa nilai MinMax test bisa di luar nol sampai satu?

**SHORT ANSWER**: Scaler dipasang pada data masa lalu tanpa clipping, sehingga nilai masa depan dapat melampaui extrema training. Mengubah scaler memakai final test akan memasukkan informasi masa depan ke preprocessing.

**EVIDENCE**: CODE_WALKTHROUGH.md; EXPERIMENT_PROTOCOL.md

**IF EXAMINER PUSHES FURTHER**: Untuk seleksi scaler hanya melihat internal training; refit final melihat seluruh pre-test, bukan holdout.

**DO NOT SAY**: “Nilai di luar interval pasti bug yang harus diperbaiki memakai test.”

**CONFIDENCE**: HIGH

### M43

**QUESTION**: Bagaimana jumlah epoch ditentukan?

**SHORT ANSWER**: Tuning arsitektur memakai maksimum 50 epoch per trial dengan objective val_mae, lalu tahap seleksi durasi memakai maksimum 200 epoch dan minimum val_loss. Riwayat seleksi LSTM dan GRU sepanjang 48 dan 20 epoch, sedangkan final refit memakai 33 dan 5 epoch.

**EVIDENCE**: results/hyperparameters_final.json; results/model_selection; logs/phase3_model_selection_freeze.json

**IF EXAMINER PUSHES FURTHER**: Bedakan panjang history, batas epoch, dan epoch terpilih; final test tidak menentukan salah satunya.

**DO NOT SAY**: “Final model memakai seluruh panjang history seleksi.”

**CONFIDENCE**: HIGH

### M44

**QUESTION**: Mengapa neural tidak memakai CV temporal yang sama dengan tree?

**SHORT ANSWER**: Neural memakai satu pemisahan internal train/validation kronologis, sedangkan tree memakai TimeSeriesSplit lima split. Prosedur seleksi berbeda dan desain common nested temporal CV tidak digunakan.

**EVIDENCE**: EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §7,15

**IF EXAMINER PUSHES FURTHER**: Desain bersama yang lebih kuat dapat menjadi rencana lanjutan, tetapi tidak boleh disebut sudah dijalankan.

**DO NOT SAY**: “Semua model menjalani prosedur tuning identik.”

**CONFIDENCE**: HIGH

## 12. Evaluation methodology

### M45

**QUESTION**: Bagaimana menjamin tanggal evaluasi sama?

**SHORT ANSWER**: Keempat model dan persistence dievaluasi pada 465 target date yang sama, dari 21 Oktober 2022 sampai 28 Agustus 2024. Actual Close pada t+1 dan current Close_t juga selaras per tanggal serta memakai evaluator bersama.

**EVIDENCE**: results/predictions_final.csv; results/run_manifest.json; DEFENSE_NUMBER_SHEET.md

**IF EXAMINER PUSHES FURTHER**: Kesamaan tanggal dibuktikan lewat artefak prediksi dan manifest, bukan hanya kesamaan panjang array.

**DO NOT SAY**: “Jumlah array sama sudah cukup membuktikan tanggal sama.”

**CONFIDENCE**: HIGH

### M46

**QUESTION**: Apakah model diperbarui sepanjang test?

**SHORT ANSWER**: Model dan scaler final tetap selama holdout. Origin bergulir menerima observasi yang telah tersedia sampai hari t, tetapi tidak ada online retraining atau pembaruan scaler.

**EVIDENCE**: EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §14–15

**IF EXAMINER PUSHES FURTHER**: Ini prediksi H+1 pada banyak origin, bukan ramalan seluruh holdout dari satu origin tanpa observasi berikutnya.

**DO NOT SAY**: “Model belajar ulang setiap hari test.”

**CONFIDENCE**: HIGH

### M47

**QUESTION**: Apakah persistence menjadi algoritma kelima?

**SHORT ANSWER**: Dalam skripsi ini persistence diberi label REFERENCE BASELINE. Aturannya deterministik dan berfungsi memberi konteks bagi empat algoritma utama, bukan menambah keluarga model pada judul.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §6; results/metrics_final.csv

**IF EXAMINER PUSHES FURTHER**: Tabel dapat menampilkan baseline secara jelas tanpa mengubah daftar empat model utama.

**DO NOT SAY**: “Judul skripsi membandingkan lima algoritma utama.”

**CONFIDENCE**: HIGH

### M48

**QUESTION**: Mengapa hasil per tahun tidak dianggap replikasi?

**SHORT ANSWER**: Test mencakup 49 observasi tahun 2022, 250 tahun 2023, dan 166 tahun 2024. Dua tahun parsial dan ukuran berbeda membuat tabel per tahun merupakan diagnostik, bukan replikasi independen.

**EVIDENCE**: results/phase4/metrics_by_year.csv; DEFENSE_NUMBER_SHEET.md

**IF EXAMINER PUSHES FURTHER**: Tidak boleh menafsirkan jumlah tahun sebagai jumlah eksperimen IID atau validasi lintas saham.

**DO NOT SAY**: “Tiga tahun adalah tiga eksperimen independen.”

**CONFIDENCE**: HIGH

## 13. Metrics

### M49

**QUESTION**: Apa beda RMSE dan MAE?

**SHORT ANSWER**: RMSE adalah akar rata-rata error kuadrat, sehingga error besar mendapat bobot relatif lebih besar. MAE adalah rata-rata nilai absolut error; keduanya dilaporkan dalam unit seri Close.

**EVIDENCE**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 30–31

**IF EXAMINER PUSHES FURTHER**: Unit mengikuti harga sumber yang dibekukan; metrik ini bukan persentase profit.

**DO NOT SAY**: “RMSE 32,97 berarti profit 32,97 persen.”

**CONFIDENCE**: HIGH

### M50

**QUESTION**: Bagaimana MAPE dihitung dan ditangani saat aktual nol?

**SHORT ANSWER**: Evaluator menghitung 100 kali rata-rata nilai absolut error dibagi actual, dengan assertion actual positif. Tidak ada epsilon atau clipping dalam formula kanonis ini.

**EVIDENCE**: EVALUATION.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb evaluator; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31

**IF EXAMINER PUSHES FURTHER**: Jika actual nol, prasyarat evaluator gagal; jangan mengimpor konvensi epsilon dari library lain ke hasil skripsi.

**DO NOT SAY**: “Evaluator diam-diam membagi dengan epsilon.”

**CONFIDENCE**: HIGH

### M51

**QUESTION**: Apa arti R² negatif?

**SHORT ANSWER**: R² sama dengan satu dikurangi SSE dibagi SST, dengan SST terhadap rata-rata actual pada sampel yang dievaluasi. Nilai negatif berarti error kuadrat melebihi acuan konstanta rata-rata matematis tersebut pada holdout.

**EVIDENCE**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31–32

**IF EXAMINER PUSHES FURTHER**: Rata-rata actual test adalah acuan definisi statistik, bukan forecast deployable yang diketahui pada origin dan bukan rata-rata training.

**DO NOT SAY**: “R² negatif membuktikan algoritma selalu buruk di semua pasar.”

**CONFIDENCE**: HIGH

### M52

**QUESTION**: DA di bawah 50 persen berarti kalah signifikan dari koin?

**SHORT ANSWER**: DA aktual empat model memang di bawah 50 persen dan memakai kecocokan tanda tiga arah. Penelitian tidak menetapkan 50 persen sebagai null inferensial atau menjalankan uji formal, sehingga saya melaporkan nilai secara deskriptif.

**EVIDENCE**: EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md

**IF EXAMINER PUSHES FURTHER**: Distribusi aktual adalah 260 naik, 204 turun, dan 1 tetap; dependensi temporal juga mencegah asumsi sederhana observasi IID.

**DO NOT SAY**: “Model terbukti signifikan lebih buruk dari koin.”

**CONFIDENCE**: HIGH

## 14. Results

### M53

**QUESTION**: Model mana terbaik pada metrik level?

**SHORT ANSWER**: GRU terbaik pada RMSE, MAE, MAPE, dan R² di antara empat model utama, dengan RMSE sekitar 32,97. Namun persistence memiliki RMSE sekitar 2,25 dan lebih baik pada seluruh metrik level tersebut.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md

**IF EXAMINER PUSHES FURTHER**: Kata terbaik harus selalu menyebut kelompok pembanding, periode, dan metrik.

**DO NOT SAY**: “GRU mengalahkan semua baseline.”

**CONFIDENCE**: HIGH

### M54

**QUESTION**: Mengapa RF terbaik DA tetapi bukan RMSE?

**SHORT ANSWER**: RF memiliki DA tertinggi di antara empat model utama, sekitar 45,376 persen. DA menilai tanda perubahan terhadap Close_t, sedangkan RMSE menilai jarak level prediksi dari actual, sehingga ranking dapat berbeda.

**EVIDENCE**: results/metrics_final.csv; EVALUATION.md

**IF EXAMINER PUSHES FURTHER**: DA bukan korelasi adjacent prediction dan bukan ukuran keuntungan trading.

**DO NOT SAY**: “Ranking terbaik selalu sama untuk semua metrik.”

**CONFIDENCE**: HIGH

### M55

**QUESTION**: Persistence jauh lebih bagus; empat model Anda gagal?

**SHORT ANSWER**: Ya, keempat model belum mengalahkan persistence pada metrik level dalam holdout ini. Itu membatasi kegunaan deployment, tetapi perbandingan penelitian tetap menunjukkan hasil empiris penting; status GRU terbaik hanya berlaku di antara empat model utama.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_SOURCE_OF_TRUTH.md §8–9,18

**IF EXAMINER PUSHES FURTHER**: Tidak boleh mengubah kegagalan terhadap baseline menjadi keberhasilan forecasting; justru baseline mencegah kesimpulan praktis yang berlebihan.

**DO NOT SAY**: “Kompleksitas model membuat kekalahan baseline tidak penting.”

**CONFIDENCE**: HIGH

### M56

**QUESTION**: Apa bukti pergeseran level dan underprediction?

**SHORT ANSWER**: Maksimum target pre-test sekitar 33,32 dan test sekitar 135,58, dengan 317 target test di atas maksimum pre-test. Diagnostik menunjukkan mean error negatif untuk keempat model, tetapi tidak menentukan satu penyebab kausal.

**EVIDENCE**: results/phase4/data_split_audit.json; results/phase4/diagnostic_summary.csv

**IF EXAMINER PUSHES FURTHER**: Kesesuaian pola dengan penjelasan konseptual bukan ablation yang mengisolasi efek arsitektur atau scaling.

**DO NOT SAY**: “Data ini sudah membuktikan penyebab tunggal underprediction.”

**CONFIDENCE**: HIGH

## 15. Persistence baseline

### M57

**QUESTION**: Apa rumus persistence dan apakah ia menyalin masa depan?

**SHORT ANSWER**: Persistence menetapkan prediksi Close pada t+1 sama dengan Close_t. Nilai tersebut tersedia setelah penutupan t dan tidak menyalin actual t+1.

**EVIDENCE**: EVALUATION.md; results/predictions_final.csv

**IF EXAMINER PUSHES FURTHER**: Baseline memakai current close yang disejajarkan dengan target date yang sama, bukan kolom target masa depan.

**DO NOT SAY**: “Baseline menggunakan target test sebagai prediksi.”

**CONFIDENCE**: HIGH

### M58

**QUESTION**: Mengapa DA persistence hanya 0,215 persen?

**SHORT ANSWER**: Persistence memprediksi perubahan nol pada seluruh 465 tanggal. Actual terdiri dari 260 naik, 204 turun, dan 1 tetap, sehingga hanya satu kecocokan tanda dan DA adalah 1 dibagi 465 kali 100, sekitar 0,215 persen.

**EVIDENCE**: DEFENSE_NUMBER_SHEET.md; EVALUATION.md

**IF EXAMINER PUSHES FURTHER**: Kemenangan level dan kelemahan tanda nol konsisten karena metrik menilai aspek berbeda.

**DO NOT SAY**: “Baseline DA rendah karena rumus salah atau model acak.”

**CONFIDENCE**: HIGH

### M59

**QUESTION**: Apakah level baik menjamin arah baik?

**SHORT ANSWER**: Tidak, baseline dapat dekat pada level karena memakai harga sebelumnya sekaligus memprediksi perubahan nol. DA membandingkan tanda actual dan predicted change terhadap Close_t, sehingga menilai hal berbeda.

**EVIDENCE**: EVALUATION.md; results/metrics_final.csv

**IF EXAMINER PUSHES FURTHER**: Hasil ini spesifik pada kontrak, seri, dan periode tersebut; tidak menjamin pola yang sama di semua pasar.

**DO NOT SAY**: “R² tinggi selalu berarti arah prediksi benar.”

**CONFIDENCE**: HIGH

### M60

**QUESTION**: Apakah kemenangan persistence membuktikan EMH?

**SHORT ANSWER**: Tidak, studi ini tidak menguji hipotesis pasar efisien secara formal. Hasil baseline hanya membandingkan error forecast H+1 pada satu seri dan satu holdout.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; DEFENSE_SOURCE_OF_TRUTH.md §16,19

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: tidak ada desain untuk memutuskan teori pasar efisien atau kausalitas mekanisme pasar.

**DO NOT SAY**: “EMH terbukti oleh hasil RMSE baseline.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

## 16. Leakage/reproducibility

### M61

**QUESTION**: Apakah final test benar-benar belum pernah terlihat?

**SHORT ANSWER**: Dalam pipeline kanonis, final test diisolasi dari tuning, validation, dan early stopping. Namun keluaran legacy dan baseline pernah terekspos, sehingga saya tidak mengklaim benchmark baru yang sepenuhnya blind.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–15; LEAKAGE_CHECKLIST.md

**IF EXAMINER PUSHES FURTHER**: Menghapus output lama bukan cara menghapus pengetahuan; riwayat paparan harus diakui.

**DO NOT SAY**: “Tidak seorang pun pernah melihat periode test.”

**CONFIDENCE**: HIGH

### M62

**QUESTION**: Kalau test pernah terlihat, apakah semua hasil tidak berguna?

**SHORT ANSWER**: Paparan historis membatasi klaim blind-test, tetapi mekanisme seleksi pipeline kanonis sudah tidak memakai final test. Setelah evaluasi dibekukan tidak ada retuning, sehingga hasil tetap merupakan bukti deskriptif untuk konfigurasi tetap ini.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–16; logs/phase3_model_selection_freeze.json

**IF EXAMINER PUSHES FURTHER**: Ini bukan benchmark pristine preregistered; kekuatan inferensi dan generalisasi tetap dibatasi.

**DO NOT SAY**: “Perbaikan kode membuat paparan historis hilang.”

**CONFIDENCE**: HIGH

### M63

**QUESTION**: Apa arti SEED 42 dan mengapa hanya satu seed?

**SHORT ANSWER**: Seed 42 dipakai secara konsisten untuk reproducibility best-effort pada komponen yang mendukungnya. Robustness lintas seed tidak dievaluasi, dan saya tidak menjamin determinisme bitwise lintas hardware.

**EVIDENCE**: results/environment.json; results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §15

**IF EXAMINER PUSHES FURTHER**: Variasi inisialisasi merupakan keterbatasan; multi-seed memerlukan eksperimen baru dengan protokol sendiri.

**DO NOT SAY**: “Seed tetap membuktikan ranking stabil di semua seed.”

**CONFIDENCE**: HIGH

### M64

**QUESTION**: Bagaimana hasil ganda dan bukti lama dicegah?

**SHORT ANSWER**: Koleksi hasil primer bersifat idempotent dengan satu entri untuk LSTM, GRU, XGBoost, dan Random Forest, sedangkan persistence diberi label baseline. Keluaran lama dibersihkan dari notebook kerja dan bukti eksekusi kanonis disimpan terpisah.

**EVIDENCE**: CODE_WALKTHROUGH.md; FILE_PROVENANCE.md; results/metrics_final.csv

**IF EXAMINER PUSHES FURTHER**: Hash dan manifest memungkinkan audit identitas artefak, tetapi tidak membuktikan kebenaran semua asumsi atau menghapus paparan lama.

**DO NOT SAY**: “Duplicate GRU atau hasil Ridge masih bagian tabel utama.”

**CONFIDENCE**: HIGH

## 17. Statistical inference

### M65

**QUESTION**: Mengapa tidak melakukan Diebold-Mariano test?

**SHORT ANSWER**: Tidak ada confirmatory test yang ditetapkan sebelum hasil final, sehingga skripsi memakai Path A deskriptif. Menambahkan uji sesudah melihat hasil bersifat post-hoc atau eksploratori, bukan konfirmasi yang telah direncanakan.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; DEFENSE_SOURCE_OF_TRUTH.md §16

**IF EXAMINER PUSHES FURTHER**: Eksperimen lanjutan dapat menetapkan uji error forecast yang memperhitungkan dependensi sejak awal; itu belum dijalankan di sini.

**DO NOT SAY**: “Tidak perlu uji karena selisih RMSE besar pasti signifikan.”

**CONFIDENCE**: HIGH

### M66

**QUESTION**: Apakah H1 diterima atau H0 ditolak?

**SHORT ANSWER**: Tidak ada keputusan confirmatory menerima H1 atau menolak H0. Penelitian ini melaporkan perbedaan deskriptif tanpa uji hipotesis formal.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2–5.3

**IF EXAMINER PUSHES FURTHER**: Ketiadaan uji juga bukan bukti menerima H0; batas ini berlaku sekalipun ranking metrik terlihat jelas.

**DO NOT SAY**: “H1 diterima karena GRU punya RMSE terendah.”

**CONFIDENCE**: HIGH

### M67

**QUESTION**: Bisakah 465 sample dianggap 465 percobaan independen?

**SHORT ANSWER**: Tidak ada bukti yang mendukung asumsi IID untuk sampel temporal dengan jendela tumpang tindih. Saya tidak menggunakan jumlah 465 sebagai dasar klaim signifikansi independen.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §15–16; STATISTICAL_CLAIMS_DECISION.md

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: inferensi dependensi memerlukan rancangan dan asumsi khusus yang belum ditetapkan atau diuji.

**DO NOT SAY**: “Jumlah sample besar otomatis menjamin independensi.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M68

**QUESTION**: Berapa confidence interval atau p-value selisih model?

**SHORT ANSWER**: Tidak ada confidence interval atau p-value confirmatory pada eksperimen ini. Saya dapat menyampaikan angka metrik beku, tetapi tidak menebak ketidakpastian inferensial yang belum dihitung.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; results/metrics_final.csv

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: tidak memiliki uji bukan berarti p-value nol atau perbedaan signifikan.

**DO NOT SAY**: “P-value pasti kurang dari 0,05.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

## 18. Limitations

### M69

**QUESTION**: Apakah hasil ini berlaku untuk saham lain?

**SHORT ANSWER**: Belum ada eksperimen lintas saham pada paket bukti ini. Kesimpulan dibatasi pada NVDA, kontrak H+1, dan periode holdout yang digunakan.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §19; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: generalisasi memerlukan data dan evaluasi baru, bukan sekadar alasan konseptual bahwa saham serupa.

**DO NOT SAY**: “GRU terbaik untuk seluruh saham teknologi.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M70

**QUESTION**: Mengapa tidak memakai berita dan fundamental?

**SHORT ANSWER**: Input kanonis adalah 25 fitur harga, volume, dan indikator turunannya. Studi tidak menambahkan berita atau fundamental, sehingga tidak menilai manfaat atau ketidakmanfaatan sumber tersebut.

**EVIDENCE**: DATA_DICTIONARY.md; DEFENSE_SOURCE_OF_TRUTH.md §5,19

**IF EXAMINER PUSHES FURTHER**: Integrasi fitur tambahan membutuhkan audit waktu ketersediaan dan dataset sendiri, bukan perubahan setelah melihat holdout.

**DO NOT SAY**: “Berita terbukti tidak berguna untuk prediksi.”

**CONFIDENCE**: HIGH

### M71

**QUESTION**: Apakah ranking stabil pada seed atau budget lain?

**SHORT ANSWER**: Stabilitas lintas seed dan anggaran belum diuji. Ranking yang saya laporkan hanya berasal dari konfigurasi, budget, dan satu seed utama yang dibekukan.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §15; results/run_manifest.json

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: replikasi diperlukan sebelum menyebut keunggulan robust.

**DO NOT SAY**: “Urutan model pasti tetap jika tuning diperluas.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M72

**QUESTION**: Apa penyebab terbesar error model?

**SHORT ANSWER**: Diagnostik mendukung adanya pergeseran level dan underprediction, tetapi tidak mengisolasi kontribusi penyebab terbesar. Saya tidak menetapkan arsitektur, scaling, atau tuning sebagai sebab dominan tanpa eksperimen pemisahan.

**EVIDENCE**: results/phase4/diagnostic_summary.csv; DEFENSE_SOURCE_OF_TRUTH.md §12,15

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: korelasi pola diagnostik bukan identifikasi kausal.

**DO NOT SAY**: “Error disebabkan satu faktor yang telah terbukti.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

## 19. Practical implications

### M73

**QUESTION**: DA RF 45 persen berarti profit 45 persen?

**SHORT ANSWER**: Tidak, DA adalah persentase kecocokan tanda terhadap Close_t, bukan keuntungan. Penelitian tidak menjalankan backtest yang memasukkan posisi, biaya transaksi, slippage, atau risiko.

**EVIDENCE**: EVALUATION.md; DEFENSE_SOURCE_OF_TRUTH.md §11,19

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED untuk profit: hit arah tidak mengukur besarnya gain atau loss, sehingga tidak dapat dikonversi menjadi return.

**DO NOT SAY**: “DA 45 persen berarti profit 45 persen.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M74

**QUESTION**: Apakah GRU siap menjadi sistem trading?

**SHORT ANSWER**: Tidak ada bukti deployment atau backtest yang mendukung rekomendasi trading. GRU terbaik di antara empat model utama pada metrik level, tetapi tetap kalah dari persistence pada holdout ini.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §8–9,19; results/metrics_final.csv

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: validasi operasional, risiko, biaya, dan data baru belum dilakukan.

**DO NOT SAY**: “GRU siap dipakai investasi nyata.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M75

**QUESTION**: Benarkah harga sumber mencapai 800 atau lebih?

**SHORT ANSWER**: Seri Close yang dibekukan memiliki maksimum sekitar 135,58, sehingga angka harga legacy di atas 800 bukan acuan data kanonis ini. Pembacaan unit dan adjustment tetap mengikuti sumber beku beserta keterbatasan provenance vendor.

**EVIDENCE**: DEFENSE_NUMBER_SHEET.md; DEFENSE_SOURCE_OF_TRUTH.md §17; results/phase4/data_split_audit.json

**IF EXAMINER PUSHES FURTHER**: Jangan menyamakan kutipan harga dari periode atau adjustment lain dengan angka eksperimen ini.

**DO NOT SAY**: “Harga di atas 800 adalah maksimum dataset kanonis.”

**CONFIDENCE**: HIGH

### M76

**QUESTION**: Model mana paling cepat atau murah dijalankan?

**SHORT ANSWER**: Belum ada benchmark latency atau biaya yang tervalidasi sebagai hasil penelitian ini. Saya tidak menyimpulkan model tercepat dari jumlah layer atau intuisi tentang jenis algoritma.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §19; results/environment.json

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: perbandingan waktu memerlukan hardware, workload, dan metode pengukuran yang dikendalikan.

**DO NOT SAY**: “GRU terbukti paling cepat dan paling murah.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

## 20. Future research

### M77

**QUESTION**: Apa penelitian lanjutan yang paling langsung?

**SHORT ANSWER**: Rencana lanjutan dapat mencakup multi-seed, anggaran seleksi lebih sebanding, saham atau horizon tambahan, serta protokol temporal yang ditetapkan sebelum evaluasi. Itu merupakan rekomendasi, bukan hasil eksperimen yang sudah dilakukan.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §19; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.3

**IF EXAMINER PUSHES FURTHER**: Prioritasnya menguji robustness dan generalisasi tanpa memakai ulang holdout lama sebagai bukti blind baru.

**DO NOT SAY**: “Penelitian lanjutan itu sudah mengonfirmasi ranking.”

**CONFIDENCE**: HIGH

### M78

**QUESTION**: Apakah walk-forward retraining pasti lebih baik?

**SHORT ANSWER**: Walk-forward retraining belum dibandingkan dalam eksperimen beku ini. Ia dapat diteliti sebagai protokol lain, tetapi tidak saya janjikan akan meningkatkan metrik.

**EVIDENCE**: EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §19

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: frekuensi retrain, scaling, biaya, dan batas seleksi perlu ditentukan sebelum data evaluasi baru.

**DO NOT SAY**: “Update harian pasti mengatasi seluruh distribution shift.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M79

**QUESTION**: Apakah return target pasti memperbaiki hasil?

**SHORT ANSWER**: Belum ada eksperimen target return pada paket kanonis ini. Mengubah target merupakan penelitian berbeda yang memerlukan evaluasi tersendiri.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §19

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: stabilitas skala konseptual tidak membuktikan ranking, directional skill, atau profit.

**DO NOT SAY**: “Return target pasti membuat model mengalahkan baseline.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### M80

**QUESTION**: Bagaimana memperoleh benchmark yang benar-benar baru?

**SHORT ANSWER**: Benchmark baru membutuhkan periode atau data evaluasi yang belum dipakai serta keputusan seleksi yang ditetapkan sebelum melihatnya. Menghapus output atau mengganti nama holdout lama tidak membuatnya kembali blind.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–16,19; LEAKAGE_CHECKLIST.md

**IF EXAMINER PUSHES FURTHER**: Ini rekomendasi rancangan prospektif; Phase 7D tidak mengumpulkan data atau menjalankan eksperimen baru.

**DO NOT SAY**: “Membersihkan notebook membuat test lama belum pernah dilihat.”

**CONFIDENCE**: HIGH

## Daftar fitur kanonis berurutan

`Open`, `High`, `Low`, `Close`, `Volume`, `MA7`, `MA20`, `MA50`, `RSI`, `MACD`, `MACD_signal`, `MACD_diff`, `BB_upper`, `BB_lower`, `BB_width`, `Volume_MA10`, `Daily_Return`, `Volatility_10d`, `HL_range`, `Lag_Close_1`, `Lag_Close_2`, `Lag_Close_3`, `Lag_Close_5`, `Lag_Return_1`, `Lag_Return_2`.

Tanggal origin, target date, Target_Close, dan Target_Diff bukan kolom input. Daftar ini diambil dari results/run_manifest.json.

## Angka rujukan cepat (bukan pertanyaan tambahan)

Sumber: results/metrics_final.csv dan results/baseline_metrics.csv. Pembulatan tampilan: RMSE/MAE/MAPE dua desimal, R² empat, DA tiga. Unit mengikuti seri Close; MAPE dan DA dalam persen.

| Entri | RMSE | MAE | MAPE (%) | R² | DA (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 36.75 | 25.12 | 34.49 | -0.1349 | 43.871 |
| GRU | 32.97 | 22.12 | 28.82 | 0.0867 | 44.731 |
| XGBoost | 43.17 | 29.18 | 36.77 | -0.5659 | 44.516 |
| Random Forest | 43.11 | 29.03 | 36.46 | -0.5615 | 45.376 |
| Persistence — REFERENCE BASELINE | 2.25 | 1.37 | 2.38 | 0.9958 | 0.215 |

Target date pre-test: 2015-06-10 sampai 2022-10-20. Final test: 2022-10-21 sampai 2024-08-28. Angka pre-test adalah target date, bukan awal periode raw data.
