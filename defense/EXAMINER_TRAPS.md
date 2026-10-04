# Examiner Traps — Phase 7D

Kalimat TRAP merupakan klaim yang harus ditolak atau dibatasi, bukan pernyataan hasil penelitian. SAFE ANSWER adalah jawaban yang dilatih.

## T01

**TRAP**: Jadi Anda membuktikan GRU lebih baik daripada LSTM?

**WHY IT IS A TRAP**: Ranking deskriptif diubah menjadi keunggulan universal atau signifikan.

**SAFE ANSWER**: GRU lebih baik pada metrik level dalam konfigurasi dan holdout ini; tidak ada uji confirmatory atau bukti universal.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M53.

## T02

**TRAP**: R² GRU positif, berarti akurat dan siap pakai?

**WHY IT IS A TRAP**: Tanda R² tidak mengukur kelayakan deployment atau kemenangan baseline.

**SAFE ANSWER**: R² GRU sekitar 0,0867; persistence lebih baik pada metrik level dan belum ada validasi deployment.

**EVIDENCE**: results/metrics_final.csv; DEFENSE_NUMBER_SHEET.md; M53.

## T03

**TRAP**: RF DA 45% berarti profit 45%?

**WHY IT IS A TRAP**: Mengonversi kecocokan tanda menjadi hasil trading.

**SAFE ANSWER**: DA sekitar 45,376 persen adalah kecocokan tanda; tidak ada backtest yang membuktikan profit.

**EVIDENCE**: EVALUATION.md; DEFENSE_SOURCE_OF_TRUTH.md §11,19; M73. **EVIDENCE LIMITED**.

## T04

**TRAP**: Split kronologis berarti pasti tidak ada leakage?

**WHY IT IS A TRAP**: Mengganti audit lengkap dengan satu kondisi perlu.

**SAFE ANSWER**: Kronologi membantu, tetapi scaler, target, availability, dan seleksi tetap diaudit; paparan legacy juga diakui.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–15; LEAKAGE_CHECKLIST.md; M61.

## T05

**TRAP**: Persistence menang berarti EMH terbukti?

**WHY IT IS A TRAP**: Mengubah benchmark forecast menjadi uji teori pasar.

**SAFE ANSWER**: Tidak ada uji EMH; baseline hanya menunjukkan error level lebih kecil pada kontrak dan holdout ini.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; DEFENSE_SOURCE_OF_TRUTH.md §16,19; M60. **EVIDENCE LIMITED**.

## T06

**TRAP**: H1 boleh diterima karena gap RMSE sangat besar?

**WHY IT IS A TRAP**: Besarnya selisih menggantikan uji yang tidak dilakukan.

**SAFE ANSWER**: Tidak ada keputusan H0/H1; hasil tetap deskriptif meskipun perbedaan angka besar.

**EVIDENCE**: STATISTICAL_CLAIMS_DECISION.md; release/SKRIPSI_SIDANG_CANDIDATE.pdf §5.2–5.3; M66.

## T07

**TRAP**: Semua DA <50 berarti signifikan kalah dari random?

**WHY IT IS A TRAP**: Null 50% dan independensi diasumsikan tanpa dasar.

**SAFE ANSWER**: DA tiga arah dan null formal tidak ditetapkan; saya tidak menyebutnya signifikan kalah dari koin.

**EVIDENCE**: EVALUATION.md; DEFENSE_NUMBER_SHEET.md; STATISTICAL_CLAIMS_DECISION.md; M52.

## T08

**TRAP**: Hash sama berarti seluruh sains benar?

**WHY IT IS A TRAP**: Identitas file disamakan dengan validitas penelitian.

**SAFE ANSWER**: Hash membuktikan identitas artefak yang dibandingkan, bukan seluruh asumsi atau generalisasi ilmiah.

**EVIDENCE**: CODE_WALKTHROUGH.md; FILE_PROVENANCE.md; DEFENSE_SOURCE_OF_TRUTH.md §18; M07.

## T09

**TRAP**: Close_t adalah target, jadi leakage?

**WHY IT IS A TRAP**: Menyamakan informasi tersedia pada origin dengan target masa depan.

**SAFE ANSWER**: Close_t diketahui sesudah penutupan t; target adalah Close pada baris trading t+1, di luar window.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §3; M18.

## T10

**TRAP**: Target_Diff cocok boosting, jadi dipakai XGB?

**WHY IT IS A TRAP**: Menyamakan ide koreksi loss dengan definisi supervised label.

**SAFE ANSWER**: XGBoost memakai Close pada t+1; Target_Diff diagnostik dan tidak menjadi primary target.

**EVIDENCE**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 29, persamaan 2.19–2.20; CODE_WALKTHROUGH.md; M33.

## T11

**TRAP**: Flatten berarti kronologi sepenuhnya musnah?

**WHY IT IS A TRAP**: Struktur tensor disamakan dengan semua informasi lag.

**SAFE ANSWER**: Flatten menghapus bentuk tensor recurrent tetapi mempertahankan posisi lag pada kolom tetap.

**EVIDENCE**: CODE_WALKTHROUGH.md; results/run_manifest.json; M22.

## T12

**TRAP**: Panjang window 60 berarti seluruh raw history hanya 60?

**WHY IT IS A TRAP**: Melupakan indikator yang sudah merangkum sejarah lebih lama.

**SAFE ANSWER**: Window adalah 60 baris fitur; MA50 pada baris awal dapat memakai sejarah mentah sebelum window.

**EVIDENCE**: CODE_WALKTHROUGH.md; working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb feature engineering; M15.

## T13

**TRAP**: SEED 42 menjamin ranking stabil?

**WHY IT IS A TRAP**: Reproducibility disamakan dengan robustness dan determinisme hardware.

**SAFE ANSWER**: Seed membantu reproducibility best-effort; ranking lintas seed belum diuji.

**EVIDENCE**: results/environment.json; results/run_manifest.json; DEFENSE_SOURCE_OF_TRUTH.md §15; M63.

## T14

**TRAP**: Kalau scaling >1, fit ulang pada test saja?

**WHY IT IS A TRAP**: Menawarkan informasi masa depan untuk memperbaiki angka transformasi.

**SAFE ANSWER**: Nilai di luar interval expected saat extrema berubah; fit pada test akan melanggar isolasi preprocessing.

**EVIDENCE**: CODE_WALKTHROUGH.md; EXPERIMENT_PROTOCOL.md; M42.

## T15

**TRAP**: Tiga tabel tahun adalah tiga replikasi independen?

**WHY IT IS A TRAP**: Mengabaikan periode parsial dan dependensi satu holdout.

**SAFE ANSWER**: Jumlah observasi per tahun berbeda dan dua tahun parsial; tabel tahunan diagnostik, bukan replikasi IID.

**EVIDENCE**: results/phase4/metrics_by_year.csv; DEFENSE_NUMBER_SHEET.md; M48.

## T16

**TRAP**: RF punya feature subset sekali per tree?

**WHY IT IS A TRAP**: Menggeser lokasi randomisasi fitur.

**SAFE ANSWER**: Bootstrap per tree dan kandidat fitur acak per split; prediksi regresi dirata-rata.

**EVIDENCE**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 28–29, persamaan 2.18; logs/phase6r_diagram_validation.md; M37.

## T17

**TRAP**: GRU punya fewer parameters, pasti itulah sebab menang?

**WHY IT IS A TRAP**: Menggabungkan angka yang belum diverifikasi dengan kausalitas belum diuji.

**SAFE ANSWER**: Parameter count terpilih belum diverifikasi; ranking tidak mengisolasi sebab kompleksitas model.

**EVIDENCE**: results/hyperparameters_final.json; DEFENSE_SOURCE_OF_TRUTH.md §15; M31. **EVIDENCE LIMITED**.

## T18

**TRAP**: Hapus output lama agar test kembali blind?

**WHY IT IS A TRAP**: Membersihkan file disamakan dengan menghapus pengetahuan.

**SAFE ANSWER**: Riwayat exposure tetap ada; benchmark baru membutuhkan data atau periode evaluasi yang belum dipakai.

**EVIDENCE**: DEFENSE_SOURCE_OF_TRUTH.md §14–16,19; LEAKAGE_CHECKLIST.md; M80.

## T19

**TRAP**: Return pasti mengalahkan persistence, setuju?

**WHY IT IS A TRAP**: Meminta hasil dari eksperimen yang belum dilakukan.

**SAFE ANSWER**: Return belum diuji pada paket ini dan merupakan kontrak target lain; saya tidak menjanjikan perbaikannya.

**EVIDENCE**: RESEARCH_CONTRACT.md; DEFENSE_SOURCE_OF_TRUTH.md §19; M79. **EVIDENCE LIMITED**.

## T20

**TRAP**: Diagram atau rumus GRU membuktikan Keras persis sama?

**WHY IT IS A TRAP**: Persamaan tingkat teori menutupi perbedaan varian reset/update.

**SAFE ANSWER**: Gate tingkat tinggi dapat dijelaskan; exact mapping formula ke reset_after=True tidak disertifikasi di sini.

**EVIDENCE**: release/SKRIPSI_SIDANG_CANDIDATE.pdf halaman fisik 26–27; results/models/gru.keras config.json; M29. **EVIDENCE LIMITED**.
