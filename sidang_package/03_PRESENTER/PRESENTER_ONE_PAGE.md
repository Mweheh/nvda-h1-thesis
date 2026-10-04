# Pegangan darurat presenter — sekitar satu halaman cetak

- **Pembukaan:** Assalamualaikum, selamat pagi/siang. Saya Fathur Achmad Hanafi. Saya memaparkan perbandingan LSTM, GRU, XGBoost, dan Random Forest untuk forecasting NVDA harian.
- **Kontrak penelitian:** Prediksi dibuat setelah trading hari t ditutup. Target seluruh model: Close pada trading t+1; horizon H+1. Input 60 baris fitur t−59 sampai t, masing-masing 25 fitur. Tree memakai flatten 1500 kolom dari window yang sama. Target berada di luar window; Target_Diff diagnostik saja.
- **Hitungan inti:** 6442 raw →2430 periode →2380 engineered →2321 sampel; 1856 pre-test dan 465 test. Target test 2022-10-21 sampai 2024-08-28. Semua model dan baseline memakai actual/tanggal yang sama.
- **Hasil GRU:** Terbaik metrik level hanya di antara empat model utama: RMSE≈32,97, MAE≈22,12, MAPE≈28,82%, R²≈0,0867. Ini bukan keunggulan universal atau signifikan.
- **Hasil RF DA:** Directional Accuracy tertinggi di antara empat model utama≈45,376%. Arah dihitung terhadap Close_t yang selaras, bukan adjacent prediction atau profit.
- **Persistence:** REFERENCE BASELINE, prediksi Close_(t+1)=Close_t. RMSE≈2,25, R²≈0,9958; lebih baik daripada semua model utama pada metrik level. DA≈0,215% karena perubahan prediksi nol; actual hanya 1 tetap dari 465.
- **Batas utama:** Satu saham/periode/seed utama 42, budget tuning berbeda, shift level besar, window bergantung, dan paparan legacy/baseline. Tidak ada uji confirmatory, ablation, bukti profit, atau benchmark blind baru. Indikator dapat merangkum sejarah mentah sebelum window.
- **Penutup:** Perbandingan empiris ini menunjukkan pentingnya kontrak target dan baseline. GRU terbaik dalam empat implementasi, namun keempatnya belum mengalahkan persistence pada level H+1. Terima kasih; saya siap menjelaskan bukti dan keterbatasannya.
