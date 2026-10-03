# Phase 6 primary reference verification: R023-R044

Verified live on 2026-10-02. Scope: metadata and manuscript claim support only. No manuscript, frozen result, model, split, feature, or graph files were edited by this research subtask. Bibliography IDs refer to the complete pre-edit inventory. B numbers are zero-based OOXML body indexes from logs/phase6_before_blocks.json, not rendered page numbers.

Metadata existence and claim support are distinct. A failed search is not a finding of fabrication. For unresolved intended works, leave supervisor review open. Books use an official publisher or authoritative institutional catalogue when the original publisher metadata is unavailable; catalogue evidence does not certify a cited passage.

Live DOI-registry requests used the primary Crossref /works API after browser DOI pages were unavailable. Retrieved author/title/venue/pages/DOI fields are reflected in the records; conflicting metadata are explicitly described below.

## Compact decisions

- CLAIM_NEEDS_QUALIFICATION: 2
- DUPLICATE: 2
- METADATA_CORRECTED: 7
- REPLACE_SOURCE: 1
- SOURCE_NOT_FOUND: 3
- VERIFIED: 7

- Duplicate groups: R023/R024 and R031/R032; both IDs remain in inventory.
- Intended source unresolved: Myer (R033), Rahman (R036), Smith (R039). No replacement paper is presumed.
- Contextual qualifications: XGBoost regularization does not certify universal resistance to overfitting; MAE is still affected by outliers; Malkiel surveys criticism while defending efficiency; past-paper error reductions do not transfer to the frozen NVDA experiment.
- Exact retained Kaggle dataset version and Yahoo upstream attribution remain a separate provenance check; the notebook URL cannot be relabeled as a Yahoo Finance page.

## R023 - METADATA_CORRECTED

**Inherited entry:** Jogiyanto, H., 2017. Teori Portofolio dan Analisis Investasi. Edisi ke-11. Yogyakarta: BPFE.

**Verified metadata:** Jogiyanto Hartono | 2017 | Teori Portofolio dan Analisis Investasi | BPFE, Yogyakarta | Edisi ke-11

**Claim support:** SOURCE NOT ACCESSIBLE

**Locations:** B229

Official IPB catalogue confirms Ed.11/Cet.2, 2017, ISBN 9789795036135. Author UGM profile confirms identity/title (older original). No primary full text of this edition accessed; B 229 definition/dividends/capital-gain passage requires page-level check. R 024 duplicates same work; catalogue, not publisher, is fallback metadata authority.

**Evidence sources:**

- [Primary or authoritative source 1](https://readily.ipb.ac.id/opac/detail-buku?id=131318)
- [Primary or authoritative source 2](https://acadstaff.ugm.ac.id/karya_files/teori-portofolio-dan-analisis-investasi-66bd094d51463241fbecaf0b32146c75)

**Proposed minimal bibliography text:** Hartono, J., 2017. Teori Portofolio dan Analisis Investasi. Edisi ke-11. Yogyakarta: BPFE.

**B229 (author citation):** Berdasarkan definisi Jogiyanto (2017), pasar modal merupakan sarana bertemunya pihak yang memiliki kelebihan dana (surplus fund) dengan pihak yang memerlukan dana (deficit fund), di mana instrumen finansial utama yang diperdagangkan adalah saham. Saham merupakan bukti kepemilikan proporsional seseorang atas suatu perusahaan publik. Keuntungan dari kepemilikan saham terdiri dari dua jenis: dividen (pembagian laba) dan capital gain (selisih harga beli dan harga jual).

## R024 - DUPLICATE

**Inherited entry:** Jogiyanto, H.M., 2017. Teori Portofolio dan Analisis Investasi. Edisi ke-11. Yogyakarta: BPFE.

**Verified metadata:** Jogiyanto Hartono | 2017 | Teori Portofolio dan Analisis Investasi | BPFE, Yogyakarta | Edisi ke-11

**Claim support:** SOURCE NOT ACCESSIBLE

**Locations:** B229

Duplicate of R 023: author initials vary but same title/year/edition/publisher. Retain inventory ID; deduplicate bibliography only after review. Claim-page unavailable.

**Evidence sources:**

- [Primary or authoritative source 1](https://readily.ipb.ac.id/opac/detail-buku?id=131318)

**Proposed minimal bibliography text:** Same verified work as R023; remove duplicate bibliography paragraph if deduplication authorized.

**B229 (author citation):** Berdasarkan definisi Jogiyanto (2017), pasar modal merupakan sarana bertemunya pihak yang memiliki kelebihan dana (surplus fund) dengan pihak yang memerlukan dana (deficit fund), di mana instrumen finansial utama yang diperdagangkan adalah saham. Saham merupakan bukti kepemilikan proporsional seseorang atas suatu perusahaan publik. Keuntungan dari kepemilikan saham terdiri dari dua jenis: dividen (pembagian laba) dan capital gain (selisih harga beli dan harga jual).

## R025 - VERIFIED

**Inherited entry:** LeCun, Y., Bengio, Y. dan Hinton, G., 2015. Deep Learning. Nature, 521(7553), hlm. 436-444.

**Verified metadata:** Yann LeCun; Yoshua Bengio; Geoffrey Hinton | 2015 | Deep learning | Nature | 521(7553) | 436–444 | 10.1038/nature14539

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** No formal body citation found.

Nature and Crossref confirm metadata. Abstract supports layered representation learning and sequential-data applications; no direct Le Cun body citation found in pre-edit blocks, so no manuscript claim assessed. Do not infer universal financial forecast superiority. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.nature.com/articles/nature14539)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.1038/nature14539)

**Proposed minimal bibliography text:** LeCun, Y., Bengio, Y. dan Hinton, G., 2015. Deep learning. Nature, 521(7553), hlm. 436–444. https://doi.org/10.1038/nature14539.

## R026 - METADATA_CORRECTED

**Inherited entry:** Liu, S., He, J. dan Chen, H., 2024. POY price prediction model based on XGBoost algorithm. International Journal of Computer Science, 21(2), hlm. 44–58.

**Verified metadata:** Yu-Hao Liu; Si-Yuan He; Cheng-Jun Chen | 2024 | POY Price Prediction Model based on XGBoost Algorithm | Proceedings of the 2024 15th International Conference on E-business, Management and Economics | 292–298 | 10.1145/3691422.3691447

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** B350; B404; B408

ACM publisher and Crossref identify exact-title work: inherited author initials, journal/volume/pages wrong. Abstract supports POY procurement-price application using 2014–2023 data. Full text unavailable; B 350 claim of greater overfitting resistance versus other boosting cannot be verified from abstract and is stronger than merely having regularization. Cite original Chen/Guestrin for objective regularization; qualify comparative superiority. B 404/B 408 topic context only is supported.

**Evidence sources:**

- [Primary or authoritative source 1](https://dl.acm.org/doi/10.1145/3691422.3691447)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.1145/3691422.3691447)

**Proposed minimal bibliography text:** Liu, Y.-H., He, S.-Y. dan Chen, C.-J., 2024. POY Price Prediction Model based on XGBoost Algorithm. Dalam: Proceedings of the 2024 15th International Conference on E-business, Management and Economics, hlm. 292–298. https://doi.org/10.1145/3691422.3691447.

**B350 (author citation):** Keunggulan utama XGBoost dibandingkan algoritma boosting lainnya terletak pada masuknya suku regularisasi di dalam fungsi objektifnya. Suku regularisasi ini membatasi kompleksitas pohon, sehingga model memiliki ketahanan yang lebih baik terhadap overfitting (Liu dkk., 2024).

**B404 (author citation):** Liu, He, dan Chen (2024) dicantumkan sebagai referensi aplikasi XGBoost. Klaim peningkatan generalisasi atau pengurangan overfitting pada penelitian ini tidak diturunkan dari sumber tersebut; verifikasi isi sumber masih diperlukan.

**B408 (author citation):** NoPeneliti (Tahun)Judul PenelitianMetode / AlgoritmaPerbedaan dengan Penelitian Ini1Oktaviani dkk. (2025)Forecasting NVIDIA Stock Prices Using LSTM and RFLSTM, Random ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.2Muncharaz (2020)Comparing Classic Time Series Models and LSTMLSTM, ARIMA, VARIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.3Liu, He & Chen (2024)POY Price Prediction Based on XGBoostXGBoostIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.4He dkk. (2018)Random Forest as Predictive Analytics AlternativeRandom ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.5Penelitian Ini (2026)Perbandingan Deep Learning dan Ensemble Learning untuk Saham NVIDIALSTM, GRU, XGBoost, Random ForestH+1 Close_(t+1), jendela identik 60×25, final holdout kronologis; persistence sebagai reference baseline.

## R027 - VERIFIED

**Inherited entry:** Lo, A.W., 2004. The Adaptive Markets Hypothesis. The Journal of Portfolio Management, 30(5), hlm. 15-29.

**Verified metadata:** Andrew W. Lo | 2004 | The Adaptive Markets Hypothesis | The Journal of Portfolio Management | 30(5) | 15–29 | 10.3905/jpm.2004.442611

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** B231

Crossref gives short publisher title; author's MIT bibliography gives expanded subtitle Market Efficiency from an Evolutionary Perspective. Author abstract supports proposed evolutionary reconciliation, not proof NVDA exploitable patterns. B 231 word disempurnakan should mean framework proposed, not settled replacement/empirical validation.

**Evidence sources:**

- [Primary or authoritative source 1](https://alo.mit.edu/topic/foundations-of-financial-behavior-and-adaptive-markets/page/4/)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.3905/jpm.2004.442611)

**Proposed minimal bibliography text:** Lo, A.W., 2004. The Adaptive Markets Hypothesis. The Journal of Portfolio Management, 30(5), hlm. 15–29. https://doi.org/10.3905/jpm.2004.442611.

**B231 (author citation):** Pembahasan mengenai prediktabilitas harga saham tidak dapat dilepaskan dari Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) yang diajukan oleh Fama (1970). Hipotesis ini menyatakan bahwa harga aset secara penuh dan segera mencerminkan seluruh informasi yang tersedia di pasar. Dalam bentuknya yang paling lemah (weak-form efficiency), EMH mengklaim bahwa informasi historis mengenai harga dan volume transaksi tidak dapat digunakan untuk menghasilkan keuntungan abnormal secara konsisten di masa depan. Implikasi langsung dari EMH terhadap penelitian ini adalah bahwa upaya prediksi harga saham menggunakan data historis secara teoretis seharusnya tidak menghasilkan keuntungan berlebih. Meskipun demikian, sejumlah besar penelitian empiris menunjukkan bahwa pasar saham individual—khususnya saham berkapitalisasi besar dengan volatilitas tinggi seperti NVIDIA—sering kali menunjukkan pola non-linear dan ketergantungan serial (serial dependency) yang dapat dieksploitasi oleh model machine learning non-parametrik (Gers dkk., 2000; Fischer dan Krauss, 2018). Kondisi ini memberikan justifikasi empiris bagi penelitian berbasis machine learning untuk memprediksi harga saham, sekaligus menempatkan penelitian ini dalam diskursus akademis yang lebih luas mengenai batas-batas efisiensi pasar. Di sisi lain, batas-batas efisiensi pasar ini telah dikritisi oleh Malkiel (2003) dan disempurnakan melalui Hipotesis Pasar Adaptif (Lo, 2004).

## R028 - CLAIM_NEEDS_QUALIFICATION

**Inherited entry:** Malkiel, B.G., 2003. The Efficient Market Hypothesis and Its Critics. The Journal of Economic Perspectives, 17(1), hlm. 59-82.

**Verified metadata:** Burton G. Malkiel | 2003 | The Efficient Market Hypothesis and Its Critics | Journal of Economic Perspectives | 17(1) | 59–82 | 10.1257/089533003321164958

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** B231

Publisher metadata verified. B 231 portrayal as criticism is incomplete: paper surveys attacks but concludes markets more efficient and less predictable than many recent papers suggest. Minimal change: Malkiel reviews debate/criticisms, Lo proposes adaptive framework; neither establishes NVDA prediction/profit.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.aeaweb.org/articles?id=10.1257/089533003321164958)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.1257/089533003321164958)

**Proposed minimal bibliography text:** Malkiel, B.G., 2003. The Efficient Market Hypothesis and Its Critics. Journal of Economic Perspectives, 17(1), hlm. 59–82. https://doi.org/10.1257/089533003321164958.

**B231 (author citation):** Pembahasan mengenai prediktabilitas harga saham tidak dapat dilepaskan dari Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) yang diajukan oleh Fama (1970). Hipotesis ini menyatakan bahwa harga aset secara penuh dan segera mencerminkan seluruh informasi yang tersedia di pasar. Dalam bentuknya yang paling lemah (weak-form efficiency), EMH mengklaim bahwa informasi historis mengenai harga dan volume transaksi tidak dapat digunakan untuk menghasilkan keuntungan abnormal secara konsisten di masa depan. Implikasi langsung dari EMH terhadap penelitian ini adalah bahwa upaya prediksi harga saham menggunakan data historis secara teoretis seharusnya tidak menghasilkan keuntungan berlebih. Meskipun demikian, sejumlah besar penelitian empiris menunjukkan bahwa pasar saham individual—khususnya saham berkapitalisasi besar dengan volatilitas tinggi seperti NVIDIA—sering kali menunjukkan pola non-linear dan ketergantungan serial (serial dependency) yang dapat dieksploitasi oleh model machine learning non-parametrik (Gers dkk., 2000; Fischer dan Krauss, 2018). Kondisi ini memberikan justifikasi empiris bagi penelitian berbasis machine learning untuk memprediksi harga saham, sekaligus menempatkan penelitian ini dalam diskursus akademis yang lebih luas mengenai batas-batas efisiensi pasar. Di sisi lain, batas-batas efisiensi pasar ini telah dikritisi oleh Malkiel (2003) dan disempurnakan melalui Hipotesis Pasar Adaptif (Lo, 2004).

## R029 - METADATA_CORRECTED

**Inherited entry:** Mehtab, S. dan Sen, J., 2020. Stock price prediction using CNN and LSTM-based deep learning models. Dalam: Proceedings of the 2020 International Conference on Decision Aid Sciences, hlm. 1–5.

**Verified metadata:** Sidra Mehtab; Jaydip Sen | 2020 | Stock Price Prediction Using CNN and LSTM-Based Deep Learning Models | 2020 International Conference on Decision Aid Sciences and Application (DASA) | 447–453 | 10.1109/DASA51403.2020.9317207

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** No formal body citation found.

IEEE title/venue/DOI and live Crossref authors/pages verify correction from 1–5 to 447–453 and full conference name. Abstract uses NIFTY 50 weekly multistep open forecasts and walk-forward retraining; cannot transfer results to frozen H+1 NVDA Close. No pre-edit direct body citation found. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://ieeexplore.ieee.org/document/9317207/)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.1109/DASA51403.2020.9317207)

**Proposed minimal bibliography text:** Mehtab, S. dan Sen, J., 2020. Stock Price Prediction Using CNN and LSTM-Based Deep Learning Models. Dalam: 2020 International Conference on Decision Aid Sciences and Application (DASA), hlm. 447–453. https://doi.org/10.1109/DASA51403.2020.9317207.

## R030 - METADATA_CORRECTED

**Inherited entry:** Muncharaz, J.C., 2020. Comparing classic time series models and the LSTM recurrent neural network. Finance Research Letters, 32, hlm. 101–112.

**Verified metadata:** Javier Oliver Muncharaz | 2020 | Comparing classic time series models and the LSTM recurrent neural network: An application to S&P 500 stocks | Finance, Markets and Valuation | 6(2) | 137–148 | 10.46503/ZVBS2781

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** B190; B403; B408

Author institutional repository/PDF and Crossref verify exact-title correction. Supplied candidate DOI 10.1016/j.frl.2019.04.015 belongs to Wang/Chen/Chen Announcement effect and its determinants of exchangeable bonds (2019), not this paper. Abstract/p 137 methods LSTM/ETS/ARIMA, 284 S&P 500 stocks, MAE; B 408 VAR unsupported. Conclusion p 144 really states >85% reduction, while Table 2 p 145 means do not directly reproduce 85%; B 190/B 403 claim percentage unverified now needs contextual wording. Keep external percentage out of NVDA result. Four stocks worse than classical models; cannot claim universal superiority.

**Evidence sources:**

- [Primary or authoritative source 1](https://riunet.upv.es/bitstreams/4b750158-d013-4616-b55e-189231dad0c5/download)
- [Primary or authoritative source 2](https://riunet.upv.es/entities/publication/1be7d461-80d0-4739-a7ae-972b0ff9bdad)
- [Primary or authoritative source 3](https://api.crossref.org/works/10.46503/ZVBS2781)
- [Primary or authoritative source 4](https://api.crossref.org/works/10.1016/j.frl.2019.04.015)

**Proposed minimal bibliography text:** Oliver Muncharaz, J., 2020. Comparing classic time series models and the LSTM recurrent neural network: An application to S&P 500 stocks. Finance, Markets and Valuation, 6(2), hlm. 137–148. https://doi.org/10.46503/ZVBS2781.

**B190 (author citation):** Muncharaz (2020) dibahas sebagai salah satu referensi aplikasi pembelajaran mesin pada saham. Persentase akurasi dari konteks penelitian lain tidak menjadi angka pembanding eksperimen ini karena target, periode, dan evaluasinya berbeda serta klaim persentase tersebut belum terverifikasi dalam audit referensi.

**B403 (author citation):** Muncharaz (2020) dicantumkan dalam konteks perbandingan model deret waktu klasik dan LSTM. Klaim pengurangan galat 85 persen pada versi lama dihilangkan karena belum terverifikasi dan tidak dapat dipindahkan ke target serta periode penelitian ini.

**B408 (author citation):** NoPeneliti (Tahun)Judul PenelitianMetode / AlgoritmaPerbedaan dengan Penelitian Ini1Oktaviani dkk. (2025)Forecasting NVIDIA Stock Prices Using LSTM and RFLSTM, Random ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.2Muncharaz (2020)Comparing Classic Time Series Models and LSTMLSTM, ARIMA, VARIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.3Liu, He & Chen (2024)POY Price Prediction Based on XGBoostXGBoostIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.4He dkk. (2018)Random Forest as Predictive Analytics AlternativeRandom ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.5Penelitian Ini (2026)Perbandingan Deep Learning dan Ensemble Learning untuk Saham NVIDIALSTM, GRU, XGBoost, Random ForestH+1 Close_(t+1), jendela identik 60×25, final holdout kronologis; persistence sebagai reference baseline.

## R031 - VERIFIED

**Inherited entry:** Murphy, J.J., 1999. Technical Analysis of the Financial Markets. New York: New York Institute of Finance.

**Verified metadata:** John J. Murphy | 1999 | Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications | New York Institute of Finance, New York

**Claim support:** SOURCE NOT ACCESSIBLE

**Locations:** B233; B243

Publisher confirms author/year/title/ISBN 9780735200661, 576 pp; current imprint Prentice Hall Press. World Cat OCLC 39615008 confirms original New York Institute of Finance, New York 1999, so no forced imprint change. Publisher description supports technical-analysis topic; no primary chapter passage accessed to certify B 233 definition or B 243 EMA lag wording. R 032 exact duplicate.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.penguinrandomhouse.com/books/350647/technical-analysis-of-the-financial-markets-by-john-j-murphy/)
- [Primary or authoritative source 2](https://search.worldcat.org/title/Technical-analysis-of-the-financial-markets-%3A-a-comprehensive-guide-to-trading-methods-and-applications/oclc/39615008)

**Proposed minimal bibliography text:** Murphy, J.J., 1999. Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications. New York: New York Institute of Finance.

**B233 (author citation):** Menurut Murphy (1999), analisis teknikal adalah pendekatan evaluasi sekuritas yang didasarkan pada rekam jejak statistik aktivitas pasar masa lalu, terutama variabel harga dan volume transaksi. Dalam pemodelan machine learning, data mentah OHLCV seringkali belum cukup representatif untuk memberikan sinyal prediktif yang memadai. Oleh sebab itu, diperlukan proses rekayasa fitur (feature engineering) dengan mengekstraksi sejumlah indikator teknikal.

**B243 (author citation):** EMA memberikan bobot eksponensial yang lebih besar pada data harga terbaru sehingga lebih responsif terhadap perubahan harga mendadak dibandingkan SMA. Bentuk persamaan matematisnya dirumuskan sebagai berikut: Dengan memberikan penalti atau bobot eksponensial yang menurun (exponentially decreasing weight) pada data historis yang lebih lama, EMA mampu meminimalkan efek kelambatan (lag) yang sering menjadi kelemahan utama pada indikator berbasis moving average (Murphy, 1999).

## R032 - DUPLICATE

**Inherited entry:** Murphy, J.J., 1999. Technical Analysis of the Financial Markets. New York: New York Institute of Finance.

**Verified metadata:** John J. Murphy | 1999 | Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications | New York Institute of Finance, New York

**Claim support:** SOURCE NOT ACCESSIBLE

**Locations:** B233; B243

Exact duplicate of R 031. Keep inventory ID; proposed bibliography deduplication does not remove any unique citation.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.penguinrandomhouse.com/books/350647/technical-analysis-of-the-financial-markets-by-john-j-murphy/)
- [Primary or authoritative source 2](https://search.worldcat.org/title/Technical-analysis-of-the-financial-markets-%3A-a-comprehensive-guide-to-trading-methods-and-applications/oclc/39615008)

**Proposed minimal bibliography text:** Same verified work as R031; remove duplicate bibliography paragraph if deduplication authorized.

**B233 (author citation):** Menurut Murphy (1999), analisis teknikal adalah pendekatan evaluasi sekuritas yang didasarkan pada rekam jejak statistik aktivitas pasar masa lalu, terutama variabel harga dan volume transaksi. Dalam pemodelan machine learning, data mentah OHLCV seringkali belum cukup representatif untuk memberikan sinyal prediktif yang memadai. Oleh sebab itu, diperlukan proses rekayasa fitur (feature engineering) dengan mengekstraksi sejumlah indikator teknikal.

**B243 (author citation):** EMA memberikan bobot eksponensial yang lebih besar pada data harga terbaru sehingga lebih responsif terhadap perubahan harga mendadak dibandingkan SMA. Bentuk persamaan matematisnya dirumuskan sebagai berikut: Dengan memberikan penalti atau bobot eksponensial yang menurun (exponentially decreasing weight) pada data historis yang lebih lama, EMA mampu meminimalkan efek kelambatan (lag) yang sering menjadi kelemahan utama pada indikator berbasis moving average (Murphy, 1999).

## R033 - SOURCE_NOT_FOUND

**Inherited entry:** Myer, P., 2020. Business Forecasting with Machine Learning. Wiley.

**Verified metadata:** Intended source unresolved; no guessed metadata.

**Claim support:** UNSUPPORTED

**Locations:** B380

Exact Myer,P.(2020) Business Forecasting with Machine Learning not established after exact-title/author/publisher searches. Linked Wiley primary page is discovery of different work: Gilliland/Tashman/Sglavo edited Business Forecasting: The Emerging Role of Artificial Intelligence and Machine Learning (2021), not proof of intended source. Do not substitute. B 380 unit-free MAPE follows formula for positive actuals but blanket cross-asset usefulness needs qualification and source; intended source unresolved/supervisor review. Not a fabrication determination.

**Evidence sources:**

- [Primary or authoritative source 1](https://onlinelibrary.wiley.com/doi/book/10.1002/9781119782605)

**Proposed minimal bibliography text:** Retain inherited entry marked unresolved pending author/supervisor source identification; no verified replacement metadata.

**B380 (author citation):** 3. Mean Absolute Percentage Error (MAPE) yang dirumuskan sebagai berikut: MAPE menyajikan nilai kesalahan dalam bentuk persentase relatif terhadap nilai aktual. Metrik ini sangat bermanfaat dalam interpretasi bisnis dan evaluasi lintas aset karena skalanya terbebas dari unit pengukuran asli (Myer, 2020).

## R034 - VERIFIED

**Inherited entry:** Nelson, C.R. dan Plosser, C.I., 1982. Trends and Random Walks in Macroeconomic Time Series: Some Evidence and Implications. Journal of Monetary Economics, 10(2), hlm. 139-162.

**Verified metadata:** Charles R. Nelson; Charles I. Plosser | 1982 | Trends and Random Walks in Macroeconomic Time Series: Some Evidence and Implications | Journal of Monetary Economics | 10(2) | 139–162 | 10.1016/0304-3932(82)90012-5

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** No formal body citation found.

Publisher verifies year/venue/pages/DOI and macroeconomic stationarity investigation. Crossref misspells macroeconmic, truncates subtitle and incorrectly gives Plosser Charles R.; manuscript Charles I. retained rather than blindly copying registry typo. No direct body citation found; this paper alone cannot establish NVDA stationarity or necessity of differencing. Author's University of Washington CV confirms coauthor Charles I. Plosser, preventing blind propagation of the Crossref initial error. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.sciencedirect.com/science/article/pii/0304393282900125)
- [Primary or authoritative source 2](https://faculty.washington.edu/cnelson/CV.htm)
- [Primary or authoritative source 3](https://api.crossref.org/works/10.1016/0304-3932(82)90012-5)

**Proposed minimal bibliography text:** Nelson, C.R. dan Plosser, C.I., 1982. Trends and Random Walks in Macroeconomic Time Series: Some Evidence and Implications. Journal of Monetary Economics, 10(2), hlm. 139–162. https://doi.org/10.1016/0304-3932(82)90012-5.

## R035 - METADATA_CORRECTED

**Inherited entry:** Oktaviani, R. dkk., 2025. Forecasting NVIDIA stock prices using LSTM and random forest: A comparative study with XAI-based KernelSHAP interpretation. Journal of Computational Finance, 28(1), hlm. 1–24.

**Verified metadata:** Zhafira Oktaviani; Nughthoh Arfawi Kurdhi; Zailan Siri; Elayaraja Aruchunan | 2025 | Forecasting NVIDIA Stock Prices Using LSTM and Random Forest: A Comparative Study with XAI-Based KernelSHAP Interpretation | 2025 International Conference on Artificial Intelligence and Technological Solutions (ICAITech) | 298–303 | 10.1109/ICAITech66481.2025.11387310

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** B189; B402; B408

Live Crossref confirms complete authors/title/year/venue/pages/DOI. Official ICAITech accepted list and author Universiti Malaya CV corroborate work/DOI/pages. Inherited R.Oktaviani/journal/volume/pages wrong. Topic-only B 189/B 402/B 408 confirmed; publisher full text not accessed, no performance percentage/chronology/horizon certified. Exact prior NVDA LSTM/RF study restricts strong general novelty claim; four-model frozen protocol novelty requires scoped wording.

**Evidence sources:**

- [Primary or authoritative source 1](https://api.crossref.org/works/10.1109/ICAITech66481.2025.11387310)
- [Primary or authoritative source 2](https://umexpert.um.edu.my/elayarajah.html)
- [Primary or authoritative source 3](https://icaitech.org/paper-accepted)
- [Primary or authoritative source 4](https://ieeexplore.ieee.org/document/11387310)

**Proposed minimal bibliography text:** Oktaviani, Z., Kurdhi, N.A., Siri, Z. dan Aruchunan, E., 2025. Forecasting NVIDIA Stock Prices Using LSTM and Random Forest: A Comparative Study with XAI-Based KernelSHAP Interpretation. Dalam: 2025 International Conference on Artificial Intelligence and Technological Solutions (ICAITech), hlm. 298–303. https://doi.org/10.1109/ICAITech66481.2025.11387310.

**B189 (author citation):** Oktaviani dkk. (2025) dibahas sebagai penelitian terdahulu mengenai peramalan deret waktu. Relevansi metodologisnya tidak digunakan sebagai bukti bahwa model tertentu pasti unggul pada NVDA; validasi bibliografi lengkap masih menjadi pekerjaan lanjutan.

**B402 (author citation):** Oktaviani dkk. (2025), sebagaimana tercantum dalam daftar referensi yang diwarisi, digunakan sebagai konteks penelitian peramalan NVDA. Identitas, isi, dan cakupan pembanding sumber ini masih memerlukan verifikasi bibliografi primer; naskah tidak menggunakan hasilnya sebagai bukti kuantitatif eksperimen ini.

**B408 (author citation):** NoPeneliti (Tahun)Judul PenelitianMetode / AlgoritmaPerbedaan dengan Penelitian Ini1Oktaviani dkk. (2025)Forecasting NVIDIA Stock Prices Using LSTM and RFLSTM, Random ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.2Muncharaz (2020)Comparing Classic Time Series Models and LSTMLSTM, ARIMA, VARIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.3Liu, He & Chen (2024)POY Price Prediction Based on XGBoostXGBoostIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.4He dkk. (2018)Random Forest as Predictive Analytics AlternativeRandom ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.5Penelitian Ini (2026)Perbandingan Deep Learning dan Ensemble Learning untuk Saham NVIDIALSTM, GRU, XGBoost, Random ForestH+1 Close_(t+1), jendela identik 60×25, final holdout kronologis; persistence sebagai reference baseline.

## R036 - SOURCE_NOT_FOUND

**Inherited entry:** Rahman, A. dkk., 2021. A hybrid LSTM-GRU model for stock price prediction. IEEE Access, 9, hlm. 45671–45683.

**Verified metadata:** Intended source unresolved; no guessed metadata.

**Claim support:** UNSUPPORTED

**Locations:** No formal body citation found.

Exact Rahman 2021 claimed paper not established. Supplied DOI identifies Lorenzo/Wong/Solgaard 2021 Optical Fiber Photonic Crystal Hydrophone for Cellular Acoustic Sensing, IEEE Access 9,42305–42313, corroborated primary IEEE PDF and Stanford author profile. Exact hybrid LSTM-GRU title exists as Farhadi et al. 2025 DOI 10.1109/ACCESS.2025.3586558, different authors/year/pages: cannot presume intended source or replace. No direct body citation; unresolved/supervisor review, not fabrication judgment. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://api.crossref.org/works/10.1109/ACCESS.2021.3066150)
- [Primary or authoritative source 2](https://ieeexplore.ieee.org/ielaam/6287639/9312710/9380386-aam.pdf)
- [Primary or authoritative source 3](https://profiles.stanford.edu/olav-solgaard)
- [Primary or authoritative source 4](https://doi.org/10.1109/ACCESS.2025.3586558)

**Proposed minimal bibliography text:** Retain inherited entry marked unresolved; do not append mismatched DOI or substitute Farhadi2025 without source-identification review.

## R037 - VERIFIED

**Inherited entry:** Sezer, O.B., Gudelek, M.U. dan Ozbayoglu, A.M., 2020. Financial time series forecasting with deep learning: A systematic literature review 2005–2019. Applied Soft Computing, 90, 106181.

**Verified metadata:** Omer Berat Sezer; Mehmet Ugur Gudelek; Ahmet Murat Ozbayoglu | 2020 | Financial time series forecasting with deep learning: A systematic literature review: 2005–2019 | Applied Soft Computing | 90 | 106181 | 10.1016/j.asoc.2020.106181

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** No formal body citation found.

Publisher and Crossref verify authors/year/volume/article ID/DOI. Survey documents varied DL financial forecasting applications/benchmarks; does not verify thesis-specific rankings or universal superiority. No pre-edit direct body citation found. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.sciencedirect.com/science/article/pii/S1568494620301216)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.1016/j.asoc.2020.106181)

**Proposed minimal bibliography text:** Sezer, O.B., Gudelek, M.U. dan Ozbayoglu, A.M., 2020. Financial time series forecasting with deep learning: A systematic literature review: 2005–2019. Applied Soft Computing, 90, 106181. https://doi.org/10.1016/j.asoc.2020.106181.

## R038 - METADATA_CORRECTED

**Inherited entry:** Siami-Namini, S. dan Namin, A.S., 2018. Forecasting economics and financial time series: ARIMA vs. LSTM. Dalam: Proceedings of the IEEE International Conference on Machine Learning and Applications, hlm. 1–9.

**Verified metadata:** Sima Siami-Namini; Akbar Siami Namin | 2018 | Forecasting Economics and Financial Time Series: ARIMA vs. LSTM | arXiv | arXiv:1803.06386

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** No formal body citation found.

Exact manuscript title/two-author identity verified as ar Xiv preprint 2018, not stated proceedings/pages 1–9. Supplied DOI 10.1109/ICMLA.2018.00227 points to related published A Comparison of ARIMA and LSTM in Forecasting Time Series, THREE authors(Sima Siami-Namini,Neda Tavakoli,Akbar Siami Namin),ICMLA 2018,1394–1401. Minimal proposal cites exact-title preprint, no unearned DOI. Published version choice needs explicit identity/version review. Abstract 84–87% is dataset-specific, no general model superiority or flattening parity proof. No body direct citation found. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://arxiv.org/abs/1803.06386)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.1109/ICMLA.2018.00227)

**Proposed minimal bibliography text:** Siami-Namini, S. dan Siami Namin, A., 2018. Forecasting Economics and Financial Time Series: ARIMA vs. LSTM. arXiv preprint arXiv:1803.06386. https://arxiv.org/abs/1803.06386.

## R039 - SOURCE_NOT_FOUND

**Inherited entry:** Smith, J. dkk., 2022. Forecasting copper price with machine learning algorithms. Resources Policy, 75, hlm. 102–115.

**Verified metadata:** Intended source unresolved; no guessed metadata.

**Claim support:** UNSUPPORTED

**Locations:** No formal body citation found.

Exact Smith,J.et al. 2022 Forecasting copper price with machine learning algorithms not established. Supplied DOI 10.1016/j.resourpol.2021.102470 identifies Godil/Sarwat/Khan/Ashraf/Sharif/Ozturk 2022 How the price dynamics of energy resources and precious met al.s interact with conventional and Islamic Stocks: Fresh insight from dynamic ARDL approach,Resources Policy 75,102470. Different relevant copper ML paper by Hong Zhang et al. 2021 DOI 10.1016/j.resourpol.2021.102189 exists, not evidence of intended Smith identity. No direct body citation; unresolved/supervisor review, not fabricated determination. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://api.crossref.org/works/10.1016/j.resourpol.2021.102470)
- [Primary or authoritative source 2](https://www.sciencedirect.com/science/article/pii/S0301420721004785)
- [Primary or authoritative source 3](https://www.sciencedirect.com/science/article/pii/S0301420721002038)

**Proposed minimal bibliography text:** Retain inherited entry marked unresolved; no guessed DOI or replacement authors.

## R040 - VERIFIED

**Inherited entry:** Sugiyono, 2019. Metode Penelitian Kuantitatif, Kualitatif, dan R&D. Bandung: Alfabeta.

**Verified metadata:** Sugiyono | 2019 | Metode Penelitian Kuantitatif, Kualitatif, dan R&D | Alfabeta, Bandung

**Claim support:** SOURCE NOT ACCESSIBLE

**Locations:** No formal body citation found.

Publisher confirms author/title and Cet 28 tahun 2019 for older 344 pp edition; ministry and official university libraries also catalogue different 2019 444 pp edition ISBN 9786022895336. Bibliography has no edition/ISBN, so verify only common core metadata; do not invent edition or page count. No body citation found; primary full text not reviewed. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://cvalfabeta.com/product/metode-penelitian-kuantitatif-kualitatif-dan-rd-mpkk-lama/)
- [Primary or authoritative source 2](https://pustaka.kemendikdasmen.go.id/libdikbud/index.php?id=45626&keywords=&p=show_detail)
- [Primary or authoritative source 3](https://opac.handayani.ac.id/index.php?id=4514&p=show_detail)

**Proposed minimal bibliography text:** Sugiyono, 2019. Metode Penelitian Kuantitatif, Kualitatif, dan R&D. Bandung: Alfabeta.

## R041 - VERIFIED

**Inherited entry:** Wilder, J.W., 1978. New Concepts in Technical Trading Systems. Greensboro: Trend Research.

**Verified metadata:** J. Welles Wilder, Jr. | 1978 | New Concepts in Technical Trading Systems | Trend Research, Greensboro

**Claim support:** SOURCE NOT ACCESSIBLE

**Locations:** B252

Publisher bookseller confirms 1978,title,author,141 pp and original RSI content; authoritative World Cat/Ci Nii corroborate Trend Research/Greensboro. No exact primary chapter passage for B 25270/30 thresholds accessed; cannot certify threshold passage from description alone. Thresholds should be heuristic indications, not certain market reversal.

**Evidence sources:**

- [Primary or authoritative source 1](https://windsorpublishing.com/product/new-concepts-in-technical-trading-systems/)
- [Primary or authoritative source 2](https://search.worldcat.org/title/New-concepts-in-technical-trading-systems/oclc/892038001)
- [Primary or authoritative source 3](https://cir.nii.ac.jp/crid/1971993809676352016)

**Proposed minimal bibliography text:** Wilder, J.W., 1978. New Concepts in Technical Trading Systems. Greensboro: Trend Research.

**B252 (author citation):** RSI adalah osilator momentum yang mengukur kecepatan dan besaran perubahan harga, berayun antara nilai 0 hingga 100. Nilai RSI di atas 70 mengindikasikan kondisi overbought, sedangkan di bawah 30 mengindikasikan oversold (Wilder, 1978). Bentuk persamaan matematisnya dirumuskan sebagai berikut:

## R042 - CLAIM_NEEDS_QUALIFICATION

**Inherited entry:** Willmott, C.J. dan Matsuura, K., 2005. Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. Climate Research, 30(1), hlm. 79-82.

**Verified metadata:** Cort J. Willmott; Kenji Matsuura | 2005 | Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance | Climate Research | 30 | 79–82 | 10.3354/cr030079

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** B375

Publisher-indexed PDF text and Crossref verify metadata/DOI. Abstract supports MAE for average absolute-error magnitude and differing RMSE dependence; B 375 should say linear rather than squared penalty, not immune to outlier distortion. MAE still increases with large errors. Source text retrieval later 401 but primary indexed abstract accessed. Climate-domain argument does not imply one universally superior thesis metric. Issue 1 is inherited but not exposed in retrieved primary metadata; volume 30 and pages verified. Proposed citation omits unverifiable issue number.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.int-res.com/articles/cr2005/30/c030p079.pdf)
- [Primary or authoritative source 2](https://api.crossref.org/works/10.3354/cr030079)

**Proposed minimal bibliography text:** Willmott, C.J. dan Matsuura, K., 2005. Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. Climate Research, 30, hlm. 79–82. https://doi.org/10.3354/cr030079.

**B375 (author citation):** 2. Mean Absolute Error (MAE) yang dirumuskan sebagai berikut: Berbeda dengan RMSE, MAE menghitung rata-rata deviasi absolut secara linear tanpa mengkuadratkannya, sehingga memberikan gambaran yang lebih representatif mengenai kesalahan prediksi rata-rata secara seragam tanpa terdistorsi oleh outlier (Willmott dan Matsuura, 2005).

## R043 - REPLACE_SOURCE

**Inherited entry:** Yahoo Finance, 2024. NVIDIA Corporation (NVDA) historical data. [daring] Tersedia di: https://www.kaggle.com/code/anseldsouza/nvidia-price-prediction-lstm-using-keras-tuner [Diakses 28 Agustus 2024].

**Verified metadata:** Intended source unresolved; no guessed metadata.

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** B417

Live Kaggle first-party page identifies Ansel D'souza notebook NVidia Price Prediction - LSTM using Keras Tuner and input NVidia_stock_history.csv, remote github.com/kalilurrahman/nvidiastockdata, notebook input Version 2. URL does not identify Yahoo Finance authored historical-data page; 2024 year/access-date not independently proven. B 417 carefully calls archived local CSV operational source, support local hashes separately. Do not relabel notebook as exact dataset vendor/version; retained-file match and Yahoo upstream remain provenance audit. Proposed notebook attribution conditional, without inventedyear. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.kaggle.com/code/anseldsouza/nvidia-price-prediction-lstm-using-keras-tuner/data)

**Proposed minimal bibliography text:** D’souza, A., tanpa tahun. NVidia Price Prediction – LSTM using Keras Tuner. Kaggle. Tersedia di: https://www.kaggle.com/code/anseldsouza/nvidia-price-prediction-lstm-using-keras-tuner [Diakses 2 Oktober 2026]. Use as notebook-origin citation only; exact retained dataset citation unresolved.

**B417 (source mention):** Sumber operasional adalah berkas lokal NVidia_stock_history.csv yang diarsipkan bersama hash SHA-256. Tautan Kaggle yang dicantumkan pada sumber naskah merupakan keterangan asal, bukan bukti bahwa seluruh semantik penyesuaian vendor telah diperiksa. Tanggal diurutkan secara kronologis dan periode penelitian disaring sebelum rekayasa fitur. Urutan baris mempertahankan hari perdagangan yang tersedia; tidak ada imputasi hari libur menjadi hari perdagangan baru.

## R044 - METADATA_CORRECTED

**Inherited entry:** Zhang, L. dkk., 2020. Stock price prediction method based on XGBoost algorithm. Journal of Finance and Data Science, 6(1), hlm. 1–15.

**Verified metadata:** Yifan Zhang | 2022 | Stock Price Prediction Method Based on XGboost Algorithm | Proceedings of the 2022 International Conference on Bigdata Blockchain and Economy Management (ICBBEM 2022) | Atlantis Highlights in Intelligent Systems, 5 | 595–603 | 10.2991/978-94-6463-030-5_60

**Claim support:** SUPPORTED WITH QUALIFICATION

**Locations:** No formal body citation found.

Exact-title publisher page/Crossref identify single author Yifan Zhang, online 20 December 2022, pp 595–603 (not L.Zhang 2020 journal). Publisher PDF lists copyright/book imprint 2023; record both, proposed online 2022 consistent official citation. Same-title identity strongly supported but intended source confirmation advised due inherited author/year mismatch. Primary PDF discusses Grid Search CV and technicalfeatures; no body Zhang citation found. Does not prove current NVDA ranking, generaloverfitting superiority, or chronology-safe evaluation. No formal author-year citation to this inventory entry was found in the pre-edit body; retained for review rather than automatically deleted.

**Evidence sources:**

- [Primary or authoritative source 1](https://www.atlantis-press.com/proceedings/icbbem-22/125979100)
- [Primary or authoritative source 2](https://www.atlantis-press.com/article/125979100.pdf)
- [Primary or authoritative source 3](https://api.crossref.org/works/10.2991/978-94-6463-030-5_60)

**Proposed minimal bibliography text:** Zhang, Y., 2022. Stock Price Prediction Method Based on XGboost Algorithm. Dalam: Proceedings of the 2022 International Conference on Bigdata Blockchain and Economy Management (ICBBEM 2022), hlm. 595–603. https://doi.org/10.2991/978-94-6463-030-5_60.

