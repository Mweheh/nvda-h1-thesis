# Phase 7A — jawaban sidang berbasis bukti

Gunakan [DEFENSE_SOURCE_OF_TRUTH.md](DEFENSE_SOURCE_OF_TRUTH.md) sebagai acuan tunggal dan [DEFENSE_NUMBER_SHEET.md](DEFENSE_NUMBER_SHEET.md) untuk angka. Otoritas naskah: release/SKRIPSI_SIDANG_CANDIDATE.docx/PDF pada checkpoint Phase 6R `21dc29fa8e7128ccfeb062bc39b0ba2ce7f3f5d6`. Jawaban di bawah langsung, lalu bukti dan batasnya. Ini persiapan sidang, bukan sertifikasi administratif atau Phase 7B.

## 1. Mengapa memilih NVDA?

**Jawaban:** NVDA menjadi satu studi kasus historis dengan dataset lokal yang tersedia untuk perbandingan empat implementasi.

**Bukti:** Naskah §1.1/1.5, §3.2; results/run_manifest.json.

**Batas:** Bukan sampel representatif seluruh pasar; penelitian tidak mengisolasi penyebab ekonomi pergerakan harga.

## 2. Mengapa H+1?

**Jawaban:** H+1 menetapkan pertanyaan yang jelas: harga penutupan baris perdagangan berikutnya setelah origin t ditutup.

**Bukti:** Naskah §1.2/3.1; kontrak target pada manifest.

**Batas:** Tidak ada eksperimen horizon lain atau bukti H+1 optimal; hari perdagangan tidak selalu hari kalender.

## 3. Mengapa window 60 hari?

**Jawaban:** 60 baris fitur adalah desain kanonis yang dibekukan agar seluruh model mendapat window yang sama.

**Bukti:** Naskah §3.3–3.4; SEQ_LEN=60 pada notebook sel 13.

**Batas:** Tidak diuji terhadap panjang lain. Indikator pada baris awal dapat memakai riwayat mentah sebelum t-59; bukan batas semua lookback tepat 60 hari.

## 4. Mengapa 25 fitur?

**Jawaban:** 25 kolom merupakan set kanonis yang sama: OHLCV, indikator teknikal, return/volatilitas/range, dan lag.

**Bukti:** Naskah Tabel 3.2; feature_columns dalam manifest/hyperparameters_final.json.

**Batas:** Tidak ada ablation atau bukti semua fitur diperlukan/optimal; tanggal dan target bukan fitur.

## 5. Kenapa LSTM dan GRU?

**Jawaban:** Keduanya menyediakan implementasi recurrent untuk memproses window berurutan; mekanisme gate berbeda menjadi konteks perbandingan.

**Bukti:** Naskah §2.1.4–2.1.5/2.1.11; tensor pada §3.4.

**Batas:** Pemilihan tidak menjamin menang, menangkap semua dependensi, atau membuktikan satu mekanisme penyebab hasil.

## 6. Kenapa XGBoost dan Random Forest?

**Jawaban:** XGBoost mewakili boosting pohon, Random Forest ensemble bagging dengan randomisasi fitur; keduanya dibandingkan pada informasi yang sama.

**Bukti:** Naskah §2.1.6–2.1.8/2.1.11, §3.7.

**Batas:** Hasil kedua implementasi tidak mewakili semua ensemble atau seluruh konfigurasi keluarga.

## 7. Apakah perbandingan ini adil?

**Jawaban:** Adil dalam target, origin, 60×25 informasi, 465 tanggal/aktual test dan evaluator bersama.

**Bukti:** Naskah §3.4–3.8; manifest/predictions_final.csv.

**Batas:** Bias induktif, scaling sesuai keluarga, anggaran 8/8 trial DL versus 25/20 kandidat pohon, satu seed dan tanpa ablation tidak dikendalikan; bukan isolasi kausal keluarga.

## 8. Kenapa tree input di-flatten?

**Jawaban:** API regresor pohon menerima matriks 2D; window yang sama diubah bentuk menjadi 1500 kolom posisi lag-fitur.

**Bukti:** Naskah §3.4/Tabel 3.3; notebook sel 13–14.

**Batas:** Hanya representasi berbeda; tidak menambah informasi atau memakai satu baris 25 fitur saja.

## 9. Apakah flattening menghilangkan time series?

**Jawaban:** Dimensi recurrent yang eksplisit hilang, tetapi urutan lag tetap terkode dalam posisi kolom tertua hingga terbaru.

**Bukti:** Naskah §3.4/4.7; FLAT_FEATURE_COLS pada notebook sel 13.

**Batas:** Pohon tidak memproses recurrence seperti LSTM/GRU; hasil ini tidak membuktikan flattening sebagai sebab galat.

## 10. Mengapa memakai scaling hanya pada neural network?

**Jawaban:** Scaling fitur/target menyediakan transformasi numerik untuk optimisasi jaringan; pohon memakai window mentah.

**Bukti:** Naskah §3.6; notebook prepare_final_dl_data dan sel 42/50.

**Batas:** Scaling bukan informasi tambahan; tidak ada ablation untuk mengukur efek kausalnya pada ranking.

## 11. Apakah terjadi data leakage?

**Jawaban:** Pemeriksaan pipeline kanonis mendukung target di luar window dan final test tidak digunakan untuk seleksi atau stopping.

**Bukti:** Naskah §3.3–3.7; logs/phase3_model_selection_freeze.json dan phase3_local_final_verification.json.

**Batas:** Bukan klaim bersih dalam semua sejarah: legacy/persistence sudah terlihat. Semantik vendor/point-in-time juga belum tersertifikasi.

## 12. Mengapa tidak random split?

**Jawaban:** Urutan kronologis menilai forecast terhadap periode yang lebih akhir tanpa memilih training dari masa depan secara acak.

**Bukti:** Naskah §3.5; target train berakhir 2022-10-20 dan test mulai 2022-10-21.

**Batas:** Rolling windows overlap dan error dapat bergantung; chronological split tidak menjadikan observasi independen.

## 13. Mengapa persistence jauh lebih baik?

**Jawaban:** Close_t sering dekat dengan Close_(t+1) untuk level H+1, dan hasil beku menunjukkan error baseline jauh lebih kecil.

**Bukti:** Naskah §4.4/Tabel 4.4; baseline_metrics.csv.

**Batas:** Tidak menyimpulkan efisiensi pasar atau manfaat investasi; DA persistence berbeda karena perubahan prediksinya nol.

## 14. Kalau persistence lebih baik, apa gunanya empat model?

**Jawaban:** Perbandingan menguji apakah implementasi yang lebih kompleks memberi peningkatan; hasil negatif terhadap baseline tetap jawaban penelitian yang perlu dilaporkan.

**Bukti:** Naskah pertanyaan §1.2 dan hasil §4.3–4.4/5.1.

**Batas:** Empat model belum menunjukkan manfaat tambahan untuk level harga pada holdout ini; kompleksitas bukan bukti kegunaan.

## 15. Mengapa GRU disebut terbaik pada metrik level?

**Jawaban:** GRU memiliki RMSE/MAE/MAPE terendah dan R² tertinggi pada agregat empat model utama.

**Bukti:** Naskah Tabel 4.3/§5.1; metrics_final.csv; angka di DEFENSE_NUMBER_SHEET.md.

**Batas:** Dibatasi implementasi/periode tersebut; persistence lebih baik pada level dan RF lebih baik pada DA.

## 16. Kenapa RF punya DA tertinggi tetapi error level buruk?

**Jawaban:** DA menghitung kecocokan tanda terhadap Close_t, sedangkan error level menghitung besar jarak terhadap aktual; tanda benar tidak mensyaratkan jarak kecil.

**Bukti:** Naskah §3.8/4.3; RF 211 tanda benar dari 465, DA 45.376344086021504%.

**Batas:** Tidak berarti RF bermanfaat untuk transaksi atau unggul secara statistik; tanda dan besaran berbeda.

## 17. Apa arti R² negatif?

**Jawaban:** SSE model lebih besar daripada SST terhadap mean aktual periode evaluasi: R² = 1 − SSE/SST.

**Bukti:** Naskah §2.1.10/4.3; EVALUATION.md dan metrics_final.csv.

**Batas:** Mean aktual test adalah comparator matematis, bukan forecast yang diketahui sebelumnya; bukan vonis universal algoritma.

## 18. Mengapa DA semua model <50%?

**Jawaban:** Model utama hanya cocok pada 204/208/207/211 dari 465 tanda; underprediction juga terlihat pada diagnostik.

**Bukti:** predictions_final.csv; naskah §4.3/4.5/4.7.

**Batas:** Penyebab tunggal tidak diuji. Aktual 260 naik/204 turun/1 tetap, jadi 50% bukan benchmark chance yang terjustifikasi; tidak menyimpulkan signifikan lebih buruk dari acak.

## 19. Mengapa persistence DA hampir nol?

**Jawaban:** Ia selalu memprediksi perubahan nol, dan hanya satu aktual memiliki perubahan nol: 100×1/465 = 0.21505376344086022%.

**Bukti:** Naskah §3.8/4.4; baseline_metrics.csv dan predictions_final.csv.

**Batas:** Tie nol dihitung eksplisit. DA hampir nol tidak membatalkan rendahnya error level.

## 20. Apakah hasilnya statistically significant?

**Jawaban:** Tidak ada bukti signifikansi inferensial; hasil dilaporkan sebagai DESCRIPTIVE PATH A.

**Bukti:** Naskah §1.7/4.7/5.2; STATISTICAL_CLAIMS_DECISION.md.

**Batas:** Tidak menerima H1, menolak H0, ataupun menyimpulkan H0 benar dari ketiadaan uji.

## 21. Mengapa tidak memakai Diebold-Mariano test?

**Jawaban:** Uji konfirmatori, pasangan/loss, penanganan dependensi serial dan banyak perbandingan tidak dipraspesifikasi; penelitian memilih batas deskriptif.

**Bukti:** Naskah §4.7/5.3; STATISTICAL_CLAIMS_DECISION.md.

**Batas:** DM bukan mustahil atau tidak berguna. Uji pada hasil yang sudah terlihat harus dilabeli exploratory/supplementary; tidak dijalankan pada fase ini.

## 22. Apakah penelitian membuktikan deep learning lebih baik?

**Jawaban:** Tidak. Dua jaringan memiliki level error agregat lebih rendah daripada dua pohon pada periode ini, tetapi itu pengamatan implementasi.

**Bukti:** Naskah §4.3/4.6–4.7/5.2; metrics_final.csv dan metrics_by_year.csv.

**Batas:** Pohon lebih baik pada segmen pendek 2022; budget tidak setara, satu seed, tanpa ablation; tidak ada bukti kausal/universal keluarga.

## 23. Apakah model bisa digunakan untuk investasi?

**Jawaban:** Penelitian ini tidak membuktikan kelayakan investasi atau keuntungan perdagangan.

**Bukti:** Naskah §1.1/5.2: tidak ada backtest, biaya transaksi, risiko dan strategi eksekusi.

**Batas:** Price error/DA saja tidak cukup untuk menjawab utility investasi.

## 24. Apa novelty / contribution penelitian?

**Jawaban:** Kontribusinya perbandingan deskriptif dengan kontrak H+1, informasi bersama, holdout kronologis, isolasi seleksi dan persistence pada studi kasus NVDA.

**Bukti:** Naskah §1.1–1.4/3/5.1; manifest dan provenance.

**Batas:** Tidak mengusulkan algoritma baru atau mengklaim studi pertama. Alignment/hash/export adalah kontribusi implementasi rekayasa, terpisah dari kontribusi penelitian.

## 25. Apa kelemahan metodologi terbesar?

**Jawaban:** Generalisasi dan sebab ranking belum dapat dipastikan: satu equity/periode/seed, budget tidak setara dan tanpa ablation; holdout juga memiliki paparan historis.

**Bukti:** Naskah §5.2; SCIENTIFIC_AUDIT.md.

**Batas:** Tidak ada satu faktor yang diuji sebagai penyebab terbesar; semua batas tersebut perlu diakui bersama vendor semantics dan absennya uji formal.

## 26. Kenapa hanya satu seed?

**Jawaban:** Eksekusi beku menetapkan satu seed utama, SEED=42, untuk menjaga konfigurasi dan jejak reproduksi.

**Bukti:** Naskah §3.8/5.2; environment.json.

**Batas:** Variasi antar-seed tidak diestimasi; seed tidak menjamin bitwise lintas hardware atau ketahanan ranking. Multi-seed adalah rencana studi berikutnya.

## 27. Kenapa tuning budget tidak sama?

**Jawaban:** Protokol mempertahankan ruang/anggaran masing-masing implementasi: 8 trial per jaringan, 25 kandidat XGB, 20 RF.

**Bukti:** Naskah §3.6–3.7; hyperparameters_final.json.

**Batas:** Bukan perbandingan biaya/anggaran setara; satu trial DL dan satu kandidat CV juga tidak memiliki biaya yang otomatis setara. Tidak mengarang alasan optimalisasi budget.

## 28. Mengapa test price level jauh lebih tinggi?

**Jawaban:** Urutan periode test memiliki aktual maksimum 135.5800018310547 versus pre-test 33.32164764404297; 317 test targets di atas maksimum pre-test.

**Bukti:** Naskah §4.1/4.7; data_split_audit.json.

**Batas:** Ini pengamatan perubahan level historis; penyebab ekonomi, arsitektur, scaling atau extrapolation tidak diisolasi.

## 29. Bagaimana stock split ditangani?

**Jawaban:** Eksperimen memakai Close sumber apa adanya; audit mencocokkan peristiwa 4:1 (2021-07-20) dan 10:1 (2024-06-10), tanpa adjustment ulang.

**Bukti:** Naskah §4.1/5.2; data_split_audit.json dan FAQ NVIDIA yang sudah diaudit.

**Batas:** Seri konsisten dengan historical split adjustment; vendor/dividend/volume/point-in-time belum tersertifikasi lengkap. Jangan menyamakan semua harga historis dengan harga raw saat itu.

## 30. Mengapa Target_Diff ada tetapi bukan target?

**Jawaban:** Target_Diff = Target_Close − Close tetap sebagai variabel diagnostik; semua supervised target utama adalah Close_(t+1).

**Bukti:** Naskah §3.1/5.1; notebook sel 12–15/42/50.

**Batas:** Keberadaannya tidak berarti model memprediksi return/difference; difference-target tidak diuji sebagai ablation.

## 31. Mengapa final test 465?

**Jawaban:** Sampel lengkap 2380−60+1=2321; pre-test floor(0.80×2321)=1856; sisa 2321−1856=465.

**Bukti:** Naskah Tabel 3.1/3.4; run_manifest.json.

**Batas:** 20% akibat pembulatan jumlah sampel; bukan 20% baris mentah, bukan jumlah dari output lama.

## 32. Bagaimana scaler mencegah leakage?

**Jawaban:** Saat seleksi, scaler fit pada 1670 internal-training samples; validation hanya transform. Setelah HP/durasi beku, scaler baru fit 1856 pre-test; test hanya transform.

**Bukti:** Naskah §3.6; notebook sel 14/23/33; selection freeze.

**Batas:** Bukan scaler sendiri yang menjamin bebas leakage: pemilihan data fit yang menjaga isolasi. Test dapat di luar [0,1] karena tidak di-clip; belum ada sertifikasi vendor point-in-time.

## 33. Mengapa XGBoost/RF tidak di-scale?

**Jawaban:** Implementasi pohon memakai nilai mentah kanonis; pemisahan fitur oleh pohon tidak membutuhkan MinMax seperti transformasi numerik jaringan dalam protokol ini.

**Bukti:** Naskah §3.6–3.7; notebook X_train_flat pada sel 42/50.

**Batas:** Tidak mengklaim seluruh transformasi selalu tidak berpengaruh atau bahwa tanpa scaling menyebabkan hasil tertentu; tidak ada ablation.

## 34. Apa perbedaan prediction horizon dan target?

**Jawaban:** Target adalah variabel yang diprediksi, Close_(t+1); horizon adalah jarak origin ke tanggal target, satu baris perdagangan H+1.

**Bukti:** Naskah §3.1; forecast_origin_date/target_date pada predictions_final.csv.

**Batas:** H+1 tidak identik satu hari kalender; window 60 adalah panjang input, bukan horizon 60.

## 35. Kalau penelitian diulang, apa yang akan diperbaiki?

**Jawaban:** Studi baru dapat menetapkan holdout baru sebelum melihat hasil, memverifikasi vendor semantics, membandingkan budget, beberapa seed/equity/horizon dan ablation terencana, dengan persistence tetap.

**Bukti:** Naskah §5.3; STATISTICAL_CLAIMS_DECISION.md.

**Batas:** Jika inferensi/utility dibutuhkan, praspesifikasikan uji dependensi-aware atau strategi/biaya. Ini usulan prospektif, bukan retuning terhadap final test yang sudah terlihat.

---

# Arsip pertanyaan checkpoint terdahulu

Bagian berikut dipertahankan utuh sebagai rekaman menurut tanggal/fasenya. Pernyataan lama tentang fase belum dimulai, jumlah referensi atau belum adanya rilis bukan status sekarang; jawaban Phase 7A di atas berlaku.

<!-- PHASE6R CURRENT -->
# Phase 6R current manuscript checkpoint — technical PASS

Use working/SKRIPSI_MASTER_NUMBERED_WORKING.docx or its exact release/SKRIPSI_SIDANG_CANDIDATE.docx/PDF copies. Word/PDF and complete visual QA are 62/62. All six local defects are resolved; all four methodology diagrams have verified content and credits, and all eight frozen result figures are preserved. The final bibliography has 28 entries (26 retained audit identities plus the two methodology implementation sources). Earlier rendering failures, missing illustrations and 26-entry counts below are historical. No reference research or scientific experiment was rerun for final closure.

The manuscript still reports descriptive frozen results and documented evidence limits. Technical release does not establish administrative sidang readiness or supervisor approval of five chapters, inherited headings/spacing or software-product applicability. See FINAL_MANUSCRIPT_QA_RECOVERY.md and ADMIN_READINESS_CHECKLIST.md. Phase 7 has not started.
<!-- END PHASE6R CURRENT -->

## Historical checkpoint records (superseded by current state above)

# Evidence-grounded manuscript questions — Phase 5

This is a claim-defense aid, not a completed defense presentation or sidang-readiness claim.

| Question | Answer and manuscript location |
|---|---|
| What is predicted and when? | Close_(t+1), next trading row, after close at t;3.1. |
| Is Close_t leakage? | Available after close; target next row stays outside60×25 window;3.1/3.4. |
| Are all models comparable? | Same targets/dates/windows; raw1500 tree inputs versus scaled sequences; budgets unequal;3.4/3.7/5.2. |
| Is Target_Diff trained? | No, diagnostic only;3.1. |
| Is test used for stopping? | No. Internal1670/186 and pretest1856 support selection/refit;3.5–3.7. |
| Which model wins? | No single composite winner. GRU leads aggregate primary level errors/R2; RF leads DA;4.3/5.1. |
| Why does persistence matter? | Stronger level metrics; predicts zero change, matching only one actual unchanged date;4.4. |
| Does flattening destroy time? | Removes explicit recurrent dimension; fixed lag positions remain columns;3.4. |
| Is H1 accepted? | No inferential test. Descriptive Path A; faculty hypothesis-heading format needs supervisor review;1.7/4.7. |
| Are failures caused by split or trees? | No causal isolation. Range/bias observations only;4.1/4.7. |
| Is stock price above800? | Not on evaluated source scale:Close max135.5800018310547;4.1. Vendor semantics qualified. |
| Are year comparisons equal replications? | No:49/250/166 dates, unequal coverage;4.6. |
| Can these models support profitable trading? | Not tested; no cost/risk/strategy analysis;1.1/5.2. |
| Is holdout fully blind? | No; legacy/persistence exposure is disclosed;3.5/5.2. |

- Supervisor review: whether the faculty requires an H0/H1 heading rather than descriptive working suppositions. No inferential acceptance is claimed under either format.
- Full bibliography verification, inherited citation identities/duplicates, formatting/SOP, administrative completion and submission/defense preparation remain later work.
- Vendor/dividend/volume/point-in-time adjustment semantics and exchange-calendar completeness remain unverified; split consistency is qualified.
- One equity/period/H+1/seed, unequal search budgets, overlapping windows and legacy exposure limit generalization. No formal confirmatory significance test or trading-profit evaluation.
- Page-number/TOC aesthetics remain dependent on the Word environment and faculty formatting requirements. Scientific synchronization does not establish sidang readiness.
- Phase 6 NOT STARTED.

## Historical Phase 6 questions and answers

- Are references verified? All 44 original entries are classified with old/new metadata and primary evidence. Twenty-six used entries remain, including two official NVIDIA FAQs. Three unidentified unused entries remain in the audit, without supporting manuscript claims.
- Does He (2018) establish stock-forecasting superiority? No. It concerns institutional research. Liu (2024) concerns POY; Oktaviani (2025) concerns NVDA, LSTM, RF, and KernelSHAP by title, but its full text was inaccessible.
- Are Oliver Muncharaz’s percentages NVDA evidence? No. The verified source compares LSTM, ETS, and ARIMA on S&P 500 stocks under a different design.
- Does the local guide demand H0/H1 acceptance? No explicit formal-heading mandate was found. No statistical test was conducted; descriptive Path A remains.
- Is the five-chapter structure approved? UNKNOWN. The user explicitly left supervisor approval unresolved. Also confirm whether the canonical notebook satisfies the software-product requirement and which signatory version applies.
- Is administrative sidang readiness established? No: 0 proven complete, 11 blank templates with unknown status, 29 user-action requirements, and 9 provisionally deferred requirements.
- Is there a final release? No. Word rendering, field refresh, and all-page visual review remain blocked. PHASE 6 FAIL; layout is uncertified and no PASS commit exists. The old Phase 5 count of 56 pages is not current proof.
