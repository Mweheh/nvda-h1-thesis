# Kebijakan demo sidang

**PRIMARY: jelaskan kode dan frozen outputs. Bukan live retraining.** Bukti authoritative adalah hasil eksperimen yang sudah dibekukan. Melatih ulang tidak diperlukan untuk menunjukkan implementasi dan hasil beku; training langsung menambah risiko waktu, hardware, lingkungan, dan kemungkinan menghasilkan eksekusi yang berbeda.

Urutan: buka ../05_CODE_WALKTHROUGH/CODE_DEFENSE_MAP.md → tunjuk kode pada NOTEBOOK_CODE_READONLY.txt atau notebook lokal → buka metrics_final.csv, baseline_metrics.csv dan predictions_final.csv → tunjuk run_manifest.json / hyperparameters_final.json / environment.json. Hasil aktual tidak bergantung pada Colab atau sesi notebook yang masih hidup. Diagram/grafik tersedia dalam PDF presentasi; angka presisi tersedia pada CSV.

Jika penguji meminta menjalankan kode, jawab dengan tenang:

“Eksperimen lengkap memerlukan lingkungan dan waktu training yang terdokumentasi. Untuk sidang, saya dapat menunjukkan implementasi persisnya, frozen outputs, prediksi, metrik, dan manifest reproducibility. Bila diperlukan, notebook dapat dijalankan ulang dalam lingkungan yang tercatat melalui pelaksanaan terpisah yang dipersiapkan.”

Jangan menolak kasar, menjanjikan training selesai dalam sidang, menekan Run All, mengaktifkan guard training, atau menganggap ulang-run sudah dilakukan. Re-run bukan bagian Phase 7E; harus memakai kontrak/protokol dan environment lengkap. Paket ini tidak memuat semua weights/tuner checkpoints maupun menyediakan runtime Python. Full project backup tetap diperlukan untuk eksperimen lengkap; frozen JSON adalah catatan, bukan instalasi atau sertifikasi kompatibilitas seluruh hardware.
