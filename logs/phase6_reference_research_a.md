# Phase 6 primary reference audit: R001–R022

Verified live on 2 October 2026. Metadata and claim support are separate. Zero-based B indices refer to the immutable before-manuscript body XML, not Word pages. All 22 inventory IDs are preserved. No manuscript, model, frozen result, or original reference-list file was changed by this research subtask.

Primary publisher, proceedings, author, and DOI registry evidence was used. Crossref/DataCite endpoints were read live directly when the browser fetcher could not expose JSON. Some publisher full texts remain unavailable; none is claimed read from metadata alone. Empty DOI means no DOI was verified.

## R001: VERIFIED

Original: Appel, G., 2005. Technical Analysis: Power Tools for Active Investors. New Jersey: FT Press.

Verified metadata: Gerald Appel (2005). Technical Analysis: Power Tools for Active Investors. FT Press. ; . DOI: none verified / not supplied

Claim support: **SUPPORTED WITH QUALIFICATION**. Publisher verifies book metadata. Original book scan, hosted by a third party, was actually read in memory: chapter 8, printed pp.166–167 (PDF indices 186–187), defines MACD as short EMA minus long EMA, illustrates 12/26 days and zero-line crossings. This verifies technical definition, not guaranteed predictive profit. Publisher was used for metadata; rehosted original authored text for claim support.

Body citation locations: B261
B261: MACD adalah indikator momentum berbasis tren yang menunjukkan hubungan antara dua EMA dari pergerakan harga (EMA periode 12 hari dan EMA periode 26 hari). Bentuk persamaan matematisnya dirumuskan sebagai berikut: MACD berosilasi di atas dan di bawah garis nol (centerline), memberikan sinyal teknikal penting seperti crossover dan divergensi yang sering dimanfaatkan untuk mengonfirmasi kekuatan suatu tren (Appel, 2005).

Primary evidence:
- [Primary source](https://www.informit.com/store/technical-analysis-power-tools-for-active-investors-9780131479029)

Proposed minimal bibliography: Appel, G., 2005. Technical Analysis: Power Tools for Active Investors. New Jersey: FT Press.

[Original authored book scan; third-party host](https://healholistic.wordpress.com/wp-content/uploads/2013/08/technical-analysis-power-tools-for-active-investors-gerald-appel.pdf)

## R002: METADATA_CORRECTED

Original: Bergstra, J. dan Bengio, Y., 2012. Random search for hyper-parameter optimization. Journal of Machine Learning Research, 13(2), hlm. 281–305.

Verified metadata: James Bergstra; Yoshua Bengio (2012). Random Search for Hyper-Parameter Optimization. Journal of Machine Learning Research. 13(10); 281–305. DOI: none verified / not supplied

Claim support: **SUPPORTED WITH QUALIFICATION**. Official JMLR gives article indicator 10, not 2. Random search efficiency is supported on studied hyperparameter spaces, not a universal guarantee. Currently uncited by name; appropriate existing source for repairing B365.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://jmlr.org/papers/v13/bergstra12a.html)

Proposed minimal bibliography: Bergstra, J. dan Bengio, Y., 2012. Random search for hyper-parameter optimization. Journal of Machine Learning Research, 13(10), hlm. 281–305.
Correction evidence: old metadata above; new metadata immediately above; reason and source URLs explicitly recorded in JSON metadata_correction.

## R003: METADATA_CORRECTED

Original: Biau, G., 2012. Analysis of a random forest model. Journal of Machine Learning Research, 13, hlm. 1063–1095.

Verified metadata: Gérard Biau (2012). Analysis of a Random Forests Model. Journal of Machine Learning Research. 13(38); 1063–1095. DOI: none verified / not supplied

Claim support: **SUPPORTED WITH QUALIFICATION**. Title uses Random Forests, plural. Official journal gives article indicator 38. Consistency/sparsity result is for the analyzed forest model and assumptions; not universal NVDA superiority. No current named body citation.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://jmlr.org/papers/v13/biau12a.html)

Proposed minimal bibliography: Biau, G., 2012. Analysis of a random forests model. Journal of Machine Learning Research, 13(38), hlm. 1063–1095.
Correction evidence: old metadata above; new metadata immediately above; reason and source URLs explicitly recorded in JSON metadata_correction.

## R004: VERIFIED

Original: Bollinger, J., 2001. Bollinger on Bollinger Bands. New York: McGraw-Hill Education.

Verified metadata: John Bollinger (2001). Bollinger on Bollinger Bands. McGraw-Hill Education. ; . DOI: none verified / not supplied

Claim support: **SUPPORTED WITH QUALIFICATION**. Book metadata verified by publisher. Construction corroborated independently by author rules 9 and 12: 20-period and 2 SD are defaults, traditional center line SMA. Rules 6 and 14 reject guaranteed buy/sell and distribution/significance interpretations. Book itself not fully accessed.

Body citation locations: B268
B268: Bollinger Bands terdiri dari tiga garis yang dibentuk di sekitar SMA, berfungsi sebagai batas volatilitas dinamis (Bollinger, 2001). Bentuk persamaan matematisnya dirumuskan sebagai berikut:

Primary evidence:
- [Primary source](https://www.mheducation.com/highered/mhp/product/bollinger-bollinger-bands.html)
- [Primary source](https://www.bollingerbands.com/bollinger-band-rules)

Proposed minimal bibliography: Bollinger, J., 2001. Bollinger on Bollinger Bands. New York: McGraw-Hill Education.

## R005: VERIFIED

Original: Breiman, L., 2001. Random forests. Machine Learning, 45(1), hlm. 5–32.

Verified metadata: Leo Breiman (2001). Random Forests. Machine Learning. 45(1); 5–32. DOI: 10.1023/A:1010933404324

Claim support: **SUPPORTED**. Author PDF sections 11–12 supports regression averaging and random feature selection on top of bagging. Existing B340 describes method, not superior forecasting. Published journal pagination verified separately from 33-page author manuscript.

Body citation locations: B340
B340: Random Forest merupakan algoritma berbasis metode Bagging yang membangun sejumlah besar pohon keputusan secara paralel pada subset data yang diambil secara acak (bootstrapping). Prediksi akhir untuk kasus regresi diperoleh dengan merata-ratakan keluaran seluruh pohon (Breiman, 2001). Bentuk persamaan matematisnya dirumuskan sebagai berikut:

Primary evidence:
- [Primary source](https://link.springer.com/article/10.1023/A:1010933404324)
- [Primary source](https://api.crossref.org/works/10.1023/A:1010933404324)
- [Primary source](https://www.stat.berkeley.edu/~breiman/randomforest2001.pdf)

Proposed minimal bibliography: Breiman, L., 2001. Random forests. Machine Learning, 45(1), hlm. 5–32. https://doi.org/10.1023/A:1010933404324.

## R006: VERIFIED

Original: Cerqueira, V. dkk., 2020. Evaluating time series forecasting models: An empirical study on performance estimation methods. Machine Learning, 109(11), hlm. 1997–2028.

Verified metadata: Vitor Cerqueira; Luis Torgo; Igor Mozetič (2020). Evaluating time series forecasting models: an empirical study on performance estimation methods. Machine Learning. 109(11); 1997–2028. DOI: 10.1007/s10994-020-05910-7

Claim support: **SUPPORTED WITH QUALIFICATION**. Publisher abstract supports time dependence caveats, blocked CV for stationary data, repeated holdout for nonstationary data. Does not prove a single 80/20 split optimal, gap=0 independence, or fully blind holdout. No current named citation.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://link.springer.com/article/10.1007/s10994-020-05910-7)
- [Primary source](https://api.crossref.org/works/10.1007/s10994-020-05910-7)

Proposed minimal bibliography: Cerqueira, V., Torgo, L. dan Mozetič, I., 2020. Evaluating time series forecasting models: An empirical study on performance estimation methods. Machine Learning, 109(11), hlm. 1997–2028. https://doi.org/10.1007/s10994-020-05910-7.

## R007: VERIFIED

Original: Chen, T. dan Guestrin, C., 2016. XGBoost: A scalable tree boosting system. Dalam: Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, hlm. 785–794.

Verified metadata: Tianqi Chen; Carlos Guestrin (2016). XGBoost: A Scalable Tree Boosting System. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. ; 785–794. DOI: 10.1145/2939672.2939785

Claim support: **SUPPORTED WITH QUALIFICATION**. Author primary full text section 2.1 eq2 describes loss plus tree complexity penalty; regularization helps control overfitting, not universally unique/better stock accuracy. Crossref confirms publication metadata/pages. Appropriate existing replacement citation for B350.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://arxiv.org/abs/1603.02754)
- [Primary source](https://api.crossref.org/works/10.1145/2939672.2939785)
- [Primary source](https://arxiv.org/html/1603.02754v3)

Proposed minimal bibliography: Chen, T. dan Guestrin, C., 2016. XGBoost: A scalable tree boosting system. Dalam: Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, hlm. 785–794. https://doi.org/10.1145/2939672.2939785.

## R008: CLAIM_NEEDS_QUALIFICATION

Original: Cho, K. dkk., 2014. Learning phrase representations using RNN encoder-decoder for statistical machine translation. Dalam: Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP), hlm. 1724–1734.

Verified metadata: Kyunghyun Cho; Bart van Merriënboer; Caglar Gulcehre; Dzmitry Bahdanau; Fethi Bougares; Holger Schwenk; Yoshua Bengio (2014). Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation. Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP). ; 1724–1734. DOI: 10.3115/v1/D14-1179

Claim support: **SUPPORTED WITH QUALIFICATION**. Section2.3/P1726 supports reset/update gates, simpler computation and adaptive timescales. B319 must qualify preservation of temporal ability as architecture design, not guaranteed same performance on NVDA. B333 update gate combines retention/update roles as an analogy, not literal LSTM gate fusion.

Body citation locations: B319; B333
B319: Gated Recurrent Unit (GRU) merupakan penyederhanaan arsitektur LSTM yang diusulkan oleh Cho dkk. (2014). GRU menggabungkan forget gate dan input gate menjadi sebuah update gate tunggal, sehingga kompleksitas komputasi berkurang namun kemampuan menangkap dependensi temporal tetap terjaga.
B333:  : keluaran update gate pada waktu , mengontrol seberapa banyak informasi lama dipertahankan . Update gate pada hakikatnya menggabungkan peran dari forget gate dan input gate yang ada pada arsitektur LSTM konvensional, menjadikannya mekanisme utama untuk memutuskan porsi memori masa lalu yang relevan untuk dibawa ke langkah komputasi selanjutnya (Cho dkk., 2014).

Primary evidence:
- [Primary source](https://aclanthology.org/D14-1179/)
- [Primary source](https://aclanthology.org/D14-1179.pdf)

Proposed minimal bibliography: Cho, K. dkk., 2014. Learning phrase representations using RNN encoder-decoder for statistical machine translation. Dalam: Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP), hlm. 1724–1734. https://doi.org/10.3115/v1/D14-1179.

## R009: CLAIM_NEEDS_QUALIFICATION

Original: Chollet, F., 2015. Keras: Deep Learning for humans. [daring] Tersedia di: https://github.com/keras-team/keras [Diakses 1 Agustus 2024].

Verified metadata: François Chollet; Keras Contributors (2015). Keras. Keras software repository. ; . DOI: none verified / not supplied

Claim support: **UNSUPPORTED**. Official software citation confirms Keras release 2015-03-27 and contributors. B365 attributes KerasTuner and random-search efficiency to this Keras reference: unsupported by Keras 2015. Repair with official KerasTuner 2019 reference and Bergstra 2012. Historical accessed 1 Aug 2024 remains manuscript assertion, not verified browsing event.

Body citation locations: B365
B365: Performa algoritma deep learning sangat bergantung pada kombinasi hyperparameter yang ditetapkan sebelum proses pelatihan dimulai. Keras Tuner adalah pustaka (library) Python yang mengotomatiskan pencarian kombinasi hyperparameter terbaik. Metode RandomSearch dalam Keras Tuner mengeksplorasi ruang pencarian (search space) secara acak namun terarah, yang terbukti lebih efisien daripada pencarian kisi (grid search) konvensional, khususnya pada ruang parameter berdimensi tinggi. (Chollet, 2015).

Primary evidence:
- [Primary source](https://raw.githubusercontent.com/keras-team/keras/master/CITATION.cff)
- [Primary source](https://github.com/keras-team/keras)
- [Primary source](https://keras.io/keras_tuner/)

Proposed minimal bibliography: Chollet, F. dkk., 2015. Keras. [daring] Tersedia di: https://github.com/keras-team/keras [Diakses 1 Agustus 2024].

## R010: DUPLICATE

Original: Chollet, F., 2015. Keras: Deep Learning for humans. [daring] Tersedia di: https://github.com/keras-team/keras.

Verified metadata: François Chollet; Keras Contributors (2015). Keras. Keras software repository. ; . DOI: none verified / not supplied

Claim support: **UNSUPPORTED**. Same author/year/title/project URL as R009; absence of access date does not identify different work. Preserve both inventory IDs; remove R010 only in verified bibliography repair. Shares unsupported B365 attribution with R009.

Body citation locations: B365
B365: Performa algoritma deep learning sangat bergantung pada kombinasi hyperparameter yang ditetapkan sebelum proses pelatihan dimulai. Keras Tuner adalah pustaka (library) Python yang mengotomatiskan pencarian kombinasi hyperparameter terbaik. Metode RandomSearch dalam Keras Tuner mengeksplorasi ruang pencarian (search space) secara acak namun terarah, yang terbukti lebih efisien daripada pencarian kisi (grid search) konvensional, khususnya pada ruang parameter berdimensi tinggi. (Chollet, 2015).

Primary evidence:
- [Primary source](https://raw.githubusercontent.com/keras-team/keras/master/CITATION.cff)
- [Primary source](https://github.com/keras-team/keras)

Proposed minimal bibliography: remove verified duplicate R010; retain inventory record and map its citation to R009

## R011: VERIFIED

Original: Chung, J., Gulcehre, C., Cho, K. dan Bengio, Y., 2014. Empirical Evaluation of Gated Recurrent Neural Networks on Sequence Modeling. arXiv preprint arXiv:1412.3555.

Verified metadata: Junyoung Chung; Caglar Gulcehre; KyungHyun Cho; Yoshua Bengio (2014). Empirical Evaluation of Gated Recurrent Neural Networks on Sequence Modeling. arXiv preprint arXiv:1412.3555. ; . DOI: 10.48550/arXiv.1412.3555

Claim support: **SUPPORTED WITH QUALIFICATION**. Primary full text section 3.2 supports reset gate controlling previous-state contribution. Empirical tests are speech/music; B334 should say input sequence, not imply demonstrated relevance inference specifically for stock prices.

Body citation locations: B334
B334:  : keluaran reset gate pada waktu , mengontrol relevansi informasi masa lalu . Secara spesifik, reset gate memungkinkan model untuk menjatuhkan atau 'melupakan' status tersembunyi sebelumnya secara drastis jika informasi tersebut dinilai sudah tidak relevan dengan konteks input harga saham yang baru (Chung dkk., 2014).

Primary evidence:
- [Primary source](https://arxiv.org/abs/1412.3555)
- [Primary source](https://arxiv.org/html/1412.3555v1)

Proposed minimal bibliography: Chung, J., Gulcehre, C., Cho, K. dan Bengio, Y., 2014. Empirical evaluation of gated recurrent neural networks on sequence modeling. arXiv preprint arXiv:1412.3555. https://doi.org/10.48550/arXiv.1412.3555.

## R012: METADATA_CORRECTED

Original: Dickey, D.A. dan Fuller, W.A., 1979. Distribution of the Estimators for Autoregressive Time Series with a Unit Root. Journal of the American Statistical Association, 74(366), hlm. 427-431.

Verified metadata: David A. Dickey; Wayne A. Fuller (1979). Distribution of the Estimators for Autoregressive Time Series with a Unit Root. Journal of the American Statistical Association. 74(366a); 427–431. DOI: 10.1080/01621459.1979.10482531

Claim support: **SOURCE NOT ACCESSIBLE**. Crossref and publisher search metadata confirm issue 366a; PDF access403. No current named body citation; this original unit-root paper does not alone document every modern ADF implementation choice. JSTOR DOI10.2307/2286348 is an alternate identifier, not invented. No source-content claim certified.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://api.crossref.org/works/10.1080/01621459.1979.10482531)
- [Primary source](https://www.tandfonline.com/doi/abs/10.1080/01621459.1979.10482531)

Proposed minimal bibliography: Dickey, D.A. dan Fuller, W.A., 1979. Distribution of the estimators for autoregressive time series with a unit root. Journal of the American Statistical Association, 74(366a), hlm. 427–431. https://doi.org/10.1080/01621459.1979.10482531.
Correction evidence: old metadata above; new metadata immediately above; reason and source URLs explicitly recorded in JSON metadata_correction.

## R013: CLAIM_NEEDS_QUALIFICATION

Original: Dietterich, T.G., 2000. Ensemble Methods in Machine Learning. Dalam: Multiple Classifier Systems. Springer, hlm. 1-15.

Verified metadata: Thomas G. Dietterich (2000). Ensemble Methods in Machine Learning. Multiple Classifier Systems; Lecture Notes in Computer Science. 1857; 1–15. DOI: 10.1007/3-540-45014-9_1

Claim support: **UNSUPPORTED**. B338 blanket independent training and statistically significant reductions of both bias and variance are unsupported. Author primary section2 describes statistical/computational/representational reasons ensembles may improve. Boosting sequential dependency also contradicts blanket independently trained claim.

Body citation locations: B338
B338: Ensemble Learning adalah paradigma di mana beberapa model prediktif dasar (weak learners) dilatih secara mandiri untuk memecahkan masalah yang sama, kemudian prediksinya digabungkan guna menghasilkan satu keluaran yang lebih akurat (strong learner). Paradigma ini terbagi ke dalam dua strategi utama: Bagging (melatih model secara paralel pada subset data yang berbeda) dan Boosting (melatih model secara sekuensial di mana setiap model baru berfokus memperbaiki kesalahan model sebelumnya). Pendekatan ansambel ini secara statistik terbukti mampu mereduksi varians dan bias secara signifikan (Dietterich, 2000).

Primary evidence:
- [Primary source](https://link.springer.com/chapter/10.1007/3-540-45014-9_1)
- [Primary source](https://web.engr.oregonstate.edu/~tgd/publications/mcs-ensembles.pdf)

Proposed minimal bibliography: Dietterich, T.G., 2000. Ensemble methods in machine learning. Dalam: Multiple Classifier Systems. Lecture Notes in Computer Science, 1857. Springer, hlm. 1–15. https://doi.org/10.1007/3-540-45014-9_1.

## R014: VERIFIED

Original: Fama, E.F., 1970. Efficient capital markets: A review of theory and empirical work. The Journal of Finance, 25(2), hlm. 383–417.

Verified metadata: Eugene F. Fama (1970). Efficient Capital Markets: A Review of Theory and Empirical Work. The Journal of Finance. 25(2); 383–417. DOI: 10.2307/2325486

Claim support: **SOURCE NOT ACCESSIBLE**. Publisher verifies title/year/venue/pages; Crossref JSTOR record and author's institution establish sole author Fama. Wiley shows Malkiel as session chairman, not paper coauthor; do not blindly add him. Full text not accessed; B231 EMH content not certified from metadata. Financial theory is contextual, not evidence current NVDA empirics satisfy it.

Body citation locations: B231
B231: Pembahasan mengenai prediktabilitas harga saham tidak dapat dilepaskan dari Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) yang diajukan oleh Fama (1970). Hipotesis ini menyatakan bahwa harga aset secara penuh dan segera mencerminkan seluruh informasi yang tersedia di pasar. Dalam bentuknya yang paling lemah (weak-form efficiency), EMH mengklaim bahwa informasi historis mengenai harga dan volume transaksi tidak dapat digunakan untuk menghasilkan keuntungan abnormal secara konsisten di masa depan. Implikasi langsung dari EMH terhadap penelitian ini adalah bahwa upaya prediksi harga saham menggunakan data historis secara teoretis seharusnya tidak menghasilkan keuntungan berlebih. Meskipun demikian, sejumlah besar penelitian empiris menunjukkan bahwa pasar saham individual—khususnya saham berkapitalisasi besar dengan volatilitas tinggi seperti NVIDIA—sering kali menunjukkan pola non-linear dan ketergantungan serial (serial dependency) yang dapat dieksploitasi oleh model machine learning non-parametrik (Gers dkk., 2000; Fischer dan Krauss, 2018). Kondisi ini memberikan justifikasi empiris bagi penelitian berbasis machine learning untuk memprediksi harga saham, sekaligus menempatkan penelitian ini dalam diskursus akademis yang lebih luas mengenai batas-batas efisiensi pasar. Di sisi lain, batas-batas efisiensi pasar ini telah dikritisi oleh Malkiel (2003) dan disempurnakan melalui Hipotesis Pasar Adaptif (Lo, 2004).

Primary evidence:
- [Primary source](https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.1970.tb00518.x)
- [Primary source](https://api.crossref.org/works/10.2307/2325486)
- [Primary source](https://www.lib.uchicago.edu/research/help/bibliographies/busfac/fama/)

Proposed minimal bibliography: Fama, E.F., 1970. Efficient capital markets: A review of theory and empirical work. The Journal of Finance, 25(2), hlm. 383–417. https://doi.org/10.2307/2325486.

## R015: CLAIM_NEEDS_QUALIFICATION

Original: Fischer, T. dan Krauss, C., 2018. Deep learning with long short-term memory networks for financial market predictions. European Journal of Operational Research, 270(2), hlm. 654–669.

Verified metadata: Thomas Fischer; Christopher Krauss (2018). Deep learning with long short-term memory networks for financial market predictions. European Journal of Operational Research. 270(2); 654–669. DOI: 10.1016/j.ejor.2017.11.054

Claim support: **SUPPORTED WITH QUALIFICATION**. Publisher/Crossref verify exact2018 metadata. Accessible author workingpaper2017 abstract+section1 examine S&P 500 1992–2015 directional classification; reported gains prior to transaction costs. Supports contextual stock application, not B231 NVDA specific exploitable dependencies or general LSTM superiority. Published fullpaper not accessed beyond preview.

Body citation locations: B231
B231: Pembahasan mengenai prediktabilitas harga saham tidak dapat dilepaskan dari Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) yang diajukan oleh Fama (1970). Hipotesis ini menyatakan bahwa harga aset secara penuh dan segera mencerminkan seluruh informasi yang tersedia di pasar. Dalam bentuknya yang paling lemah (weak-form efficiency), EMH mengklaim bahwa informasi historis mengenai harga dan volume transaksi tidak dapat digunakan untuk menghasilkan keuntungan abnormal secara konsisten di masa depan. Implikasi langsung dari EMH terhadap penelitian ini adalah bahwa upaya prediksi harga saham menggunakan data historis secara teoretis seharusnya tidak menghasilkan keuntungan berlebih. Meskipun demikian, sejumlah besar penelitian empiris menunjukkan bahwa pasar saham individual—khususnya saham berkapitalisasi besar dengan volatilitas tinggi seperti NVIDIA—sering kali menunjukkan pola non-linear dan ketergantungan serial (serial dependency) yang dapat dieksploitasi oleh model machine learning non-parametrik (Gers dkk., 2000; Fischer dan Krauss, 2018). Kondisi ini memberikan justifikasi empiris bagi penelitian berbasis machine learning untuk memprediksi harga saham, sekaligus menempatkan penelitian ini dalam diskursus akademis yang lebih luas mengenai batas-batas efisiensi pasar. Di sisi lain, batas-batas efisiensi pasar ini telah dikritisi oleh Malkiel (2003) dan disempurnakan melalui Hipotesis Pasar Adaptif (Lo, 2004).

Primary evidence:
- [Primary source](https://www.sciencedirect.com/science/article/pii/S0377221717310652)
- [Primary source](https://api.crossref.org/works/10.1016/j.ejor.2017.11.054)
- [Primary source](https://www.econstor.eu/bitstream/10419/157808/1/886576210.pdf)

Proposed minimal bibliography: Fischer, T. dan Krauss, C., 2018. Deep learning with long short-term memory networks for financial market predictions. European Journal of Operational Research, 270(2), hlm. 654–669. https://doi.org/10.1016/j.ejor.2017.11.054.

## R016: CLAIM_NEEDS_QUALIFICATION

Original: Gers, F.A., Schmidhuber, J. dan Cummins, F., 2000. Learning to forget: Continual prediction with LSTM. Neural Computation, 12(10), hlm. 2451–2471.

Verified metadata: Felix A. Gers; Jürgen Schmidhuber; Fred Cummins (2000). Learning to Forget: Continual Prediction with LSTM. Neural Computation. 12(10); 2451–2471. DOI: 10.1162/089976600300015015

Claim support: **UNSUPPORTED**. B231 cites architecture/benchmark paper as empirical stock market/NVDA evidence: unsupported. Primary author paper abstract supports adaptive forget gate to reset continuing LSTM memory; move citation to B280/B284–285 discussing modern forget gate extension. AuthorPDF accessible but text encoding corrupt; registry metadata and authorabstract corroborated.

Body citation locations: B231
B231: Pembahasan mengenai prediktabilitas harga saham tidak dapat dilepaskan dari Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) yang diajukan oleh Fama (1970). Hipotesis ini menyatakan bahwa harga aset secara penuh dan segera mencerminkan seluruh informasi yang tersedia di pasar. Dalam bentuknya yang paling lemah (weak-form efficiency), EMH mengklaim bahwa informasi historis mengenai harga dan volume transaksi tidak dapat digunakan untuk menghasilkan keuntungan abnormal secara konsisten di masa depan. Implikasi langsung dari EMH terhadap penelitian ini adalah bahwa upaya prediksi harga saham menggunakan data historis secara teoretis seharusnya tidak menghasilkan keuntungan berlebih. Meskipun demikian, sejumlah besar penelitian empiris menunjukkan bahwa pasar saham individual—khususnya saham berkapitalisasi besar dengan volatilitas tinggi seperti NVIDIA—sering kali menunjukkan pola non-linear dan ketergantungan serial (serial dependency) yang dapat dieksploitasi oleh model machine learning non-parametrik (Gers dkk., 2000; Fischer dan Krauss, 2018). Kondisi ini memberikan justifikasi empiris bagi penelitian berbasis machine learning untuk memprediksi harga saham, sekaligus menempatkan penelitian ini dalam diskursus akademis yang lebih luas mengenai batas-batas efisiensi pasar. Di sisi lain, batas-batas efisiensi pasar ini telah dikritisi oleh Malkiel (2003) dan disempurnakan melalui Hipotesis Pasar Adaptif (Lo, 2004).

Primary evidence:
- [Primary source](https://api.crossref.org/works/10.1162/089976600300015015)
- [Primary source](https://sferics.idsia.ch/pub/juergen/FgGates-NC.pdf)
- [Primary source](https://pubmed.ncbi.nlm.nih.gov/11032042/)

Proposed minimal bibliography: Gers, F.A., Schmidhuber, J. dan Cummins, F., 2000. Learning to forget: Continual prediction with LSTM. Neural Computation, 12(10), hlm. 2451–2471. https://doi.org/10.1162/089976600300015015.

## R017: METADATA_CORRECTED

Original: Gholamy, A., Kreinovich, V. dan Kosheleva, O., 2018. Why 70/30 or 80/20 Relation Between Training and Testing Sets: A Pedagogical Explanation. Texas: University of Texas at El Paso.

Verified metadata: Afshin Gholamy; Vladik Kreinovich; Olga Kosheleva (2018). Why 70/30 or 80/20 Relation Between Training and Testing Sets: A Pedagogical Explanation. University of Texas at El Paso, Departmental Technical Reports (CS). UTEP-CS-18-09; . DOI: none verified / not supplied

Claim support: **SUPPORTED WITH QUALIFICATION**. Repository identifies technical report, February 2018, not simply unspecified Texas book. General pedagogical split explanation is not time-series chronology/holdout-independence proof. No current named body citation. No DOI displayed by primary record; leave blank.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://scholarworks.utep.edu/cs_techrep/1209/)
- [Primary source](https://cs.utep.edu/vladik/2018/tr18-09.pdf)

Proposed minimal bibliography: Gholamy, A., Kreinovich, V. dan Kosheleva, O., 2018. Why 70/30 or 80/20 relation between training and testing sets: A pedagogical explanation. Technical Report UTEP-CS-18-09. University of Texas at El Paso. https://scholarworks.utep.edu/cs_techrep/1209/.
Correction evidence: old metadata above; new metadata immediately above; reason and source URLs explicitly recorded in JSON metadata_correction.

## R018: CLAIM_NEEDS_QUALIFICATION

Original: Goodfellow, I., Bengio, Y. dan Courville, A., 2016. Deep Learning. Cambridge: MIT Press.

Verified metadata: Ian Goodfellow; Yoshua Bengio; Aaron Courville (2016). Deep Learning. MIT Press. ; . DOI: none verified / not supplied

Claim support: **SUPPORTED WITH QUALIFICATION**. Author official citation and chapter1 hierarchy support B278 learned hierarchical representations. RMSE squared-error weighting is mathematical, but subjective 'metrik sangat ketat' B368 is not a cited comparative theorem; drop adjective. Book not universal assurance financial DL superiority.

Body citation locations: B278; B368
B278: Deep Learning merupakan bentuk mutakhir dari machine learning yang terinspirasi dari struktur jaringan saraf biologis. Arsitektur ini memiliki banyak lapisan tersembunyi (hidden layers) yang memungkinkannya mengekstraksi representasi fitur secara hierarkis dari data berdimensi tinggi (Goodfellow dkk., 2016).
B368: 1. Root Mean Squared Error (RMSE) yang dirumuskan sebagai berikut: RMSE mengukur akar dari rata-rata kuadrat kesalahan antara nilai prediksi dan aktual. Karena sifat penguadratannya, RMSE memberikan penalti yang lebih besar terhadap kesalahan prediksi yang bernilai ekstrem (outlier), menjadikannya metrik evaluasi yang sangat ketat (Goodfellow dkk., 2016).

Primary evidence:
- [Primary source](https://www.deeplearningbook.org/)
- [Primary source](https://www.deeplearningbook.org/contents/intro.html)

Proposed minimal bibliography: Goodfellow, I., Bengio, Y. dan Courville, A., 2016. Deep Learning. Cambridge: MIT Press.

## R019: VERIFIED

Original: Gu, S., Kelly, B. dan Xiu, D., 2020. Empirical Asset Pricing via Machine Learning. The Review of Financial Studies, 33(5), hlm. 2223-2273.

Verified metadata: Shihao Gu; Bryan Kelly; Dacheng Xiu (2020). Empirical Asset Pricing via Machine Learning. The Review of Financial Studies. 33(5); 2223–2273. DOI: 10.1093/rfs/hhaa009

Claim support: **SUPPORTED WITH QUALIFICATION**. Author-hosted final published PDF supports nonlinear predictor interactions for expected excess returns/riskpremiums. No current named body citation or R² threshold claim found; legacy claim that R² 0.25/0.3 validates NVDA price forecast would be unsupported and not transferable from return prediction.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://dachxiu.chicagobooth.edu/download/ML.pdf)
- [Primary source](https://api.crossref.org/works/10.1093/rfs/hhaa009)
- [Primary source](https://academic.oup.com/rfs/article/33/5/2223/5758276)

Proposed minimal bibliography: Gu, S., Kelly, B. dan Xiu, D., 2020. Empirical asset pricing via machine learning. The Review of Financial Studies, 33(5), hlm. 2223–2273. https://doi.org/10.1093/rfs/hhaa009.

## R020: VERIFIED

Original: Han, J., Kamber, M. dan Pei, J., 2011. Data Mining: Concepts and Techniques. Edisi ke-3. Waltham: Morgan Kaufmann.

Verified metadata: Jiawei Han; Micheline Kamber; Jian Pei (2011). Data Mining: Concepts and Techniques. Morgan Kaufmann. 3rd edition; . DOI: none verified / not supplied

Claim support: **SOURCE NOT ACCESSIBLE**. Publisher author/year/title/edition verified, author's official bk3 page confirmsMorgan Kaufmann 2011. No current named body citation. Publisherdescription accessible but full textbook not read; cannot certify page-specific formulas or scaling claims. ISBN 9780123814791; no DOI added.

Body citation locations: no named author-year citation in current before-manuscript body

Primary evidence:
- [Primary source](https://shop.elsevier.com/books/data-mining-concepts-and-techniques/han/978-0-12-381479-1)
- [Primary source](https://hanj.cs.illinois.edu/bk3/)

Proposed minimal bibliography: Han, J., Kamber, M. dan Pei, J., 2011. Data Mining: Concepts and Techniques. Edisi ke-3. Waltham: Morgan Kaufmann.

## R021: METADATA_CORRECTED

Original: He, X. dkk., 2018. Random forest as a predictive analytics alternative to regression. Journal of Big Data Analytics, 5(1), hlm. 1–25.

Verified metadata: Lingjun He; Richard A. Levine; Juanjuan Fan; Joshua Beemer; Jeanne Stronach (2018). Random Forest as a Predictive Analytics Alternative to Regression in Institutional Research. Practical Assessment, Research & Evaluation. 23(1), article 1; 1–16. DOI: 10.7275/1wpr-m024

Claim support: **SUPPORTED WITH QUALIFICATION**. Intended paper established via primary publisher PDF and DataCite API. Correct author initial L, full title, venue, volume/article and16 pages. PDF abstract and sections2–3 concern highereducation/simulations, not financial forecasting. B405 can retain context with explicitdomain; table408 full title should be corrected. DataCite incorrectly separates first author's personal name; PDF controls.

Body citation locations: B405; B408
B405: He dkk. (2018) dicantumkan sebagai konteks penggunaan Random Forest. Klaim ketangguhan umum atau superioritas atas regresi tidak digunakan untuk menyimpulkan hasil NVDA; rincian sumber perlu diverifikasi pada audit bibliografi lanjutan.
B408: NoPeneliti (Tahun)Judul PenelitianMetode / AlgoritmaPerbedaan dengan Penelitian Ini1Oktaviani dkk. (2025)Forecasting NVIDIA Stock Prices Using LSTM and RFLSTM, Random ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.2Muncharaz (2020)Comparing Classic Time Series Models and LSTMLSTM, ARIMA, VARIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.3Liu, He & Chen (2024)POY Price Prediction Based on XGBoostXGBoostIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.4He dkk. (2018)Random Forest as Predictive Analytics AlternativeRandom ForestIdentitas/isi sumber perlu verifikasi primer; tanpa klaim hasil kuantitatif.5Penelitian Ini (2026)Perbandingan Deep Learning dan Ensemble Learning untuk Saham NVIDIALSTM, GRU, XGBoost, Random ForestH+1 Close_(t+1), jendela identik 60×25, final holdout kronologis; persistence sebagai reference baseline.

Primary evidence:
- [Primary source](https://openpublishing.library.umass.edu/pare/article/1665/galley/1616/download/)
- [Primary source](https://api.datacite.org/dois/10.7275/1wpr-m024)

Proposed minimal bibliography: He, L., Levine, R.A., Fan, J., Beemer, J. dan Stronach, J., 2018. Random forest as a predictive analytics alternative to regression in institutional research. Practical Assessment, Research & Evaluation, 23(1), hlm. 1–16. https://doi.org/10.7275/1wpr-m024.
Correction evidence: old metadata above; new metadata immediately above; reason and source URLs explicitly recorded in JSON metadata_correction.

## R022: CLAIM_NEEDS_QUALIFICATION

Original: Hochreiter, S. dan Schmidhuber, J., 1997. Long short-term memory. Neural Computation, 9(8), hlm. 1735–1780.

Verified metadata: Sepp Hochreiter; Jürgen Schmidhuber (1997). Long Short-Term Memory. Neural Computation. 9(8); 1735–1780. DOI: 10.1162/neco.1997.9.8.1735

Claim support: **SUPPORTED WITH QUALIFICATION**. AuthorPDF and Crossref verify original LSTM mechanism. B280 memory and vanishinggradient context supported. Modernforget gate derivationB284–317 should distinguish Gers 2000 extension from1997 original and cite it at B284/285. No guaranteed NVDA superiority supported.

Body citation locations: B280
B280: Recurrent Neural Network (RNN) konvensional seringkali gagal dalam mempelajari deret waktu yang panjang akibat masalah vanishing gradient. Untuk mengatasi kelemahan ini, Hochreiter dan Schmidhuber (1997) memperkenalkan arsitektur Long Short-Term Memory (LSTM) yang dilengkapi dengan sel ingatan (cell state) beserta serangkaian mekanisme gerbang (gates).

Primary evidence:
- [Primary source](https://www.bioinf.jku.at/publications/older/2604.pdf)
- [Primary source](https://api.crossref.org/works/10.1162/neco.1997.9.8.1735)

Proposed minimal bibliography: Hochreiter, S. dan Schmidhuber, J., 1997. Long short-term memory. Neural Computation, 9(8), hlm. 1735–1780. https://doi.org/10.1162/neco.1997.9.8.1735.

## Material claim repairs

### B231: UNSUPPORTED as currently worded

Supporting source location: Fischer/Krauss author working paper abstract and section 1; Gers paper abstract
Minimal proposed wording: Penelitian Fischer dan Krauss (2018) menerapkan LSTM pada prediksi arah saham konstituen S&P 500 dan melaporkan hasil dalam pengaturan evaluasinya. Temuan tersebut memberi konteks penggunaan model recurrent pada data finansial, tetapi tidak membuktikan ketergantungan serial yang dapat dieksploitasi pada NVDA atau keunggulan pada target harga H+1 penelitian ini.
Note: Retain EMH discussion if independently supported; remove Gers from financial empirical assertion and attach it to forget gate mechanism.

### B280: SUPPORTED WITH QUALIFICATION

Supporting source location: Original LSTM article abstract; Gers abstract
Minimal proposed wording: Hochreiter dan Schmidhuber (1997) memperkenalkan LSTM dengan sel memori dan gerbang untuk mengatasi pembelajaran dependensi panjang. Mekanisme forget gate dikembangkan oleh Gers dkk. (2000) untuk pengolahan aliran masukan berkelanjutan.
Note: Preserves architecture content; appropriately attributes modern forget gate equations B284–317.

### B319: SUPPORTED WITH QUALIFICATION

Supporting source location: Cho section 2.3; Chung section 3.2
Minimal proposed wording: GRU diusulkan oleh Cho dkk. (2014) sebagai unit recurrent dengan update gate dan reset gate serta komputasi yang lebih sederhana. Gerbang tersebut mengatur kontribusi keadaan sebelumnya dan masukan baru; kinerja pada tugas tertentu tetap memerlukan evaluasi.

### B334: SUPPORTED WITH QUALIFICATION

Minimal proposed wording: Reset gate mengatur kontribusi keadaan tersembunyi sebelumnya dalam pembentukan keadaan kandidat (Chung dkk., 2014).
Note: Avoid task-specific semantic relevance claim as a guaranteed property.

### B338: UNSUPPORTED as currently worded

Supporting source location: Dietterich section 2, printed pp.2–4; figure 1
Short verified quotation: Three fundamental reasons why an ensemble may work better than a single classifier
Minimal proposed wording: Ensemble learning menggabungkan prediksi beberapa model dasar. Bagging membentuk model pada sampel ulang data, sedangkan boosting membentuk model secara berurutan. Penggabungan model dapat memperbaiki prediksi bergantung pada keragaman model, data, dan mekanisme penggabungannya (Dietterich, 2000).

### B350: SUPPORTED WITH QUALIFICATION using existing replacement citation

Supporting source location: Chen/Guestrin section 2.1, equation 2
Short verified quotation: The second term Ω penalizes the complexity of the model
Minimal proposed wording: XGBoost menggunakan objektif yang memadukan fungsi loss dan penalti kompleksitas pohon untuk membantu mengendalikan overfitting (Chen dan Guestrin, 2016).
Note: No unique regularization or universal performance superiority claim.

### B365: UNSUPPORTED with Chollet2015 alone; repair supported by KerasTuner2019 and Bergstra2012

Supporting source location: Official KerasTuner page Citing KerasTuner; JMLR abstract
Minimal proposed wording: KerasTuner mengotomatiskan pencarian hiperparameter melalui ruang pencarian yang ditentukan, termasuk algoritma RandomSearch (O'Malley dkk., 2019). RandomSearch mengambil konfigurasi secara acak; Bergstra dan Bengio (2012) menunjukkan efisiensi random search dibanding grid search pada ruang hiperparameter yang mereka teliti.

### B368: SUPPORTED WITH QUALIFICATION

Minimal proposed wording: RMSE mengukur akar rata-rata kuadrat kesalahan antara prediksi dan aktual. Penguadratan memberi bobot lebih besar pada kesalahan yang besar.
Note: Drop subjective very strict metric label; formula is mathematical identity.

### B405: SUPPORTED WITH QUALIFICATION

Supporting source location: He publisher PDF p.1 abstract; pp.2–3
Minimal proposed wording: He dkk. (2018) membahas Random Forest dalam riset institusional pendidikan tinggi. Sumber ini menjadi konteks karakteristik metode, bukan bukti superioritas pada prediksi saham NVDA.

### B408: METADATA_CORRECTED

Table title: Random Forest as a Predictive Analytics Alternative to Regression in Institutional Research. Table scope: Domain pendidikan tinggi dan simulasi; tidak mengevaluasi prakiraan saham NVDA.

## Optional one-reference repair for KerasTuner

O'Malley, T. dkk., 2019. KerasTuner. [daring] Tersedia di: https://github.com/keras-team/keras-tuner. [Diakses 2 Oktober 2026].

Official preferred authors: Tom O'Malley; Elie Bursztein; James Long; François Chollet; Haifeng Jin; Luca Invernizzi; others. [Official KerasTuner citation instructions](https://keras.io/keras_tuner/) and [repository citation](https://github.com/keras-team/keras-tuner) verify the 2019 software entry. This is a repair candidate, not an invented historical administrative completion.

## Access limitations
- R012 original article full text inaccessible; currently uncited in body.
- R014 full EMH article text inaccessible; metadata and author identity established.
- R020 full textbook inaccessible; currently uncited in body.
- R015 publication preview and author 2017 predecessor accessible; never presented the predecessor as the 2018 published full text.

## R001 claim support update

The original authored book scan was actually read in memory at chapter 8, printed pages166–167 (PDF indices186–187). It supports the12/26 EMA difference and zero-line construction in B261. The publisher remains metadata authority; the scan is hosted by a third party and is identified as such. Claim support is now SUPPORTED WITH QUALIFICATION: a technical indicator definition does not guarantee predictive profit.

[Original Appel book text scan](https://healholistic.wordpress.com/wp-content/uploads/2013/08/technical-analysis-power-tools-for-active-investors-gerald-appel.pdf)
