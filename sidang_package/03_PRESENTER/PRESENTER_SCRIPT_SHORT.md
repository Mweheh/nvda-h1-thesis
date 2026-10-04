# Naskah presenter — SHORT

Acuan beku: Phase 7B `8e7d514ec8ad429dee88a85847d810d722101f2c`; gunakan 13 slide utama dari SKRIPSI_DEFENSE_FINAL.pptx/PDF. Tidak ada perubahan cerita ilmiah atau slide. Backup B1–B8 hanya untuk pertanyaan; tidak termasuk waktu presentasi.

Baca bagian SCRIPT dan TRANSITION saja. KEY MESSAGE, angka jangkar, dan DO NOT SAY adalah catatan latihan, bukan teks yang ikut dibacakan. Penutup tidak perlu menyebut transisi. Salam waktu boleh disesuaikan.

Target alokasi: **7:20**. Estimasi kata/jeda per slide dan pengucapan angka: [PRESENTER_TIMING_MAP.md](PRESENTER_TIMING_MAP.md). Ini perkiraan, bukan hasil rehearsal dengan stopwatch.

## Slide 1 — PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST

**SLIDE NUMBER:** 1
**SLIDE TITLE:** PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST
**TARGET TIME:** 30 detik

**KEEP:** identitas, judul satu kali, fokus H+1.
**COMPRESS:** salam dan pembacaan identitas tanpa mengulang judul.
**SKIP EXPLANATION:** NIM lisan; judul tidak dibaca kedua kali.

**SCRIPT**

Assalamualaikum warahmatullahi wabarakatuh. Selamat pagi Bapak dan Ibu penguji. Saya Fathur Achmad Hanafi. Judul skripsi saya: Perbandingan Algoritma Deep Learning dan Ensemble Learning untuk Prediksi Harga Saham NVIDIA Corporation: Studi Komparatif LSTM, GRU, XGBoost, dan Random Forest. Fokusnya membandingkan harga penutupan satu hari perdagangan ke depan dengan informasi yang sama.

**KEY MESSAGE:** Empat implementasi, satu fokus forecast harga penutupan H+1.
**NUMBER(S) TO EMPHASIZE:** NVDA; H+1; LSTM/GRU; XGBoost/RF
**DO NOT SAY:** Jangan menjanjikan manfaat investasi.

**TRANSITION TO NEXT SLIDE**

Mengapa perbandingan ini penting?

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §1–3; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 1.

## Slide 2 — Latar belakang dan fokus perbandingan

**SLIDE NUMBER:** 2
**SLIDE TITLE:** Latar belakang dan fokus perbandingan
**TARGET TIME:** 30 detik

**KEEP:** alasan keselarasan target/informasi/periode.
**COMPRESS:** uraian motivasi.
**SKIP EXPLANATION:** literatur latar dan sejarah model.

**SCRIPT**

Perbandingan algoritma bermakna jika target, informasi input, dan periode evaluasinya selaras. Tanpa itu, perbedaan galat belum tentu mencerminkan perbedaan model. Saya membandingkan dua model recurrent dan dua ensemble pohon pada NVDA. Fokusnya kinerja empiris untuk forecasting harga penutupan, tanpa mengklaim algoritma baru atau manfaat investasi.

**KEY MESSAGE:** Perbandingan memerlukan target, informasi, dan periode yang selaras.
**NUMBER(S) TO EMPHASIZE:** target sama; informasi sama; periode sama
**DO NOT SAY:** Jangan mengklaim penelitian pertama atau kebaruan algoritma.

**TRANSITION TO NEXT SLIDE**

Pertanyaannya sebagai berikut.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,5–6; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 2.

## Slide 3 — Pertanyaan penelitian

**SLIDE NUMBER:** 3
**SLIDE TITLE:** Pertanyaan penelitian
**TARGET TIME:** 20 detik

**KEEP:** tiga kelompok pertanyaan.
**COMPRESS:** uraian tiap pertanyaan.
**SKIP EXPLANATION:** penjelasan ulang seluruh metrik.

**SCRIPT**

Penelitian menjawab penerapan kontrak bersama, kinerja metrik level dan arah, serta perbandingan dengan persistence. Galat level harga dan Directional Accuracy menjawab pertanyaan berbeda. Karena itu, keduanya dibahas terpisah.

**KEY MESSAGE:** Level harga, arah, dan baseline merupakan pertanyaan berbeda.
**NUMBER(S) TO EMPHASIZE:** level harga; arah; persistence
**DO NOT SAY:** Jangan menyatukan semua metrik menjadi satu pemenang.

**TRANSITION TO NEXT SLIDE**

Kontraknya sebagai berikut.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,8–9; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 3.

## Slide 4 — Data dan kontrak forecast H+1

**SLIDE NUMBER:** 4
**SLIDE TITLE:** Data dan kontrak forecast H+1
**TARGET TIME:** 45 detik

**KEEP:** after-close, H+1 perdagangan, 60×25, target di luar window.
**COMPRESS:** tahap pengurangan jumlah baris.
**SKIP EXPLANATION:** angka mentah/intermediate; daftar 25 fitur.

**SCRIPT**

Prediksi dilakukan setelah hari perdagangan t ditutup. Inputnya enam puluh hari perdagangan dengan dua puluh lima fitur. Targetnya Close pada t tambah satu, yaitu hari perdagangan berikutnya, bukan selalu hari kalender berikutnya. Target berada di luar window. Proses persiapan menghasilkan dua ribu tiga ratus dua puluh satu sampel. Enam puluh baris ini adalah baris fitur; indikator rolling dapat merangkum riwayat yang lebih tua. Close hari t sah dipakai karena sudah tersedia ketika prediksi dibuat.

**KEY MESSAGE:** After-close t; target hari perdagangan berikutnya di luar window.
**NUMBER(S) TO EMPHASIZE:** 60 × 25; 2.321 sampel; Close_(t+1); hari perdagangan
**DO NOT SAY:** Jangan menyamakan hari perdagangan dan hari kalender, atau memasukkan target ke input.

**TRANSITION TO NEXT SLIDE**

Lalu, pembagian datanya.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §3–4; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 4.

## Slide 5 — Pembagian kronologis dan isolasi final test

**SLIDE NUMBER:** 5
**SLIDE TITLE:** Pembagian kronologis dan isolasi final test
**TARGET TIME:** 45 detik

**KEEP:** kronologi, 465, test bukan selection/stopping, legacy exposure.
**COMPRESS:** detail training/validation internal dan tanggal test.
**SKIP EXPLANATION:** jumlah internal train/validation dan tanggal panjang.

**SCRIPT**

Sampel dibagi kronologis: delapan puluh persen pre-test dan dua puluh persen final test, tanpa shuffle. Final test berisi empat ratus enam puluh lima sampel. Pemilihan hyperparameter dan early stopping tidak memakai final test; jaringan memiliki validation internal yang lebih akhir di pre-test. Setelah konfigurasi dibekukan, model dilatih pada seluruh pre-test sebelum dievaluasi. Hasil legacy pernah terlihat, sehingga saya tidak mengklaim test sepenuhnya blind sepanjang sejarah penelitian.

**KEY MESSAGE:** Kronologi dipertahankan; final test terpisah dari seleksi dan stopping.
**NUMBER(S) TO EMPHASIZE:** 80/20%; 1.856/465; internal kronologis; bukan historically blind
**DO NOT SAY:** Jangan menyebut test sepenuhnya blind sepanjang sejarah penelitian.

**TRANSITION TO NEXT SLIDE**

Bentuk inputnya berbeda.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §4,7,14–15; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 5.

## Slide 6 — Informasi sama, representasi berbeda

**SLIDE NUMBER:** 6
**SLIDE TITLE:** Informasi sama, representasi berbeda
**TARGET TIME:** 25 detik

**KEEP:** informasi sama, 1500, posisi lag.
**COMPRESS:** dimensi sampel serta scaling.
**SKIP EXPLANATION:** mekanisme gate atau boosting.

**SCRIPT**

LSTM dan GRU menerima sekuens tiga dimensi. XGBoost dan Random Forest menerima window enam puluh kali dua puluh lima yang sama, diratakan menjadi seribu lima ratus kolom. Posisi lag tetap dipertahankan sebagai kolom. Scaling jaringan; pohon memakai fitur mentah. Target_Diff hanya diagnostik.

**KEY MESSAGE:** Informasi sama; bentuk sekuens atau flat mengikuti algoritma.
**NUMBER(S) TO EMPHASIZE:** 3D; 1.500 kolom; posisi lag; Target_Diff diagnostik
**DO NOT SAY:** Jangan menyebut flattening menghapus seluruh kronologi.

**TRANSITION TO NEXT SLIDE**

Seleksi modelnya sebagai berikut.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §3,5; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 6.

## Slide 7 — Seleksi model dan protokol evaluasi

**SLIDE NUMBER:** 7
**SLIDE TITLE:** Seleksi model dan protokol evaluasi
**TARGET TIME:** 25 detik

**KEEP:** seleksi pre-test, evaluator sama, anggaran berbeda.
**COMPRESS:** anggaran trial dan fold lebih rinci.
**SKIP EXPLANATION:** hyperparameter rinci, callbacks, epoch.

**SCRIPT**

Seleksi jaringan memakai validation internal kronologis dan scaler training internal. Pohon memakai lima fold TimeSeriesSplit pada pre-test. Anggaran pencarian berbeda. Evaluasi akhir memakai tanggal dan fungsi metrik yang sama. DA mengukur tanda perubahan dari Close origin, bukan selisih antarprediksi.

**KEY MESSAGE:** Seleksi hanya pre-test; evaluator sama, anggaran berbeda.
**NUMBER(S) TO EMPHASIZE:** TimeSeriesSplit 5; 8 trial/jaringan; 25/20 kandidat pohon; DA terhadap Close_t
**DO NOT SAY:** Jangan menyebut anggaran tuning setara atau semua error independen.

**TRANSITION TO NEXT SLIDE**

Berikut hasilnya.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §7–8,13,15; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 7.

## Slide 8 — Hasil utama pada 465 target yang sama

**SLIDE NUMBER:** 8
**SLIDE TITLE:** Hasil utama pada 465 target yang sama
**TARGET TIME:** 45 detik

**KEEP:** GRU level dan RF DA, cakupan empat model.
**COMPRESS:** angka selain RMSE GRU dan DA RF.
**SKIP EXPLANATION:** membaca semua sel tabel.

**SCRIPT**

GRU memiliki RMSE, MAE, dan MAPE terendah serta R kuadrat tertinggi di antara empat model utama. RMSE sekitar tiga puluh dua koma sembilan tujuh. Untuk arah, Random Forest memiliki DA tertinggi, sekitar empat puluh lima koma tiga delapan persen. Ini dua jawaban yang berbeda. Keduanya berlaku pada periode test ini, tanpa satu skor kemenangan gabungan dan tanpa uji signifikansi formal.

**KEY MESSAGE:** GRU memimpin level di antara empat model; RF memimpin DA.
**NUMBER(S) TO EMPHASIZE:** GRU RMSE 32,97; RF DA ≈45,38%; level ≠ arah
**DO NOT SAY:** Jangan menyebut GRU pemenang universal atau selisih metrik terbukti signifikan.

**TRANSITION TO NEXT SLIDE**

Sekarang, acuan persistence.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §8–10,13; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 8.

## Slide 9 — Persistence sebagai reference baseline

**SLIDE NUMBER:** 9
**SLIDE TITLE:** Persistence sebagai reference baseline
**TARGET TIME:** 55 detik

**KEEP:** baseline level versus perubahan nol dan DA hampir nol.
**COMPRESS:** metrik baseline selain dua metrik level dan DA.
**SKIP EXPLANATION:** seluruh nilai panjang CSV.

**SCRIPT**

Persistence adalah reference baseline dengan prediksi harga besok sama dengan Close hari ini. RMSE sekitar dua koma dua lima dan R kuadrat sekitar nol koma sembilan sembilan enam, lebih baik pada level harga daripada empat model utama. Namun, perubahan prediksinya selalu nol. Dengan pencocokan tanda arah, ia hanya benar pada satu tanggal aktual yang tetap dari empat ratus enam puluh lima tanggal. DA sekitar nol koma dua dua persen. Harga yang dekat dengan aktual belum tentu menentukan arah dengan baik. Hasil baseline ini juga tidak membuktikan keuntungan trading.

**KEY MESSAGE:** Persistence kuat pada level, tetapi selalu memprediksi perubahan nol.
**NUMBER(S) TO EMPHASIZE:** RMSE ≈2,25; R² ≈0,996; DA ≈0,22%; 1/465 tetap
**DO NOT SAY:** Jangan menyebut persistence strategi trading yang terbukti menguntungkan.

**TRANSITION TO NEXT SLIDE**

Berikut diagnostiknya.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §8–9,11,13; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 9.

## Slide 10 — Diagnostik: harga uji melampaui rentang pre-test

**SLIDE NUMBER:** 10
**SLIDE TITLE:** Diagnostik: harga uji melampaui rentang pre-test
**TARGET TIME:** 35 detik

**KEEP:** 33,32 /135,58; 317/465; qualifier tanpa sebab tunggal.
**COMPRESS:** analisis rentang prediksi tiap model.
**SKIP EXPLANATION:** perincian per-tahun atau mekanisme penyebab.

**SCRIPT**

Maksimum target pre-test sekitar tiga puluh tiga koma tiga dua, sedangkan maksimum aktual test sekitar seratus tiga puluh lima koma lima delapan. Tiga ratus tujuh belas dari empat ratus enam puluh lima target melampaui maksimum pre-test. Prediksi tertinggal pada level tinggi. Ini konsisten dengan kesulitan mengikuti level harga tersebut, tanpa membuktikan arsitektur, scaling, atau extrapolation sebagai penyebab tunggal.

**KEY MESSAGE:** Perubahan rentang harga mendukung diagnostik, bukan sebab tunggal.
**NUMBER(S) TO EMPHASIZE:** maks. 33,32 → 135,58; 317/465; konsisten, bukan kausal
**DO NOT SAY:** Jangan menetapkan extrapolation, scaling, atau arsitektur sebagai sebab tunggal.

**TRANSITION TO NEXT SLIDE**

Batasnya perlu dijelaskan.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §12; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 10.

## Slide 11 — Kekuatan bukti dan batas interpretasi

**SLIDE NUMBER:** 11
**SLIDE TITLE:** Kekuatan bukti dan batas interpretasi
**TARGET TIME:** 35 detik

**KEEP:** satu saham/horizon/seed, budget, tanpa formal test/backtest.
**COMPRESS:** window overlap dan perubahan antar-subperiode.
**SKIP EXPLANATION:** rincian statistik yang tidak dilakukan.

**SCRIPT**

Kesimpulan dibatasi satu saham, satu horizon, dan satu seed utama. Anggaran tuning berbeda dan hasil legacy pernah diamati. Tidak ada uji statistik konfirmatori atau trading backtest. Karena itu, temuan ini bersifat deskriptif. Saya dapat menyatakan hasil pada metrik dan periode yang digunakan, tetapi belum menetapkan keunggulan universal, sebab arsitektur, atau manfaat investasi.

**KEY MESSAGE:** Kesimpulan deskriptif dibatasi rancangan, tanpa statistik konfirmatori/backtest.
**NUMBER(S) TO EMPHASIZE:** satu saham/horizon/seed; budget berbeda; tanpa uji konfirmatori; tanpa backtest
**DO NOT SAY:** Jangan menyatakan penelitian membuktikan semua saham atau semua periode.

**TRANSITION TO NEXT SLIDE**

Kesimpulannya sebagai berikut.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §9,14–16,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 11.

## Slide 12 — Kesimpulan

**SLIDE NUMBER:** 12
**SLIDE TITLE:** Kesimpulan
**TARGET TIME:** 35 detik

**KEEP:** jawaban penelitian + baseline + tanpa pemenang universal.
**COMPRESS:** uraian implementasi ulang.
**SKIP EXPLANATION:** membaca tabel hasil lagi.

**SCRIPT**

Kontrak yang sama memungkinkan perbandingan empat implementasi. GRU memimpin level harga di antara model utama, sedangkan Random Forest memimpin arah. Persistence lebih baik pada level harga daripada keempatnya. Tidak ada satu pemenang universal; jawaban bergantung pada metrik dan periode. Hasil persistence menunjukkan pentingnya reference baseline sederhana untuk membaca hasil model kompleks.

**KEY MESSAGE:** Jawaban berbeda menurut metrik; baseline sederhana penting.
**NUMBER(S) TO EMPHASIZE:** GRU level; RF arah; persistence level; batas periode/metrik
**DO NOT SAY:** Jangan menerima H1 atau menetapkan superioritas universal tanpa dasar.

**TRANSITION TO NEXT SLIDE**

Terakhir, saran.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,9,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 12.

## Slide 13 — Penelitian lanjutan dan diskusi

**SLIDE NUMBER:** 13
**SLIDE TITLE:** Penelitian lanjutan dan diskusi
**TARGET TIME:** 15 detik

**KEEP:** saran prospektif dan penutup.
**COMPRESS:** cakupan usulan lanjutan.
**SKIP EXPLANATION:** rincian rancangan backtest.

**SCRIPT**

Penelitian lanjutan dapat memperluas cakupan dan menyetarakan anggaran, dengan holdout baru yang ditetapkan sebelumnya. Ini usulan yang belum dijalankan. Terima kasih; saya siap berdiskusi.

**KEY MESSAGE:** Usulan lanjutan belum dijalankan; buka diskusi.
**NUMBER(S) TO EMPHASIZE:** cakupan; budget sebanding; holdout baru; usulan
**DO NOT SAY:** Jangan menyebut saran penelitian sebagai eksperimen yang sudah dilakukan.

**TRANSITION TO NEXT SLIDE**

— (selesai; buka pertanyaan)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §16,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 13.
