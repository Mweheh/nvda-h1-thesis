# Transisi dan pemulihan saat berbicara

Gunakan salah satu set transisi sesuai versi; jangan menambahkan ketiganya sekaligus. Transisi ini sudah termasuk hitungan waktu naskah. Tiga set memakai cerita ilmiah yang sama. Acuan: slide final dan SIDANG_QA.md; tidak ada perubahan deck.

## Dua belas transisi antar-slide utama

| Perpindahan | Full | Short | Emergency |
|---|---|---|---|
| 1 → 2 | Mengapa perbandingan ini penting? | Mengapa perbandingan ini penting? | Mengapa perlu dibandingkan? |
| 2 → 3 | Dari sini, saya rumuskan tiga pertanyaan. | Pertanyaannya sebagai berikut. | Klik; lanjut kalimat slide berikutnya. |
| 3 → 4 | Saya mulai dengan kontrak prediksinya. | Kontraknya sebagai berikut. | Klik; lanjut kalimat slide berikutnya. |
| 4 → 5 | Berikutnya, bagaimana sampel dibagi untuk evaluasi? | Lalu, pembagian datanya. | Berikut pembagiannya. |
| 5 → 6 | Dari sampel yang sama, bentuk inputnya berbeda. | Bentuk inputnya berbeda. | Klik; lanjut kalimat slide berikutnya. |
| 6 → 7 | Selanjutnya, bagaimana konfigurasi model dipilih? | Seleksi modelnya sebagai berikut. | Klik; lanjut kalimat slide berikutnya. |
| 7 → 8 | Sekarang, hasil pada tanggal uji yang sama. | Berikut hasilnya. | Klik; lanjut kalimat slide berikutnya. |
| 8 → 9 | Hasil ini perlu dibandingkan dengan acuan sederhana. | Sekarang, acuan persistence. | Bandingkan dengan persistence. |
| 9 → 10 | Grafik berikut membantu membaca kesulitan model. | Berikut diagnostiknya. | Berikut konteks harga uji. |
| 10 → 11 | Pengamatan tersebut perlu dibaca bersama batas penelitian. | Batasnya perlu dijelaskan. | Klik; lanjut kalimat slide berikutnya. |
| 11 → 12 | Dengan batas itu, berikut jawaban penelitian saya. | Kesimpulannya sebagai berikut. | Klik; lanjut kalimat slide berikutnya. |
| 12 → 13 | Terakhir, arah penelitian lanjutan. | Terakhir, saran. | Terakhir, saran. |

## Risiko berbicara dan kalimat pemulihan

Kalimat di bawah untuk situasi tanya-jawab; tidak dibaca dalam naskah utama dan tidak termasuk estimasi durasi.

### 1. Lupa angka

Jangan menebak desimal. Sampaikan hubungan yang diketahui, lalu buka angka persis di B7 atau DEFENSE_NUMBER_SHEET.md.

“GRU memiliki galat level terendah di antara empat model utama. Untuk angka persisnya, saya merujuk tabel hasil agar tidak keliru menyebut desimal.”

Jika lupa jumlah sampel, jangan melanjutkan dengan angka kira-kira: “Saya cek kembali jumlah final test pada slide pembagian data.” B3 menyediakan jumlah dan tanggal; B1 menyediakan hyperparameter.

### 2. Kehilangan posisi

Lihat satu ide pada cue card, bukan seluruh paragraf. Klik kembali hanya jika perlu; lanjut dari judul yang sedang tampil.

“Poin utama bagian ini adalah informasi input yang sama. Dari sini saya lanjut ke pemilihan model.”

Sesuaikan kalimat dengan posisi aktual. Jangan otomatis melompat ke hasil bila kontrak belum dijelaskan.

### 3. Diinterupsi penguji

Berhenti bicara dan dengarkan sampai selesai. Catat kata kunci; jawab dengan satu klaim, satu bukti, dan satu batas. Jangan melanjutkan dua percakapan sekaligus.

“Baik, saya jawab bagian itu terlebih dahulu. Final test tidak dipakai untuk seleksi atau early stopping; proses seleksi berada di pre-test. Namun, hasil legacy memang pernah terlihat.”

Jika pertanyaan belum jelas: “Apakah yang Bapak/Ibu maksud definisi arah atau hasil metriknya?” Setelah menjawab: “Saya kembali ke pembagian data, lalu melanjutkan hasilnya.”

### 4. Pertanyaan sebelum presentasi selesai

Jika bisa dijawab singkat, jawab sekarang; jangan menolak dengan alasan “nanti ada slide”. Bila perlu bukti, buka backup yang relevan dan kembali ke slide semula.

“Jawaban singkatnya, level harga dan arah adalah dua ukuran berbeda. Persistence selalu memprediksi perubahan nol. Penjelasan hasilnya ada di slide baseline; saya dapat menunjukkan tabelnya sekarang bila diperlukan.”

Jika penjelasan akan panjang: “Untuk menjawab lengkap saya perlu menunjukkan tabel baseline. Apakah saya jelaskan sekarang atau setelah ringkasan hasil?” Ikuti keputusan ketua/penguji. Waktu tanya-jawab dicatat terpisah; gunakan versi lebih pendek bila waktu sisa dibatasi.

### 5. Hal yang tidak boleh diimprovisasi

Jangan mengarang p-value, signifikansi, profit, aturan trading, data vendor, harga di luar skala sumber, hyperparameter baru, atau sebab tunggal galat. Jangan menyebut test blind sepanjang seluruh riwayat, anggaran tuning setara, atau flattening menghapus seluruh kronologi.

“Grafik ini konsisten dengan kesulitan mengikuti level yang lebih tinggi. Saya belum mengisolasi penyebabnya melalui eksperimen mekanisme.”

“Angka itu belum ada dalam bukti penelitian ini. Saya tidak akan memberi nilai tanpa sumber.”

Jangan menyamakan DA di bawah 50% dengan hasil uji lebih buruk dari peluang acak; kelas arah memiliki turun/tetap/naik dan distribusinya tidak seimbang (SOT §13).

### 6. “Belum tahu” versus “di luar ruang lingkup”

**Belum tahu:** pertanyaan faktual yang tidak dapat dipastikan dari bukti yang tersedia. Akui ketidakpastian, sebutkan yang diketahui, lalu apa yang harus diverifikasi.

“Saya belum bisa memastikan semantik penyesuaian vendor dari sumber yang tersedia. Sumber operasional yang digunakan adalah CSV lokal, tetapi keterangannya belum cukup untuk menyertifikasi seluruh penyesuaian harga dan volume.”

**Di luar ruang lingkup:** analisis memang tidak dilakukan. Jangan memakai ini untuk menutupi lupa angka yang sebenarnya sudah ada.

“Trading backtest berada di luar ruang lingkup penelitian ini. Saya mengevaluasi galat forecast dan arah, sehingga tidak dapat menyimpulkan profit setelah biaya transaksi.”

**Keduanya bisa berlaku:** “Eksperimen itu belum dilakukan dalam penelitian ini. Karena itu, saya belum mengetahui bagaimana hasilnya.” Hindari janji hasil pasti jika diuji nanti.

Rujukan: SIDANG_QA.md §7–13 dan bagian baseline/kausalitas/vendor/keterbatasan; PAPER_WALKTHROUGH.md BAB III–V; CODE_WALKTHROUGH.md §5–9; DEFENSE_SOURCE_OF_TRUTH.md §3,5,7–16,19. Ini panduan pemulihan, bukan temuan tambahan.
