# Phase 7A — alur pembelaan naskah rilis

Acuan: [DEFENSE_SOURCE_OF_TRUTH.md](DEFENSE_SOURCE_OF_TRUTH.md) dan [DEFENSE_NUMBER_SHEET.md](DEFENSE_NUMBER_SHEET.md). Naskah otoritatif adalah release/SKRIPSI_SIDANG_CANDIDATE.docx/PDF, checkpoint Phase 6R `21dc29fa8e7128ccfeb062bc39b0ba2ce7f3f5d6`, 62 halaman fisik. Peta ini menyiapkan alur argumentasi, bukan membuat slide atau memulai Phase 7B. Urutan: masalah → metode yang dibandingkan → kontrak/isolasi → hasil/baseline → kesimpulan terbatas.

## BAB I — Pertanyaan dan ruang lingkup

**Main point:** Menetapkan studi kasus NVDA dan perbandingan deskriptif H+1, bukan sistem investasi.

**Evidence:** §1.1–1.5/1.7 (PDF fisik 14–18); target/origin/counts pada run_manifest.json.

**Likely examiner challenge:** Apa gap/novelty, dan mengapa tidak menerima H1?

**Safest answer:** Kontribusi saya perbandingan empat implementasi dengan target/informasi dan holdout yang sama. Tidak ada tinjauan sistematis yang membuktikan ini studi pertama atau uji konfirmatori prespecified.

**Do not overclaim:** Tidak mengklaim algoritma baru, first-ever, profit, hipotesis statistik diterima atau representasi seluruh pasar.

## BAB II — Mekanisme dan alasan representasi

**Main point:** Jelaskan recurrent gates, bagging/random features dan boosting sebagai mekanisme, lalu bedakan level error dan tanda arah.

**Evidence:** §2.1.4–2.1.11/2.2–2.3 (PDF 19–34); empat diagram metodologi tervalidasi ada di keseluruhan naskah; teori bukan hasil NVDA.

**Likely examiner challenge:** Apakah teori/literatur menjamin neural menang atau flattening merusak waktu?

**Safest answer:** Tidak. LSTM/GRU memakai dimensi recurrent eksplisit; pohon memiliki lag-position columns. Literatur memberi konteks, tidak memindahkan angka kinerja atau menjamin hasil studi ini.

**Do not overclaim:** Tidak mengklaim gate membuktikan sebab ranking, semua ensemble mengurangi semua jenis galat, atau angka studi lain sebagai pembanding eksperimen NVDA yang setara.

## BAB III — Pipeline dan isolasi

**Main point:** Uraikan load/filter→25 fitur→label berikutnya→60×25 samples→chronological splits→isolated selection→fresh pre-test fit→common evaluator/baseline.

**Evidence:** §3.1–3.8, Tabel 3.1–3.6, Gambar 3.1–3.2 (PDF 35–44); run_manifest/hyperparameters_final dan canonical source/trace.

**Likely examiner challenge:** Close_t legal? Window overlap leakage? Budget adil? Test dipakai stopping?

**Safest answer:** Origin setelah t tutup membuat Close_t sah; target di luar window. Label train tersedia pada evaluation origin; scaler train-only dan test tidak masuk selection/stopping/eval_set. Informasi sama, budget dan bias induktif berbeda; legacy exposure tetap diakui.

**Do not overclaim:** Tidak menyebut holdout blind dalam semua sejarah, overlap independen, window60/fitur25 optimal, scaler certifying vendor semantics, atau budget setara.

## BAB IV — Tampilkan hasil yang tidak nyaman secara utuh

**Main point:** Pisahkan ranking level (GRU antar-primary), ranking DA (RF antar-primary), dan persistence yang jauh lebih kuat di level; lalu diagnostics tanpa sebab tunggal.

**Evidence:** §4.1–4.7, Tabel 4.1–4.6/Gambar 4.1–4.8 (PDF 45–54); frozen metrics/baseline/predictions dan phase4 audit.

**Likely examiner challenge:** Mengapa kompleks kalah persistence, R² negatif, DA<50%, dan underprediction?

**Safest answer:** Level H+1 dapat dekat dengan Close_t. R² negatif berarti SSE di atas SST terhadap mean aktual periode evaluasi. DA menggunakan sign terhadap Close_t, bukan jarak level.317 targets melampaui pre-test max; prediksi lebih rendah konsisten dengan difficulty tracking higher levels, bukan causal proof.

**Do not overclaim:** Tidak mengklaim market efficiency, statistik below-chance50%, extrapolation/flattening sebagai sebab tunggal, year groups sebagai replika setara, atau >$800 pada skala sumber.

## BAB V — Jawaban, batas dan penelitian berikutnya

**Main point:** Jawab rumusan masalah dengan klaim deskriptif terikat periode, jelaskan kontribusi penelitian versus engineering dan saran prospektif.

**Evidence:** §5.1–5.3 (PDF 55–56;bibliografi fisik 57–59); SOURCE_OF_TRUTH dan keputusan statistik.

**Likely examiner challenge:** Jika hasil rendah, apa kontribusi dan perbaikan berikutnya?

**Safest answer:** Hasil menunjukkan implementasi kompleks belum mengalahkan reference pada level; transparansi perbandingan bernilai, tanpa algoritma baru. Studi baru dapat memverifikasi vendor, menetapkan holdout/budget/seeds/ablation sebelum hasil terlihat.

**Do not overclaim:** Tidak universal winner, superiority keluarga, signifikansi/H1/H0, atau retuning atas test saat ini. Administrasi/five-chapter approval belum terbukti.

Lembar pengesahan/pernyataan dan appendix bukan bukti eligibility. Bibliografi 28 entries dan QA 62 pages adalah checkpoint teknis historis, bukan verifikasi 49 administrative requirements. Supervisor tetap perlu mengonfirmasi five-chapter structure, inherited headings/1.5spacing, appendix guidance dan product/signatory applicability. Lihat ADMIN_READINESS_CHECKLIST.md.

---

# Arsip pemetaan naskah checkpoint terdahulu

Materi lama dipertahankan utuh. Pernyataan Phase6FAIL/belum ada rilis/Phase7belum dimulai di bawah adalah historis dan tidak menggantikan checkpoint rilis serta persiapan Phase7A di atas.

<!-- PHASE6R CURRENT -->
# Phase 6R current manuscript checkpoint — technical PASS

Use working/SKRIPSI_MASTER_NUMBERED_WORKING.docx or its exact release/SKRIPSI_SIDANG_CANDIDATE.docx/PDF copies. Word/PDF and complete visual QA are 62/62. All six local defects are resolved; all four methodology diagrams have verified content and credits, and all eight frozen result figures are preserved. The final bibliography has 28 entries (26 retained audit identities plus the two methodology implementation sources). Earlier rendering failures, missing illustrations and 26-entry counts below are historical. No reference research or scientific experiment was rerun for final closure.

The manuscript still reports descriptive frozen results and documented evidence limits. Technical release does not establish administrative sidang readiness or supervisor approval of five chapters, inherited headings/spacing or software-product applicability. See FINAL_MANUSCRIPT_QA_RECOVERY.md and ADMIN_READINESS_CHECKLIST.md. Phase 7 has not started.
<!-- END PHASE6R CURRENT -->

## Historical checkpoint records (superseded by current state above)

# Working manuscript walkthrough — Phase 5

Title remains the v5 title; only working/SKRIPSI_MASTER_WORKING.docx changes. Historical v5 paragraph locators remain in logs/SKRIPSI_FINAL_v5_text.txt. Current navigation uses headings and caption numbers.

| Location | Old claim / defect | New claim / action | Evidence |
|---|---|---|---|
| Abstract / ABSTRAK | Old winner, scores, counts and vague closing-price target | H+1 after-close target; exact four-model CSV scores; GRU level/R2 and RF DA; persistence context | metrics_final.csv; baseline_metrics.csv; run_manifest.json |
| Bab I 1.1–1.3, 1.5, 1.7 | Investment utility, ambiguous scope, statistical question and H1 acceptance rule | Precisely scoped descriptive questions; counts separated; working supposition rather than inferential acceptance | run_manifest.json; STATISTICAL_CLAIMS_DECISION.md; REFERENCES_AUDIT.md |
| Bab II 2.1.10–2.3 | Unqualified R2 comparison, literature superiority/85% claim, obsolete global-normalization flowchart | R2 mathematical comparator; cautious inherited references; canonical text workflow; valid theory retained | REFERENCES_AUDIT.md; EVALUATION.md; executed canonical notebook |
| Bab III 3.1–3.8 | Target/feature/window/split/scaling/CV and hyperparameter descriptions contradicted repair | Shared Close_(t+1), 60×25 windows; raw 1500 tree inputs; isolated internal selection and fresh pre-test refits | run_manifest.json; hyperparameters_final.json; results/executed/* |
| Bab IV 4.1–4.7 | Legacy scores, LSTM winner, tree failure causality and above-$800 narrative | Exact frozen scores and HPs, baseline, eight figures, bias/year diagnostics, qualified split consistency | results/metrics_final.csv; baseline_metrics.csv; hyperparameters_final.json; results/phase4/*; figures/phase4/* |
| Bab V 5.1–5.3 | Universal winner and H1 acceptance | Descriptive metric-specific conclusions; limits and evidence-based follow-up suggestions | RESULTS_INTERPRETATION.md; ERROR_ANALYSIS.md; STATISTICAL_CLAIMS_DECISION.md |
| Contents / lists / captions / appendix | Cached Linear Regression entry, stale caption numbers and obsolete model code | Field-derived contents, chapter caption numbering; canonical excerpt and evidence archive pointers | Current working DOCX; canonical notebook; final HP JSON |

Read methods in order:3.1 target/origin;3.2 counts;3.3 ordered features;3.4 samples/shapes;3.5 chronological isolation;3.6 scaler and DL selection;3.7 tree CV;3.8 common evaluation/DA/baseline/seed. Results:4.1 price/split qualification;4.2 exact selected HPs;4.3 four-model scores;4.4 persistence;4.5 bias/largest errors;4.6 unequal calendar diagnostics;4.7 limits. Conclusions5.1 answer the three questions in1.2 and retain limitations5.2.

- Supervisor review: whether the faculty requires an H0/H1 heading rather than descriptive working suppositions. No inferential acceptance is claimed under either format.
- Full bibliography verification, inherited citation identities/duplicates, formatting/SOP, administrative completion and submission/defense preparation remain later work.
- Vendor/dividend/volume/point-in-time adjustment semantics and exchange-calendar completeness remain unverified; split consistency is qualified.
- One equity/period/H+1/seed, unequal search budgets, overlapping windows and legacy exposure limit generalization. No formal confirmatory significance test or trading-profit evaluation.
- Page-number/TOC aesthetics remain dependent on the Word environment and faculty formatting requirements. Scientific synchronization does not establish sidang readiness.
- Phase 6 NOT STARTED.

## Historical Phase 6 manuscript checkpoint

Read the corrected 26-entry bibliography with REFERENCE_VERIFICATION_REPORT.md. Literature claims are conditional; identifying a publication does not establish NVDA performance evidence. The abstracts are single paragraphs with five keywords and exact frozen numbers, with English before Indonesian. Decimal-comma presentation preserves every reported digit.

Valid theory and equations remain. Two illustrations without established attribution were removed from the working manuscript only. Faculty-supported font, spacing, caption, and section repairs are prepared, but Word fields, the current PDF, page flow, and all-page visual review remain blocked. PHASE 6 FAIL; no release exists. Five-chapter, software-product, and signatory approval remain UNKNOWN. Phase 7 has not started.
