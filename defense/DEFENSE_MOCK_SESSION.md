# Mock Defense Session — Phase 7D

Sasaran 36 menit: briefing 1 menit, lima ronde 7 + 7 + 7 + 7 + 6 menit, lalu debrief 1 menit. Ini rancangan latihan, bukan simulasi yang sudah dijalankan atau skor kesiapan. Satu orang menjadi penguji dan mengatur waktu. Peserta hanya membuka bagian pertanyaan dahulu; kunci ada setelah seluruh ronde.

Jawaban awal 30–45 detik, lanjut satu challenge dengan sisa waktu; penguji boleh memotong. Setiap ronde memuat lima pertanyaan. Nilai setiap jawaban 0–2: 0 menebak/overclaim, 1 inti benar tetapi batas atau bukti hilang, 2 inti+bukti+batas. Rubrik ini alat latihan, bukan hasil pengukuran ilmiah. Tidak ada ambang yang mengesahkan sidang atau administrasi.

## Pertanyaan saja

### ROUND 1 — supervisor / methodology — 7 menit

S01. Mengapa memilih NVIDIA?

S02. Apa target utama dan apa panjang inputnya?

S03. MA50 berarti sebenarnya memakai lebih dari 60 hari?

S04. Mengapa split 80/20 dan tidak shuffle?

S05. Apakah final test benar-benar belum pernah terlihat?

### ROUND 2 — ML examiner — 7 menit

S06. Bagaimana inti LSTM bekerja?

S07. Bagaimana GRU bekerja dan apakah persamaan teori identik dengan Keras?

S08. Bagaimana Random Forest bekerja?

S09. Bagaimana XGBoost belajar?

S10. Apakah flatten menghancurkan kronologi?

### ROUND 3 — statistics/evaluation examiner — 7 menit

S11. Apa arti R² negatif?

S12. DA di bawah 50 persen berarti kalah signifikan dari koin?

S13. Mengapa DA persistence hanya 0,215 persen?

S14. Mengapa tidak melakukan Diebold-Mariano test?

S15. Apakah H1 diterima atau H0 ditolak?

### ROUND 4 — practical/research contribution — 7 menit

S16. Persistence jauh lebih bagus; empat model Anda gagal?

S17. Ini hanya memakai library; apa kontribusi penelitian?

S18. Judul menyebut keluarga; apakah kesimpulan berlaku untuk seluruh keluarga?

S19. DA RF 45 persen berarti profit 45 persen?

S20. Apakah GRU siap menjadi sistem trading?

### ROUND 5 — closing pressure questions — 6 menit

S21. Apakah range pre-test 33 dan test 135 merusak evaluasi?

S22. Mengapa anggaran tuning tidak sama?

S23. Apa arti SEED 42 dan mengapa hanya satu seed?

S24. Berapa tepatnya parameter count LSTM?

S25. Bagaimana memperoleh benchmark yang benar-benar baru?

---

## Kunci jawaban — buka setelah latihan

Kunci contoh tidak perlu dihafal kata demi kata. Untuk jawaban limited, poin penuh berarti mengakui batas dengan tepat, bukan mengarang angka.

### S01 — M01

**JAWABAN**: NVIDIA menjadi kasus empiris pada data harian yang dibekukan dalam penelitian ini. Pemilihan satu saham membatasi generalisasi, sehingga hasilnya bukan kesimpulan untuk seluruh pasar.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Perubahan level pada holdout perlu dibaca sebagai kondisi kasus NVDA, bukan bukti universal.

**BUKTI**: DEFENSE_SOURCE_OF_TRUTH.md §2–4; release/SKRIPSI_SIDANG_CANDIDATE.pdf Bab I.

**HINDARI**: “NVDA mewakili semua saham.”

**CONFIDENCE**: HIGH

### S02 — M17

**JAWABAN**: Target utama adalah Close pada hari perdagangan t+1. Input berisi 60 baris fitur dari t−59 hingga t, sehingga target berada di luar jendela.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Panjang input 60 bukan horizon prediksi 60 hari; target date adalah baris perdagangan berikutnya.

**BUKTI**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3.

**HINDARI**: “Model memprediksi harga 60 hari ke depan.”

**CONFIDENCE**: HIGH

### S03 — M15

**JAWABAN**: Ya, pada tingkat dependensi data mentah, indikator dalam suatu baris dapat merangkum sejarah sebelum awal jendela. Enam puluh kali 25 adalah jendela baris fitur, bukan batas seluruh dependensi historis indikator.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Indikator tetap hanya memakai sejarah yang tersedia sampai origin; sejarah lebih lama berbeda dari informasi masa depan.

**BUKTI**: CODE_WALKTHROUGH.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb feature engineering.

**HINDARI**: “Seluruh informasi mentah dibatasi tepat 60 hari.”

**CONFIDENCE**: HIGH

### S04 — M21

**JAWABAN**: Sampel dibagi secara kronologis, dengan 1856 sampel pre-test dan 465 final test. Rasio 80/20 adalah pilihan desain untuk pengembangan dan evaluasi, bukan rasio yang terbukti optimal.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Batas dihitung dari floor 0,8 kali 2321 sampel; shuffle final holdout akan merusak urutan simulasi informasi masa depan.

**BUKTI**: results/run_manifest.json; EXPERIMENT_PROTOCOL.md.

**HINDARI**: “Dua puluh persen adalah batas optimal secara matematis.”

**CONFIDENCE**: HIGH

### S05 — M61

**JAWABAN**: Dalam pipeline kanonis, final test diisolasi dari tuning, validation, dan early stopping. Namun keluaran legacy dan baseline pernah terekspos, sehingga saya tidak mengklaim benchmark baru yang sepenuhnya blind.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Menghapus output lama bukan cara menghapus pengetahuan; riwayat paparan harus diakui.

**BUKTI**: DEFENSE_SOURCE_OF_TRUTH.md §14–15; LEAKAGE_CHECKLIST.md.

**HINDARI**: “Tidak seorang pun pernah melihat periode test.”

**CONFIDENCE**: HIGH

### S06 — M25

**JAWABAN**: Cell state menggabungkan bagian state lama yang dipilih forget gate dengan kandidat baru yang dipilih input gate. Hidden state berasal dari tanh cell state yang dikendalikan output gate.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Di papan tulis gunakan C_t = f_t ⊙ C_(t−1) + i_t ⊙ C̃_t dan h_t = o_t ⊙ tanh(C_t); operasi perkalian bersifat elemen per elemen.

**BUKTI**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 24–26, persamaan 2.8–2.13.

**HINDARI**: “LSTM pasti menangkap semua pola panjang.”

**CONFIDENCE**: HIGH

### S07 — M29

**JAWABAN**: Secara tingkat tinggi, reset gate mengendalikan kontribusi state lama dalam kandidat dan update gate mengendalikan kombinasi state lama dengan kandidat. Model beku memakai reset_after=True, sehingga saya tidak menyamakan seluruh konvensi persamaan teori dengan varian Keras yang dijalankan.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: EVIDENCE LIMITED untuk kesetaraan persamaan persis: posisi reset dan konvensi update pada naskah perlu dibaca hati-hati; penjelasan gate umum tetap didukung.

**BUKTI**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 26–27; results/models/gru.keras config.json.

**HINDARI**: “Persamaan cetak identik persis dengan setiap varian GRU.”

**CONFIDENCE**: MEDIUM — EVIDENCE LIMITED

### S08 — M37

**JAWABAN**: Random Forest membangun pohon dari bootstrap dengan pengembalian dan memakai subset kandidat fitur acak pada setiap split. Prediksi regresinya merupakan rata-rata prediksi pohon.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Randomisasi fitur bukan satu subset tetap yang dipilih sekali untuk seluruh pohon.

**BUKTI**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 28–29, persamaan 2.18; logs/phase6r_diagram_validation.md.

**HINDARI**: “Fitur dipilih acak hanya sekali per pohon.”

**CONFIDENCE**: HIGH

### S09 — M33

**JAWABAN**: XGBoost menambah pohon secara bertahap untuk memperbaiki fungsi loss dari prediksi sebelumnya. Implementasi regresi memakai reg:squarederror dan tree_method hist, dengan target tetap Close pada t+1.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Ide koreksi residual/gradien tidak berarti Target_Diff menjadi supervised label; objektif dan regularisasi ada di bagian teori.

**BUKTI**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 29, persamaan 2.19–2.20; CODE_WALKTHROUGH.md.

**HINDARI**: “XGBoost dilatih memakai Target_Diff karena boosting.”

**CONFIDENCE**: HIGH

### S10 — M22

**JAWABAN**: Flatten mengubah 60 kali 25 menjadi 1500 kolom tabular. Struktur tensor recurrent hilang, tetapi posisi lag tetap terwakili oleh kolom tetap, sehingga tidak tepat mengatakan seluruh informasi kronologi musnah.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Urutan reshape konsisten pada seluruh sampel; pohon tidak menerima hanya 25 fitur hari terakhir.

**BUKTI**: CODE_WALKTHROUGH.md; results/run_manifest.json.

**HINDARI**: “Tree kehilangan seluruh urutan waktu.”

**CONFIDENCE**: HIGH

### S11 — M51

**JAWABAN**: R² sama dengan satu dikurangi SSE dibagi SST, dengan SST terhadap rata-rata actual pada sampel yang dievaluasi. Nilai negatif berarti error kuadrat melebihi acuan konstanta rata-rata matematis tersebut pada holdout.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Rata-rata actual test adalah acuan definisi statistik, bukan forecast deployable yang diketahui pada origin dan bukan rata-rata training.

**BUKTI**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31–32.

**HINDARI**: “R² negatif membuktikan algoritma selalu buruk di semua pasar.”

**CONFIDENCE**: HIGH

### S12 — M52

**JAWABAN**: DA aktual empat model memang di bawah 50 persen dan memakai kecocokan tanda tiga arah. Penelitian tidak menetapkan 50 persen sebagai null inferensial atau menjalankan uji formal, sehingga saya melaporkan nilai secara deskriptif.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Distribusi aktual adalah 260 naik, 204 turun, dan 1 tetap; dependensi temporal juga mencegah asumsi sederhana observasi IID.

**BUKTI**: EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md.

**HINDARI**: “Model terbukti signifikan lebih buruk dari koin.”

**CONFIDENCE**: HIGH

### S13 — M58

**JAWABAN**: Persistence memprediksi perubahan nol pada seluruh 465 tanggal. Actual terdiri dari 260 naik, 204 turun, dan 1 tetap, sehingga hanya satu kecocokan tanda dan DA adalah 1 dibagi 465 kali 100, sekitar 0,215 persen.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Kemenangan level dan kelemahan tanda nol konsisten karena metrik menilai aspek berbeda.

**BUKTI**: DEFENSE_NUMBER_SHEET.md; EVALUATION.md.

**HINDARI**: “Baseline DA rendah karena rumus salah atau model acak.”

**CONFIDENCE**: HIGH

### S14 — M65

**JAWABAN**: Tidak ada confirmatory test yang ditetapkan sebelum hasil final, sehingga skripsi memakai Path A deskriptif. Menambahkan uji sesudah melihat hasil bersifat post-hoc atau eksploratori, bukan konfirmasi yang telah direncanakan.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Eksperimen lanjutan dapat menetapkan uji error forecast yang memperhitungkan dependensi sejak awal; itu belum dijalankan di sini.

**BUKTI**: STATISTICAL_CLAIMS_DECISION.md; DEFENSE_SOURCE_OF_TRUTH.md §16.

**HINDARI**: “Tidak perlu uji karena selisih RMSE besar pasti signifikan.”

**CONFIDENCE**: HIGH

### S15 — M66

**JAWABAN**: Tidak ada keputusan confirmatory menerima H1 atau menolak H0. Penelitian ini melaporkan perbedaan deskriptif tanpa uji hipotesis formal.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Ketiadaan uji juga bukan bukti menerima H0; batas ini berlaku sekalipun ranking metrik terlihat jelas.

**BUKTI**: STATISTICAL_CLAIMS_DECISION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2–5.3.

**HINDARI**: “H1 diterima karena GRU punya RMSE terendah.”

**CONFIDENCE**: HIGH

### S16 — M55

**JAWABAN**: Ya, keempat model belum mengalahkan persistence pada metrik level dalam holdout ini. Itu membatasi kegunaan deployment, tetapi perbandingan penelitian tetap menunjukkan hasil empiris penting; status GRU terbaik hanya berlaku di antara empat model utama.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Tidak boleh mengubah kegagalan terhadap baseline menjadi keberhasilan forecasting; justru baseline mencegah kesimpulan praktis yang berlebihan.

**BUKTI**: results/metrics_final.csv; DEFENSE_SOURCE_OF_TRUTH.md §8–9,18.

**HINDARI**: “Kompleksitas model membuat kekalahan baseline tidak penting.”

**CONFIDENCE**: HIGH

### S17 — M05

**JAWABAN**: Kontribusinya berupa perbandingan empiris dengan target H+1, informasi, dan tanggal evaluasi yang selaras. Pembanding persistence menunjukkan bahwa terbaik di antara empat model belum berarti lebih baik daripada aturan sederhana.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Perbaikan leakage dan provenance adalah kontribusi engineering; temuan empiris dan batas interpretasinya adalah kontribusi penelitian.

**BUKTI**: DEFENSE_SOURCE_OF_TRUTH.md §18; results/metrics_final.csv.

**HINDARI**: “Saya menemukan algoritma baru.”

**CONFIDENCE**: HIGH

### S18 — M08

**JAWABAN**: Empat model terpilih mewakili dua keluarga dalam studi ini. Eksperimen tidak mengisolasi efek kausal keluarga, sehingga kesimpulan saya berlaku pada implementasi dan konfigurasi yang diuji.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Anggaran tuning berbeda dan satu seed utama membatasi generalisasi perbandingan keluarga.

**BUKTI**: DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2.

**HINDARI**: “Deep learning pasti lebih unggul daripada ensemble learning.”

**CONFIDENCE**: HIGH

### S19 — M73

**JAWABAN**: Tidak, DA adalah persentase kecocokan tanda terhadap Close_t, bukan keuntungan. Penelitian tidak menjalankan backtest yang memasukkan posisi, biaya transaksi, slippage, atau risiko.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: EVIDENCE LIMITED untuk profit: hit arah tidak mengukur besarnya gain atau loss, sehingga tidak dapat dikonversi menjadi return.

**BUKTI**: EVALUATION.md; DEFENSE_SOURCE_OF_TRUTH.md §11,19.

**HINDARI**: “DA 45 persen berarti profit 45 persen.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### S20 — M74

**JAWABAN**: Tidak ada bukti deployment atau backtest yang mendukung rekomendasi trading. GRU terbaik di antara empat model utama pada metrik level, tetapi tetap kalah dari persistence pada holdout ini.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: EVIDENCE LIMITED: validasi operasional, risiko, biaya, dan data baru belum dilakukan.

**BUKTI**: DEFENSE_SOURCE_OF_TRUTH.md §8–9,19; results/metrics_final.csv.

**HINDARI**: “GRU siap dipakai investasi nyata.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### S21 — M12

**JAWABAN**: Pergeseran level memang besar: maksimum target pre-test sekitar 33,32, sedangkan test sekitar 135,58, dan 317 dari 465 target test melebihi maksimum pre-test. Evaluasi kronologis mempertahankan kejadian historis itu, sehingga hasil dibaca sebagai satu rezim, bukan digeneralisasikan.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Mengubah split setelah melihat masa depan akan mengubah pertanyaan evaluasi dan membuka kontaminasi; pergeseran ini bukan hal yang boleh diabaikan.

**BUKTI**: results/phase4/data_split_audit.json; DEFENSE_NUMBER_SHEET.md.

**HINDARI**: “Pergeseran distribusi tidak berpengaruh.”

**CONFIDENCE**: HIGH

### S22 — M41

**JAWABAN**: Anggaran aktual adalah 8 trial per model neural, 25 kandidat XGBoost, dan 20 kandidat Random Forest. Anggaran tersebut tidak setara, sehingga hasilnya adalah perbandingan implementasi dengan desain praktis ini, bukan efek kausal keluarga model.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Saya tidak mengarang alasan hardware sebagai bukti penyebab perbedaan budget; evaluasi anggaran setara belum dilakukan.

**BUKTI**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §7,15.

**HINDARI**: “Delapan trial identik dengan 25 kandidat.”

**CONFIDENCE**: HIGH

### S23 — M63

**JAWABAN**: Seed 42 dipakai secara konsisten untuk reproducibility best-effort pada komponen yang mendukungnya. Robustness lintas seed tidak dievaluasi, dan saya tidak menjamin determinisme bitwise lintas hardware.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Variasi inisialisasi merupakan keterbatasan; multi-seed memerlukan eksperimen baru dengan protokol sendiri.

**BUKTI**: results/environment.json; results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §15.

**HINDARI**: “Seed tetap membuktikan ranking stabil di semua seed.”

**CONFIDENCE**: HIGH

### S24 — M28

**JAWABAN**: Saya tidak memiliki ringkasan parameter model terpilih yang telah diverifikasi dalam paket bukti ini dan tidak akan menebak angkanya. Yang terkonfirmasi adalah konfigurasi unit 96 dan 16 serta Dense 32.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: EVIDENCE LIMITED: audit angka harus memakai config dan bobot pada results/models/lstm.keras; ringkasan notebook lama bukan bukti model terpilih.

**BUKTI**: results/models/lstm.keras config.json; results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb.

**HINDARI**: “Menyalin parameter count dari output model lama.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

### S25 — M80

**JAWABAN**: Benchmark baru membutuhkan periode atau data evaluasi yang belum dipakai serta keputusan seleksi yang ditetapkan sebelum melihatnya. Menghapus output atau mengganti nama holdout lama tidak membuatnya kembali blind.

**FOLLOW-UP YANG DAPAT DIAJUKAN**: Minta penguji menekan batas berikut: Ini rekomendasi rancangan prospektif; Phase 7D tidak mengumpulkan data atau menjalankan eksperimen baru.

**BUKTI**: DEFENSE_SOURCE_OF_TRUTH.md §14–16,19; LEAKAGE_CHECKLIST.md.

**HINDARI**: “Membersihkan notebook membuat test lama belum pernah dilihat.”

**CONFIDENCE**: HIGH

## Debrief satu menit

Catat ID yang memicu tebakan, kelompok pembanding yang hilang, atau confusion angka. Rujuk bukti pada ID itu sebelum latihan ulang; jangan memperbaiki jawaban dengan eksperimen atau klaim baru. Latih sekali lagi lima jawaban yang terlemah. Durasi, skor, dan completion latihan ini belum tercatat; Phase 7D hanya menyiapkan materinya.
