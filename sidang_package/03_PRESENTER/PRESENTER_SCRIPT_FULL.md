# Naskah presenter — FULL

Acuan beku: Phase 7B `8e7d514ec8ad429dee88a85847d810d722101f2c`; gunakan 13 slide utama dari SKRIPSI_DEFENSE_FINAL.pptx/PDF. Tidak ada perubahan cerita ilmiah atau slide. Backup B1–B8 hanya untuk pertanyaan; tidak termasuk waktu presentasi.

Baca bagian SCRIPT dan TRANSITION saja. KEY MESSAGE, angka jangkar, dan DO NOT SAY adalah catatan latihan, bukan teks yang ikut dibacakan. Penutup tidak perlu menyebut transisi. Salam waktu boleh disesuaikan.

Target alokasi: **11:25**. Estimasi kata/jeda per slide dan pengucapan angka: [PRESENTER_TIMING_MAP.md](PRESENTER_TIMING_MAP.md). Ini perkiraan, bukan hasil rehearsal dengan stopwatch.

## Slide 1 — PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST

**SLIDE NUMBER:** 1
**SLIDE TITLE:** PERBANDINGAN ALGORITMA DEEP LEARNING DAN ENSEMBLE LEARNING UNTUK PREDIKSI HARGA SAHAM NVIDIA CORPORATION: STUDI KOMPARATIF LSTM, GRU, XGBOOST, DAN RANDOM FOREST
**TARGET TIME:** 30 detik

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
**TARGET TIME:** 50 detik

**SCRIPT**

Harga penutupan harian dapat diperlakukan sebagai masalah forecasting. Namun, angka galat saja belum cukup untuk membandingkan algoritma. Dua model dapat terlihat berbeda karena target, input, atau periode ujinya berbeda. Karena itu, penelitian saya menempatkan keselarasan tersebut sebagai dasar perbandingan. LSTM dan GRU memakai representasi sekuens, sedangkan XGBoost dan Random Forest memakai representasi tabular. Empat implementasi ini dibandingkan pada saham NVDA dengan target dan periode uji yang sama. Tujuannya mengetahui kinerja empiris dalam rancangan tersebut. Saya tidak menawarkan algoritma baru atau mengklaim bahwa pendekatan tertentu pasti unggul sebelum melihat hasil.

**KEY MESSAGE:** Perbandingan memerlukan target, informasi, dan periode yang selaras.
**NUMBER(S) TO EMPHASIZE:** target sama; informasi sama; periode sama
**DO NOT SAY:** Jangan mengklaim penelitian pertama atau kebaruan algoritma.

**TRANSITION TO NEXT SLIDE**

Dari sini, saya rumuskan tiga pertanyaan.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,5–6; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 2.

## Slide 3 — Pertanyaan penelitian

**SLIDE NUMBER:** 3
**SLIDE TITLE:** Pertanyaan penelitian
**TARGET TIME:** 40 detik

**SCRIPT**

Ada tiga pertanyaan yang saya jawab. Pertama, bagaimana menerapkan keempat model pada satu kontrak prediksi yang sama. Kedua, bagaimana kinerjanya berdasarkan RMSE, MAE, MAPE, R kuadrat, dan Directional Accuracy. Ketiga, bagaimana hasil tersebut jika dibandingkan dengan acuan sederhana, yaitu persistence. Pertanyaan kedua perlu dipisahkan menjadi dua bagian: seberapa dekat prediksi dengan level harga aktual, dan apakah arah perubahannya benar. Kedekatan level harga belum tentu berarti arah yang benar.

**KEY MESSAGE:** Level harga, arah, dan baseline merupakan pertanyaan berbeda.
**NUMBER(S) TO EMPHASIZE:** level harga; arah; persistence
**DO NOT SAY:** Jangan menyatukan semua metrik menjadi satu pemenang.

**TRANSITION TO NEXT SLIDE**

Saya mulai dengan kontrak prediksinya.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,8–9; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 3.

## Slide 4 — Data dan kontrak forecast H+1

**SLIDE NUMBER:** 4
**SLIDE TITLE:** Data dan kontrak forecast H+1
**TARGET TIME:** 60 detik

**SCRIPT**

Prediksi dilakukan setelah hari perdagangan t ditutup. Artinya, harga Close pada hari t sudah tersedia dan boleh menjadi input. Window berisi enam puluh hari perdagangan, masing-masing dengan dua puluh lima fitur. Targetnya Close pada t tambah satu, yaitu hari perdagangan berikutnya, bukan selalu hari kalender berikutnya. Target berada di luar window input. Data mentah berisi enam ribu empat ratus empat puluh dua baris. Pembatasan periode, kelengkapan fitur, dan pembentukan window menghasilkan dua ribu tiga ratus dua puluh satu sampel. Window ini berarti enam puluh baris fitur; indikator rolling pada baris awal dapat merangkum riwayat yang lebih tua. Karena itu, saya tidak menyebut semua riwayat mentah dibatasi tepat enam puluh hari.

**KEY MESSAGE:** After-close t; target hari perdagangan berikutnya di luar window.
**NUMBER(S) TO EMPHASIZE:** 60 × 25; 2.321 sampel; Close_(t+1); hari perdagangan
**DO NOT SAY:** Jangan menyamakan hari perdagangan dan hari kalender, atau memasukkan target ke input.

**TRANSITION TO NEXT SLIDE**

Berikutnya, bagaimana sampel dibagi untuk evaluasi?

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §3–4; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 4.

## Slide 5 — Pembagian kronologis dan isolasi final test

**SLIDE NUMBER:** 5
**SLIDE TITLE:** Pembagian kronologis dan isolasi final test
**TARGET TIME:** 70 detik

**SCRIPT**

Sampel dibangun terlebih dahulu, lalu dibagi secara kronologis tanpa shuffle. Delapan puluh persen pertama menjadi wilayah pre-test, sebanyak seribu delapan ratus lima puluh enam sampel. Sisanya empat ratus enam puluh lima sampel menjadi final test. Tanggal target test dimulai dua puluh satu Oktober dua ribu dua puluh dua dan berakhir dua puluh delapan Agustus dua ribu dua puluh empat. Untuk seleksi jaringan, pre-test dibagi lagi menjadi training internal dan validation internal yang lebih akhir. Final test tidak digunakan untuk pemilihan hyperparameter atau early stopping. Setelah konfigurasi ditetapkan, model dilatih kembali pada seluruh pre-test sebelum evaluasi akhir. Saya tetap mengakui bahwa hasil legacy pernah diamati, sehingga holdout ini tidak saya sebut sepenuhnya blind sepanjang sejarah penelitian.

**KEY MESSAGE:** Kronologi dipertahankan; final test terpisah dari seleksi dan stopping.
**NUMBER(S) TO EMPHASIZE:** 80/20%; 1.856/465; internal kronologis; bukan historically blind
**DO NOT SAY:** Jangan menyebut test sepenuhnya blind sepanjang sejarah penelitian.

**TRANSITION TO NEXT SLIDE**

Dari sampel yang sama, bentuk inputnya berbeda.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §4,7,14–15; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 5.

## Slide 6 — Informasi sama, representasi berbeda

**SLIDE NUMBER:** 6
**SLIDE TITLE:** Informasi sama, representasi berbeda
**TARGET TIME:** 50 detik

**SCRIPT**

Informasi setiap sampel tetap sama, tetapi bentuk input mengikuti kebutuhan algoritma. LSTM dan GRU menerima tensor tiga dimensi: sampel, enam puluh langkah waktu, dan dua puluh lima fitur. XGBoost dan Random Forest menerima window yang sama, lalu diratakan menjadi seribu lima ratus kolom. Posisi lag tetap dipertahankan sebagai kolom. Jadi, flattening mengubah bentuk tensor tanpa menghapus seluruh informasi urutan. Jaringan memakai scaling yang dipelajari dari bagian training yang sesuai. Model pohon memakai nilai fitur mentah. Scaling hanya transformasi numerik. Targetnya tetap Close hari berikutnya; Target_Diff hanya diagnostik.

**KEY MESSAGE:** Informasi sama; bentuk sekuens atau flat mengikuti algoritma.
**NUMBER(S) TO EMPHASIZE:** 3D; 1.500 kolom; posisi lag; Target_Diff diagnostik
**DO NOT SAY:** Jangan menyebut flattening menghapus seluruh kronologi.

**TRANSITION TO NEXT SLIDE**

Selanjutnya, bagaimana konfigurasi model dipilih?

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §3,5; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 6.

## Slide 7 — Seleksi model dan protokol evaluasi

**SLIDE NUMBER:** 7
**SLIDE TITLE:** Seleksi model dan protokol evaluasi
**TARGET TIME:** 50 detik

**SCRIPT**

Pemilihan model hanya berlangsung di wilayah pre-test. LSTM dan GRU memakai KerasTuner dengan validation internal kronologis. Scaler untuk tahap seleksi dipelajari hanya dari training internal. Model pohon memakai RandomizedSearchCV dengan lima fold TimeSeriesSplit. Anggaran pencarian memang berbeda: masing-masing jaringan memakai delapan trial, XGBoost dua puluh lima kandidat, dan Random Forest dua puluh kandidat. Jadi, anggaran tuning berbeda. Evaluasi akhir menggunakan tanggal, nilai aktual, dan fungsi metrik yang sama. Untuk Directional Accuracy, arah aktual dan prediksi dihitung terhadap Close pada origin yang sama, bukan terhadap prediksi sebelumnya.

**KEY MESSAGE:** Seleksi hanya pre-test; evaluator sama, anggaran berbeda.
**NUMBER(S) TO EMPHASIZE:** TimeSeriesSplit 5; 8 trial/jaringan; 25/20 kandidat pohon; DA terhadap Close_t
**DO NOT SAY:** Jangan menyebut anggaran tuning setara atau semua error independen.

**TRANSITION TO NEXT SLIDE**

Sekarang, hasil pada tanggal uji yang sama.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §7–8,13,15; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 7.

## Slide 8 — Hasil utama pada 465 target yang sama

**SLIDE NUMBER:** 8
**SLIDE TITLE:** Hasil utama pada 465 target yang sama
**TARGET TIME:** 65 detik

**SCRIPT**

Tabel ini menjawab pertanyaan kinerja empat model utama. Pada metrik level harga, GRU menghasilkan RMSE, MAE, dan MAPE paling rendah, serta R kuadrat paling tinggi di antara empat model. RMSE-nya sekitar tiga puluh dua koma sembilan tujuh. Tetapi untuk arah, Random Forest memiliki Directional Accuracy tertinggi, sekitar empat puluh lima koma tiga delapan persen. Karena kedua ukuran menjawab pertanyaan berbeda, saya tidak menggabungkannya menjadi satu skor kemenangan. RMSE dan MAE memakai unit Close pada data sumber, bukan persen. MAPE dan Directional Accuracy memakai persen. Hasil ini berlaku pada periode test dan konfigurasi yang digunakan. Perbedaan angka tersebut juga belum diuji sebagai perbedaan yang signifikan secara statistik.

**KEY MESSAGE:** GRU memimpin level di antara empat model; RF memimpin DA.
**NUMBER(S) TO EMPHASIZE:** GRU RMSE 32,97; RF DA ≈45,38%; level ≠ arah
**DO NOT SAY:** Jangan menyebut GRU pemenang universal atau selisih metrik terbukti signifikan.

**TRANSITION TO NEXT SLIDE**

Hasil ini perlu dibandingkan dengan acuan sederhana.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §8–10,13; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 8.

## Slide 9 — Persistence sebagai reference baseline

**SLIDE NUMBER:** 9
**SLIDE TITLE:** Persistence sebagai reference baseline
**TARGET TIME:** 70 detik

**SCRIPT**

Sekarang saya bandingkan dengan persistence sebagai reference baseline. Prediksinya sangat sederhana: Close besok sama dengan Close hari ini. Pada level harga, acuan ini lebih baik daripada keempat model utama. RMSE-nya sekitar dua koma dua lima dan R kuadrat sekitar nol koma sembilan sembilan enam. Mengapa bisa demikian? Untuk horizon pendek, harga penutupan berikutnya sering dekat dengan harga hari ini. Maka, mempertahankan harga terakhir dapat menghasilkan galat level yang kecil. Tetapi perubahan yang diprediksi persistence selalu nol. Directional Accuracy mencocokkan tanda turun, tetap, atau naik. Prediksi tetap hanya cocok pada satu tanggal aktual yang juga tetap, dari empat ratus enam puluh lima tanggal. DA-nya sekitar nol koma dua dua persen. Jadi, akurasi level yang baik tidak otomatis memberi kemampuan arah atau membuktikan strategi trading yang menguntungkan.

**KEY MESSAGE:** Persistence kuat pada level, tetapi selalu memprediksi perubahan nol.
**NUMBER(S) TO EMPHASIZE:** RMSE ≈2,25; R² ≈0,996; DA ≈0,22%; 1/465 tetap
**DO NOT SAY:** Jangan menyebut persistence strategi trading yang terbukti menguntungkan.

**TRANSITION TO NEXT SLIDE**

Grafik berikut membantu membaca kesulitan model.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §8–9,11,13; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 9.

## Slide 10 — Diagnostik: harga uji melampaui rentang pre-test

**SLIDE NUMBER:** 10
**SLIDE TITLE:** Diagnostik: harga uji melampaui rentang pre-test
**TARGET TIME:** 60 detik

**SCRIPT**

Grafik prediksi membantu membaca kesulitan pada periode test. Maksimum target pre-test sekitar tiga puluh tiga koma tiga dua, sedangkan maksimum aktual final test sekitar seratus tiga puluh lima koma lima delapan. Ada tiga ratus tujuh belas dari empat ratus enam puluh lima target test yang melampaui maksimum pre-test. Pada bagian harga lebih tinggi, prediksi model utama terlihat tertinggal di bawah aktual. Pengamatan ini konsisten dengan kesulitan mengikuti level harga yang lebih tinggi. Namun, grafik tidak memisahkan pengaruh arsitektur, scaling, anggaran pencarian, atau karakteristik data. Saya tidak menetapkan salah satunya sebagai penyebab tunggal. Ini diagnostik deskriptif dari prediksi yang sudah dibekukan, bukan eksperimen tambahan untuk membuktikan mekanisme penyebab galat.

**KEY MESSAGE:** Perubahan rentang harga mendukung diagnostik, bukan sebab tunggal.
**NUMBER(S) TO EMPHASIZE:** maks. 33,32 → 135,58; 317/465; konsisten, bukan kausal
**DO NOT SAY:** Jangan menetapkan extrapolation, scaling, atau arsitektur sebagai sebab tunggal.

**TRANSITION TO NEXT SLIDE**

Pengamatan tersebut perlu dibaca bersama batas penelitian.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §12; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 10.

## Slide 11 — Kekuatan bukti dan batas interpretasi

**SLIDE NUMBER:** 11
**SLIDE TITLE:** Kekuatan bukti dan batas interpretasi
**TARGET TIME:** 60 detik

**SCRIPT**

Bukti yang tersedia mendukung perbandingan deskriptif: GRU unggul pada level harga di antara model utama, Random Forest pada arah, dan persistence pada level harga. Kinerja juga berubah antar-subperiode. Ada batas yang perlu dipertahankan. Penelitian memakai satu saham, satu horizon, dan satu seed utama. Anggaran tuning berbeda antar-model, dan window yang berdekatan dapat saling tumpang tindih. Hasil legacy juga pernah terlihat. Tidak ada uji statistik konfirmatori maupun trading backtest. Karena itu, penelitian ini belum menetapkan keunggulan universal, sebab arsitektur tertentu, atau manfaat investasi. Batas tersebut menentukan seberapa jauh kesimpulan dapat digunakan; hasilnya tetap dapat dibaca sebagai bukti empiris pada rancangan dan periode yang diteliti.

**KEY MESSAGE:** Kesimpulan deskriptif dibatasi rancangan, tanpa statistik konfirmatori/backtest.
**NUMBER(S) TO EMPHASIZE:** satu saham/horizon/seed; budget berbeda; tanpa uji konfirmatori; tanpa backtest
**DO NOT SAY:** Jangan menyatakan penelitian membuktikan semua saham atau semua periode.

**TRANSITION TO NEXT SLIDE**

Dengan batas itu, berikut jawaban penelitian saya.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §9,14–16,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 11.

## Slide 12 — Kesimpulan

**SLIDE NUMBER:** 12
**SLIDE TITLE:** Kesimpulan
**TARGET TIME:** 55 detik

**SCRIPT**

Saya kembali ke tiga pertanyaan awal. Pertanyaan implementasi dijawab dengan satu kontrak prediksi dan sampel yang sama untuk seluruh model. Pertanyaan kinerja memiliki jawaban yang berbeda menurut metrik: GRU terbaik pada level harga di antara empat model utama, sementara Random Forest tertinggi pada Directional Accuracy. Pertanyaan baseline menunjukkan bahwa persistence justru lebih akurat pada level harga dibandingkan empat model tersebut. Jadi, penelitian ini tidak menetapkan satu model sebagai pemenang universal. Kesimpulannya terikat periode, metrik, dan protokol. Persistence juga menunjukkan mengapa acuan sederhana perlu disertakan: hasil model yang kompleks harus dibaca terhadap pembanding yang relevan, bukan hanya dibandingkan sesama model kompleks.

**KEY MESSAGE:** Jawaban berbeda menurut metrik; baseline sederhana penting.
**NUMBER(S) TO EMPHASIZE:** GRU level; RF arah; persistence level; batas periode/metrik
**DO NOT SAY:** Jangan menerima H1 atau menetapkan superioritas universal tanpa dasar.

**TRANSITION TO NEXT SLIDE**

Terakhir, arah penelitian lanjutan.

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §2,9,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 12.

## Slide 13 — Penelitian lanjutan dan diskusi

**SLIDE NUMBER:** 13
**SLIDE TITLE:** Penelitian lanjutan dan diskusi
**TARGET TIME:** 25 detik

**SCRIPT**

Penelitian berikutnya dapat memperluas saham, horizon, dan seed, dengan anggaran seleksi yang sebanding. Holdout baru dan pengujian statistik perlu ditetapkan sebelum hasil dilihat. Jika manfaat ekonomi diteliti, diperlukan backtest dengan biaya, aturan eksekusi, dan risiko. Semua ini masih usulan. Terima kasih; saya siap menerima pertanyaan.

**KEY MESSAGE:** Usulan lanjutan belum dijalankan; buka diskusi.
**NUMBER(S) TO EMPHASIZE:** cakupan; budget sebanding; holdout baru; usulan
**DO NOT SAY:** Jangan menyebut saran penelitian sebagai eksperimen yang sudah dilakukan.

**TRANSITION TO NEXT SLIDE**

— (selesai; buka pertanyaan)

**EVIDENCE:** DEFENSE_SOURCE_OF_TRUTH.md §16,19; DEFENSE_NUMBER_SHEET.md; SLIDE_CONTENT_MAP.md slide 13.
