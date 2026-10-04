# Fallback notebook, Python, internet, dan Colab

- **IF NOTEBOOK OPENS:** buka salinan ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb untuk navigasi saja. CODE_DEFENSE_MAP.md memakai indeks zero-based dan posisi tampilan. Pilih fitur/target sel 12–14, evaluator15, builder21/32, seleksi22/32/42/50, refit23/33/43/51, prediksi25/36/45/51. Jangan menjalankan sel training.
- **IF NOTEBOOK DOES NOT OPEN:** buka ../05_CODE_WALKTHROUGH/CODE_WALKTHROUGH.md dan CODE_DEFENSE_MAP.md. NOTEBOOK_CODE_READONLY.txt berisi setiap code cell sumber secara verbatim, dengan indeks; dapat dibaca di editor teks tanpa Jupyter.
- **IF PYTHON ENVIRONMENT FAILS:** jangan troubleshooting saat sidang. Gunakan CSV/JSON beku dan environment.json / requirements_frozen.txt sebagai catatan reproducibility, bukan klaim bahwa lingkungan lokal telah diuji ulang.
- **IF INTERNET FAILS:** gunakan seluruh folder lokal. Presentasi PDF, tesis PDF, skrip, QA, source sheet, kode teks, dan angka beku ada dalam paket; sumber online hanya locator provenance.
- **IF COLAB FAILS:** alur normal tidak membutuhkan Colab. Tunjukkan frozen evidence, jangan mount Drive atau melakukan instalasi/training langsung.

Notebook adalah source code beku, bukan penentu status hasil melalui cached output. Sebagian catatan Markdown/prasyarat notebook masih berupa teks warisan (misalnya nama NB-00 dan klaim generik GRU lebih cepat). Teks itu bukan bukti benchmark waktu/parameter/keunggulan pada eksperimen ini. Angka dan kesimpulan sidang mengikuti DEFENSE_SOURCE_OF_TRUTH, CSV final, dan map ini; jangan menyampaikan catatan warisan sebagai temuan baru. Notebook tidak diubah.

Model/scaler final tetap sepanjang holdout dengan origin bergulir; bukan online retraining. Run_manifest mencatat hash artefak model lengkap yang berada di repository/full backup dan sengaja tidak disalin seluruhnya ke paket ringan ini. Kalau diperlukan rerun resmi, gunakan full project, recorded environment, source CSV dan artefak seleksi sesuai protokol terpisah, bukan folder fallback sebagai lingkungan training mandiri.
