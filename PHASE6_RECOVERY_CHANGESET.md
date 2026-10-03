# Phase 6R validated recovery changeset

Only the exact Phase 5 Git blob is the baseline. No damaged-DOCX layout is replayed. Original primary-source access dates remain 2 October 2026.

## Phase5 B280

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Recurrent Neural Network (RNN) konvensional seringkali gagal dalam mempelajari deret waktu yang panjang akibat masalah vanishing gradient. Untuk mengatasi kelemahan ini, Hochreiter dan Schmidhuber (1997) memperkenalkan arsitektur Long Short-Term Memory (LSTM) yang dilengkapi dengan sel ingatan (cell state) beserta serangkaian mekanisme gerbang (gates).

Validated replacement: Recurrent Neural Network (RNN) konvensional dapat menghadapi kesulitan mempelajari dependensi panjang akibat vanishing gradient. Hochreiter dan Schmidhuber (1997) memperkenalkan Long Short-Term Memory (LSTM) dengan sel ingatan dan mekanisme gerbang. Forget gate pada formulasi LSTM yang digunakan secara luas dikembangkan oleh Gers, Schmidhuber dan Cummins (2000). Mekanisme tersebut tidak menjamin keunggulan prediksi pada setiap dataset.

Reason: Correct unsupported mechanism or metric generalization

Evidence: R022 original LSTM; R016 forget-gate paper

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B319

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Gated Recurrent Unit (GRU) merupakan penyederhanaan arsitektur LSTM yang diusulkan oleh Cho dkk. (2014). GRU menggabungkan forget gate dan input gate menjadi sebuah update gate tunggal, sehingga kompleksitas komputasi berkurang namun kemampuan menangkap dependensi temporal tetap terjaga.

Validated replacement: Gated Recurrent Unit (GRU) diperkenalkan dalam arsitektur encoder–decoder oleh Cho et al. (2014). GRU menggunakan reset gate dan update gate untuk mengatur pembaruan keadaan tersembunyi. Arsitekturnya berbeda dari LSTM; kemampuan menangkap dependensi temporal dan kinerja prediksi perlu dievaluasi pada data yang digunakan, bukan diasumsikan setara atau lebih baik.

Reason: Correct unsupported mechanism or metric generalization

Evidence: R008 ACL paper; no stock-performance guarantee

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B338

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Ensemble Learning adalah paradigma di mana beberapa model prediktif dasar (weak learners) dilatih secara mandiri untuk memecahkan masalah yang sama, kemudian prediksinya digabungkan guna menghasilkan satu keluaran yang lebih akurat (strong learner). Paradigma ini terbagi ke dalam dua strategi utama: Bagging (melatih model secara paralel pada subset data yang berbeda) dan Boosting (melatih model secara sekuensial di mana setiap model baru berfokus memperbaiki kesalahan model sebelumnya). Pendekatan ansambel ini secara statistik terbukti mampu mereduksi varians dan bias secara signifikan (Dietterich, 2000).

Validated replacement: Ensemble Learning menggabungkan beberapa model dasar untuk membentuk prediksi kolektif. Bagging menggunakan model yang dilatih pada sampel data berbeda, sedangkan boosting membangun model secara berurutan berdasarkan model sebelumnya. Manfaat penggabungan bergantung pada metode, keragaman model, dan data; pengurangan bias maupun varians tidak dijamin untuk semua penerapan (Dietterich, 2000).

Reason: Correct unsupported mechanism or metric generalization

Evidence: R013 original ensemble chapter

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B350

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Keunggulan utama XGBoost dibandingkan algoritma boosting lainnya terletak pada masuknya suku regularisasi di dalam fungsi objektifnya. Suku regularisasi ini membatasi kompleksitas pohon, sehingga model memiliki ketahanan yang lebih baik terhadap overfitting (Liu dkk., 2024).

Validated replacement: XGBoost memasukkan regularisasi kompleksitas pohon dalam fungsi objektif serta teknik optimasi untuk pembelajaran boosting (Chen dan Guestrin, 2016). Regularisasi bertujuan mengendalikan kompleksitas model, tetapi tidak menjamin bahwa XGBoost selalu lebih tahan terhadap overfitting atau lebih akurat daripada algoritma lain.

Reason: Correct unsupported mechanism or metric generalization

Evidence: R007 ACM original; replaces unsupported R026 claim

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B368

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: 1. Root Mean Squared Error (RMSE) yang dirumuskan sebagai berikut: RMSE mengukur akar dari rata-rata kuadrat kesalahan antara nilai prediksi dan aktual. Karena sifat penguadratannya, RMSE memberikan penalti yang lebih besar terhadap kesalahan prediksi yang bernilai ekstrem (outlier), menjadikannya metrik evaluasi yang sangat ketat (Goodfellow dkk., 2016).

Validated replacement: 1. Root Mean Squared Error (RMSE) mengukur akar rata-rata kuadrat selisih prediksi dan aktual. Penguadratan memberi bobot lebih besar pada selisih yang besar. Rumus berikut digunakan untuk evaluasi model dalam penelitian ini (Goodfellow, Bengio dan Courville, 2016).

Reason: Correct unsupported mechanism or metric generalization

Evidence: R018 squared loss; removes unsupported adjective

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B375

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: 2. Mean Absolute Error (MAE) yang dirumuskan sebagai berikut: Berbeda dengan RMSE, MAE menghitung rata-rata deviasi absolut secara linear tanpa mengkuadratkannya, sehingga memberikan gambaran yang lebih representatif mengenai kesalahan prediksi rata-rata secara seragam tanpa terdistorsi oleh outlier (Willmott dan Matsuura, 2005).

Validated replacement: 2. Mean Absolute Error (MAE) menghitung rata-rata nilai absolut selisih prediksi dan aktual. Penalti galat bersifat linear, berbeda dari penalti kuadrat pada RMSE. MAE tetap dipengaruhi galat besar dan tidak kebal terhadap outlier (Willmott dan Matsuura, 2005).

Reason: Correct unsupported mechanism or metric generalization

Evidence: R042 original article

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B380

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: 3. Mean Absolute Percentage Error (MAPE) yang dirumuskan sebagai berikut: MAPE menyajikan nilai kesalahan dalam bentuk persentase relatif terhadap nilai aktual. Metrik ini sangat bermanfaat dalam interpretasi bisnis dan evaluasi lintas aset karena skalanya terbebas dari unit pengukuran asli (Myer, 2020).

Validated replacement: 3. Mean Absolute Percentage Error (MAPE) menghitung rata-rata galat absolut relatif terhadap nilai aktual dalam persen, sesuai rumus berikut. MAPE tidak terdefinisi ketika nilai aktual nol dan dapat sangat besar ketika nilai aktual mendekati nol. Penggunaannya pada penelitian ini dibatasi pada seri aktual final test yang tidak mengandung nol; tidak digunakan untuk menyimpulkan perbandingan universal lintas aset.

Reason: Correct unsupported mechanism or metric generalization

Evidence: Local evaluator formula; removes unresolved R033 citation

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B189

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Oktaviani dkk. (2025) dibahas sebagai penelitian terdahulu mengenai peramalan deret waktu. Relevansi metodologisnya tidak digunakan sebagai bukti bahwa model tertentu pasti unggul pada NVDA; validasi bibliografi lengkap masih menjadi pekerjaan lanjutan.

Validated replacement: Oktaviani et al. (2025) membahas peramalan saham NVIDIA dengan LSTM dan Random Forest serta interpretasi KernelSHAP. Penelitian tersebut menjadi konteks topik; angka kinerjanya tidak digunakan sebagai pembanding dalam eksperimen ini.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B190

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Muncharaz (2020) dibahas sebagai salah satu referensi aplikasi pembelajaran mesin pada saham. Persentase akurasi dari konteks penelitian lain tidak menjadi angka pembanding eksperimen ini karena target, periode, dan evaluasinya berbeda serta klaim persentase tersebut belum terverifikasi dalam audit referensi.

Validated replacement: Oliver Muncharaz (2020) membandingkan LSTM dengan ETS dan ARIMA pada saham S&P 500. Hasil pengurangan galat pada konteks tersebut tidak menjadi angka pembanding NVDA karena target, periode, dan desain evaluasinya berbeda.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B225

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Kebutuhan fakultas untuk mempertahankan format hipotesis H0/H1 perlu ditinjau bersama pembimbing. Apa pun formatnya, kesimpulan penelitian tetap deskriptif dan tidak menyatakan bukti inferensial.

Validated replacement: Dugaan penelitian digunakan secara deskriptif. Kesimpulan tidak menyatakan penerimaan atau penolakan hipotesis statistik tanpa uji inferensial formal.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B231

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Pembahasan mengenai prediktabilitas harga saham tidak dapat dilepaskan dari Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) yang diajukan oleh Fama (1970). Hipotesis ini menyatakan bahwa harga aset secara penuh dan segera mencerminkan seluruh informasi yang tersedia di pasar. Dalam bentuknya yang paling lemah (weak-form efficiency), EMH mengklaim bahwa informasi historis mengenai harga dan volume transaksi tidak dapat digunakan untuk menghasilkan keuntungan abnormal secara konsisten di masa depan. Implikasi langsung dari EMH terhadap penelitian ini adalah bahwa upaya prediksi harga saham menggunakan data historis secara teoretis seharusnya tidak menghasilkan keuntungan berlebih. Meskipun demikian, sejumlah besar penelitian empiris menunjukkan bahwa pasar saham individual—khususnya saham berkapitalisasi besar dengan volatilitas tinggi seperti NVIDIA—sering kali menunjukkan pola non-linear dan ketergantungan serial (serial dependency) yang dapat dieksploitasi oleh model machine learning non-parametrik (Gers dkk., 2000; Fischer dan Krauss, 2018). Kondisi ini memberikan justifikasi empiris bagi penelitian berbasis machine learning untuk memprediksi harga saham, sekaligus menempatkan penelitian ini dalam diskursus akademis yang lebih luas mengenai batas-batas efisiensi pasar. Di sisi lain, batas-batas efisiensi pasar ini telah dikritisi oleh Malkiel (2003) dan disempurnakan melalui Hipotesis Pasar Adaptif (Lo, 2004).

Validated replacement: Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) merupakan kerangka pembahasan informasi dan harga aset (Fama, 1970). Malkiel (2003) meninjau kritik terhadap efisiensi pasar dan menekankan keterbatasan memperoleh hasil investasi berlebih secara konsisten. Lo (2004) membahas efisiensi dalam kerangka pasar adaptif. Fischer dan Krauss (2018) meneliti prediksi arah serta strategi pada saham S&P 500 dalam konteks historis tertentu. Hasil tersebut tidak membuktikan prediktabilitas NVDA, keuntungan abnormal, atau manfaat investasi dari prediksi level harga H+1 dalam penelitian ini.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B233

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Menurut Murphy (1999), analisis teknikal adalah pendekatan evaluasi sekuritas yang didasarkan pada rekam jejak statistik aktivitas pasar masa lalu, terutama variabel harga dan volume transaksi. Dalam pemodelan machine learning, data mentah OHLCV seringkali belum cukup representatif untuk memberikan sinyal prediktif yang memadai. Oleh sebab itu, diperlukan proses rekayasa fitur (feature engineering) dengan mengekstraksi sejumlah indikator teknikal.

Validated replacement: Menurut Murphy (1999), analisis teknikal adalah pendekatan evaluasi sekuritas yang didasarkan pada aktivitas pasar masa lalu, terutama harga dan volume transaksi. Dalam penelitian ini, OHLCV diperkaya dengan indikator teknikal melalui rekayasa fitur (feature engineering). Pilihan representasi ini merupakan bagian dari desain penelitian, bukan jaminan sinyal prediktif atau keuntungan investasi.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B365

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Performa algoritma deep learning sangat bergantung pada kombinasi hyperparameter yang ditetapkan sebelum proses pelatihan dimulai. Keras Tuner adalah pustaka (library) Python yang mengotomatiskan pencarian kombinasi hyperparameter terbaik. Metode RandomSearch dalam Keras Tuner mengeksplorasi ruang pencarian (search space) secara acak namun terarah, yang terbukti lebih efisien daripada pencarian kisi (grid search) konvensional, khususnya pada ruang parameter berdimensi tinggi. (Chollet, 2015).

Validated replacement: Penelitian ini menggunakan KerasTuner untuk menjalankan ruang pencarian yang ditentukan dalam prosedur pemodelan. RandomSearch mengevaluasi kombinasi acak berdasarkan validasi internal kronologis. Bergstra dan Bengio (2012) menunjukkan manfaat random search pada kondisi ruang pencarian tertentu; hasil tersebut bukan jaminan efisiensi atau konfigurasi optimal untuk semua masalah.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B402

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Oktaviani dkk. (2025), sebagaimana tercantum dalam daftar referensi yang diwarisi, digunakan sebagai konteks penelitian peramalan NVDA. Identitas, isi, dan cakupan pembanding sumber ini masih memerlukan verifikasi bibliografi primer; naskah tidak menggunakan hasilnya sebagai bukti kuantitatif eksperimen ini.

Validated replacement: Oktaviani et al. (2025) membahas perbandingan LSTM dan Random Forest untuk NVIDIA dengan interpretasi KernelSHAP. Penelitian tersebut digunakan sebagai konteks topik, tanpa mengadopsi angka kinerja atau klaim superioritas model untuk eksperimen ini.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B403

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Muncharaz (2020) dicantumkan dalam konteks perbandingan model deret waktu klasik dan LSTM. Klaim pengurangan galat 85 persen pada versi lama dihilangkan karena belum terverifikasi dan tidak dapat dipindahkan ke target serta periode penelitian ini.

Validated replacement: Oliver Muncharaz (2020) membandingkan LSTM, ETS, dan ARIMA pada saham S&P 500. Perbaikan galat yang dilaporkan berlaku pada desain penelitian tersebut; persentasenya tidak dipindahkan ke eksperimen NVDA H+1 karena perbedaan data, target, dan evaluasi.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B404

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Liu, He, dan Chen (2024) dicantumkan sebagai referensi aplikasi XGBoost. Klaim peningkatan generalisasi atau pengurangan overfitting pada penelitian ini tidak diturunkan dari sumber tersebut; verifikasi isi sumber masih diperlukan.

Validated replacement: Liu, He dan Chen (2024) membahas peramalan harga POY menggunakan XGBoost. Penelitian tersebut menjadi konteks penerapan metode, bukan bukti peningkatan generalisasi atau pengurangan overfitting pada NVDA.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B405

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: He dkk. (2018) dicantumkan sebagai konteks penggunaan Random Forest. Klaim ketangguhan umum atau superioritas atas regresi tidak digunakan untuk menyimpulkan hasil NVDA; rincian sumber perlu diverifikasi pada audit bibliografi lanjutan.

Validated replacement: He et al. (2018) meneliti Random Forest sebagai alternatif analitik prediktif terhadap regresi dalam penelitian institusional. Penelitian tersebut bukan studi peramalan harga saham dan tidak menjadi bukti superioritas Random Forest pada NVDA.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B420

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Angka 6442 tidak menyatakan jumlah baris periode 2015–2024. Pengurangan dari 2430 menjadi 2380 terkait kebutuhan riwayat indikator, lag, dan target berikutnya; jumlah di atas ditelusuri ke run_manifest.json dan audit data Phase 4. Pembagian dilakukan pada sampel yang telah lengkap, bukan dengan membangun definisi target terpisah untuk keluarga algoritma.

Validated replacement: Angka 6442 tidak menyatakan jumlah baris periode 2015–2024. Pengurangan dari 2430 menjadi 2380 terkait kebutuhan riwayat indikator, lag, dan target berikutnya; jumlah tersebut dicatat dalam manifest pelaksanaan eksperimen. Pembagian dilakukan pada sampel yang telah lengkap, bukan dengan membangun definisi target terpisah untuk keluarga algoritma.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B452

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Prediksi per tanggal, metrik, hiperparameter, riwayat seleksi, dan hash artefak dibekukan sebelum pembahasan. Analisis Bab IV bersumber dari predictions_final.csv, metrics_final.csv, baseline_metrics.csv, hyperparameters_final.json, dan audit results/phase4. Tidak ada pelatihan atau optimasi baru untuk sinkronisasi naskah.

Validated replacement: Prediksi per tanggal, metrik, hiperparameter, dan riwayat seleksi ditetapkan sebelum pembahasan hasil. Analisis Bab IV menggunakan prediksi final yang tersimpan, konfigurasi model terpilih, serta perhitungan metrik pada tanggal target yang sama. Pembahasan menggunakan hasil eksperimen tersebut tanpa pelatihan atau optimasi tambahan.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B455

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Final test berisi 465 target dari 2022-10-21 sampai 2024-08-28. Jumlah, target, dan tanggal identik untuk LSTM, GRU, XGBoost, Random Forest, serta persistence. Pemeriksaan Phase 4 mencocokkan ulang metrik dari prediksi beku, memeriksa keselarasan tanggal dan nilai Close_t, serta memeriksa bahwa hasil tidak berubah. Pembahasan berikut tidak menggunakan angka keluaran legacy.

Validated replacement: Final test berisi 465 target dari 2022-10-21 sampai 2024-08-28. Jumlah, target, dan tanggal identik untuk LSTM, GRU, XGBoost, Random Forest, serta persistence. Metrik dihitung ulang dari prediksi final dan diperiksa bersama keselarasan tanggal serta nilai Close_t. Pembahasan berikut menggunakan hasil eksperimen ini.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B517

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Keempat, hasil kalender dan galat per tanggal menunjukkan perbedaan kinerja antarbagian periode yang tidak seragam. Kesimpulan tidak menyatakan penerimaan H1, penolakan H0, atau signifikansi inferensial. Format dugaan penelitian dapat ditinjau pembimbing bila fakultas meminta format H0/H1, tanpa mengubah batas bukti deskriptif.

Validated replacement: Keempat, hasil kalender dan galat per tanggal menunjukkan perbedaan kinerja antarbagian periode yang tidak seragam. Kesimpulan tidak menyatakan penerimaan H1, penolakan H0, atau signifikansi inferensial tanpa uji formal.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B522

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Jika inferensi statistik dibutuhkan, prosedur perbandingan untuk galat time series yang saling bergantung perlu dipraspesifikasi, disertai batas interpretasi dan penanganan banyak perbandingan. Verifikasi vendor serta bibliografi perlu dituntaskan sebelum finalisasi akademik. Rekomendasi ini tidak mengubah eksperimen beku dan tidak menjadi pelatihan tambahan pada fase sinkronisasi naskah.

Validated replacement: Jika inferensi statistik dibutuhkan, prosedur perbandingan untuk galat time series yang saling bergantung perlu dipraspesifikasi, disertai batas interpretasi dan penanganan banyak perbandingan. Semantik penyesuaian data vendor juga perlu diverifikasi lebih lanjut. Rekomendasi ini merupakan arah penelitian berikutnya dan tidak mengubah hasil eksperimen yang dilaporkan.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B572

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Sumber operasional: NVidia_stock_history.csv. Arsip reproduksi: working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb, results/run_manifest.json, results/environment.json, dan hash artefak pada FILE_PROVENANCE.md. Tautan asal Kaggle pada naskah tidak menggantikan verifikasi data lokal.

Validated replacement: Sumber operasional: NVidia_stock_history.csv. Arsip reproduksi: working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb, results/run_manifest.json, results/environment.json, dan hash artefak pada FILE_PROVENANCE.md. Tautan notebook Kaggle D’souza (tanpa tahun) adalah rujukan daring; tautan tersebut tidak membuktikan identitas vendor atau versi CSV yang digunakan.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B574

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Hasil trial KerasTuner dan CV pohon serta riwayat pemilihan durasi tersimpan pada results/model_selection/. Konfigurasi yang terpilih tercatat pada results/hyperparameters_final.json; tidak digunakan tangkapan hasil legacy sebagai bukti baru.

Validated replacement: Hasil trial KerasTuner dan CV pohon serta riwayat pemilihan durasi tersimpan pada results/model_selection/. Konfigurasi yang terpilih tercatat pada results/hyperparameters_final.json; bukti seleksi berasal dari catatan pelaksanaan eksperimen ini.

Reason: Preserve scientific meaning; correct scope or replace repository-process prose with academic wording

Evidence: logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B333

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original:  : keluaran update gate pada waktu , mengontrol seberapa banyak informasi lama dipertahankan . Update gate pada hakikatnya menggabungkan peran dari forget gate dan input gate yang ada pada arsitektur LSTM konvensional, menjadikannya mekanisme utama untuk memutuskan porsi memori masa lalu yang relevan untuk dibawa ke langkah komputasi selanjutnya (Cho dkk., 2014).

Validated replacement:  : keluaran update gate pada waktu , mengontrol seberapa banyak informasi lama dipertahankan . Update gate mengatur pembaruan keadaan tersembunyi dari informasi lama dan kandidat baru (Cho dkk., 2014).

Reason: Correct literal gate-fusion claim while preserving OMML

Evidence: R008

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B334

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original:  : keluaran reset gate pada waktu , mengontrol relevansi informasi masa lalu . Secara spesifik, reset gate memungkinkan model untuk menjatuhkan atau 'melupakan' status tersembunyi sebelumnya secara drastis jika informasi tersebut dinilai sudah tidak relevan dengan konteks input harga saham yang baru (Chung dkk., 2014).

Validated replacement:  : keluaran reset gate pada waktu , mengontrol relevansi informasi masa lalu . Secara spesifik, reset gate memungkinkan model untuk menjatuhkan atau 'melupakan' status tersembunyi sebelumnya secara drastis jika informasi tersebut dinilai sudah tidak relevan dengan konteks input sekuens yang baru (Chung dkk., 2014).

Reason: Avoid stock-specific mechanism attribution

Evidence: R011

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B435

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Final test tidak digunakan dalam KerasTuner, validation loss, EarlyStopping, ReduceLROnPlateau, pemilihan epoch, pemilihan arsitektur, atau RandomizedSearchCV. Fit akhir XGBoost memakai n_estimators terpilih dan tidak memiliki final-test eval_set. Prosedur ini mengisolasi seleksi model dalam kode yang diperbaiki, tetapi hasil legacy dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.

Validated replacement: Final test tidak digunakan dalam KerasTuner, validation loss, EarlyStopping, ReduceLROnPlateau, pemilihan epoch, pemilihan arsitektur, atau RandomizedSearchCV. Fit akhir XGBoost memakai n_estimators terpilih dan tidak memiliki final-test eval_set. Prosedur ini mengisolasi seleksi model dalam kode yang diperbaiki, tetapi hasil analisis sebelumnya dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.

Reason: Retain genuine prior-result exposure limit in academic prose

Evidence: Frozen evaluation exposure record

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B519

Category: BODY CLAIM QUALIFICATIONS

Phase 5 original: Cakupan dibatasi satu equity NVDA, satu periode historis, satu horizon H+1, fitur teknikal/historis harga, dan satu seed utama. Anggaran pencarian antar-model tidak setara. Jendela time series bertumpang tindih dan kelompok tahun tidak memiliki cakupan sama. Paparan hasil legacy dan persistence menghalangi klaim evaluasi yang sepenuhnya buta. Tidak ada uji konfirmatori formal. Semantik penyesuaian vendor, termasuk dividen/volume dan ketersediaan point-in-time, belum sepenuhnya diverifikasi. Akurasi harga tidak mencakup biaya transaksi, risiko, atau keuntungan perdagangan.

Validated replacement: Cakupan dibatasi satu equity NVDA, satu periode historis, satu horizon H+1, fitur teknikal/historis harga, dan satu seed utama. Anggaran pencarian antar-model tidak setara. Jendela time series bertumpang tindih dan kelompok tahun tidak memiliki cakupan sama. Paparan hasil analisis sebelumnya dan persistence menghalangi klaim evaluasi yang sepenuhnya buta. Tidak ada uji konfirmatori formal. Semantik penyesuaian vendor, termasuk dividen/volume dan ketersediaan point-in-time, belum sepenuhnya diverifikasi. Akurasi harga tidak mencakup biaya transaksi, risiko, atau keuntungan perdagangan.

Reason: Retain genuine prior-result exposure limit in academic prose

Evidence: Frozen evaluation exposure record

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B456

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Dalam periode penelitian, Close minimum adalah 0.4594532549381256 (2015-01-07), Close maksimum 135.5800018310547 (2024-06-18), dan High maksimum 140.75999450683594. Angka ini menggunakan skala harga dalam berkas sumber; Interpretasi harga dibatasi pada skala seri yang dievaluasi. Observasi Stock Splits mencatat 4.0 pada 2021-07-20 dan 10.0 pada 2024-06-10. FAQ resmi NVIDIA mengonfirmasi pemecahan 4:1 dan 10:1 serta awal perdagangan yang disesuaikan pada tanggal tersebut.

Validated replacement: Dalam periode penelitian, Close minimum adalah 0.4594532549381256 (2015-01-07), Close maksimum 135.5800018310547 (2024-06-18), dan High maksimum 140.75999450683594. Angka ini menggunakan skala harga dalam berkas sumber; interpretasi harga dibatasi pada skala seri yang dievaluasi. Observasi Stock Splits mencatat 4.0 pada 2021-07-20 dan 10.0 pada 2024-06-10. FAQ resmi NVIDIA mengonfirmasi pemecahan 4:1 dan 10:1 serta awal perdagangan yang disesuaikan pada tanggal tersebut (NVIDIA Corporation, 2021; 2024).

Reason: Cite corporate primary split-event sources

Evidence: Official NVIDIA FAQ PDFs, accessed 2 Oct 2026

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B457

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Seri harga di sekitar tanggal split tidak mengalami penurunan mekanis sebesar pembagi 4 atau 10 dan konsisten dengan representasi historis yang telah disesuaikan terhadap split. Konsistensi tersebut bukan sertifikasi semantik penyesuaian vendor. Detail penyesuaian dividen, volume, mata uang, serta ketersediaan point-in-time belum diverifikasi secara menyeluruh. Sumber pemeriksaan peristiwa adalah FAQ Stock Split NVIDIA 2021 dan FAQ NVIDIA 2024; tautan dan temuan audit dicatat pada arsip bukti penelitian.

Validated replacement: Seri harga di sekitar tanggal split tidak mengalami penurunan mekanis sebesar pembagi 4 atau 10 dan konsisten dengan representasi historis yang telah disesuaikan terhadap split. Konsistensi tersebut bukan sertifikasi semantik penyesuaian vendor. Detail penyesuaian dividen, volume, mata uang, serta ketersediaan point-in-time belum diverifikasi secara menyeluruh. Sumber pemeriksaan peristiwa adalah FAQ NVIDIA Corporation (2021; 2024).

Reason: Reconcile primary event citations; retain vendor uncertainty

Evidence: R045/R046

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row1 col1

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Oktaviani dkk. (2025)

Validated replacement: Oktaviani et al. (2025)

Reason: Correct prior-study identity/method/scope

Evidence: R035

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row1 col2

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Forecasting NVIDIA Stock Prices Using LSTM and RF

Validated replacement: Forecasting NVIDIA Stock Prices Using LSTM and Random Forest: A Comparative Study with XAI-Based KernelSHAP Interpretation

Reason: Correct prior-study identity/method/scope

Evidence: R035

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row1 col4

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Identitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.

Validated replacement: NVDA dan interpretasi KernelSHAP; tanpa adopsi angka hasil.

Reason: Correct prior-study identity/method/scope

Evidence: R035

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row2 col1

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Muncharaz (2020)

Validated replacement: Oliver Muncharaz (2020)

Reason: Correct prior-study identity/method/scope

Evidence: R030

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row2 col2

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Comparing Classic Time Series Models and LSTM

Validated replacement: Comparing classic time series models and the LSTM recurrent neural network: An application to S&P 500 stocks

Reason: Correct prior-study identity/method/scope

Evidence: R030

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row2 col3

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: LSTM, ARIMA, VAR

Validated replacement: LSTM, ETS, ARIMA

Reason: Correct prior-study identity/method/scope

Evidence: R030

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row2 col4

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Identitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.

Validated replacement: Saham S&P 500; desain berbeda dari NVDA H+1.

Reason: Correct prior-study identity/method/scope

Evidence: R030

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row3 col1

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Liu, He & Chen (2024)

Validated replacement: Liu, He dan Chen (2024)

Reason: Correct prior-study identity/method/scope

Evidence: R026

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row3 col2

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: POY Price Prediction Based on XGBoost

Validated replacement: POY Price Prediction Model based on XGBoost Algorithm

Reason: Correct prior-study identity/method/scope

Evidence: R026

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row3 col4

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Identitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.

Validated replacement: Peramalan harga POY; bukan hasil eksperimen NVDA.

Reason: Correct prior-study identity/method/scope

Evidence: R026

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row4 col1

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: He dkk. (2018)

Validated replacement: He et al. (2018)

Reason: Correct prior-study identity/method/scope

Evidence: R021

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row4 col2

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Random Forest as Predictive Analytics Alternative

Validated replacement: Random Forest as a Predictive Analytics Alternative to Regression in Institutional Research

Reason: Correct prior-study identity/method/scope

Evidence: R021

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row4 col3

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Random Forest

Validated replacement: Random Forest, regresi

Reason: Correct prior-study identity/method/scope

Evidence: R021

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B408 table row4 col4

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Identitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.

Validated replacement: Penelitian institusional, bukan peramalan harga saham.

Reason: Correct prior-study identity/method/scope

Evidence: R021

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B229

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Berdasarkan definisi Jogiyanto (2017), pasar modal merupakan sarana bertemunya pihak yang memiliki kelebihan dana (surplus fund) dengan pihak yang memerlukan dana (deficit fund), di mana instrumen finansial utama yang diperdagangkan adalah saham. Saham merupakan bukti kepemilikan proporsional seseorang atas suatu perusahaan publik. Keuntungan dari kepemilikan saham terdiri dari dua jenis: dividen (pembagian laba) dan capital gain (selisih harga beli dan harga jual).

Validated replacement: Berdasarkan definisi Hartono (2017), pasar modal merupakan sarana bertemunya pihak yang memiliki kelebihan dana (surplus fund) dengan pihak yang memerlukan dana (deficit fund), di mana instrumen finansial utama yang diperdagangkan adalah saham. Saham merupakan bukti kepemilikan proporsional seseorang atas suatu perusahaan publik. Keuntungan dari kepemilikan saham terdiri dari dua jenis: dividen (pembagian laba) dan capital gain (selisih harga beli dan harga jual).

Reason: Local author display and consolidated identity

Evidence: Guide P162–163; verified reference records

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B278

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Deep Learning merupakan bentuk mutakhir dari machine learning yang terinspirasi dari struktur jaringan saraf biologis. Arsitektur ini memiliki banyak lapisan tersembunyi (hidden layers) yang memungkinkannya mengekstraksi representasi fitur secara hierarkis dari data berdimensi tinggi (Goodfellow dkk., 2016).

Validated replacement: Deep Learning merupakan bentuk mutakhir dari machine learning yang terinspirasi dari struktur jaringan saraf biologis. Arsitektur ini memiliki banyak lapisan tersembunyi (hidden layers) yang memungkinkannya mengekstraksi representasi fitur secara hierarkis dari data berdimensi tinggi (Goodfellow, Bengio dan Courville, 2016).

Reason: Local author display and consolidated identity

Evidence: Guide P162–163; verified reference records

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B333

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original:  : keluaran update gate pada waktu , mengontrol seberapa banyak informasi lama dipertahankan . Update gate mengatur pembaruan keadaan tersembunyi dari informasi lama dan kandidat baru (Cho dkk., 2014).

Validated replacement:  : keluaran update gate pada waktu , mengontrol seberapa banyak informasi lama dipertahankan . Update gate mengatur pembaruan keadaan tersembunyi dari informasi lama dan kandidat baru (Cho et al., 2014).

Reason: Local author display and consolidated identity

Evidence: Guide P162–163; verified reference records

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B334

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original:  : keluaran reset gate pada waktu , mengontrol relevansi informasi masa lalu . Secara spesifik, reset gate memungkinkan model untuk menjatuhkan atau 'melupakan' status tersembunyi sebelumnya secara drastis jika informasi tersebut dinilai sudah tidak relevan dengan konteks input sekuens yang baru (Chung dkk., 2014).

Validated replacement:  : keluaran reset gate pada waktu , mengontrol relevansi informasi masa lalu . Secara spesifik, reset gate memungkinkan model untuk menjatuhkan atau 'melupakan' status tersembunyi sebelumnya secara drastis jika informasi tersebut dinilai sudah tidak relevan dengan konteks input sekuens yang baru (Chung et al., 2014).

Reason: Local author display and consolidated identity

Evidence: Guide P162–163; verified reference records

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B80

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Penelitian ini membandingkan LSTM, GRU, XGBoost, dan Random Forest untuk memprediksi harga penutupan harian NVIDIA Corporation (NVDA) satu hari perdagangan ke depan, Close_(t+1), setelah hari t ditutup. Setiap model menggunakan informasi yang sama: jendela 60 hari perdagangan dengan 25 fitur. Dari 6442 baris mentah tahun 1999–2024, periode penelitian 2015-01-02 sampai 2024-08-28 memuat 2430 baris; rekayasa fitur menghasilkan 2380 baris dan 2321 sampel kanonis. Pembagian sampel kronologis menghasilkan 1856 sampel pre-test dan 465 sampel final test bertanggal target 2022-10-21 sampai 2024-08-28. Seleksi jaringan menggunakan 1670 sampel pelatihan dan 186 sampel validasi internal; seleksi model pohon menggunakan TimeSeriesSplit(5) hanya pada pre-test. Final test tidak digunakan untuk pemilihan hiperparameter atau penghentian dini.

Validated replacement: Penelitian ini membandingkan LSTM, GRU, XGBoost, dan Random Forest untuk peramalan harga penutupan NVIDIA (NVDA) satu hari perdagangan ke depan, Close_(t+1), setelah hari t ditutup. Semua model memakai jendela identik 60 hari perdagangan dengan 25 fitur. Dari 6442 baris mentah, periode penelitian 2015-01-02 sampai 2024-08-28 memuat 2430 baris; rekayasa fitur menghasilkan 2380 baris dan 2321 sampel. Pembagian kronologis menghasilkan 1856 sampel pre-test dan 465 final test bertanggal target 2022-10-21 sampai 2024-08-28. Seleksi jaringan memakai 1670 sampel pelatihan dan 186 validasi internal; seleksi pohon memakai TimeSeriesSplit(5) pada pre-test. Final test tidak digunakan untuk seleksi atau penghentian dini. Metrik berikut berurutan RMSE; MAE; MAPE (%); R2; Directional Accuracy (%): LSTM: 36,7512; 25,1195; 34,4936; -0,1349; 43,8710. GRU: 32,9691; 22,1178; 28,8241; 0,0867; 44,7312. XGBoost: 43,1697; 29,1756; 36,7692; -0,5659; 44,5161. Random Forest: 43,1094; 29,0280; 36,4601; -0,5615; 45,3763. GRU memperoleh galat level terendah dan R2 tertinggi di antara empat model; Random Forest unggul pada arah. Persistence (REFERENCE BASELINE), Close_(t+1) = Close_t, lebih baik pada metrik level; RMSE 2,2457 dan DA 0,2151%. Hasil bersifat deskriptif, tanpa bukti superioritas universal, sebab-akibat arsitektur, signifikansi statistik, atau manfaat investasi. Keterbatasan meliputi satu saham, periode, horizon H+1, seed utama, paparan hasil analisis sebelumnya, dan ketiadaan uji konfirmatori formal.

Reason: Readable rounded prose; single paragraph ≤250 words

Evidence: Guide P370/P720; frozen metrics

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B89

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: This study compares LSTM, GRU, XGBoost, and Random Forest for NVIDIA Corporation (NVDA) daily closing-price forecasting one trading day ahead, Close_(t+1), after trading day t has closed. All four models use the same 60-trading-day window and 25 features. The raw dataset contains 6442 rows spanning 1999–2024; the research period, 2015-01-02 through 2024-08-28, contains 2430 rows. Feature engineering leaves 2380 rows and yields 2321 canonical samples. A chronological sample split assigns 1856 samples to the pre-test region and 465 to the final test, whose target dates span 2022-10-21 through 2024-08-28. Neural model selection uses 1670 training and 186 internal validation samples; tree selection uses TimeSeriesSplit(5) within the pre-test region. The final test is excluded from hyperparameter selection and early stopping.

Validated replacement: This study compares LSTM, GRU, XGBoost, and Random Forest for NVIDIA (NVDA) closing-price forecasting one trading day ahead, Close_(t+1), after day t closes. All models use identical 60-trading-day windows with 25 features. From 6442 raw rows, the research period, 2015-01-02 through 2024-08-28, contains 2430 rows; feature engineering leaves 2380 rows and 2321 samples. A chronological split assigns 1856 samples to pre-test and 465 to final test, with target dates 2022-10-21 through 2024-08-28. Neural selection uses 1670 training and 186 internal validation samples; tree selection uses TimeSeriesSplit(5) on pre-test. Final test is excluded from selection and early stopping. Metrics below are ordered RMSE; MAE; MAPE (%); R2; Directional Accuracy (%): LSTM: 36.7512; 25.1195; 34.4936; -0.1349; 43.8710. GRU: 32.9691; 22.1178; 28.8241; 0.0867; 44.7312. XGBoost: 43.1697; 29.1756; 36.7692; -0.5659; 44.5161. Random Forest: 43.1094; 29.0280; 36.4601; -0.5615; 45.3763. GRU leads level-price errors and R2 among the four primary models; Random Forest leads direction. Persistence (REFERENCE BASELINE), Close_(t+1) = Close_t, performs better on level metrics; RMSE is 2.2457 and DA is 0.2151%. Findings are descriptive and do not establish universal superiority, architecture causality, statistical significance, or investment utility. Limitations include one equity, period, H+1 horizon, main seed, prior exposure to earlier results, and no formal confirmatory test.

Reason: Readable rounded prose; single paragraph ≤250 words

Evidence: Guide P362/P707; frozen metrics

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B81

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Evaluasi memakai RMSE, MAE, MAPE (%), R2, dan Directional Accuracy (DA, %) dengan nilai aktual serta tanggal target yang sama. Berikut nilai lengkap dari hasil beku, dengan urutan RMSE; MAE; MAPE; R2; DA:

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B82

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: LSTM: 36.751169942166783; 25.119533428069083; 34.493620116096047; -0.13485835530015611; 43.870967741935488.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B83

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: GRU: 32.969095097845752; 22.117786850467805; 28.824069710587651; 0.086700172003245202; 44.731182795698928.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B84

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: XGBoost: 43.169711987919094; 29.175598331164288; 36.76924854190554; -0.56587692317170823; 44.516129032258064.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B85

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Random Forest: 43.109409457460195; 29.027957930513612; 36.460080514308487; -0.56150532161182487; 45.376344086021504.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B86

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: GRU memperoleh galat level harga agregat terendah dan R2 tertinggi di antara empat model utama pada periode uji ini. Random Forest memiliki DA tertinggi, sehingga keunggulan level harga dan arah perlu dibedakan. Persistence (REFERENCE BASELINE), yang memprediksi Close_(t+1) = Close_t, memiliki metrik level lebih baik daripada keempat model; RMSE-nya 2.2456766405558195 dan DA-nya 0.21505376344086022%. Hasil ini bersifat deskriptif, tidak membuktikan superioritas universal, sebab-akibat arsitektur, atau manfaat investasi. Keterbatasan meliputi satu saham, satu periode, satu horizon H+1, satu seed utama, paparan hasil legacy, dan ketiadaan uji konfirmatori formal.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B90

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Evaluation uses RMSE, MAE, MAPE (%), R2, and Directional Accuracy (DA, %) on identical actual values and target dates. Exact frozen results are listed in the order RMSE; MAE; MAPE; R2; DA:

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B91

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: LSTM: 36.751169942166783; 25.119533428069083; 34.493620116096047; -0.13485835530015611; 43.870967741935488.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B92

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: GRU: 32.969095097845752; 22.117786850467805; 28.824069710587651; 0.086700172003245202; 44.731182795698928.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B93

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: XGBoost: 43.169711987919094; 29.175598331164288; 36.76924854190554; -0.56587692317170823; 44.516129032258064.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B94

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Random Forest: 43.109409457460195; 29.027957930513612; 36.460080514308487; -0.56150532161182487; 45.376344086021504.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B95

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: GRU achieves the lowest aggregate level-price errors and highest R2 among the four primary models on this held-out period. Random Forest leads DA, showing that level-price accuracy and directional accuracy answer different questions. Persistence (REFERENCE BASELINE), predicting Close_(t+1) = Close_t, outperforms all four models on level metrics; its RMSE is 2.2456766405558195 and DA is 0.21505376344086022%. These findings are descriptive and do not establish universal superiority, architecture-family causality, or investment utility. Limitations include one equity, one historical period, one H+1 horizon, one main seed, legacy exposure, and no formal confirmatory significance test.

Validated replacement: Integrated into single rounded abstract paragraph

Reason: One paragraph, ≤250 words; all exact numbers remain in detailed tables

Evidence: Guide P362/P370/P707/P720; metrics_final.csv

Layout impact: Removes separate abstract result paragraphs only

Status: APPLIED

## Phase5 B87

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Kata kunci: NVDA; H+1; LSTM; GRU; XGBoost; Random Forest; evaluasi kronologis.

Validated replacement: Kata kunci: NVDA; H+1; jaringan rekuren; ansambel pohon; evaluasi kronologis.

Reason: Five keywords

Evidence: Guide P723

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B96

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: Keywords: NVDA; H+1; LSTM; GRU; XGBoost; Random Forest; chronological evaluation.

Validated replacement: Keywords: NVDA; H+1; recurrent networks; tree ensembles; chronological evaluation.

Reason: Five keywords

Evidence: Guide P710

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B80/B89

Category: PURE FORMAT CHANGES

Phase 5 original: Abstract line spacing 1.10

Validated replacement: Single line spacing, body paragraphs only

Reason: Explicit abstract exception in faculty guide

Evidence: Guide P134/P362/P370

Layout impact: Two paragraph spacing attributes only; global styles unchanged

Status: APPLIED — independently justified

## Abstract blocks

Category: SOP-INFORMED REQUIRED TEXT CHANGES

Phase 5 original: ABSTRAK before ABSTRACT

Validated replacement: ABSTRACT before ABSTRAK; preface stays in its Phase5 position

Reason: Explicit guide order

Evidence: Guide P361–371

Layout impact: Moves existing blocks intact; no cover or new title page

Status: APPLIED — independently justified

## Phase5 B525 / R002

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Bergstra, J. dan Bengio, Y., 2012. Random search for hyper-parameter optimization. Journal of Machine Learning Research, 13(2), hlm. 281–305.

Validated replacement: Bergstra, J. dan Y. Bengio, 2012. Random search for hyper-parameter optimization. Journal of Machine Learning Research, 13(10), hlm. 281–305.

Reason: Verified identity/metadata and local author display

Evidence: R002

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B526 / R003

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Biau, G., 2012. Analysis of a random forest model. Journal of Machine Learning Research, 13, hlm. 1063–1095.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R003; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B528 / R005

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Breiman, L., 2001. Random forests. Machine Learning, 45(1), hlm. 5–32.

Validated replacement: Breiman, L., 2001. Random forests. Machine Learning, 45(1), hlm. 5–32. https://doi.org/10.1023/A:1010933404324. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R005

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B529 / R006

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Cerqueira, V. dkk., 2020. Evaluating time series forecasting models: An empirical study on performance estimation methods. Machine Learning, 109(11), hlm. 1997–2028.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R006; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B530 / R007

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Chen, T. dan Guestrin, C., 2016. XGBoost: A scalable tree boosting system. Dalam: Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, hlm. 785–794.

Validated replacement: Chen, T. dan C. Guestrin, 2016. XGBoost: A scalable tree boosting system. Dalam: Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, hlm. 785–794. https://doi.org/10.1145/2939672.2939785. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R007

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B531 / R008

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Cho, K. dkk., 2014. Learning phrase representations using RNN encoder-decoder for statistical machine translation. Dalam: Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP), hlm. 1724–1734.

Validated replacement: Cho, K., B. van Merriënboer, C. Gulcehre, D. Bahdanau, F. Bougares, H. Schwenk dan Y. Bengio, 2014. Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation. Dalam: Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP), hlm. 1724–1734. https://doi.org/10.3115/v1/D14-1179. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R008

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B532 / R009

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Chollet, F., 2015. Keras: Deep Learning for humans. [daring] Tersedia di: https://github.com/keras-team/keras [Diakses 1 Agustus 2024].

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R009; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B533 / R010

Category: BIBLIOGRAPHY DUPLICATE REMOVALS

Phase 5 original: Chollet, F., 2015. Keras: Deep Learning for humans. [daring] Tersedia di: https://github.com/keras-team/keras.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R010; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B534 / R011

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Chung, J., Gulcehre, C., Cho, K. dan Bengio, Y., 2014. Empirical Evaluation of Gated Recurrent Neural Networks on Sequence Modeling. arXiv preprint arXiv:1412.3555.

Validated replacement: Chung, J., C. Gulcehre, K. Cho dan Y. Bengio, 2014. Empirical evaluation of gated recurrent neural networks on sequence modeling. arXiv preprint arXiv:1412.3555. https://doi.org/10.48550/arXiv.1412.3555. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R011

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B535 / R012

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Dickey, D.A. dan Fuller, W.A., 1979. Distribution of the Estimators for Autoregressive Time Series with a Unit Root. Journal of the American Statistical Association, 74(366), hlm. 427-431.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R012; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B536 / R013

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Dietterich, T.G., 2000. Ensemble Methods in Machine Learning. Dalam: Multiple Classifier Systems. Springer, hlm. 1-15.

Validated replacement: Dietterich, T.G., 2000. Ensemble methods in machine learning. Dalam: Multiple Classifier Systems. Lecture Notes in Computer Science, 1857. Springer, hlm. 1–15. https://doi.org/10.1007/3-540-45014-9_1. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R013

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B537 / R014

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Fama, E.F., 1970. Efficient capital markets: A review of theory and empirical work. The Journal of Finance, 25(2), hlm. 383–417.

Validated replacement: Fama, E.F., 1970. Efficient capital markets: A review of theory and empirical work. The Journal of Finance, 25(2), hlm. 383–417. https://doi.org/10.2307/2325486. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R014

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B538 / R015

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Fischer, T. dan Krauss, C., 2018. Deep learning with long short-term memory networks for financial market predictions. European Journal of Operational Research, 270(2), hlm. 654–669.

Validated replacement: Fischer, T. dan C. Krauss, 2018. Deep learning with long short-term memory networks for financial market predictions. European Journal of Operational Research, 270(2), hlm. 654–669. https://doi.org/10.1016/j.ejor.2017.11.054. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R015

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B539 / R016

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Gers, F.A., Schmidhuber, J. dan Cummins, F., 2000. Learning to forget: Continual prediction with LSTM. Neural Computation, 12(10), hlm. 2451–2471.

Validated replacement: Gers, F.A., J. Schmidhuber dan F. Cummins, 2000. Learning to forget: Continual prediction with LSTM. Neural Computation, 12(10), hlm. 2451–2471. https://doi.org/10.1162/089976600300015015. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R016

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B540 / R017

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Gholamy, A., Kreinovich, V. dan Kosheleva, O., 2018. Why 70/30 or 80/20 Relation Between Training and Testing Sets: A Pedagogical Explanation. Texas: University of Texas at El Paso.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R017; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B541 / R018

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Goodfellow, I., Bengio, Y. dan Courville, A., 2016. Deep Learning. Cambridge: MIT Press.

Validated replacement: Goodfellow, I., Y. Bengio dan A. Courville, 2016. Deep Learning. Cambridge: MIT Press.

Reason: Verified identity/metadata and local author display

Evidence: R018

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B542 / R019

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Gu, S., Kelly, B. dan Xiu, D., 2020. Empirical Asset Pricing via Machine Learning. The Review of Financial Studies, 33(5), hlm. 2223-2273.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R019; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B543 / R020

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Han, J., Kamber, M. dan Pei, J., 2011. Data Mining: Concepts and Techniques. Edisi ke-3. Waltham: Morgan Kaufmann.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R020; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B544 / R021

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: He, X. dkk., 2018. Random forest as a predictive analytics alternative to regression. Journal of Big Data Analytics, 5(1), hlm. 1–25.

Validated replacement: He, L., R.A. Levine, J. Fan, J. Beemer dan J. Stronach, 2018. Random forest as a predictive analytics alternative to regression in institutional research. Practical Assessment, Research & Evaluation, 23(1), artikel 1, hlm. 1–16. https://doi.org/10.7275/1wpr-m024. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R021

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B545 / R022

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Hochreiter, S. dan Schmidhuber, J., 1997. Long short-term memory. Neural Computation, 9(8), hlm. 1735–1780.

Validated replacement: Hochreiter, S. dan J. Schmidhuber, 1997. Long short-term memory. Neural Computation, 9(8), hlm. 1735–1780. https://doi.org/10.1162/neco.1997.9.8.1735. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R022

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B546 / R023

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Jogiyanto, H., 2017. Teori Portofolio dan Analisis Investasi. Edisi ke-11. Yogyakarta: BPFE.

Validated replacement: Hartono, J., 2017. Teori Portofolio dan Analisis Investasi. Edisi ke-11. Yogyakarta: BPFE.

Reason: Verified identity/metadata and local author display

Evidence: R023

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B547 / R024

Category: BIBLIOGRAPHY DUPLICATE REMOVALS

Phase 5 original: Jogiyanto, H.M., 2017. Teori Portofolio dan Analisis Investasi. Edisi ke-11. Yogyakarta: BPFE.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R024; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B548 / R025

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: LeCun, Y., Bengio, Y. dan Hinton, G., 2015. Deep Learning. Nature, 521(7553), hlm. 436-444.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R025; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B549 / R026

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Liu, S., He, J. dan Chen, H., 2024. POY price prediction model based on XGBoost algorithm. International Journal of Computer Science, 21(2), hlm. 44–58.

Validated replacement: Liu, Y.-H., S.-Y. He dan C.-J. Chen, 2024. POY Price Prediction Model based on XGBoost Algorithm. Dalam: Proceedings of the 2024 15th International Conference on E-business, Management and Economics, hlm. 292–298. https://doi.org/10.1145/3691422.3691447. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R026

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B550 / R027

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Lo, A.W., 2004. The Adaptive Markets Hypothesis. The Journal of Portfolio Management, 30(5), hlm. 15-29.

Validated replacement: Lo, A.W., 2004. The Adaptive Markets Hypothesis. The Journal of Portfolio Management, 30(5), hlm. 15–29. https://doi.org/10.3905/jpm.2004.442611. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R027

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B551 / R028

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Malkiel, B.G., 2003. The Efficient Market Hypothesis and Its Critics. The Journal of Economic Perspectives, 17(1), hlm. 59-82.

Validated replacement: Malkiel, B.G., 2003. The Efficient Market Hypothesis and Its Critics. Journal of Economic Perspectives, 17(1), hlm. 59–82. https://doi.org/10.1257/089533003321164958. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R028

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B552 / R029

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Mehtab, S. dan Sen, J., 2020. Stock price prediction using CNN and LSTM-based deep learning models. Dalam: Proceedings of the 2020 International Conference on Decision Aid Sciences, hlm. 1–5.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R029; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B553 / R030

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Muncharaz, J.C., 2020. Comparing classic time series models and the LSTM recurrent neural network. Finance Research Letters, 32, hlm. 101–112.

Validated replacement: Oliver Muncharaz, J., 2020. Comparing classic time series models and the LSTM recurrent neural network: An application to S&P 500 stocks. Finance, Markets and Valuation, 6(2), hlm. 137–148. https://doi.org/10.46503/ZVBS2781. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R030

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B554 / R031

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Murphy, J.J., 1999. Technical Analysis of the Financial Markets. New York: New York Institute of Finance.

Validated replacement: Murphy, J.J., 1999. Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications. New York: New York Institute of Finance.

Reason: Verified identity/metadata and local author display

Evidence: R031

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B555 / R032

Category: BIBLIOGRAPHY DUPLICATE REMOVALS

Phase 5 original: Murphy, J.J., 1999. Technical Analysis of the Financial Markets. New York: New York Institute of Finance.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R032; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B556 / R033

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Myer, P., 2020. Business Forecasting with Machine Learning. Wiley.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R033; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B557 / R034

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Nelson, C.R. dan Plosser, C.I., 1982. Trends and Random Walks in Macroeconomic Time Series: Some Evidence and Implications. Journal of Monetary Economics, 10(2), hlm. 139-162.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R034; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B558 / R035

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Oktaviani, R. dkk., 2025. Forecasting NVIDIA stock prices using LSTM and random forest: A comparative study with XAI-based KernelSHAP interpretation. Journal of Computational Finance, 28(1), hlm. 1–24.

Validated replacement: Oktaviani, Z., N.A. Kurdhi, Z. Siri dan E. Aruchunan, 2025. Forecasting NVIDIA Stock Prices Using LSTM and Random Forest: A Comparative Study with XAI-Based KernelSHAP Interpretation. Dalam: 2025 International Conference on Artificial Intelligence and Technological Solutions (ICAITech), hlm. 298–303. https://doi.org/10.1109/ICAITech66481.2025.11387310. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R035

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B559 / R036

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Rahman, A. dkk., 2021. A hybrid LSTM-GRU model for stock price prediction. IEEE Access, 9, hlm. 45671–45683.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R036; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B560 / R037

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Sezer, O.B., Gudelek, M.U. dan Ozbayoglu, A.M., 2020. Financial time series forecasting with deep learning: A systematic literature review 2005–2019. Applied Soft Computing, 90, 106181.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R037; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B561 / R038

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Siami-Namini, S. dan Namin, A.S., 2018. Forecasting economics and financial time series: ARIMA vs. LSTM. Dalam: Proceedings of the IEEE International Conference on Machine Learning and Applications, hlm. 1–9.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R038; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B562 / R039

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Smith, J. dkk., 2022. Forecasting copper price with machine learning algorithms. Resources Policy, 75, hlm. 102–115.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R039; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B563 / R040

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Sugiyono, 2019. Metode Penelitian Kuantitatif, Kualitatif, dan R&D. Bandung: Alfabeta.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R040; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## Phase5 B565 / R042

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Willmott, C.J. dan Matsuura, K., 2005. Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. Climate Research, 30(1), hlm. 79-82.

Validated replacement: Willmott, C.J. dan K. Matsuura, 2005. Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. Climate Research, 30, hlm. 79–82. https://doi.org/10.3354/cr030079. [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R042

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B566 / R043

Category: REFERENCE METADATA CORRECTIONS

Phase 5 original: Yahoo Finance, 2024. NVIDIA Corporation (NVDA) historical data. [daring] Tersedia di: https://www.kaggle.com/code/anseldsouza/nvidia-price-prediction-lstm-using-keras-tuner [Diakses 28 Agustus 2024].

Validated replacement: D’souza, A., tanpa tahun. NVidia Price Prediction – LSTM using Keras Tuner. Kaggle. Tersedia di: https://www.kaggle.com/code/anseldsouza/nvidia-price-prediction-lstm-using-keras-tuner [Diakses 2 Oktober 2026].

Reason: Verified identity/metadata and local author display

Evidence: R043

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Phase5 B567 / R044

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Zhang, L. dkk., 2020. Stock price prediction method based on XGBoost algorithm. Journal of Finance and Data Science, 6(1), hlm. 1–15.

Validated replacement: Removed; full inventory/evidence retained

Reason: Guide P424; full original record remains in inventory

Evidence: Phase6 verified record R044; Guide P424

Layout impact: One bibliography paragraph removed

Status: APPLIED

## R045

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Murphy, J.J., 1999. Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications. New York: New York Institute of Finance.

Validated replacement: NVIDIA Corporation, 2021. NVIDIA 2021 Stock Split Frequently Asked Questions. Tersedia di: https://investor.nvidia.com/files/doc_downloads/doc_faq/06/21/NVIDIA-2021-Stock-Split-FAQ.pdf [Diakses 2 Oktober 2026].

Reason: Necessary primary event source; clone existing bibliography formatting

Evidence: Official NVIDIA PDF

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## R046

Category: CITATION/BIBLIOGRAPHY RECONCILIATION

Phase 5 original: Murphy, J.J., 1999. Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications. New York: New York Institute of Finance.

Validated replacement: NVIDIA Corporation, 2024. NVIDIA 2024 Stock Split Frequently Asked Questions – Investors. Tersedia di: https://investor.nvidia.com/files/doc_downloads/2024/05/NVIDIA-2024-Stock-Split-FAQ.pdf [Diakses 2 Oktober 2026].

Reason: Necessary primary event source; clone existing bibliography formatting

Evidence: Official NVIDIA PDF

Layout impact: Text wrapping/pagination only; existing properties and non-text markup retained

Status: APPLIED

## Pure format changes intentionally not replayed

Duplicate cover/added logos; empty TOC/list shells; global fonts/spacing/indentation; Heading 1 size reduction; caption renumbering/capitalization; new chapter sections/page-number design; removal of theory images; blanket italic/decimal conversion. Restored Phase 5 properties remain authoritative. Abstract spacing/order changes above are individually justified by exact faculty text.

## Administrative and audit-only additions omitted

No draft approval banner or supervisor uncertainty inserted into the thesis; these remain in ADMIN_READINESS_CHECKLIST.md. No new claim of administrative readiness. Metadata access limits remain in audit evidence.

## Required appendix list

Category: SOP-INFORMED REQUIRED TEXT CHANGES / specific new formatting.

Location: after existing List of Tables, before BAB I; existing Lampiran 1–3 headings.

Phase 5 original: no appendix list.

Validated replacement: one new DAFTAR LAMPIRAN heading and native Word TOC field collecting three hidden TC entries with identical appendix titles.

Reason/evidence: Guide P398–400 requires this list and matching page locators.

Layout impact: one additional front-matter page; 12pt/center only on the newly added heading. Existing TOC/list structures, cached contents, appendix paragraph/run properties, global styles and all images retained.

Status: APPLIED; native Word population and page review required.

## Late verified recovery addendum

- Actual method paragraph (Phase5B435/currentB423): “Prosedur ini membatasi seleksi model dalam kode yang diperbaiki, tetapi hasil analisis sebelumnya dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.” -> “Prosedur ini membatasi seleksi model pada wilayah pre-test, tetapi hasil analisis sebelumnya dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.” Reason: remove repair-process wording while retaining real prior-exposure limit. Evidence: independent content review. Impact: text wrapping only; all existing properties retained. Status: APPLIED.
- Single bibliography boundary space after Word save: Conferenceon -> Conference on in Oktaviani conference title. Exact old/new/hash record logs/phase6r_bibliography_space_repair.json. Evidence: audited metadata and serialization diagnostic; xml:space=preserve prevents loss. Impact: one space; no style/property changes. Status: APPLIED/STATIC PASS.
- Required appendix list: nativeTOC field and3 hidden TC entries added locally with guideP398-400 authority; existing figure/table/contents caches were not replaced. Evidence logs/phase6r_appendix_list.json. Status: native update returned No table of contents entries found.; list generation and page locations unresolved.
- No LSTM or other diagram edit applied. Independent content validation found restored LSTM topology errors; LSTM scientific correctness remains a release blocker. Original assets preserved.
- Word removed a lastRenderedPageBreak cache marker within one formula; 91 semantic formulas remain identical. Evidence logs/phase6r_word_serialization_diagnostic.json. Excluded only this cached-pagination marker from the semantic comparison.

## Continuation: four verified diagrams and locale-specific appendix field

See logs/phase6r_diagram_insertion.json for four exact insertions/captions/credits and two necessary bibliography entries. All pre-existing styles unchanged; add one formatting-equivalent Heading3 clone for exactly3 appendix headings. Appendix TOC first mapped that style, then changed only its separator comma→semicolon under MS-OI29500 and host sList evidence. logs/phase6r_appendix_locale_fix.json records before/after hash. Native population/PDF/all-page approval remain pending; no fabricated cached result or global spacing change.

## Continuation after user-native59page PDF review

Historical additions above remain audit trail. Actual appendix list now3entries and four diagrams are inserted/validated; old statements of empty lists/unreplaced LSTM are superseded. logs/phase6r_visual_repairs.json records defect-specific sections/PAGE/table/space/bibliography/appendix edits. No global style normalization, scientific value/formula/image change, source edit or model execution. Native Word62pages; chapter prefix recognition unresolved; disposable tests in logs did not change working. The original59page PDF and all historical reports are preserved.


## V2 continuation: validation only —2026-10-03

Completed full62-page native-PDF review, exact59-to62accounting, local numbering authority comparison and source/scientific preservation. No manuscript/source/model/results edits. Only logs and current audit/provenance/decision/state reports updated. Remaining defects documented in FINAL_MANUSCRIPT_QA_RECOVERY.md; no release/manifest/commit/push. See logs/phase6r_v2_validation.json and page-level QA.


## V3six-local-defectrepair

See logs/phase6r_v3_scope_validation.json and currentQAreport. Applied only to NUMBEREDworkingDOCX: oneTOCparagraphdirecttabs/indent, two scopednativeTOCbookmarkranges and appendix no-page switches, two short-tablekeepchains, three provenwordboundaryspaces. Naturalpage44tailresolvedbycoupledtableflow; noadditionalpageboundary/font/spacingchange. Nativefieldsrefresh/savePASS;automaticPDFblocked, oneuserexportrequested. No release/commit/push/Phase7.

## Final v3 QA closure (2026-10-04)

Allsixknownlocaldefects RESOLVED; Word/PDF62/62; visual62/62 (47newdirect,15exactpixelreuse). Numbered promotedcanonical; preservedalternativeunchanged. Nativecaptionfields retained throughWordfldSimple normalization. No globalstyle/scientific drift,132protectedinputsunchanged; administrative approval remainsseparate. NoPhase7.
