# Naskah presenter — EMERGENCY

Acuan beku: Phase 7B `8e7d514ec8ad429dee88a85847d810d722101f2c`; gunakan 13 slide utama dari SKRIPSI_DEFENSE_FINAL.pptx/PDF. Tidak ada perubahan cerita ilmiah atau slide. Backup B1–B8 hanya untuk pertanyaan; tidak termasuk waktu presentasi.

Baca bagian SCRIPT dan TRANSITION saja. KEY MESSAGE, angka jangkar, dan DO NOT SAY adalah catatan latihan, bukan teks yang ikut dibacakan. Penutup tidak perlu menyebut transisi. Salam waktu boleh disesuaikan.

Target alokasi: **4:38**. Estimasi kata/jeda per slide dan pengucapan angka: [PRESENTER_TIMING_MAP.md](PRESENTER_TIMING_MAP.md). Ini perkiraan, bukan hasil rehearsal dengan stopwatch.

## Slide 1 — PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST

**SLIDE NUMBER:** 1
**SLIDE TITLE:** PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST
**TARGET TIME:** 30 detik

**MODE:** penjelasan inti.

**SCRIPT**

Assalamualaikum warahmatullahi wabarakatuh. Selamat pagi Bapak dan Ibu penguji. Saya Fathur Achmad Hanafi. Judul skripsi saya: Perbandingan Algoritma Deep Learning dan Ensemble Learning untuk Prediksi Harga Saham NVIDIA Corporation: Studi Komparatif LSTM, GRU, XGBoost, dan Random Forest. Fokusnya membandingkan harga penutupan satu hari perdagangan ke depan dengan informasi yang sama.

**KEY MESSAGE:** Empat implementasi, satu fokus forecast harga penutupan H+1.
**NUMBER(S) TO EMPHASIZE:** NVDA; H+1; LSTM/GRU; XGBoost/RF
**DO NOT SAY:** Jangan menjanjikan manfaat investasi.

**TRANSITION TO NEXT SLIDE**

Mengapa perlu dibandingkan?

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §1–3; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 1.

## Slide 2 — Latar belakang dan fokus perbandingan

**SLIDE NUMBER:** 2
**SLIDE TITLE:** Latar belakang dan fokus perbandingan
**TARGET TIME:** 16 detik

**MODE:** penjelasan inti.

**SCRIPT**

Saya membandingkan empat model pada NVDA dengan target, informasi, dan periode uji yang sama agar perbedaan hasil dapat dibaca dalam rancangan yang selaras.

**KEY MESSAGE:** Perbandingan memerlukan target, informasi, dan periode yang selaras.
**NUMBER(S) TO EMPHASIZE:** target sama; informasi sama; periode sama
**DO NOT SAY:** Jangan mengklaim penelitian pertama atau kebaruan algoritma.

**TRANSITION TO NEXT SLIDE**

— (tanpa kalimat transisi; lanjut slide berikutnya)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,5–6; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 2.

## Slide 3 — Pertanyaan penelitian

**SLIDE NUMBER:** 3
**SLIDE TITLE:** Pertanyaan penelitian
**TARGET TIME:** 8 detik

**MODE:** maksimum satu kalimat; lanjut cepat.

**SCRIPT**

Pertanyaannya mencakup implementasi bersama, kinerja level dan arah, serta pembandingan persistence.

**KEY MESSAGE:** Level harga, arah, dan baseline merupakan pertanyaan berbeda.
**NUMBER(S) TO EMPHASIZE:** level harga; arah; persistence
**DO NOT SAY:** Jangan menyatukan semua metrik menjadi satu pemenang.

**TRANSITION TO NEXT SLIDE**

— (tanpa kalimat transisi; lanjut slide berikutnya)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,8–9; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 3.

## Slide 4 — Data dan kontrak forecast H+1

**SLIDE NUMBER:** 4
**SLIDE TITLE:** Data dan kontrak forecast H+1
**TARGET TIME:** 33 detik

**MODE:** penjelasan inti.

**SCRIPT**

Prediksi dilakukan setelah hari perdagangan t ditutup. Window berisi enam puluh hari perdagangan dan dua puluh lima fitur. Targetnya Close pada t tambah satu, yaitu hari perdagangan berikutnya, bukan selalu hari kalender berikutnya. Target berada di luar window; Close hari t sudah tersedia. Persiapan menghasilkan dua ribu tiga ratus dua puluh satu sampel.

**KEY MESSAGE:** After-close t; target hari perdagangan berikutnya di luar window.
**NUMBER(S) TO EMPHASIZE:** 60 × 25; 2.321 sampel; Close_(t+1); hari perdagangan
**DO NOT SAY:** Jangan menyamakan hari perdagangan dan hari kalender, atau memasukkan target ke input.

**TRANSITION TO NEXT SLIDE**

Berikut pembagiannya.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §3–4; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 4.

## Slide 5 — Pembagian kronologis dan isolasi final test

**SLIDE NUMBER:** 5
**SLIDE TITLE:** Pembagian kronologis dan isolasi final test
**TARGET TIME:** 27 detik

**MODE:** penjelasan inti.

**SCRIPT**

Split dilakukan kronologis tanpa shuffle. Final test berisi empat ratus enam puluh lima sampel. Final test tidak dipakai untuk pemilihan hyperparameter atau early stopping. Seleksi hanya di pre-test, lalu model dilatih pada seluruh pre-test. Hasil legacy pernah dilihat, sehingga saya tidak mengklaim test sepenuhnya blind.

**KEY MESSAGE:** Kronologi dipertahankan; final test terpisah dari seleksi dan stopping.
**NUMBER(S) TO EMPHASIZE:** 80/20%; 1.856/465; internal kronologis; bukan historically blind
**DO NOT SAY:** Jangan menyebut test sepenuhnya blind sepanjang sejarah penelitian.

**TRANSITION TO NEXT SLIDE**

— (tanpa kalimat transisi; lanjut slide berikutnya)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §4,7,14–15; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 5.

## Slide 6 — Informasi sama, representasi berbeda

**SLIDE NUMBER:** 6
**SLIDE TITLE:** Informasi sama, representasi berbeda
**TARGET TIME:** 11 detik

**MODE:** maksimum satu kalimat; lanjut cepat.

**SCRIPT**

Window yang sama menjadi sekuens jaringan atau seribu lima ratus kolom pohon; posisi lag tetap dipertahankan sebagai kolom.

**KEY MESSAGE:** Informasi sama; bentuk sekuens atau flat mengikuti algoritma.
**NUMBER(S) TO EMPHASIZE:** 3D; 1.500 kolom; posisi lag; Target_Diff diagnostik
**DO NOT SAY:** Jangan menyebut flattening menghapus seluruh kronologi.

**TRANSITION TO NEXT SLIDE**

— (tanpa kalimat transisi; lanjut slide berikutnya)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §3,5; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 6.

## Slide 7 — Seleksi model dan protokol evaluasi

**SLIDE NUMBER:** 7
**SLIDE TITLE:** Seleksi model dan protokol evaluasi
**TARGET TIME:** 9 detik

**MODE:** maksimum satu kalimat; lanjut cepat.

**SCRIPT**

Seleksi hanya di pre-test; seluruh model memakai target, tanggal, dan evaluator yang sama.

**KEY MESSAGE:** Seleksi hanya pre-test; evaluator sama, anggaran berbeda.
**NUMBER(S) TO EMPHASIZE:** TimeSeriesSplit 5; 8 trial/jaringan; 25/20 kandidat pohon; DA terhadap Close_t
**DO NOT SAY:** Jangan menyebut anggaran tuning setara atau semua error independen.

**TRANSITION TO NEXT SLIDE**

— (tanpa kalimat transisi; lanjut slide berikutnya)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §7–8,13,15; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 7.

## Slide 8 — Hasil utama pada 465 target yang sama

**SLIDE NUMBER:** 8
**SLIDE TITLE:** Hasil utama pada 465 target yang sama
**TARGET TIME:** 30 detik

**MODE:** penjelasan inti.

**SCRIPT**

GRU terbaik pada metrik level harga di antara empat model utama pada periode uji ini, dengan RMSE sekitar tiga puluh dua koma sembilan tujuh. Random Forest tertinggi pada DA, sekitar empat puluh lima koma tiga delapan persen. Kinerja level dan arah dibedakan, tanpa uji signifikansi formal.

**KEY MESSAGE:** GRU memimpin level di antara empat model; RF memimpin DA.
**NUMBER(S) TO EMPHASIZE:** GRU RMSE 32,97; RF DA ≈45,38%; level ≠ arah
**DO NOT SAY:** Jangan menyebut GRU pemenang universal atau selisih metrik terbukti signifikan.

**TRANSITION TO NEXT SLIDE**

Bandingkan dengan persistence.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §8–10,13; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 8.

## Slide 9 — Persistence sebagai reference baseline

**SLIDE NUMBER:** 9
**SLIDE TITLE:** Persistence sebagai reference baseline
**TARGET TIME:** 41 detik

**MODE:** penjelasan inti.

**SCRIPT**

Persistence memprediksi harga besok sama dengan Close hari ini. RMSE sekitar dua koma dua lima, lebih baik pada level harga daripada empat model. Tetapi perubahan prediksinya selalu nol. Arah hanya cocok pada satu tanggal aktual yang tetap dari empat ratus enam puluh lima. DA sekitar nol koma dua dua persen. Jadi, dekat dengan harga aktual belum tentu mampu menentukan arah, dan ini bukan bukti keuntungan trading.

**KEY MESSAGE:** Persistence kuat pada level, tetapi selalu memprediksi perubahan nol.
**NUMBER(S) TO EMPHASIZE:** RMSE ≈2,25; R² ≈0,996; DA ≈0,22%; 1/465 tetap
**DO NOT SAY:** Jangan menyebut persistence strategi trading yang terbukti menguntungkan.

**TRANSITION TO NEXT SLIDE**

Berikut konteks harga uji.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §8–9,11,13; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 9.

## Slide 10 — Diagnostik: harga uji melampaui rentang pre-test

**SLIDE NUMBER:** 10
**SLIDE TITLE:** Diagnostik: harga uji melampaui rentang pre-test
**TARGET TIME:** 28 detik

**MODE:** penjelasan inti.

**SCRIPT**

Maksimum target pre-test sekitar tiga puluh tiga koma tiga dua; maksimum aktual test sekitar seratus tiga puluh lima koma lima delapan. Tiga ratus tujuh belas dari empat ratus enam puluh lima target melampaui maksimum pre-test. Ini konsisten dengan kesulitan mengikuti level lebih tinggi, tanpa menetapkan satu penyebab arsitektur atau scaling.

**KEY MESSAGE:** Perubahan rentang harga mendukung diagnostik, bukan sebab tunggal.
**NUMBER(S) TO EMPHASIZE:** maks. 33,32 → 135,58; 317/465; konsisten, bukan kausal
**DO NOT SAY:** Jangan menetapkan extrapolation, scaling, atau arsitektur sebagai sebab tunggal.

**TRANSITION TO NEXT SLIDE**

— (tanpa kalimat transisi; lanjut slide berikutnya)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §12; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 10.

## Slide 11 — Kekuatan bukti dan batas interpretasi

**SLIDE NUMBER:** 11
**SLIDE TITLE:** Kekuatan bukti dan batas interpretasi
**TARGET TIME:** 13 detik

**MODE:** maksimum satu kalimat; lanjut cepat.

**SCRIPT**

Batasnya satu saham, satu horizon, satu seed utama, anggaran tuning berbeda, tanpa uji statistik konfirmatori dan tanpa trading backtest.

**KEY MESSAGE:** Kesimpulan deskriptif dibatasi rancangan, tanpa statistik konfirmatori/backtest.
**NUMBER(S) TO EMPHASIZE:** satu saham/horizon/seed; budget berbeda; tanpa uji konfirmatori; tanpa backtest
**DO NOT SAY:** Jangan menyatakan penelitian membuktikan semua saham atau semua periode.

**TRANSITION TO NEXT SLIDE**

— (tanpa kalimat transisi; lanjut slide berikutnya)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §9,14–16,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 11.

## Slide 12 — Kesimpulan

**SLIDE NUMBER:** 12
**SLIDE TITLE:** Kesimpulan
**TARGET TIME:** 22 detik

**MODE:** penjelasan inti.

**SCRIPT**

Kontrak bersama berhasil diterapkan. Pada periode ini, GRU unggul pada level di antara model utama, Random Forest pada arah, dan persistence lebih baik pada level. Tidak ada pemenang universal; baseline sederhana penting untuk memahami hasil perbandingan.

**KEY MESSAGE:** Jawaban berbeda menurut metrik; baseline sederhana penting.
**NUMBER(S) TO EMPHASIZE:** GRU level; RF arah; persistence level; batas periode/metrik
**DO NOT SAY:** Jangan menerima H1 atau menetapkan superioritas universal tanpa dasar.

**TRANSITION TO NEXT SLIDE**

Terakhir, saran.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,9,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 12.

## Slide 13 — Penelitian lanjutan dan diskusi

**SLIDE NUMBER:** 13
**SLIDE TITLE:** Penelitian lanjutan dan diskusi
**TARGET TIME:** 10 detik

**MODE:** penjelasan inti.

**SCRIPT**

Saran berikutnya: perluas cakupan dengan holdout baru yang ditetapkan sebelumnya. Terima kasih; saya siap menerima pertanyaan.

**KEY MESSAGE:** Usulan lanjutan belum dijalankan; buka diskusi.
**NUMBER(S) TO EMPHASIZE:** cakupan; budget sebanding; holdout baru; usulan
**DO NOT SAY:** Jangan menyebut saran penelitian sebagai eksperimen yang sudah dilakukan.

**TRANSITION TO NEXT SLIDE**

— (selesai; buka pertanyaan)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §16,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 13.
