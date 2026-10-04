# Mulai di sini — paket sidang offline

Jika hanya punya 30 detik, buka berkas berikut dalam urutan ini:

1. [Presentasi PPTX](02_PRESENTATION/SKRIPSI_DEFENSE_FINAL.pptx).
2. Siapkan [PDF presentasi](02_PRESENTATION/SKRIPSI_DEFENSE_FINAL.pdf); **jika PowerPoint gagal, langsung gunakan PDF**. Ada 13 slide utama dan 8 backup.
3. Buka [pegangan satu halaman](03_PRESENTER/PRESENTER_ONE_PAGE.md).
4. Siapkan [20 pertanyaan berisiko tinggi](04_QA/TOP_20_EXAMINER_QUESTIONS.md).
5. Siapkan [tesis PDF 62 halaman](01_THESIS/SKRIPSI_SIDANG_CANDIDATE.pdf).
6. **Jangan mulai training, tuning, Run All, atau troubleshooting Colab saat sidang.**
7. Bila angka dipertanyakan, buka [ringkasan hasil beku](07_DEMO_FALLBACK/DEMO_RESULTS_SUMMARY.md), CSV/JSON di folder yang sama, dan [kode teks read-only](05_CODE_WALKTHROUGH/NOTEBOOK_CODE_READONLY.txt).

Markdown/TXT dapat dibaca di editor teks lokal; CSV di spreadsheet/editor teks, JSON sebagai teks. Notebook dan Python tidak diperlukan untuk alur utama. Semua tautan utama di atas menunjuk file dalam folder paket. Keterangan sumber di salinan dokumen lama memakai path repository; gunakan CODE_DEFENSE_MAP dan DEMO_RESULTS_SUMMARY untuk locator paket lokal. Halaman PDF presentasi sama dengan nomor slide.

Peta folder: 01_THESIS release beku;02_PRESENTATION PPTX/PDF;03_PRESENTER skrip/cue/rehearsal/checklist;04_QA drill;05_CODE_WALKTHROUGH map dan kode;06_EVIDENCE angka/kontrak/readiness;07_DEMO_FALLBACK frozen CSV/JSON/notebook;08_ADMIN SOP dan tindakan yang belum diverifikasi.

Baca [readiness enam kategori](06_EVIDENCE/FINAL_SIDANG_READINESS.md). Technical package PASS tidak berarti izin/jadwal sidang disetujui, latihan sudah dilakukan, atau laptop/proyektor/USB sudah diuji. Latih dahulu; cocokkan administrasi dengan pembimbing/admin. USB dan Drive tidak ditandai selesai oleh pembuatan folder ini.

Untuk berpindah laptop, salin **seluruh sidang_package**, bukan hanya PPTX. PACKAGE_MANIFEST.json mencatat ukuran/hash/provenance seluruh payload; hash manifest itu sendiri tercatat eksternal pada QA/final report untuk menghindari self-hash melingkar. Source checkpoint adalah Phase 7D; paket disimpan oleh commit Phase 7E berikutnya. Paket adalah pegangan sidang, bukan backup seluruh project/model runtime. Jangan mengganti artefak dengan versi yang sekadar tampak lebih baru.

Kebijakan .gitattributes lokal paket menonaktifkan normalisasi line endings: checksum salinan tetap sama saat disimpan/diambil melalui Git. Dokumen hasil copy mempertahankan locator repository asal; bila locator lama tidak cocok di paket, gunakan peta folder di atas. Rencana latihan/checklist di03_PRESENTER, bank pertanyaan di04_QA, dan SOP/tindakan admin di08_ADMIN.
