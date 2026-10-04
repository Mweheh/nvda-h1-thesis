# Dua puluh pertanyaan berisiko tinggi

Pilihan berdasarkan risiko overclaim dan kelemahan yang tercatat, bukan frekuensi empiris pertanyaan penguji. Jawaban lisan menargetkan 15–30 detik pada sekitar120 kata/menit plus jeda, belum diuji rehearsal. ID H/M menunjuk bank di folder 04_QA; sumber numerik pada ../06_EVIDENCE/DEFENSE_NUMBER_SHEET.md dan CSV di ../07_DEMO_FALLBACK.

## P01 — Persistence beats all models

Ya, keempat model kalah dari persistence pada metrik level holdout ini. GRU terbaik hanya di antara empat model utama; hasil perbandingan tetap penting, tetapi tidak membuktikan kegunaan deployment atau kemenangan atas baseline.

Sumber jawaban: H01; M55 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P02 — Negative R²

R² negatif berarti squared error lebih besar daripada acuan konstanta rata-rata actual pada sampel evaluasi. Itu acuan matematis, bukan forecast deployable yang diketahui saat origin, dan bukan bukti bahwa algoritma selalu buruk.

Sumber jawaban: H03; M51 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P03 — DA below 50%

DA empat model memang di bawah 50%, dengan kecocokan tanda tiga arah. Null formal 50% tidak ditetapkan dan tidak ada uji confirmatory; saya hanya melaporkan angka deskriptif, bukan kekalahan signifikan dari tebakan koin.

Sumber jawaban: H04; M52 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P04 — Train/test level shift

Pergeseran level besar: pre-test target maksimum≈33,32 dan test≈135,58, dengan 317/465 target test di atas pre-max. Chronological holdout mempertahankan kondisi historis; resplit setelah melihat future mengontaminasi evaluasi. Hasil dibatasi pada rezim ini.

Sumber jawaban: H06; M12 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P05 — Stock split

Seri konsisten dengan riwayat split-adjusted dan peristiwa NVIDIA terdokumentasi. Namun semantik vendor belum sepenuhnya disertifikasi, sehingga saya tidak menyatakan split sebagai penyebab tunggal lonjakan atau error; provenance dan attribution itu EVIDENCE LIMITED.

Sumber jawaban: H07; M11 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P06 — Leakage and previously exposed test

Seleksi pipeline kanonis tidak memakai final test untuk tuning, validation, stopping, atau scaler fitting. Keluaran legacy/baseline sebelumnya pernah terekspos, sehingga saya tidak mengklaim benchmark baru sepenuhnya blind; tidak ada retuning setelah hasil dibekukan.

Sumber jawaban: H19–H20; M61–M62 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P07 — Close_t leakage

Close_t sah karena forecast diterbitkan sesudah trading hari t ditutup. Target adalah Close pada baris perdagangan t+1 di luar input; jika origin sebelum penutupan, kontraknya berubah dan legalitas input harus diaudit ulang.

Sumber jawaban: H09; M18 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P08 — Fairness of comparison

Target, origin, window 60×25, actual, dan tanggal final test sama. Preprocessing, inductive bias, dan budget berbeda, dengan robustness hanya satu seed utama; ini perbandingan deskriptif implementasi, bukan eksperimen kausal keluarga model.

Sumber jawaban: H14; M08 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P09 — Flattening

Tree menerima flatten dari window 60×25 yang sama menjadi 1500 kolom, bukan current row saja. Bentuk tensor recurrent hilang, tetapi lag position tetap pada kolom terpisah; mengatakan semua chronology hancur terlalu jauh.

Sumber jawaban: H13; M22 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P10 — Unequal tuning budgets

Anggaran aktual 8 trial per neural,25 kandidat XGBoost, dan 20 Random Forest memang tidak setara. Saya mengakui batas desain praktis itu; jumlah trial tidak diperlakukan sama dan hasil tidak menetapkan superioritas kausal keluarga.

Sumber jawaban: H15; M41 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P11 — One seed

Seed 42 dipakai bersama untuk reproducibility best-effort. Robustness lintas seed belum diuji, sehingga saya tidak menyebut ranking stabil di semua inisialisasi ataupun determinisme bitwise lintas hardware; multi-seed adalah rencana penelitian lain.

Sumber jawaban: H16; M63 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P12 — No statistical test

Penelitian memakai Path A deskriptif tanpa keputusan confirmatory menerima H1 atau menolak H0. DM tidak prespecified; tambahan uji setelah hasil akan bersifat post-hoc, bukan konfirmasi terencana. Selisih metrik besar tidak menggantikan uji.

Sumber jawaban: H17–H18; M65–M66 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P13 — Research contribution

Tidak ada algoritma atau teori baru. Engineering menyelaraskan target, informasi, evaluator, dan provenance; kontribusi penelitian berupa perbandingan empiris serta temuan bahwa terbaik di antara model kompleks belum berarti mengalahkan persistence pada kontrak H+1.

Sumber jawaban: H31; M05–M07 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P14 — Title and family comparison

Empat implementasi dipilih dari keluarga recurrent dan ensemble pohon, tetapi efek kausal keluarga tidak diisolasi. Judul menyatakan perbandingan, bukan janji mengalahkan semua baseline; kesimpulan dibatasi pada model, konfigurasi, dan holdout yang diuji.

Sumber jawaban: H30–H32; M08 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P15 — Why H+1?

H+1 dipilih dalam kontrak sebagai penutupan pada hari perdagangan berikutnya, sehingga label dan waktu informasi jelas. Horizon ini belum dibandingkan dengan horizon lain, jadi saya tidak menyatakan satu hari paling optimal atau paling menguntungkan.

Sumber jawaban: M02; M17 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P16 — Why 60 days?

Enam puluh baris adalah pilihan desain beku, bukan hasil optimasi window length. Semua model menerima window itu, tetapi indikator dapat merangkum sejarah mentah lebih tua. Tidak ada ablation yang membuktikan 60 optimal.

Sumber jawaban: H10; M04–M15 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P17 — Why 25 features?

Dua puluh lima fitur kanonis merangkum OHLCV, indikator teknikal, volume, return, volatilitas, range, dan lag. Setnya sama untuk semua model; tidak ada feature ablation yang membuktikan setiap fitur perlu atau menyebabkan hasil lebih baik.

Sumber jawaban: H11; M13–M14 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P18 — Overlapping windows

Overlap tidak otomatis leakage bila input tersedia hanya sampai origin t dan label berada pada trading berikutnya. Namun sampel saling bergantung; TSS gap 0 mempertahankan kronologi tetapi tidak membuktikan IID atau menghapus dependensi.

Sumber jawaban: H25–H26; M23–M24 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P19 — Why persistence baseline?

Persistence adalah REFERENCE BASELINE yang memprediksi Close_(t+1)=Close_t, informasi legal pada origin. Ia memberi konteks apakah kompleksitas model mengalahkan aturan sederhana, bukan menjadi algoritma kelima pada judul. DA rendahnya sesuai predicted change nol.

Sumber jawaban: H29; M47–M58 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.

## P20 — Investment usefulness

DA adalah kecocokan tanda, bukan persentase profit. Belum ada backtest biaya transaksi, slippage, posisi, atau risiko, dan empat model kalah baseline pada level; rekomendasi investasi atau deployment tidak didukung. Kegunaan trading adalah EVIDENCE LIMITED.

Sumber jawaban: M73–M74 pada EXAMINER_QA_HARD.md / EXAMINER_QA_MASTER.md.
