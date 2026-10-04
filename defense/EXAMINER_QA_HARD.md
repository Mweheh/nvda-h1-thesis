# Hard Examiner Questions — Phase 7D

H01–H30 mengikuti seluruh pertanyaan kritis yang diwajibkan; H31–H32 memperdalam serangan kontribusi dan judul. Akui kelemahan tanpa mengubahnya menjadi kemenangan.

## H01 — Persistence jauh lebih bagus. Jadi bukankah empat model Anda gagal?

**SHORT ANSWER**: Ya, keempat model belum mengalahkan persistence pada metrik level dalam holdout ini. Itu membatasi kegunaan deployment, tetapi perbandingan penelitian tetap menunjukkan hasil empiris penting; status GRU terbaik hanya berlaku di antara empat model utama.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_SOURCE_OF_TRUTH.md §8–9,18; EXAMINER_QA_MASTER.md M55.

**IF EXAMINER PUSHES FURTHER**: Tidak boleh mengubah kegagalan terhadap baseline menjadi keberhasilan forecasting; justru baseline mencegah kesimpulan praktis yang berlebihan.

**DO NOT SAY**: “Kompleksitas model membuat kekalahan baseline tidak penting.”

**CONFIDENCE**: HIGH

## H02 — Kalau begitu apa gunanya penelitian ini?

**SHORT ANSWER**: Gunanya adalah menghasilkan perbandingan empiris dengan target, informasi, dan tanggal evaluasi yang terkontrol, sekaligus mengungkap batas model kompleks terhadap baseline. Penyelarasan pipeline merupakan kontribusi engineering, sedangkan hasil dan batas interpretasinya merupakan kontribusi penelitian; tidak ada algoritma atau teori baru.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §18; results/metrics_final.csv; EXAMINER_QA_MASTER.md M05.

**IF EXAMINER PUSHES FURTHER**: Perbaikan leakage dan provenance adalah kontribusi engineering; temuan empiris dan batas interpretasinya adalah kontribusi penelitian.

**DO NOT SAY**: “Saya menemukan algoritma baru.”

**CONFIDENCE**: HIGH

## H03 — R² LSTM, XGBoost, dan RF negatif. Artinya model Anda jelek?

**SHORT ANSWER**: R² sama dengan satu dikurangi SSE dibagi SST, dengan SST terhadap rata-rata actual pada sampel yang dievaluasi. Nilai negatif berarti error kuadrat melebihi acuan konstanta rata-rata matematis tersebut pada holdout.

**EVIDENCE**: EVALUATION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 31–32; EXAMINER_QA_MASTER.md M51.

**IF EXAMINER PUSHES FURTHER**: Rata-rata actual test adalah acuan definisi statistik, bukan forecast deployable yang diketahui pada origin dan bukan rata-rata training.

**DO NOT SAY**: “R² negatif membuktikan algoritma selalu buruk di semua pasar.”

**CONFIDENCE**: HIGH

## H04 — DA semua model di bawah 50%. Bukankah lebih buruk dari tebak koin?

**SHORT ANSWER**: DA aktual empat model memang di bawah 50 persen dan memakai kecocokan tanda tiga arah. Penelitian tidak menetapkan 50 persen sebagai null inferensial atau menjalankan uji formal, sehingga saya melaporkan nilai secara deskriptif.

**EVIDENCE**: EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md; EXAMINER_QA_MASTER.md M52.

**IF EXAMINER PUSHES FURTHER**: Distribusi aktual adalah 260 naik, 204 turun, dan 1 tetap; dependensi temporal juga mencegah asumsi sederhana observasi IID.

**DO NOT SAY**: “Model terbukti signifikan lebih buruk dari koin.”

**CONFIDENCE**: HIGH

## H05 — Mengapa persistence DA hanya 0,215%?

**SHORT ANSWER**: Persistence memprediksi perubahan nol pada seluruh 465 tanggal. Actual terdiri dari 260 naik, 204 turun, dan 1 tetap, sehingga hanya satu kecocokan tanda dan DA adalah 1 dibagi 465 kali 100, sekitar 0,215 persen.

**EVIDENCE**: DEFENSE_NUMBER_SHEET.md; EVALUATION.md; EXAMINER_QA_MASTER.md M58.

**IF EXAMINER PUSHES FURTHER**: Kemenangan level dan kelemahan tanda nol konsisten karena metrik menilai aspek berbeda.

**DO NOT SAY**: “Baseline DA rendah karena rumus salah atau model acak.”

**CONFIDENCE**: HIGH

## H06 — Pre-test hanya sampai 33 tetapi test sampai 135. Bukankah desainnya rusak?

**SHORT ANSWER**: Pergeseran level memang besar: maksimum target pre-test sekitar 33,32, sedangkan test sekitar 135,58, dan 317 dari 465 target test melebihi maksimum pre-test. Evaluasi kronologis mempertahankan kejadian historis itu, sehingga hasil dibaca sebagai satu rezim, bukan digeneralisasikan.

**EVIDENCE**: results/phase4/data_split_audit.json; DEFENSE_NUMBER_SHEET.md; EXAMINER_QA_MASTER.md M12.

**IF EXAMINER PUSHES FURTHER**: Mengubah split setelah melihat masa depan akan mengubah pertanyaan evaluasi dan membuka kontaminasi; pergeseran ini bukan hal yang boleh diabaikan.

**DO NOT SAY**: “Pergeseran distribusi tidak berpengaruh.”

**CONFIDENCE**: HIGH

## H07 — Bukankah stock split menyebabkan angka 33 ke 135?

**SHORT ANSWER**: Perilaku seri konsisten dengan riwayat yang disesuaikan terhadap split, dan peristiwa split NVIDIA terdokumentasi. Namun semantik adjustment vendor belum sepenuhnya disertifikasi, sehingga split saja tidak saya tetapkan sebagai penyebab perubahan level tersebut.

**EVIDENCE**: logs/phase4_primary_sources.md; DEFENSE_SOURCE_OF_TRUTH.md §17; EXAMINER_QA_MASTER.md M11.

**IF EXAMINER PUSHES FURTHER**: EVIDENCE LIMITED: perdagangan adjusted tercatat 20 Juli 2021 dan 10 Juni 2024; tanggal itu tidak membuktikan mekanisme seluruh seri vendor.

**DO NOT SAY**: “Split pasti satu-satunya penyebab seluruh error.”

**CONFIDENCE**: LIMITED — EVIDENCE LIMITED

## H08 — Kenapa tidak memprediksi return saja?

**SHORT ANSWER**: Kontrak skripsi memilih level harga penutupan H+1. Return merupakan pertanyaan lain dengan perilaku skala dan evaluasi berbeda, sehingga tidak diganti setelah hasil terlihat.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §19; EXAMINER_QA_MASTER.md M20.

**IF EXAMINER PUSHES FURTHER**: Return valid untuk penelitian lanjutan, tetapi belum diuji dalam eksperimen beku ini.

**DO NOT SAY**: “Return pasti menyelesaikan error penelitian ini.”

**CONFIDENCE**: HIGH

## H09 — Mengapa memasukkan Close_t; bukankah leakage?

**SHORT ANSWER**: Forecast origin ditetapkan setelah hari t selesai diperdagangkan, sehingga Close_t sudah diketahui. Target adalah Close pada t+1 yang berada di luar jendela input.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; EXAMINER_QA_MASTER.md M18.

**IF EXAMINER PUSHES FURTHER**: Jika prediksi diterbitkan sebelum penutupan t, kontraknya berubah dan legalitas fitur harus diaudit ulang.

**DO NOT SAY**: “Close_t selalu boleh dipakai pada jam berapa pun.”

**CONFIDENCE**: HIGH

## H10 — Mengapa 60 hari?

**SHORT ANSWER**: Enam puluh hari adalah pilihan rancangan jendela fitur dalam naskah dan kontrak yang dibekukan. Tidak ada ablation panjang jendela, sehingga saya tidak menyebutnya optimal.

**EVIDENCE**: RESEARCH_CONTRACT.md; CODE_WALKTHROUGH.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §3.4; EXAMINER_QA_MASTER.md M04.

**IF EXAMINER PUSHES FURTHER**: Penjelasan sekitar tiga bulan perdagangan adalah konteks desain, bukan hasil optimasi; seluruh model menerima jendela yang sama.

**DO NOT SAY**: “Enam puluh hari dipilih karena menghasilkan akurasi tertinggi.”

**CONFIDENCE**: HIGH

## H11 — Mengapa 25 fitur?

**SHORT ANSWER**: Jumlah 25 mengikuti feature set kanonis yang dibekukan dalam penelitian. Tidak ada feature ablation yang membuktikan setiap fitur diperlukan atau menyumbang secara kausal terhadap hasil.

**EVIDENCE**: DATA_DICTIONARY.md; DEFENSE_SOURCE_OF_TRUTH.md §5,15; EXAMINER_QA_MASTER.md M14.

**IF EXAMINER PUSHES FURTHER**: Kesamaan feature set mengontrol informasi lintas model, tetapi tidak membuktikan set itu optimal.

**DO NOT SAY**: “Semua fitur telah terbukti meningkatkan akurasi.”

**CONFIDENCE**: HIGH

## H12 — MA50 berarti sebenarnya memakai lebih dari 60 hari?

**SHORT ANSWER**: Ya, pada tingkat dependensi data mentah, indikator dalam suatu baris dapat merangkum sejarah sebelum awal jendela. Enam puluh kali 25 adalah jendela baris fitur, bukan batas seluruh dependensi historis indikator.

**EVIDENCE**: CODE_WALKTHROUGH.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb feature engineering; EXAMINER_QA_MASTER.md M15.

**IF EXAMINER PUSHES FURTHER**: Indikator tetap hanya memakai sejarah yang tersedia sampai origin; sejarah lebih lama berbeda dari informasi masa depan.

**DO NOT SAY**: “Seluruh informasi mentah dibatasi tepat 60 hari.”

**CONFIDENCE**: HIGH

## H13 — Flatten berarti time-series information hilang?

**SHORT ANSWER**: Flatten mengubah 60 kali 25 menjadi 1500 kolom tabular. Struktur tensor recurrent hilang, tetapi posisi lag tetap terwakili oleh kolom tetap, sehingga tidak tepat mengatakan seluruh informasi kronologi musnah.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json; EXAMINER_QA_MASTER.md M22.

**IF EXAMINER PUSHES FURTHER**: Urutan reshape konsisten pada seluruh sampel; pohon tidak menerima hanya 25 fitur hari terakhir.

**DO NOT SAY**: “Tree kehilangan seluruh urutan waktu.”

**CONFIDENCE**: HIGH

## H14 — Apakah perbandingan neural dengan XGB/RF fair?

**SHORT ANSWER**: Target, origin, jendela 60 kali 25, actual, dan tanggal final test dikontrol sama. Preprocessing, inductive bias, dan anggaran tuning berbeda, sementara robustness lintas seed belum diuji; ini perbandingan deskriptif implementasi, bukan eksperimen kausal keluarga.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2; EXAMINER_QA_MASTER.md M08.

**IF EXAMINER PUSHES FURTHER**: Anggaran tuning berbeda dan satu seed utama membatasi generalisasi perbandingan keluarga.

**DO NOT SAY**: “Deep learning pasti lebih unggul daripada ensemble learning.”

**CONFIDENCE**: HIGH

## H15 — Kenapa tuning budget berbeda?

**SHORT ANSWER**: Anggaran aktual adalah 8 trial per model neural, 25 kandidat XGBoost, dan 20 kandidat Random Forest. Anggaran tersebut tidak setara, sehingga hasilnya adalah perbandingan implementasi dengan desain praktis ini, bukan efek kausal keluarga model.

**EVIDENCE**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §7,15; EXAMINER_QA_MASTER.md M41.

**IF EXAMINER PUSHES FURTHER**: Saya tidak mengarang alasan hardware sebagai bukti penyebab perbedaan budget; evaluasi anggaran setara belum dilakukan.

**DO NOT SAY**: “Delapan trial identik dengan 25 kandidat.”

**CONFIDENCE**: HIGH

## H16 — Mengapa cuma satu seed?

**SHORT ANSWER**: Seed 42 dipakai secara konsisten untuk reproducibility best-effort pada komponen yang mendukungnya. Robustness lintas seed tidak dievaluasi, dan saya tidak menjamin determinisme bitwise lintas hardware.

**EVIDENCE**: results/environment.json; results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §15; EXAMINER_QA_MASTER.md M63.

**IF EXAMINER PUSHES FURTHER**: Variasi inisialisasi merupakan keterbatasan; multi-seed memerlukan eksperimen baru dengan protokol sendiri.

**DO NOT SAY**: “Seed tetap membuktikan ranking stabil di semua seed.”

**CONFIDENCE**: HIGH

## H17 — Kenapa tidak pakai Diebold-Mariano test?

**SHORT ANSWER**: Tidak ada confirmatory test yang ditetapkan sebelum hasil final, sehingga skripsi memakai Path A deskriptif. Menambahkan uji sesudah melihat hasil bersifat post-hoc atau eksploratori, bukan konfirmasi yang telah direncanakan.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; DEFENSE_SOURCE_OF_TRUTH.md §16; EXAMINER_QA_MASTER.md M65.

**IF EXAMINER PUSHES FURTHER**: Eksperimen lanjutan dapat menetapkan uji error forecast yang memperhitungkan dependensi sejak awal; itu belum dijalankan di sini.

**DO NOT SAY**: “Tidak perlu uji karena selisih RMSE besar pasti signifikan.”

**CONFIDENCE**: HIGH

## H18 — Jadi hipotesis diterima atau ditolak?

**SHORT ANSWER**: Tidak ada keputusan confirmatory menerima H1 atau menolak H0. Penelitian ini melaporkan perbedaan deskriptif tanpa uji hipotesis formal.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2–5.3; EXAMINER_QA_MASTER.md M66.

**IF EXAMINER PUSHES FURTHER**: Ketiadaan uji juga bukan bukti menerima H0; batas ini berlaku sekalipun ranking metrik terlihat jelas.

**DO NOT SAY**: “H1 diterima karena GRU punya RMSE terendah.”

**CONFIDENCE**: HIGH

## H19 — Final test benar-benar belum pernah Anda lihat?

**SHORT ANSWER**: Dalam pipeline kanonis, final test diisolasi dari tuning, validation, dan early stopping. Namun keluaran legacy dan baseline pernah terekspos, sehingga saya tidak mengklaim benchmark baru yang sepenuhnya blind.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–15; LEAKAGE_CHECKLIST.md; EXAMINER_QA_MASTER.md M61.

**IF EXAMINER PUSHES FURTHER**: Menghapus output lama bukan cara menghapus pengetahuan; riwayat paparan harus diakui.

**DO NOT SAY**: “Tidak seorang pun pernah melihat periode test.”

**CONFIDENCE**: HIGH

## H20 — Kalau pernah lihat test, bukankah penelitian tidak valid?

**SHORT ANSWER**: Paparan historis membatasi klaim blind-test, tetapi mekanisme seleksi pipeline kanonis sudah tidak memakai final test. Setelah evaluasi dibekukan tidak ada retuning, sehingga hasil tetap merupakan bukti deskriptif untuk konfigurasi tetap ini.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–16; logs/phase3_model_selection_freeze.json; EXAMINER_QA_MASTER.md M62.

**IF EXAMINER PUSHES FURTHER**: Ini bukan benchmark pristine preregistered; kekuatan inferensi dan generalisasi tetap dibatasi.

**DO NOT SAY**: “Perbaikan kode membuat paparan historis hilang.”

**CONFIDENCE**: HIGH

## H21 — Mengapa XGBoost tidak memakai eval_set final test?

**SHORT ANSWER**: Memakai final test untuk early stopping akan membiarkan outcome evaluasi memengaruhi pelatihan atau seleksi. Fit final memakai n_estimators terpilih dan tidak memakai final-test eval_set.

**EVIDENCE**: CODE_WALKTHROUGH.md; LEAKAGE_CHECKLIST.md; logs/phase3_model_selection_freeze.json; EXAMINER_QA_MASTER.md M35.

**IF EXAMINER PUSHES FURTHER**: Penghapusan dependensi ini memperbaiki mekanisme kanonis; ia tidak menghapus fakta paparan hasil lama.

**DO NOT SAY**: “Test boleh mengatur early stopping karena bukan training loss.”

**CONFIDENCE**: HIGH

## H22 — Mengapa scaling neural tetapi bukan tree?

**SHORT ANSWER**: Neural memakai scaling fitur dan target sebagai transformasi numerik untuk optimasi, sedangkan tree menerima jendela mentah yang di-flatten. Keduanya tetap menerima informasi kanonis yang sama.

**EVIDENCE**: CODE_WALKTHROUGH.md; DEFENSE_SOURCE_OF_TRUTH.md §5,15; EXAMINER_QA_MASTER.md M40.

**IF EXAMINER PUSHES FURTHER**: Tidak ada ablation yang mengisolasi pengaruh scaling terhadap ranking; perbedaan preprocessing tidak boleh diubah menjadi klaim sebab tunggal.

**DO NOT SAY**: “Scaling memberi neural informasi tambahan.”

**CONFIDENCE**: HIGH

## H23 — Mengapa MinMaxScaler dapat menghasilkan test di luar [0,1]?

**SHORT ANSWER**: Scaler dipasang pada data masa lalu tanpa clipping, sehingga nilai masa depan dapat melampaui extrema training. Mengubah scaler memakai final test akan memasukkan informasi masa depan ke preprocessing.

**EVIDENCE**: CODE_WALKTHROUGH.md; EXPERIMENT_PROTOCOL.md; EXAMINER_QA_MASTER.md M42.

**IF EXAMINER PUSHES FURTHER**: Untuk seleksi scaler hanya melihat internal training; refit final melihat seluruh pre-test, bukan holdout.

**DO NOT SAY**: “Nilai di luar interval pasti bug yang harus diperbaiki memakai test.”

**CONFIDENCE**: HIGH

## H24 — Mengapa tidak update scaler selama test?

**SHORT ANSWER**: Model dan scaler final tetap selama holdout. Origin bergulir menerima observasi yang telah tersedia sampai hari t, tetapi tidak ada online retraining atau pembaruan scaler.

**EVIDENCE**: EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §14–15; EXAMINER_QA_MASTER.md M46.

**IF EXAMINER PUSHES FURTHER**: Ini prediksi H+1 pada banyak origin, bukan ramalan seluruh holdout dari satu origin tanpa observasi berikutnya.

**DO NOT SAY**: “Model belajar ulang setiap hari test.”

**CONFIDENCE**: HIGH

## H25 — Apakah overlapping windows menyebabkan leakage?

**SHORT ANSWER**: Overlap sendiri bukan otomatis leakage karena pada setiap origin hanya sejarah sampai t yang tersedia. Namun sampel time-series yang tumpang tindih saling bergantung, sehingga tidak boleh dianggap IID.

**EVIDENCE**: LEAKAGE_CHECKLIST.md; DEFENSE_SOURCE_OF_TRUTH.md §14–15; EXAMINER_QA_MASTER.md M23.

**IF EXAMINER PUSHES FURTHER**: Titik pemeriksaan adalah waktu ketersediaan informasi dan pemisahan seleksi, bukan sekadar kesamaan baris historis.

**DO NOT SAY**: “Overlap membuktikan semua 465 observasi independen.”

**CONFIDENCE**: HIGH

## H26 — TimeSeriesSplit gap=0 aman?

**SHORT ANSWER**: TimeSeriesSplit lima split dengan gap nol menjaga urutan training mendahului validation. Ia tidak menghilangkan dependensi antarsampel akibat jendela yang tumpang tindih.

**EVIDENCE**: results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §14–15; EXAMINER_QA_MASTER.md M24.

**IF EXAMINER PUSHES FURTHER**: Desain purged atau gapped dapat dipertimbangkan pada eksperimen lain; tidak dijalankan dan bukan jaminan independensi di sini.

**DO NOT SAY**: “Gap nol membuktikan tidak ada dependensi temporal.”

**CONFIDENCE**: HIGH

## H27 — Kenapa final test 20%?

**SHORT ANSWER**: Sampel dibagi secara kronologis, dengan 1856 sampel pre-test dan 465 final test. Rasio 80/20 adalah pilihan desain untuk pengembangan dan evaluasi, bukan rasio yang terbukti optimal.

**EVIDENCE**: results/run_manifest.json; EXPERIMENT_PROTOCOL.md; EXAMINER_QA_MASTER.md M21.

**IF EXAMINER PUSHES FURTHER**: Batas dihitung dari floor 0,8 kali 2321 sampel; shuffle final holdout akan merusak urutan simulasi informasi masa depan.

**DO NOT SAY**: “Dua puluh persen adalah batas optimal secara matematis.”

**CONFIDENCE**: HIGH

## H28 — Kenapa tidak cross-validation untuk LSTM?

**SHORT ANSWER**: Neural memakai satu pemisahan internal train/validation kronologis, sedangkan tree memakai TimeSeriesSplit lima split. Prosedur seleksi berbeda dan desain common nested temporal CV tidak digunakan.

**EVIDENCE**: EXPERIMENT_PROTOCOL.md; DEFENSE_SOURCE_OF_TRUTH.md §7,15; EXAMINER_QA_MASTER.md M44.

**IF EXAMINER PUSHES FURTHER**: Desain bersama yang lebih kuat dapat menjadi rencana lanjutan, tetapi tidak boleh disebut sudah dijalankan.

**DO NOT SAY**: “Semua model menjalani prosedur tuning identik.”

**CONFIDENCE**: HIGH

## H29 — Apakah persistence lebih tepat disebut model?

**SHORT ANSWER**: Dalam skripsi ini persistence diberi label REFERENCE BASELINE. Aturannya deterministik dan berfungsi memberi konteks bagi empat algoritma utama, bukan menambah keluarga model pada judul.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §6; results/metrics_final.csv; EXAMINER_QA_MASTER.md M47.

**IF EXAMINER PUSHES FURTHER**: Tabel dapat menampilkan baseline secara jelas tanpa mengubah daftar empat model utama.

**DO NOT SAY**: “Judul skripsi membandingkan lima algoritma utama.”

**CONFIDENCE**: HIGH

## H30 — Kalau persistence menang, kesimpulan judul Anda salah?

**SHORT ANSWER**: Tidak, judul menyatakan perbandingan empat model, bukan janji bahwa salah satunya akan mengalahkan setiap baseline. Persistence mengontekstualkan kekuatan praktis hasil dan menunjukkan bahwa terbaik di antara empat model belum cukup untuk deployment.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2; EXAMINER_QA_MASTER.md M08.

**IF EXAMINER PUSHES FURTHER**: Anggaran tuning berbeda dan satu seed utama membatasi generalisasi perbandingan keluarga.

**DO NOT SAY**: “Deep learning pasti lebih unggul daripada ensemble learning.”

**CONFIDENCE**: HIGH

## H31 — Ini cuma implementasi empat library. Mana kontribusi ilmiahnya?

**SHORT ANSWER**: Kontribusinya berupa perbandingan empiris dengan target H+1, informasi, dan tanggal evaluasi yang selaras. Pembanding persistence menunjukkan bahwa terbaik di antara empat model belum berarti lebih baik daripada aturan sederhana.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §18; results/metrics_final.csv; EXAMINER_QA_MASTER.md M05.

**IF EXAMINER PUSHES FURTHER**: Perbaikan leakage dan provenance adalah kontribusi engineering; temuan empiris dan batas interpretasinya adalah kontribusi penelitian.

**DO NOT SAY**: “Saya menemukan algoritma baru.”

**CONFIDENCE**: HIGH

## H32 — Judul bilang keluarga Deep Learning dan Ensemble Learning; bukankah hanya empat implementasi?

**SHORT ANSWER**: Empat model terpilih mewakili dua keluarga dalam studi ini. Eksperimen tidak mengisolasi efek kausal keluarga, sehingga kesimpulan saya berlaku pada implementasi dan konfigurasi yang diuji.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §15,18; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2; EXAMINER_QA_MASTER.md M08.

**IF EXAMINER PUSHES FURTHER**: Anggaran tuning berbeda dan satu seed utama membatasi generalisasi perbandingan keluarga.

**DO NOT SAY**: “Deep learning pasti lebih unggul daripada ensemble learning.”

**CONFIDENCE**: HIGH

## Serangan kontribusi: tiga panjang jawaban (perkiraan, belum diuji lewat rehearsal)

Kecepatan berbicara berbeda; durasi label adalah sasaran latihan dengan jeda, bukan waktu terukur.

**15 detik**: “Kontribusinya perbandingan empiris H+1 dengan target, informasi, dan tanggal yang sama. Persistence mengungkap batas empat model; penyelarasan pipeline adalah engineering, bukan algoritma baru.”

**45 detik**: “Benar, saya menggunakan library yang tersedia dan tidak mengklaim algoritma atau arsitektur baru. Kontribusi engineering adalah memperbaiki penyelarasan target dan jendela, memisahkan final test dari seleksi, dan membekukan bukti yang dapat diaudit. Kontribusi penelitian adalah perbandingan empiris empat implementasi pada kontrak H+1 yang sama serta penggunaan persistence sebagai acuan. Temuan pentingnya, GRU terbaik di antara empat model pada metrik level tetapi seluruhnya kalah dari baseline. Itu membatasi deployment dan menunjukkan mengapa ranking internal saja dapat menyesatkan.”

**2 menit**: “Kritik bahwa ini menggunakan empat library benar. Saya tidak membuat algoritma baru, dan saya tidak mengklaim teori atau arsitektur baru. Nilai yang dapat saya pertanggungjawabkan berada pada rancangan perbandingan dan hasil empirisnya. Pertama, target setiap model adalah Close pada hari perdagangan berikutnya. Forecast origin sesudah penutupan t dan jendela fitur t minus 59 sampai t dibuat sama, sehingga model tidak dibandingkan dengan makna temporal target yang berbeda. Kedua, tree menerima flatten jendela yang sama; posisi lag tetap ada, walaupun tidak memakai struktur recurrent. Ketiga, seleksi model di pipeline kanonis dibatasi ke pre-test, sedangkan final test berfungsi untuk evaluasi. Ini kontribusi engineering yang membuat hasil lebih dapat ditelusuri.

Kontribusi penelitiannya adalah apa yang terungkap ketika perbandingan itu diberi baseline yang jujur. GRU terbaik pada metrik level di antara empat model utama, namun persistence jauh lebih baik pada holdout yang sama. Karena itu saya tidak merekomendasikan empat model sebagai solusi superior untuk forecast level H+1. RF mempunyai DA tertinggi di antara empat model, tetapi angka arah tersebut juga bukan bukti profit. Batasnya tetap jelas: satu saham, satu periode, satu seed utama, anggaran tuning berbeda, pergeseran level besar, dan paparan hasil lama. Saya tidak menarik keunggulan universal keluarga, signifikansi, atau generalisasi deployment. Dengan batas tersebut, hasilnya masih dapat dibaca sebagai perbandingan empiris konfigurasi tetap yang menunjukkan pentingnya kontrak target dan baseline.”

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §3,5–9,14–19; CODE_WALKTHROUGH.md; results/metrics_final.csv; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.1–5.3. Ketiga skrip adalah versi lisan H31, bukan tiga temuan tambahan.

## Kebijakan “saya tidak tahu”

| Status | Respons lisan aman | Langkah bukti |
|---|---|---|
| NOT MEMORIZED | “Angka tepat learning rate tidak saya hafal dan saya tidak ingin menebak. Yang dapat saya pastikan adalah konfigurasinya beku dan tercatat; saya akan menunjuk nilainya.” | results/hyperparameters_final.json, objek model terkait; DEFENSE_NUMBER_SHEET.md. |
| OUT OF SCOPE | “Pertanyaan profit berada di luar evaluasi forecasting skripsi ini. Saya hanya dapat menjelaskan metrik prediksi; tidak ada backtest untuk menyimpulkan profit.” | DEFENSE_SOURCE_OF_TRUTH.md §19 dan EVALUATION.md; EVIDENCE LIMITED untuk profit. |
| NOT TESTED | “Ablation panjang jendela belum dilakukan. Karena itu saya tidak mengatakan 60 optimal; itu pilihan desain yang sama bagi seluruh model.” | Kontrak dan manifest; tidak ada hasil ablation. EVIDENCE LIMITED untuk klaim optimal. |
| NOT SUPPORTED BY EVIDENCE | “Bukti saya tidak menetapkan stock split sebagai penyebab tunggal error. Saya dapat menunjukkan tanggal split dan audit seri, tetapi semantik vendor belum sepenuhnya disertifikasi.” | logs/phase4_primary_sources.md dan DEFENSE_SOURCE_OF_TRUTH.md §17; EVIDENCE LIMITED untuk kausalitas. |

**Contoh parameter count**: Jangan menyamakan tidak hafal dengan angka yang sebenarnya belum diverifikasi. Katakan: “Angka parameter model terpilih belum saya verifikasi dalam paket bukti ini, jadi saya tidak menebak. Config dan bobot ada di results/models/lstm.keras; ringkasan model legacy tidak boleh saya gunakan sebagai pengganti.” EVIDENCE LIMITED. Audit konfigurasi/bobot adalah locator untuk pemeriksaan berikutnya, bukan parameter count yang sudah dibuktikan sekarang. Gunakan M28 bila diminta angka persis.

## Tujuh mode gaya pertanyaan penguji

Ini strategi komunikasi terhadap bentuk pertanyaan, bukan dugaan psikologi seseorang.

1. **Sering memotong**: Berikan kesimpulan satu kalimat dahulu, lalu tawarkan angka dan batasnya dalam kalimat berikut. Saat dipotong, jawab bagian baru secara langsung dan kembali ke satu batas utama.
2. **Meminta persamaan**: Tulis simbol dan definisinya, jelaskan satu operasi, lalu hubungkan ke data. Pada GRU gunakan gate tingkat tinggi dan akui batas kesetaraan varian; lihat WHITEBOARD W03.
3. **Menyerang setiap asumsi**: Bedakan pilihan desain, kondisi yang diverifikasi, dan asumsi yang tidak diuji. Jangan mengubah alasan konseptual menjadi bukti ablation.
4. **Meminta detail coding**: Sebut fungsi/tahap dan locator artefak. Jangan menebak parameter count; tunjukkan config terpilih dan status verifikasinya.
5. **Menekan statistik**: Tegaskan Path A deskriptif, tidak ada keputusan H0/H1, dan observasi temporal bukan IID. Besarnya selisih tidak menggantikan uji.
6. **Bertanya “mengapa bukan X?”**: Jelaskan kontrak empat model dan kebutuhan protokol lain tanpa merendahkan metode X. Katakan bila metode itu belum diuji.
7. **Memaksa ya/tidak**: Jawab ya/tidak dengan kelompok pembanding yang tepat: “Ya, kalah dari persistence pada metrik level holdout ini”; lalu satu kalimat batas. Untuk klaim majemuk, pisahkan bagian yang didukung dan bagian yang belum didukung.
